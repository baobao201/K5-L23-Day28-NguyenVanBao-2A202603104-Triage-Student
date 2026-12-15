# Guideline Cá Nhân · Nguyễn Tuấn Điệp (ID: 104 · P4)

- **Họ và tên:** Nguyễn Tuấn Điệp
- **MSSV:** `2A202603057`
- **GitHub:** `@diepnguyentuan`
- **ID nội bộ:** `104`
- **Vai trò:** **P4 — Trưởng báo cáo**
- **Mã nhóm / SEED:** `004`
- **Chặng dẫn chính:** T6 (110–135′) — Giữ `report/team/group_report.md`, `ket-qua/decision.md`, `ket-qua/present.pdf`

---

## 1. Danh sách tệp bạn trực tiếp tạo / giữ

| Tệp | Mục đích | Mốc xong |
| --- | --- | --- |
| `triage_104.json` *(tạm, không commit)* | Kết quả phân loại 10 episode (`#31–#40`) gửi Khanh (`103`) | Phút 80 |
| `report/team/group_report.md` | Báo cáo 1 trang gửi đội mô hình *(điền tại chỗ, đã ghi sẵn Nhóm 004)* | Phút 125 |
| `ket-qua/decision.md` | Quyết định Release / Hold / Rework có điều kiện & số liệu | Phút 125 |
| `ket-qua/present.pdf` | 5 slide trình bày (thêm slide 6 nếu nhóm làm phần nâng cao) | Phút 125 |
| `report/team/2A202603057_NguyenTuanDiep.md` | Báo cáo cá nhân của bạn *(đã tạo sẵn khung)* | Phút 125 |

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
```

Mở `error_triage.html` bằng trình duyệt, nhập Mã nhóm **`004`**, bấm **Lấy mẫu 40 episode** để sẵn sàng cho T4.

---

## 3. Chặng T2–T3 · Dựng khung hồ sơ & Slide sớm (Phút 10–45 · `[SONG SONG]` với Kiên P1)

Đừng đợi đến phút 110 mới tạo file báo cáo! Trong phút 10–45 bạn làm song song các bước sau:

1. **Task:** `T2T3-ReportScaffold-104`
2. **Tạo `ket-qua/decision.md`** từ mẫu `templates/decision.md` (giữ nguyên bản gốc trong `templates/`):
   ```powershell
   Copy-Item ".\templates\decision.md" ".\ket-qua\decision.md"
   ```
   Thay `<tên>` thành `004`.
3. **Dựng khung 5 slide trình bày** (trên PowerPoint / Google Slides / Canva — cuối T6 xuất ra **`ket-qua/present.pdf`**):
   - **Slide 1:** Giả thuyết đội mô hình, giao thức đo (BEV IoU ≥ 0,3, greedy, class-agnostic, gộp 5 seq) và phương pháp đánh giá độc lập của Nhóm `004`.
   - **Slide 2:** Số liệu tái lập v1 vs v2 (Recall, Precision, IDSW, Frag — đủ tử số/mẫu số) & giải thích chênh lệch.
   - **Slide 3:** Kết quả cắt lát (khoảng cách, class, `< 8` điểm LiDAR, gần khoảng đứt) & lát làm thay đổi kết luận.
   - **Slide 4:** Kết quả phân loại 40 episode (SEED `004`: MDL / LBL / SNS / PRC) kèm bằng chứng tiêu biểu có số + tóm tắt kết quả sửa nhãn `fixes.csv`.
   - **Slide 5:** Recall có trọng số theo class + Quyết định **Release / Hold / Rework** kèm điều kiện & ưu tiên hành động.
   - *(Lưu ý `RULES.md`)*: **TUYỆT ĐỐI KHÔNG chèn ảnh chụp màn hình BEV hay bản đồ nhiệt** vào slide hay báo cáo! Chỉ dùng bảng số liệu tổng hợp và biểu đồ tự vẽ từ số tổng hợp.
4. **Phút 30–45 (`[PHỤ THUỘC Kiên xong T2]`):** Nhận `ket-qua/metrics_repro.md` từ Kiên (`102`), điền ngay bảng số liệu T2 vào **Slide 2** và mục **"Suy giảm recall"** của `report/team/group_report.md`; đồng thời hỗ trợ Kiên rà soát mẫu số các lát ở T3.

---

## 4. Chặng T4 · Phân loại 40 episode (Phút 45–90)

### Bước 4.1 — Phân loại phần của bạn (Phút 45–70 · `[SONG SONG]`)
- **Task:** `T4-Triage-104`
- Mở `error_triage.html` → mã nhóm `004` → Thẻ **3 · Mẫu 40 & phân loại**.
- Xử lý **10 episode cuối: `#31` đến `#40`**.
- Gán `root_cause` ∈ `{MDL, LBL, SNS, PRC}`, bấm **"Chèn số liệu"** và viết câu bằng chứng có **ít nhất 1 con số**.
- Xuất dự phòng thành `triage_104.json` *(không commit)*.

### Bước 4.2 — Phản biện chéo (Phút 70–80 · `[PHỤ THUỘC Khanh xong #21–#25]`)
- **Task:** `T4-CrossReview-104`
- Kiểm tra chéo **5 episode `#21–#25`** của Khanh (`103`): kiểm tra số liệu, giả thuyết thay thế, tính khách quan.
- Đồng thời trao đổi nhanh với Bảo (`101`) về 5 episode `#31–#35` của bạn mà Bảo kiểm chéo.

### Bước 4.3 — Bàn giao (Phút 80 · `[BÀN GIAO → Khanh 103]`)
- Gửi `triage_104.json` cho Khanh (`103`) hợp nhất vào `ket-qua/triage.json`.

---

## 5. Chặng T5 · Điền sớm phần T2–T4 vào Báo cáo & Slide (Phút 90–110 · `[SONG SONG]` với Bảo P3 & Kiên P1)

> **PHỤ THUỘC:** Nhận `ket-qua/slices.md` (từ Kiên) và bảng tổng hợp `ket-qua/triage.json` (từ Khanh lúc phút 90).

- **Task:** `T5-DraftReport-104`
- Điền ngay vào **`report/team/group_report.md`**:
  1. **Suy giảm recall và phân loại nguyên nhân:** Ghi recall gộp v1, v2 kèm `(TP / n_gt)`, chênh lệch điểm phần trăm, và bảng đếm số episode `MDL`, `LBL`, `SNS`, `PRC` trên mẫu số 40.
  2. **Lưu ý điểm Rubric cực quan trọng (12đ):** Ghi rõ **giới hạn khi quy phần suy giảm recall** cho từng nguyên nhân (mẫu 40 là mẫu ưu tiên loại lỗi `id/cls/yaw/size` và `miss/fp >= 3 frame` trên v2; nêu rõ giả định hoặc ghi *"chưa đủ chứng cứ để quy phần chênh lệch"* nếu dữ liệu chỉ mô tả mẫu v2).
  3. **Bảng Phát hiện (ít nhất 3 phát hiện chính):** Mỗi phát hiện đủ 4 cột: Nguyên nhân gốc, Bằng chứng (có số), Khuyến nghị cụ thể, Mức ưu tiên (`P0/P1/P2`).
- Hoàn thiện **Slide 1, 2, 3, 4** trong bộ slide.

---

## 6. Chặng T6 · Hoàn thiện Báo cáo, Quyết định & `present.pdf` (Phút 110–135 · `[DẪN CHẶNG]`)

> **PHỤ THUỘC (lúc phút 110):**
> - Nhận phần **"Căn cứ sửa nhãn"** (số thứ tự dòng trong `fixes.csv` + bằng chứng LiDAR) từ **Bảo (`101`)**.
> - Nhận bảng **"Recall có trọng số theo class"** (v1, v2, tử số/mẫu số có trọng số, lý do chọn trọng số, so sánh với recall thường, IDSW riêng) từ **Kiên (`102`)**.

### Bước 6.1 — Chốt `report/team/group_report.md` (Phút 110–118)
- Ghép phần **Căn cứ sửa nhãn** (của Bảo) và **Recall có trọng số theo class** (của Kiên) vào `report/team/group_report.md`.
- Viết **Kết luận ngắn (2 câu)** ở đầu trang và dòng **Quyết định: Release / Hold / Rework — điều kiện: ...** ở cuối trang.
- Kiểm tra độ dài gọn gàng (tinh thần báo cáo 1 trang), **không chứa ảnh hay số liệu từng hộp VinFast**.

### Bước 6.2 — Chốt `ket-qua/decision.md` (Phút 118–122)
- Điền rõ quyết định cho từng đối tượng:
  - **Mô hình v2** (`Hold` hoặc `Rework` hoặc `Release` — phải nhất quán 100% với bằng chứng số liệu ở T2–T5).
  - **Bộ nhãn các `sequence_0N` có lỗi `LBL`** (nêu rõ số thao tác đã sửa trong `fixes.csv` và lỗi còn lại chưa sửa được cần làm tiếp).
  - **Quy trình dữ liệu / khoảng đứt** (nếu phát hiện lỗi `PRC` quanh `ego.json = null`).
- Mỗi dòng bắt buộc có **Lý do (kèm số liệu)** và **Điều kiện / việc cần làm (ai làm, đạt ngưỡng nào)**.

### Bước 6.3 — Xuất `ket-qua/present.pdf` & Báo cáo cá nhân (Phút 122–125)
- Hoàn thiện **Slide 5** (Recall có trọng số + Quyết định & điều kiện).
- Xuất toàn bộ slide thành đúng tệp **`ket-qua/present.pdf`**.
- Hoàn thiện tệp báo cáo cá nhân **`report/team/2A202603057_NguyenTuanDiep.md`**.
- **Bàn giao đúng phút 125 (`[BÀN GIAO → Bảo 101]`):** Báo Bảo kiểm tra và commit đẩy tag `nop-d28` trước phút 135!

---

## 7. Chặng T7 · Trình bày, Chất vấn & Exit Ticket (Phút 135–180)

1. **Trình bày (135–175′):** Bạn trình bày **Slide 5** (Recall có trọng số theo class, Quyết định Release/Hold/Rework và điều kiện, ~2 phút) và chủ trì bảo vệ quyết định trước câu hỏi chất vấn của đội mô hình (nhớ trích dẫn số liệu cụ thể; nếu chưa đo thì trả lời thẳng *"Chưa kiểm"* kèm đề xuất phép đo).
2. **Exit ticket (175–180′):** Tự hoàn thành 3 câu theo `templates/exit_ticket.md` và gửi qua kênh Coach thông báo.
3. **Nộp LMS:** Đăng nhập LMS cá nhân và nộp URL repo nhóm.
