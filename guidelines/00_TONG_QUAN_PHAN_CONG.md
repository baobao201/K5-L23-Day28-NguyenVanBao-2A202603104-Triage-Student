# Tổng quan phân công & điều phối · Lab Day 28 (Nhóm 004)

## 1. Thông tin chung & Thiết lập bắt buộc

| Thông số | Giá trị cố định | Ghi chú |
| --- | --- | --- |
| **Tên nhóm** | `Nhóm 004` | Dùng nhất quán trong mọi báo cáo & slide |
| **Mã nhóm / SEED** | `004` | Nhập vào `error_triage.html` và `python -m evalkit --sample 004`. **Tuyệt đối không đổi** sau phút 10 |
| **Gói dữ liệu lab** | `student_pack.zip` → giải nén thành `student_pack/` | Đặt ngay tại thư mục gốc repo, cạnh `error_triage.html` (đã có trong `.gitignore`) |
| **Dữ liệu gốc tham khảo** | `E:\VinUni\Labs\Data-VF` (`sequence_01..05/cameras, lidar, calib.json`) | Chỉ dùng đối chiếu cục bộ nếu cần kiểm tra ngữ cảnh cảm biến/camera; **tuyệt đối không chụp, không chia sẻ, không commit** |

### Bảng thành viên & ID nội bộ

| ID nội bộ | Họ và tên | MSSV | GitHub | Vai trò | File guideline cá nhân |
| :---: | --- | --- | --- | --- | --- |
| `101` | **Nguyễn Văn Bảo** *(Lead)* | `2A202603104` | `@baobao201` | **P3 + P5** · Trưởng sửa nhãn kiêm Điều phối | `guidelines/101_NguyenVanBao_P3_P5_Lead.md` |
| `102` | **Hồ Trung Kiên** | `2A202603090` | `@TrungKien0905` | **P1** · Trưởng đánh giá | `guidelines/102_HoTrungKien_P1_TruongDanhGia.md` |
| `103` | **Vũ Duy Khanh** | `2A202603142` | `@o0DzeroK0o` | **P2** · Trưởng phân loại | `guidelines/103_VuDuyKhanh_P2_TruongPhanLoai.md` |
| `104` | **Nguyễn Tuấn Điệp** | `2A202603057` | `@diepnguyentuan` | **P4** · Trưởng báo cáo | `guidelines/104_NguyenTuanDiep_P4_TruongBaoCao.md` |

---

## 2. Sơ đồ phụ thuộc & Luồng làm việc song song

```mermaid
flowchart TD
    T1["T1 (0–10′) Cả 4 người: Setup + check_setup.py<br/>Bảo: chốt TEAM.md | Khanh: --sample 004"]

    T2_P1["T2 (10–30′) Kiên (P1)<br/>metrics_repro.md"]
    T2_P2["T2 (10–30′) Khanh (P2) [SONG SONG]<br/>Rà heatmap 5 seq + chuẩn bị T4"]
    T2_P4["T2 (10–30′) Điệp (P4) [SONG SONG]<br/>Dựng khung group_report, decision, 5 slide"]
    T2_P3["T2 (10–30′) Bảo (P3+P5) [SONG SONG]<br/>Kiểm repo/quyền coach + bảng chia 40 ep"]

    T3_P1["T3 (30–45′) Kiên (P1)<br/>slices.md (≥4 lát, a/b)"]
    T3_P4["T3 (30–45′) Điệp (P4) [SONG SONG]<br/>Điền số T2 vào Slide 1–2 + hỗ trợ kiểm lát"]
    T3_P23["T3 (30–45′) Khanh & Bảo [SONG SONG]<br/>Xem trước ep đầu của phần mình (SEED 004)"]

    T4_SPLIT["T4a (45–70′) SONG SONG 4 NGƯỜI<br/>Bảo #01–10 | Kiên #11–20 | Khanh #21–30 | Điệp #31–40"]
    T4_REV["T4b (70–80′) PHẢN BIỆN CHÉO SONG SONG<br/>Kiên→Bảo | Khanh→Kiên | Điệp→Khanh | Bảo→Điệp"]
    T4_MERGE["T4c (80–90′) Khanh (P2) [PHỤ THUỘC]<br/>Hợp nhất 4 triage.json → ket-qua/triage.json (40/40)"]

    T5_FIX["T5 (90–110′) Bảo (P3+P5) + Khanh [PHỤ THUỘC T4]<br/>ket-qua/fixes.csv (≤30 ops) + tag fixes-d28 (MỐC CỨNG 110′)"]
    T5_WR["T5 (90–110′) Kiên (P1) [SONG SONG]<br/>Tính Recall có trọng số theo class (v1 & v2)"]
    T5_REP["T5 (90–110′) Điệp (P4) [SONG SONG]<br/>Điền T2, T3, T4 vào group_report.md + Slide 1–4"]

    T6_FIN["T6 (110–125′) Điệp (P4) [PHỤ THUỘC T5]<br/>Hoàn thiện group_report.md, decision.md, present.pdf"]
    T6_IND["T6 (110–125′) SONG SONG 4 NGƯỜI<br/>Hoàn thiện report/team/<MSSV>_<HoTen>.md"]
    T6_TAG["T6 (125–135′) Bảo (Lead) [PHỤ THUỘC]<br/>Tổng kiểm git + tag nop-d28 (MỐC CỨNG 135′)"]

    T7["T7 (135–180′) Trình bày 6′ + Chất vấn 2′<br/>175–180′: Cả 4 người làm Exit ticket + nộp link LMS"]

    T1 --> T2_P1 & T2_P2 & T2_P4 & T2_P3
    T2_P1 --> T3_P1 & T3_P4
    T2_P2 --> T3_P23
    T2_P3 --> T3_P23
    T2_P4 --> T3_P4
    T3_P1 --> T4_SPLIT
    T3_P23 --> T4_SPLIT
    T4_SPLIT --> T4_REV --> T4_MERGE
    T4_MERGE --> T5_FIX & T5_REP
    T3_P1 --> T5_WR
    T5_FIX --> T6_FIN
    T5_WR --> T6_FIN
    T5_REP --> T6_FIN
    T6_FIN --> T6_TAG
    T6_IND --> T6_TAG
    T6_TAG --> T7
```

---

## 3. Bảng chia 40 Episode & Phản biện chéo (Chặng T4 · Phút 45–90)

Sau khi chạy `python -m evalkit --sample 004` (hoặc nhập mã `004` trên `error_triage.html`), danh sách 40 episode được đánh số theo thứ tự xuất hiện `#01` → `#40`:

| Thành viên (ID) | Phân loại chính (45–70′) | Phản biện chéo (70–80′) | File xuất tạm gửi Khanh (phút 80) |
| --- | --- | --- | --- |
| **Nguyễn Văn Bảo** (`101`) | `#01` – `#10` (10 ep) | `#31` – `#35` (của Điệp) | `triage_101.json` *(không commit)* |
| **Hồ Trung Kiên** (`102`) | `#11` – `#20` (10 ep) | `#01` – `#05` (của Bảo) | `triage_102.json` *(không commit)* |
| **Vũ Duy Khanh** (`103`) | `#21` – `#30` (10 ep) | `#11` – `#15` (của Kiên) | `triage_103.json` *(nhập trực tiếp)* |
| **Nguyễn Tuấn Điệp** (`104`) | `#31` – `#40` (10 ep) | `#21` – `#25` (của Khanh) | `triage_104.json` *(không commit)* |

> **Lưu ý:** Không được gán hàng loạt theo loại lỗi (vd: mọi `id` là `MDL`). Mọi `evidence` bắt buộc có **ít nhất 1 con số**. Khi chưa đủ chứng cứ, chọn mã tạm và ghi rõ số đo + giả thuyết còn lại + phép đo phân biệt.

---

## 4. Danh mục tệp nộp & Mốc giờ cứng

| Mốc giờ | Chặng | Tệp nộp (đúng đường dẫn) | Người chịu trách nhiệm | Hành động nộp |
| --- | --- | --- | --- | --- |
| **Phút 10** | T1 | `TEAM.md` | Bảo (`101`) | Kiểm `python check_setup.py` in `Sẵn sàng.` |
| **Phút 30** | T2 | `ket-qua/metrics_repro.md` | Kiên (`102`) | Đủ v1, v2, gộp & 5 sequence, tử số/mẫu số |
| **Phút 45** | T3 | `ket-qua/slices.md` | Kiên (`102`) | ≥ 4 lát, mỗi ô có `a/b`, phân tích thời gian/khoảng đứt |
| **Phút 90** | T4 | `ket-qua/triage.json`, `ket-qua/sample40.json` | Khanh (`103`) | Đủ 40/40 mã & số; gửi qua kênh nội bộ coach thông báo |
| **Phút 110** *(CỨNG)* | T5 | `ket-qua/fixes.csv` | Bảo (`101`) | ≤ 30 thao tác; **commit & push tag `fixes-d28`** (1 lần duy nhất) |
| **Phút 135** *(CỨNG)* | T6 | `report/team/group_report.md`<br>`report/team/2A202603104_NguyenVanBao.md`<br>`report/team/2A202603090_HoTrungKien.md`<br>`report/team/2A202603142_VuDuyKhanh.md`<br>`report/team/2A202603057_NguyenTuanDiep.md`<br>`ket-qua/decision.md`<br>`ket-qua/present.pdf` | Điệp (`104`) + Cả nhóm + Bảo (`101`) | Bảo kiểm `git diff --cached --name-only`, **commit & push tag `nop-d28`** + `git push origin HEAD` |
| **Phút 135–175** | T7 | Trình bày 6′ + Chất vấn 2′ | Cả nhóm | Slide 1 (Bảo 1′), Slide 2–3 (Kiên 1.5′), Slide 4 (Khanh 1.5′), Slide 5 (Điệp 2′) |
| **Phút 175–180** | T7 | Exit ticket (3 câu) + Link repo lên LMS | Từng cá nhân | Mỗi người tự nộp theo tài khoản LMS cá nhân |

---

## 5. Phần nâng cao tùy chọn (+10 điểm cộng — chỉ làm khi tiến độ chính an toàn)

- **Phần A (+4đ) — `ket-qua/cvat_features.md`:** Ít nhất 5 tính năng CVAT gắn với vấn đề thực tế nhóm gặp (nêu seq/track/episode kèm số liệu). Mỗi thành viên đóng góp 1–2 tính năng, Khanh/Bảo tổng hợp.
- **Phần B (+6đ) — `src/tinh-nang/` + Slide 6 trong `present.pdf`:** Kiên hoặc Bảo hiện thực 1 script Python mở rộng `evalkit` (chạy được trên `student_pack/`, hướng dẫn ≤ 5 dòng, 1 con số đo hiệu quả, demo ≤ 2 phút trong tổng 6 phút trình bày).

---

## 6. Quy tắc bảo mật dữ liệu (`RULES.md` — Bắt buộc tuân thủ)

1. **Tuyệt đối không commit** `student_pack/`, `student_pack.zip`, file tạm `triage_10*.json`, ảnh chụp màn hình BEV/heatmap, hay bất kỳ dữ liệu nào từ `E:\VinUni\Labs\Data-VF`.
2. **Không chèn ảnh chụp màn hình** trình xem BEV hay bản đồ nhiệt vào `present.pdf`, báo cáo hay chat. Khi trình bày nếu cần minh họa thì mở `error_triage.html` trực tiếp trên máy.
3. Khi commit để tạo tag `fixes-d28` và `nop-d28`, chỉ `git add` đúng các tệp trong bảng ở `SUBMISSION.md` (không stage `guidelines/` nếu không muốn nộp kèm vào repo chấm bài).
