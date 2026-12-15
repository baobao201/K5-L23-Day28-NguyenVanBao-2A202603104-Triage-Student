# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603104`
- **Họ và tên:** Nguyễn Văn Bảo (`@baobao201` · ID nội bộ `101`)
- **Mã nhóm và vai trò:** Mã nhóm `004` (Nhóm 004) — **P3 + P5: Trưởng sửa nhãn kiêm Điều phối (Lead)**

## Việc đã thực hiện

- **T1 (0–10′):** Chốt phân công vai trò và mã nhóm (SEED) `004` trong [TEAM.md](../../TEAM.md), khởi tạo khung báo cáo nhóm/cá nhân và bộ hướng dẫn điều phối; cài đặt môi trường (`Python 3.12.3`, `numpy 2.4.4`), giải nén `student_pack/` ngoài Git, kiểm tra sẵn sàng bằng `python check_setup.py` (`Sẵn sàng.`), sinh và xác minh mẫu cố định 40 episode theo SEED `004` tại [ket-qua/sample40.json](../../ket-qua/sample40.json) (`40/1009` episode: `13 id, 13 miss, 7 size, 3 cls, 3 fp, 1 yaw`).
- **T4 (45–90′):** Hoàn thành phân loại 10 episode được giao (`#01–#10`, lưu cục bộ tại `triage_101.json` ngoài Git, hợp lệ `10/10` có số liệu định lượng: **`7 MDL`, `2 LBL`, `1 SNS`**). Thực hiện phản biện chéo độc lập 5 episode `#31–#35` của Nguyễn Tuấn Điệp (`104`), đồng thuận kết quả theo bằng chứng LiDAR & đối chiếu `v1`/`v2` (`#31 LBL`, `#32 MDL`, `#33 MDL`, `#34 SNS`, `#35 SNS`).
- **T5 (90–110′):** Dẫn chặng sửa nhãn, tổng hợp ứng viên `LBL` từ toàn nhóm và kết quả kiểm toán `src/tinh-nang/track_health_audit.py`, lập và kiểm chuẩn `0` lỗi định dạng (đã được P2 nhập đối chiếu lại trên thẻ 4 `error_triage.html`) cho **30/30 thao tác** trong [ket-qua/fixes.csv](../../ket-qua/fixes.csv) (`6 set_size` giữ gộp `587/598 = 98,16%` điểm BEV trên 5/6 track có điểm chiếu, `12 delete_label` xóa **28 hộp** trùng lặp, `6 set_class`, `4 split+merge` xử lý tráo ID, `2 merge` nối track đứt gãy có khoảng cách bù ego `0,08–0,40 m`), cập nhật mục **Căn cứ sửa nhãn** trong [group_report.md](group_report.md) và tạo/đẩy tag **`fixes-d28`** đúng mốc.
- **T6–T7 (110–180′):** Kiểm chuẩn `ket-qua/triage.json` (`40/40` khớp `ket-qua/sample40.json`, `19 MDL, 10 LBL, 9 SNS, 2 PRC`, `40/40` có số), rà soát tuân thủ quy định bảo mật dữ liệu (`RULES.md` — không commit `student_pack/`, ảnh BEV hay file tạm) và tổng kiểm đủ toàn bộ hồ sơ T1–T6 + Phần Nâng cao A & B theo `SUBMISSION.md`, sau đó tạo và đẩy tag **`nop-d28`** cùng nhánh `main` lên GitHub.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm chứng:**
  1. Trong 10 episode `#01–#10`, có 7 ca loại `id` nhưng khi đối chiếu quỹ đạo liên frame của cả `v1` và `v2` cùng `support.csv`, chỉ `4/7` là `MDL`, còn `2/7` là `LBL` (nhãn trùng hộp và tráo ID giữa 2 xe chạy gần nhau) và `1/7` là `SNS` (mất điểm LiDAR đồng loạt trên vùng góc sau xe suốt 10 frame liên tiếp). Cả 3 ca `size` trên `Class 3` đều có `v1` khớp sát nhãn còn `v2` cắt ngắn chiều dài ~38–40%, khẳng định `MDL` chứ không phải `LBL`/`PRC`.
  2. Trước khi đưa 6 thao tác `set_size` vào `ket-qua/fixes.csv`, đã kiểm chứng trực tiếp tỷ lệ giữ điểm BEV LiDAR (đạt `95,7%–100%`, ví dụ `171/172` điểm ở `#23`, `40/40` ở ca phình kích thước thứ hai) và chạy bộ kiểm thử mô phỏng toàn bộ quy tắc từ trên xuống của `error_triage.html` (kể cả ID sinh mới `30000 + dòng` sau `split`) đạt `30/30` hợp lệ, `0` lỗi.
- **Điều đã học:** Không được gán nguyên nhân gốc hàng loạt theo loại episode hay chỉ dựa vào cờ `near_gap`, và tuyệt đối không xóa nhãn ở vùng mất cung góc cảm biến (`SNS`) hay sửa nhãn cho khớp `v2`. Mọi thao tác sửa trong `fixes.csv` phải chứng minh được bằng cụm điểm LiDAR và tính liên tục động học độc lập với mô hình.
