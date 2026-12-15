# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603104`
- **Họ và tên:** Nguyễn Văn Bảo (`@baobao201` · ID nội bộ `101`)
- **Mã nhóm và vai trò:** Mã nhóm `004` (Nhóm 004) — **P3 + P5: Trưởng sửa nhãn kiêm Điều phối (Lead)**

## Việc đã thực hiện

- **T1 (0–10′):** Chốt phân công vai trò và mã nhóm (SEED) `004` trong `TEAM.md`, khởi tạo khung báo cáo nhóm/cá nhân và bộ hướng dẫn điều phối; cài đặt môi trường (`numpy 2.4.4`, Python `3.12.3`), giải nén `student_pack` và kiểm tra sẵn sàng bằng `python check_setup.py` (kết quả: `Sẵn sàng.`), kiểm chạy `python -m evalkit --metrics sequence_01` (`Recall v2 = 81,2%`, `Precision v2 = 98,0%`, `IDSW = 25`, `Frag = 62`).
- **T4 (45–90′):** Sinh và xác minh mẫu cố định 40 episode theo SEED `004` (`ket-qua/sample40.json`: 40/1009 episode gồm `13 id`, `13 miss`, `7 size`, `3 cls`, `3 fp`, `1 yaw`). Hoàn thành phân loại 10 episode được giao (`#01–#10`, xuất ra `triage_101.json` hợp lệ 10/10 có số liệu định lượng: `7 MDL`, `2 LBL`, `1 SNS`). *(Đang chờ phản biện chéo `#31–#35` của Nguyễn Tuấn Điệp và bản hợp nhất `ket-qua/triage.json` từ Vũ Duy Khanh.)*
- **T5 (90–110′):** Đã rà soát trước các ứng viên lỗi nhãn `LBL` có bằng chứng LiDAR/động học rõ (hộp nhãn trùng lặp và tráo ID nhãn) để sẵn sàng lập `ket-qua/fixes.csv` (≤ 30 thao tác) và đẩy tag `fixes-d28` ngay khi nhóm chốt xong T4.
- **T6–T7 (110–180′):** *(Sẽ cập nhật sau khi hoàn tất tag `fixes-d28`, `nop-d28`, trình bày và exit ticket.)*

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm chứng:** Trong 10 episode `#01–#10`, có 7 episode thuộc loại `id` nhưng khi đối chiếu quỹ đạo liên frame của cả `v1` và `v2` kèm số điểm LiDAR (`support.csv`), chỉ 4/7 là lỗi mô hình (`MDL`), còn lại 2/7 là lỗi nhãn (`LBL` — nhãn trùng hộp và nhãn tráo ID giữa 2 xe chạy gần nhau) và 1/7 là lỗi cảm biến (`SNS` — mất điểm LiDAR đồng loạt trên cả vùng góc sau xe ở 10 frame liên tiếp). Tương tự, cả 3 episode `size` trên `class 3` đều có `v1` khớp sát nhãn và điểm LiDAR trong khi `v2` cắt ngắn chiều dài ~38–40%, cho thấy đây là lỗi mô hình (`MDL`) chứ không phải lỗi nhãn hay quy trình (`PRC`) dù nằm gần khoảng đứt dữ liệu.
- **Điều đã học:** Tuyệt đối không được gán nguyên nhân gốc hàng loạt theo loại episode hay chỉ nhìn cờ `near_gap`; bắt buộc phải đối chiếu đồng thời số điểm LiDAR, tính liên tục động học của quỹ đạo và hành vi của bản `v1` trên cùng frame để tách bạch chính xác `MDL`, `LBL`, `SNS` và `PRC`.
