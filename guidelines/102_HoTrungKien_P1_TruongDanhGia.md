# Guideline Cá Nhân · Hồ Trung Kiên (ID: 102 · P1)

- **Họ và tên:** Hồ Trung Kiên
- **MSSV:** `2A202603090`
- **GitHub:** `@TrungKien0905`
- **ID nội bộ:** `102`
- **Vai trò:** **P1 — Trưởng đánh giá**
- **Mã nhóm / SEED:** `004`
- **Chặng dẫn chính:** T2 (10–30′) & T3 (30–45′), kèm tính **Recall có trọng số theo class** cho T6

---

## 1. Danh sách tệp bạn trực tiếp tạo / giữ

| Tệp | Mục đích | Mốc xong |
| --- | --- | --- |
| `ket-qua/metrics_repro.md` | Tái lập số liệu v1 & v2 (gộp + 5 sequence), giải thích chênh lệch | Phút 30 |
| `ket-qua/slices.md` | Cắt lát ≥ 4 lát (tử số/mẫu số `a/b` cho v1 & v2) + phân tích thời gian | Phút 45 |
| `triage_102.json` *(tạm, không commit)* | Kết quả phân loại 10 episode (`#11–#20`) gửi Khanh (`103`) | Phút 80 |
| Bảng **Recall có trọng số theo class** | Tính cho v1 & v2, gửi Điệp (`104`) đưa vào `report/team/group_report.md` | Phút 110 |
| `report/team/2A202603090_HoTrungKien.md` | Báo cáo cá nhân của bạn *(đã tạo sẵn khung)* | Phút 125 |

---

## 2. Chuẩn bị môi trường (Chặng T1 · Phút 0–10 · `[SONG SONG]`)

Chạy trong PowerShell tại thư mục gốc repo:

```powershell
# 1. Cài phụ thuộc Python (>= 3.10)
python -m pip install -r requirements.txt

# 2. Giải nén student_pack.zip ngay tại thư mục gốc repo
Expand-Archive -Path ".\student_pack.zip" -DestinationPath "." -Force

# 3. Kiểm tra môi trường (phải in ra: "Sẵn sàng.")
python check_setup.py

# 4. Chạy thử evalkit
python -m evalkit --metrics sequence_01
```

Mở `error_triage.html` bằng trình duyệt, nhập Mã nhóm **`004`**, bấm **Lấy mẫu 40 episode** để sẵn sàng cho T4.

---

## 3. Chặng T2 · Tái lập số liệu (Phút 10–30 · `[DẪN CHẶNG]`)

- **Task:** `T2-MetricsRepro-102`
- **Tạo tệp:** Sao chép khuôn từ `templates/metrics_repro.md` sang **`ket-qua/metrics_repro.md`** (giữ nguyên bản gốc ở `templates/`):

```powershell
Copy-Item ".\templates\metrics_repro.md" ".\ket-qua\metrics_repro.md"
```

- **Các lệnh cần chạy:**

```powershell
# 1. Chỉ số v1 và v2 theo đúng giao thức mặc định (BEV IoU >= 0.3)
python -m evalkit --metrics all --v1
python -m evalkit --metrics all

# 2. Kiểm tra độ nhạy ngưỡng IoU (thử 0.5) và cách đếm IDSW liên tiếp
python -m evalkit --metrics all --iou 0.5 --v1
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --consecutive-idsw --v1
python -m evalkit --metrics all --consecutive-idsw
```

- **Điền đầy đủ vào `ket-qua/metrics_repro.md`:**
  1. Thay `<tên>` thành `004`.
  2. Dán nguyên văn lệnh đã chạy.
  3. Điền bảng **Gộp 5 sequence**: Recall, Precision, IDSW, Frag cho cả v1 & v2, ghi rõ **Tử số / mẫu số** (vd: `TP / n_gt`, `TP / n_pred`), cách đếm IDSW & Frag, so sánh với số đội mô hình công bố và giải thích mọi chênh lệch.
  4. Điền đủ 2 bảng **Theo sequence (v1)** và **Theo sequence (v2)** cho `sequence_01` → `sequence_05`.
  5. Ghi kết quả thử nghiệm `--iou 0.5` và `--consecutive-idsw` ở mục **Giao thức đã kiểm** để xem kết luận có đổi khi đổi ngưỡng không.
- **Bàn giao lúc phút 30 (`[BÀN GIAO → Điệp 104]`):** Gửi/push `ket-qua/metrics_repro.md` ngay để Điệp điền Slide 2 và phần T2 của `group_report.md`.

---

## 4. Chặng T3 · Cắt lát & Phân tích thời gian (Phút 30–45 · `[DẪN CHẶNG]`)

- **Task:** `T3-Slices-102`
- **Tạo tệp:** Sao chép khuôn từ `templates/slices.md` sang **`ket-qua/slices.md`**:

```powershell
Copy-Item ".\templates\slices.md" ".\ket-qua\slices.md"
```

- **Chạy script Python cắt lát trên cả 5 sequence** (dùng cùng tập hộp nhãn cho v1 và v2, hộp khớp khi `lab_match >= 0`). Bạn có thể chạy nhanh script inline trong PowerShell hoặc lưu tạm ngoài Git (không commit file script tạm):

```powershell
python -c "
import numpy as np
from evalkit import SEQS, load_seq, match_all

def eval_slice(name, pred_fn):
    res = {}
    for v1 in (True, False):
        num = den = 0
        for s in SEQS:
            seq = load_seq(s, v1=v1)
            M = match_all(seq)
            mask = pred_fn(seq)
            matched = M['lab_match'] >= 0
            num += int((mask & matched).sum())
            den += int(mask.sum())
        res['v1' if v1 else 'v2'] = (num, den)
    for k in ('v1', 'v2'):
        a, b = res[k]
        pct = f'{100*a/b:.1f}%' if b else 'N/A'
        res[k] = f'{pct} ({a}/{b})'
    print(f'{name:<28} | v1: {res[\"v1\"]:<18} | v2: {res[\"v2\"]}')

# 1. Khoảng cách BEV
eval_slice('Dist 0-10m', lambda seq: np.hypot(seq['labels']['box'][:,0], seq['labels']['box'][:,1]) < 10)
eval_slice('Dist 10-30m', lambda seq: (np.hypot(seq['labels']['box'][:,0], seq['labels']['box'][:,1]) >= 10) & (np.hypot(seq['labels']['box'][:,0], seq['labels']['box'][:,1]) < 30))
eval_slice('Dist >=30m', lambda seq: np.hypot(seq['labels']['box'][:,0], seq['labels']['box'][:,1]) >= 30)

# 2. Theo class 1..5
for c in range(1, 6):
    eval_slice(f'Class {c}', lambda seq, c=c: seq['labels']['cls'] == c)

# 3. Số điểm LiDAR trong hộp nhãn (< 8 điểm vs >= 8 điểm)
def pts_mask(seq, lo, hi):
    L = seq['labels']
    pts = np.array([seq['support'].get(('label', int(L['frame'][i]), int(L['id'][i])), (0, 0))[0] for i in range(len(L['id']))])
    return (pts >= lo) & (pts < hi)
eval_slice('LiDAR < 8 pts', lambda seq: pts_mask(seq, 0, 8))
eval_slice('LiDAR >= 8 pts', lambda seq: pts_mask(seq, 8, 10**9))

# 4. Gần khoảng đứt dữ liệu (trong vòng +/- 2 frame quanh gap trong ego.json)
def near_gap_mask(seq):
    f = seq['labels']['frame']
    gaps = seq['gaps']
    if not gaps: return np.zeros(len(f), dtype=bool)
    return np.array([any(abs(int(fr) - g) <= 2 or abs(int(fr) - (g - 1)) <= 2 for g in gaps) for fr in f])
eval_slice('Near data gap (+/-2f)', near_gap_mask)

# 5. Vị trí trong sequence (đầu 0-19, giữa 20-39, cuối 40-59)
eval_slice('Frames 0-19 (dau)', lambda seq: seq['labels']['frame'] < 20)
eval_slice('Frames 20-39 (giua)', lambda seq: (seq['labels']['frame'] >= 20) & (seq['labels']['frame'] < 40))
eval_slice('Frames 40-59 (cuoi)', lambda seq: seq['labels']['frame'] >= 40)
"
```

- **Điền vào `ket-qua/slices.md`:**
  - Mỗi ô ghi đủ tỉ lệ và `(a/b)`, ví dụ `71,2% (412/579)`.
  - Nếu mẫu số `< 30`, ghi chú rõ **"ít mẫu"**.
  - Trả lời rõ 2 câu hỏi cuối trong `slices.md`:
    1. Lát nào suy giảm nhiều nhất từ v1 sang v2? (chỉ ra lát làm thay đổi kết luận chung)
    2. Lát nào recall thấp ở cả hai bản (nghi do nhãn/cảm biến/quy trình chứ không riêng v2)?
- **Bàn giao lúc phút 45 (`[BÀN GIAO → Toàn nhóm & Điệp 104]`):** Thông báo nhanh 2–3 lát nổi bật nhất để cả nhóm lưu ý khi phân loại T4, và gửi `ket-qua/slices.md` cho Điệp điền Slide 3.

---

## 5. Chặng T4 · Phân loại 40 episode (Phút 45–90)

### Bước 5.1 — Phân loại phần của bạn (Phút 45–70 · `[SONG SONG]`)
- **Task:** `T4-Triage-102`
- Mở `error_triage.html` → mã nhóm `004` → Thẻ **3 · Mẫu 40 & phân loại**.
- Xử lý **10 episode: `#11` đến `#20`**.
- Gán `root_cause` ∈ `{MDL, LBL, SNS, PRC}`, bấm **"Chèn số liệu"** và viết câu bằng chứng có **ít nhất 1 con số**.
- Xuất dự phòng ra `triage_102.json` *(không commit)*.

### Bước 5.2 — Phản biện chéo (Phút 70–80 · `[PHỤ THUỘC Bảo xong #01–#05]`)
- **Task:** `T4-CrossReview-102`
- Kiểm tra chéo **5 episode `#01–#05`** của Bảo (`101`): rà số liệu, rà giả thuyết thay thế, góp ý chỉnh sửa nếu cần.
- Đồng thời trao đổi với Khanh (`103`) về 5 episode `#11–#15` của bạn mà Khanh kiểm chéo.

### Bước 5.3 — Bàn giao (Phút 80 · `[BÀN GIAO → Khanh 103]`)
- Gửi `triage_102.json` cho Khanh (`103`) hợp nhất vào `ket-qua/triage.json`.

---

## 6. Chặng T5 · Tính Recall có trọng số theo class (Phút 90–110 · `[SONG SONG]` với Bảo P3)

> Trong lúc Bảo (`101`) & Khanh (`103`) làm `fixes.csv`, bạn tính phần **Recall có trọng số theo class (8 điểm trong Rubric)**!

- **Task:** `T5-WeightedRecall-102`
- Chọn bộ trọng số dương hợp lý theo mức độ nghiêm trọng an toàn (ví dụ: `weight = {1: 1, 2: 1, 3: 1, 4: 2, 5: 2}` — ưu tiên đối tượng dễ tổn thương như người đi bộ/xe hai bánh ở class 4–5; nêu rõ lý do chọn trọng số). Dùng **cùng 1 bộ trọng số** cho v1 và v2.
- Chạy script Python tính đúng **tổng trọng số hộp nhãn đã khớp** (tử số) và **tổng trọng số mọi hộp nhãn** (mẫu số), kèm IDSW báo riêng:

```powershell
python -c "
import numpy as np
from evalkit import SEQS, load_seq, match_all, count_seq

# Điều chỉnh trọng số dương theo class 1..5 nếu nhóm thống nhất khác
W = {1: 1, 2: 1, 3: 1, 4: 2, 5: 2}

for v1 in (True, False):
    w_tp = w_gt = tp = gt = idsw = 0
    for s in SEQS:
        seq = load_seq(s, v1=v1)
        M = match_all(seq)
        c = count_seq(seq, M)
        cls = seq['labels']['cls']
        ws = np.array([W.get(int(x), 1) for x in cls])
        matched = M['lab_match'] >= 0
        w_tp += int(ws[matched].sum())
        w_gt += int(ws.sum())
        tp += c['tp']; gt += c['n_gt']; idsw += c['idsw']
    ver = 'v1' if v1 else 'v2'
    print(f'{ver}: Recall thuong = {100*tp/gt:.2f}% ({tp}/{gt}) | Recall co trong so = {100*w_tp/w_gt:.2f}% ({w_tp}/{w_gt}) | IDSW = {idsw}')
"
```

- **Bàn giao lúc phút 110 (`[BÀN GIAO → Điệp 104]`):** Gửi bảng kết quả, lý do chọn trọng số, nhận xét so sánh chênh lệch v1 → v2 giữa recall thường vs recall có trọng số, và IDSW riêng cho Điệp đưa vào `report/team/group_report.md`.

---

## 7. Chặng T6–T7 · Báo cáo cá nhân, Trình bày & Exit Ticket (Phút 110–180)

1. **Phút 110–125 (`[SONG SONG]`):** Hoàn thiện tệp **`report/team/2A202603090_HoTrungKien.md`** (báo cáo cá nhân) rồi báo Bảo (`101`) trước phút 125 để kịp tag `nop-d28`.
   - *(Tùy chọn nâng cao nếu dư giờ)*: hỗ trợ viết 1 script trong `src/tinh-nang/` cho phần điểm cộng +6đ.
2. **Phút 135–175:** Trình bày **Slide 2 & Slide 3** (Tái lập số liệu & Cắt lát, ~1.5 phút) và trả lời chất vấn về giao thức đo / tử số mẫu số.
3. **Phút 175–180:** Tự hoàn thành Exit ticket (3 câu) và nộp URL repo nhóm lên LMS.
