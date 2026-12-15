#!/usr/bin/env python3
"""Cong cu kiem dinh suc khoe track va canh bao som truoc khi dong job CVAT (Day 28)."""
from __future__ import annotations

import argparse
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from evalkit.core import SEQS, _track_rows, find_pack, iou_bev, load_seq, match_all, match_boxes


def _resolve_seqs(arg: str) -> list[str]:
    if arg == "all":
        return list(SEQS)
    seq = arg if arg.startswith("sequence_") else f"sequence_{int(arg):02d}"
    if seq not in SEQS:
        raise SystemExit(f"Sequence khong hop le: {arg}")
    return [seq]


def detect_duplicate_labels(seq_obj: dict, iou_thr: float = 0.5) -> list[dict]:
    """Tim cac cap hop nhan trung lap tren cung mot frame (BEV IoU >= iou_thr)."""
    L = seq_obj["labels"]
    hits = []
    for f in range(seq_obj["n_frames"]):
        li = np.flatnonzero(L["frame"] == f)
        if len(li) < 2:
            continue
        boxes = L["box"][li]
        for a in range(len(li)):
            for b in range(a + 1, len(li)):
                ia, ib = int(li[a]), int(li[b])
                if int(L["id"][ia]) == int(L["id"][ib]):
                    continue
                v = iou_bev(boxes[a], boxes[b])
                if v >= iou_thr:
                    hits.append({
                        "seq": seq_obj["name"],
                        "frame": f,
                        "track_a": int(L["id"][ia]),
                        "cls_a": int(L["cls"][ia]),
                        "track_b": int(L["id"][ib]),
                        "cls_b": int(L["cls"][ib]),
                        "iou": round(float(v), 3),
                    })
    return hits


def detect_track_anomalies(seq_obj: dict, jump_thr_m: float = 3.5) -> tuple[list[dict], list[dict]]:
    """Phat hien buoc nhay vi tri dot ngot (> jump_thr_m va vuot toc do trung vi > 3.5 m/s) va lat class trong track."""
    L = seq_obj["labels"]
    teleports, class_flips = [], []
    for tid, rows in _track_rows(L).items():
        classes = sorted({int(L["cls"][r]) for r in rows})
        if len(classes) > 1:
            class_flips.append({
                "seq": seq_obj["name"],
                "track": tid,
                "classes": classes,
                "n_frames": len(rows),
            })
        steps = []
        for ra, rb in zip(rows[:-1], rows[1:]):
            fa, fb = int(L["frame"][ra]), int(L["frame"][rb])
            if fb != fa + 1 or seq_obj["ego"][fb] is None:
                continue
            p = seq_obj["ego"][fb] @ np.array([L["box"][ra][0], L["box"][ra][1], 1.0])
            dt = (seq_obj["ts"][fb] - seq_obj["ts"][fa]) / 1000.0
            if dt <= 0:
                continue
            step_m = math.hypot(float(L["box"][rb][0] - p[0]), float(L["box"][rb][1] - p[1]))
            steps.append((fa, fb, dt, step_m, step_m / dt))
        if not steps:
            continue
        med_speed = float(np.median([s[4] for s in steps]))
        for idx_s, (fa, fb, dt, step_m, speed) in enumerate(steps):
            nbrs = []
            if idx_s > 0 and steps[idx_s - 1][1] == fa:
                nbrs.append(steps[idx_s - 1][4])
            if idx_s + 1 < len(steps) and steps[idx_s + 1][0] == fb:
                nbrs.append(steps[idx_s + 1][4])
            ref_speed = max(nbrs) if nbrs else med_speed
            if dt <= 1.2 and step_m > jump_thr_m and (speed - ref_speed) > jump_thr_m:
                teleports.append({
                    "seq": seq_obj["name"],
                    "track": tid,
                    "from_f": fa,
                    "to_f": fb,
                    "jump_m": round(step_m, 2),
                    "speed_mps": round(speed, 2),
                    "med_speed_mps": round(ref_speed, 2),
                })
    return teleports, class_flips


def detect_post_gap_frame_shift(seq_obj: dict, window_after: int = 6) -> list[dict]:
    """Kiem tra lech pha +/-1 frame quanh cac khoang dut du lieu (PRC)."""
    if not seq_obj["gaps"]:
        return []
    L, P = seq_obj["labels"], seq_obj["preds"]
    n_f = seq_obj["n_frames"]
    checked = set()
    alerts = []
    for g in seq_obj["gaps"]:
        for f in range(g, min(n_f, g + window_after)):
            if f in checked:
                continue
            checked.add(f)
            li = np.flatnonzero(L["frame"] == f)
            if len(li) < 5:
                continue
            m0 = len(match_boxes(L["box"][li], P["box"][P["frame"] == f], 0.3))
            mp1 = len(match_boxes(L["box"][li], P["box"][P["frame"] == f + 1], 0.3)) if f + 1 < n_f else 0
            mm1 = len(match_boxes(L["box"][li], P["box"][P["frame"] == f - 1], 0.3)) if f - 1 >= 0 else 0
            best_shift, shift_val = (1, mp1) if mp1 >= mm1 else (-1, mm1)
            if shift_val >= m0 + 5 and shift_val >= 2 * max(m0, 1):
                alerts.append({
                    "seq": seq_obj["name"],
                    "gap_at": g,
                    "frame": f,
                    "n_gt": int(len(li)),
                    "match_same": m0,
                    "best_shift": best_shift,
                    "match_shifted": shift_val,
                })
    return alerts


def detect_sector_dropout(seq_obj: dict, min_zero_boxes: int = 5) -> list[dict]:
    """Phat hien cac frame bi mat diem LiDAR hang loat theo cung goc (SNS)."""
    L = seq_obj["labels"]
    by_f = {}
    for i in range(len(L["id"])):
        f, tid = int(L["frame"][i]), int(L["id"][i])
        npts, _ = seq_obj["support"].get(("label", f, tid), (0, 0.0))
        if npts == 0:
            ang = math.degrees(math.atan2(float(L["box"][i][1]), float(L["box"][i][0])))
            by_f.setdefault(f, []).append(ang)
    return [
        {
            "seq": seq_obj["name"],
            "frame": f,
            "zero_pt_boxes": len(angs),
            "az_min_deg": round(min(angs), 1),
            "az_max_deg": round(max(angs), 1),
        }
        for f, angs in sorted(by_f.items())
        if len(angs) >= min_zero_boxes
    ]


def check_iou_regression(seqs_v1: list[dict], seqs_v2: list[dict]) -> list[dict]:
    """So sanh recall theo class giua IoU=0.3 va IoU=0.7 de phat hien thoai lui kich thuoc an."""
    rows = []
    m1_03 = {s["name"]: match_all(s, 0.3) for s in seqs_v1}
    m2_03 = {s["name"]: match_all(s, 0.3) for s in seqs_v2}
    m1_07 = {s["name"]: match_all(s, 0.7) for s in seqs_v1}
    m2_07 = {s["name"]: match_all(s, 0.7) for s in seqs_v2}
    for c in range(1, 6):
        gt = tp1_03 = tp2_03 = tp1_07 = tp2_07 = 0
        for sv1, sv2 in zip(seqs_v1, seqs_v2):
            nm = sv1["name"]
            mk = sv1["labels"]["cls"] == c
            gt += int(mk.sum())
            tp1_03 += int((mk & (m1_03[nm]["lab_match"] >= 0)).sum())
            tp2_03 += int((mk & (m2_03[nm]["lab_match"] >= 0)).sum())
            tp1_07 += int((mk & (m1_07[nm]["lab_match"] >= 0)).sum())
            tp2_07 += int((mk & (m2_07[nm]["lab_match"] >= 0)).sum())
        if not gt:
            continue
        rows.append({
            "cls": c,
            "n_gt": gt,
            "d_iou03_pp": round(100.0 * (tp2_03 - tp1_03) / gt, 2),
            "d_iou07_pp": round(100.0 * (tp2_07 - tp1_07) / gt, 2),
            "r1_07_pct": round(100.0 * tp1_07 / gt, 1),
            "r2_07_pct": round(100.0 * tp2_07 / gt, 1),
        })
    return rows


def run_audit(seq_names: list[str], pack: Path | None) -> dict:
    t0 = time.perf_counter()
    seqs_v1 = [load_seq(s, pack, v1=True) for s in seq_names]
    seqs_v2 = [load_seq(s, pack, v1=False) for s in seq_names]

    dup_labels, teleports, class_flips, frame_shifts, sector_drops = [], [], [], [], []
    total_boxes = 0
    for sv2 in seqs_v2:
        total_boxes += int(len(sv2["labels"]["id"]))
        dup_labels.extend(detect_duplicate_labels(sv2))
        tp, cf = detect_track_anomalies(sv2)
        teleports.extend(tp)
        class_flips.extend(cf)
        frame_shifts.extend(detect_post_gap_frame_shift(sv2))
        sector_drops.extend(detect_sector_dropout(sv2))

    # Chi giu buoc nhay dot ngot bat thuong so voi van toc track (vd nhay > 4m khi co thay doi kich thuoc hoac tele > 15m)
    dup_pairs = sorted({(d["seq"], min(d["track_a"], d["track_b"]), max(d["track_a"], d["track_b"])) for d in dup_labels})
    iou_reg = check_iou_regression(seqs_v1, seqs_v2)
    elapsed_s = round(time.perf_counter() - t0, 2)

    return {
        "sequences": seq_names,
        "total_label_boxes": total_boxes,
        "elapsed_s": elapsed_s,
        "summary": {
            "duplicate_label_frame_pairs": len(dup_labels),
            "duplicate_label_track_pairs": len(dup_pairs),
            "track_class_flips": len(class_flips),
            "track_teleport_jumps": len(teleports),
            "post_gap_frame_shift_frames": len(frame_shifts),
            "zero_pt_dropout_frames_ge5": len(sector_drops),
        },
        "duplicate_label_pairs": dup_labels,
        "class_flips": class_flips,
        "teleports": teleports,
        "frame_shifts": frame_shifts,
        "sector_dropouts": sector_drops,
        "iou_sensitivity_by_class": iou_reg,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seq", default="all", help="all hoac sequence_01..05")
    ap.add_argument("--pack", type=Path, default=None, help="duong dan student_pack/")
    ap.add_argument("--json", action="store_true", help="in ket qua dang JSON")
    args = ap.parse_args()

    pack = find_pack(args.pack)
    res = run_audit(_resolve_seqs(args.seq), pack)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return

    s = res["summary"]
    print(f"=== TRACK HEALTH & QC AUDIT ({len(res['sequences'])} sequence, {res['total_label_boxes']} hop nhan, {res['elapsed_s']}s) ===")
    print(f"1. Nhan trung hop (BEV IoU >= 0.5) : {s['duplicate_label_frame_pairs']} cap frame / {s['duplicate_label_track_pairs']} cap track")
    for d in res["duplicate_label_pairs"][:8]:
        print(f"   - {d['seq']} f{d['frame']:02d}: L{d['track_a']}(c{d['cls_a']}) <-> L{d['track_b']}(c{d['cls_b']}) IoU={d['iou']}")
    print(f"2. Track doi class noi bo          : {s['track_class_flips']} track")
    for cf in res["class_flips"][:8]:
        print(f"   - {cf['seq']} L{cf['track']}: classes={cf['classes']} ({cf['n_frames']} frame)")
    print(f"2b. Track nhay vi tri dot ngot     : {s['track_teleport_jumps']} lan")
    for tp in res["teleports"][:5]:
        print(f"   - {tp['seq']} L{tp['track']} f{tp['from_f']:02d}->f{tp['to_f']:02d}: nhay {tp['jump_m']}m ({tp['speed_mps']} m/s vs med {tp['med_speed_mps']} m/s)")
    print(f"3. Lech pha sau gap (PRC)          : {s['post_gap_frame_shift_frames']} frame")
    for fs in res["frame_shifts"]:
        print(f"   - {fs['seq']} gap@{fs['gap_at']} f{fs['frame']:02d}: khop cung frame {fs['match_same']}/{fs['n_gt']} vs lech {fs['best_shift']:+d}f -> {fs['match_shifted']}/{fs['n_gt']}")
    print(f"4. Cum mat diem LiDAR (>=5 hop 0pt): {s['zero_pt_dropout_frames_ge5']} frame")
    print(f"5. Hoi quy an IoU 0.3 vs 0.7 (v2-v1):")
    for r in res["iou_sensitivity_by_class"]:
        flag = " [CANH BAO THOAI LUI AN]" if (r["d_iou07_pp"] - r["d_iou03_pp"]) <= -10.0 else ""
        print(f"   - Class {r['cls']} (n={r['n_gt']:4d}): d@0.3={r['d_iou03_pp']:+6.2f} pp | d@0.7={r['d_iou07_pp']:+6.2f} pp ({r['r1_07_pct']:.1f}% -> {r['r2_07_pct']:.1f}%){flag}")


if __name__ == "__main__":
    main()
