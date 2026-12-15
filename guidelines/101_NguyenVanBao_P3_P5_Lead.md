# Guideline Cá Nhân · Nguyễn Văn Bảo (ID: 101 · Lead)

- **Họ và tên:** Nguyễn Văn Bảo
- **MSSV:** `2A202603104`
- **GitHub:** `@baobao201`
- **ID nội bộ:** `101`
- **Vai trò:** **P3 + P5 — Trưởng sửa nhãn kiêm Điều phối (Lead)**
- **Mã nhóm / SEED:** `004`
- **Chặng dẫn chính:** T1 (0–10′), T5 (90–110′) và điều phối mốc nộp cả buổi (`fixes-d28`, `nop-d28`)

---

## 1. Danh sách tệp bạn trực tiếp tạo / giữ / commit

| Tệp | Mục đích | Mốc xong |
| --- | --- | --- |
| `TEAM.md` | Thông tin nhóm `004`, vai trò, phân công *(đã điền sẵn, kiểm lại ở T1)* | Phút 10 |
| `triage_101.json` *(tạm, không commit)* | Kết quả phân loại 10 episode (`#01–#10`) gửi Khanh (`103`) | Phút 80 |
| `ket-qua/fixes.csv` | Tối đa 30 thao tác sửa nhãn có bằng chứng LiDAR (**nộp 1 lần**) | Phút 110 *(CỨNG)* |
| `report/team/2A202603104_NguyenVanBao.md` | Báo cáo cá nhân của bạn *(đã tạo sẵn khung)* | Phút 125 |
| Git tags `fixes-d28` & `nop-d28` | Mốc chấm tự động của Coach trên GitHub | Phút 110 & 135 |

---

## 2. Chuẩn bị môi trường (Chặng T1 · Phút 0–10 · `[SONG SONG]`)

Mở PowerShell tại thư mục gốc repo (`e:\VinUni\Labs\K5-L23-Day28-NguyenVanBao-2A202603104-Triage-Student`) và chạy lần lượt:

```powershell
# 1. Cài phụ thuộc Python (>= 3.10)
python -m pip install -r requirements.txt

# 2. Giải nén student_pack.zip vào thư mục gốc repo (tạo ra thư mục student_pack/)
Expand-Archive -Path ".\student_pack.zip" -DestinationPath "." -Force

# 3. Kiểm tra gói dữ liệu và môi trường (phải in ra: "Sẵn sàng.")
python check_setup.py

# 4. Chạy thử evalkit trên sequence_01
python -m evalkit --metrics sequence_01
```

**Việc điều phối ở T1 (0–10′):**
1. Xác nhận cả 4 thành viên đều chạy `python check_setup.py` ra `Sẵn sàng.`.
2. Mở `error_triage.html` bằng trình duyệt, nhập Mã nhóm **`004`**, bấm **Lấy mẫu 40 episode**.
3. Kiểm tra repo nhóm trên GitHub đã cấp quyền **Read** cho Coach và **Write** cho 3 bạn còn lại (`@TrungKien0905`, `@o0DzeroK0o`, `@diepnguyentuan`).
4. Rà lại `TEAM.md` đảm bảo đã ghi đúng mã nhóm `004`.

---

## 3. Chặng T2–T3 (Phút 10–45 · `[SONG SONG]` với Kiên P1)

Trong lúc Kiên (`102`) dẫn T2 (`metrics_repro.md`) và T3 (`slices.md`), bạn làm song song các việc sau:
1. **Giữ giờ:** Nhắc mốc phút 30 (xong `metrics_repro.md`) và phút 45 (xong `slices.md`).
2. **Đợi Khanh (`103`)** chạy `python -m evalkit --sample 004` (tạo `ket-qua/sample40.json`), sau đó kiểm tra danh sách 40 episode đã khớp với `error_triage.html` mã `004`.
3. **Xem trước 10 episode của bạn (`#01` – `#10`)** trên Thẻ 3 của `error_triage.html` (bắt đầu từ phút 30 để giảm tải cho T4).
4. **Chuẩn bị sổ nháp căn cứ sửa nhãn:** Ghi chú sẵn các track có dấu hiệu `LBL` rõ ràng (kích thước nhảy bất thường, hướng lật 180°, class sai, hộp nhãn không có điểm LiDAR).
   - *Lưu ý tài nguyên:* Nếu cần kiểm tra thông số camera/LiDAR gốc để hiểu ngữ cảnh vật lý, có thể tham khảo cục bộ tại `E:\VinUni\Labs\Data-VF` nhưng **tuyệt đối không chụp ảnh, không copy file vào repo**.

---

## 4. Chặng T4 · Phân loại 40 episode (Phút 45–90)

### Bước 4.1 — Phân loại phần của bạn (Phút 45–70 · `[SONG SONG]`)
- **Task:** `T4-Triage-101`
- Mở `error_triage.html` → mã nhóm `004` → Thẻ **3 · Mẫu 40 & phân loại**.
- Xử lý **10 episode đầu tiên: `#01` đến `#10`**.
- Với mỗi episode:
  1. Kiểm tra BEV viewer (kéo thanh frame trước & sau episode) và đồ thị số điểm LiDAR trong hộp.
  2. Kiểm tra `v1` có bị lỗi tương tự không nếu nghi ngờ `MDL` vs `PRC`:
     ```powershell
     python -m evalkit --episodes sequence_0N --v1
     ```
  3. Chọn `root_cause` ∈ `{MDL, LBL, SNS, PRC}`.
  4. Bấm **"Chèn số liệu"** rồi viết lại thành câu lập luận có **ít nhất 1 con số** (trung vị điểm LiDAR, khoảng cách `m`, bước nhảy kích thước/yaw, có gần khoảng đứt không).
  5. Nếu thấy là lỗi nhãn (`LBL`) có bằng chứng LiDAR chắc chắn, bấm đẩy track sang bảng sửa nhãn (Thẻ 4) để ghi nhớ cho T5.
- **Lưu dự phòng:** Bấm xuất JSON thường xuyên (lưu thành `triage_101.json` ở máy cục bộ, **không commit**).

### Bước 4.2 — Phản biện chéo (Phút 70–80 · `[PHỤ THUỘC Điệp xong #31–#35]`)
- **Task:** `T4-CrossReview-101`
- Nhận nhận xét/file từ Điệp (`104`) và **phản biện chéo 5 episode `#31–#35`** của Điệp:
  - Kiểm tra mỗi câu `evidence` đã có số chưa?
  - Kiểm tra có bị gán hàng loạt theo loại lỗi không?
  - Kiểm tra đã loại trừ giả thuyết còn lại chưa (đặc biệt `MDL` vs `LBL` vs `PRC`)?
- Đồng thời trao đổi nhanh với Kiên (`102`) về 5 episode `#01–#05` của bạn mà Kiên phản biện.

### Bước 4.3 — Bàn giao cho P2 (Phút 80 · `[BÀN GIAO → Khanh 103]`)
- Xuất file `triage_101.json` gửi Khanh (`103`) qua kênh nội bộ nhóm để Khanh hợp nhất vào `ket-qua/triage.json` trước phút 90.

---

## 5. Chặng T5 · Sửa nhãn & Mốc cứng `fixes-d28` (Phút 90–110 · `[DẪN CHẶNG]`)

> **PHỤ THUỘC:** Đợi Khanh (`103`) chốt `ket-qua/triage.json` và lọc danh sách các episode `LBL` (lúc phút 90).

### Bước 5.1 — Lập bảng sửa nhãn (Phút 90–103)
- **Task:** `T5-LabelFixes-101`
- Cùng Khanh (`103`) mở Thẻ **4 · Sửa nhãn** trong `error_triage.html`.
- Chọn lọc **tối đa 30 thao tác** có tác động lớn nhất và **có bằng chứng LiDAR rõ ràng** (ưu tiên các lỗi tác động nhiều frame trên cùng 1 track trước để tối ưu ngân sách 30 thao tác):
  - `delete_label`: `seq, track, f_from, f_to` (hộp nhãn ma — 0 điểm LiDAR)
  - `set_size`: `seq, track, l, w, h` (kích thước nhãn lệch/trôi so với cụm điểm LiDAR)
  - `set_yaw`: `seq, track, frame, yaw_rad` (hướng lật 180° so với hướng chuyển động/cụm điểm)
  - `set_class`: `seq, track, cls` (class sai rõ ràng so với kích thước cụm điểm)
  - `merge`: `seq, track_keep, track_merged` (1 vật thể bị tách thành 2 track nhãn)
  - `split`: `seq, track, frame` (2 vật thể bị gộp nhầm chung 1 track ID)
- **QUY TẮC SỐNG CÒN:** Tuyệt đối **KHÔNG** sửa nhãn chỉ để khớp dự đoán v2! Mọi thao tác phải dựa trên điểm LiDAR.
- Kiểm tra toàn bộ bảng từ trên xuống dưới: sửa mọi dòng báo lỗi; nếu có `split`/`merge`, kiểm lại track ID ở các dòng phía sau.
- Xuất tệp và lưu đúng đường dẫn: **`ket-qua/fixes.csv`**.

### Bước 5.2 — Ghi căn cứ sửa nhãn & Bàn giao cho Điệp (`104`) (Phút 103–106)
- Viết phần **"Căn cứ sửa nhãn"** (số thứ tự dòng trong `fixes.csv`, thao tác, bằng chứng LiDAR cụ thể) gửi cho Điệp (`104`) dán vào `report/team/group_report.md`.

### Bước 5.3 — Commit & Push Tag `fixes-d28` (Phút 106–110 · **MỐC CỨNG #1**)
Chạy các lệnh sau từ gốc repo (kiểm tra kỹ để không stage file dữ liệu hay file tạm):

```powershell
# 1. Kiểm tra trạng thái file
git status --short

# 2. Chỉ stage đúng tệp ket-qua/fixes.csv (và TEAM.md nếu chưa commit)
git add ket-qua/fixes.csv

# 3. Soát lại danh sách sắp commit (chỉ được có đường dẫn hợp lệ trong SUBMISSION.md)
git diff --cached --name-only

# 4. Commit, tạo tag fixes-d28 và push tag
git commit -m "T5: nop ket-qua/fixes.csv (<=30 thao tac co bang chung LiDAR)"
git tag fixes-d28
git push origin fixes-d28
```

- Mở GitHub xác nhận tag `fixes-d28` đã xuất hiện trước phút 110!

---

## 6. Chặng T6 · Báo cáo cá nhân & Mốc cứng `nop-d28` (Phút 110–135)

### Bước 6.1 — Báo cáo cá nhân (Phút 110–125 · `[SONG SONG]`)
- **Task:** `T6-IndividualReport-101`
- Mở và hoàn thiện tệp **`report/team/2A202603104_NguyenVanBao.md`** (ghi số liệu tổng hợp, kết quả kiểm chứng LiDAR và bài học rút ra).

### Bước 6.2 — Tổng kiểm & Push Tag `nop-d28` (Phút 125–135 · **MỐC CỨNG #2**)
> **PHỤ THUỘC:** Đợi đủ file từ Kiên (`metrics_repro.md`, `slices.md`), Khanh (`triage.json`, `sample40.json`), Điệp (`group_report.md`, `decision.md`, `present.pdf`), và 4 báo cáo cá nhân trong `report/team/`.

Kiểm tra đủ toàn bộ danh sách nộp theo `SUBMISSION.md`:
- `TEAM.md`
- `ket-qua/metrics_repro.md`
- `ket-qua/slices.md`
- `ket-qua/triage.json`
- `ket-qua/sample40.json`
- `ket-qua/fixes.csv`
- `ket-qua/decision.md`
- `ket-qua/present.pdf`
- `report/team/group_report.md`
- `report/team/2A202603104_NguyenVanBao.md`
- `report/team/2A202603090_HoTrungKien.md`
- `report/team/2A202603142_VuDuyKhanh.md`
- `report/team/2A202603057_NguyenTuanDiep.md`
- *(Nếu có làm phần nâng cao)*: `ket-qua/cvat_features.md` và `src/tinh-nang/`

Chạy lệnh nộp cuối:

```powershell
# 1. Kiểm tra file chưa commit (tuyệt đối KHÔNG có student_pack/, ảnh chụp, triage_10*.json)
git status --short

# 2. Chỉ stage đúng các tệp nộp trong SUBMISSION.md
git add TEAM.md ket-qua/metrics_repro.md ket-qua/slices.md ket-qua/triage.json ket-qua/sample40.json ket-qua/fixes.csv ket-qua/decision.md ket-qua/present.pdf report/team/group_report.md report/team/2A202603104_NguyenVanBao.md report/team/2A202603090_HoTrungKien.md report/team/2A202603142_VuDuyKhanh.md report/team/2A202603057_NguyenTuanDiep.md

# 3. Kiểm tra lại danh sách stage (KHÔNG chứa guidelines/ hoặc dữ liệu nhạy cảm)
git diff --cached --name-only

# 4. Commit, tạo tag nop-d28 và push
git commit -m "T6: nop ho so day du Day 28 (Nhom 004)"
git tag nop-d28
git push origin nop-d28
git push origin HEAD
```

---

## 7. Chặng T7 · Trình bày, Chất vấn & Exit Ticket (Phút 135–180)

1. **Trình bày (135–175′):** Bạn mở đầu **Slide 1** (Giả thuyết, giao thức đánh giá & phương pháp, ~1 phút) và hỗ trợ trả lời câu hỏi chất vấn về phần sửa nhãn `fixes.csv` và bằng chứng LiDAR.
2. **Exit ticket (175–180′):** Trả lời đủ 3 câu theo khuôn `templates/exit_ticket.md` và gửi qua kênh Coach thông báo.
3. **Nộp LMS:** Đăng nhập LMS cá nhân và nộp URL repo nhóm.
