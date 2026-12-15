# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603057`
- **Họ và tên:** Nguyễn Tuấn Điệp (`@diepnguyentuan` · ID nội bộ `104`)
- **Mã nhóm và vai trò:** Mã nhóm `004` (Nhóm 004) — **P4: Trưởng báo cáo**

## Việc đã thực hiện

- **T1–T3 (0–45′):** Cài đặt môi trường (`Python 3.12.10`, `numpy 2.4.4`), giải nén `student_pack/` ngoài Git, kiểm tra `python check_setup.py` đạt `Sẵn sàng.` và đối chiếu độc lập bảng tái lập T2 (`v1 = 83,38% [5683/6816]`, `v2 = 79,78% [5438/6816]`, `IDSW = 49 → 94`, `Frag = 207 → 225`), bảng cắt lát T3 cùng phép đối chiếu từng cặp hộp `(sequence, frame, track_id)` (`245` hộp `TP→FN`, `0` hộp `FN→TP`, `1133` hộp `FN→FN`) với P1 Hồ Trung Kiên (`102`).
- **T4 (45–90′):**
  - Hoàn thành phân loại **10 episode được giao (`#31–#40`)** trong mẫu cố định `SEED = 004` trên `error_triage.html` (lưu cục bộ tại `triage_104.json` ngoài Git, đạt `10/10` hợp lệ có con số và đối chiếu `v1`): **`4 MDL`, `2 LBL`, `3 SNS`, `1 PRC`** (gồm `3 fp`: `2 LBL`, `1 MDL` và `7 miss`: `3 MDL`, `3 SNS`, `1 PRC`).
  - Thực hiện **phản biện chéo 5 episode `#21–#25`** của P2 Vũ Duy Khanh (`103`): nhất trí `100%` với kết luận `#21 MDL` (xe 4,33 m bị v2 gán nhầm class 2), `#22 MDL` (nhãn hướng mượt 6,9° ở 9,6 m/s nhưng v2 lật hướng), `#23 LBL` (nhảy diện tích `5,83 m²` chuyển P3 dùng `set_size`), `#24 LBL` (trùng hộp `L1339 ↔ L1350` IoU `0,935`), `#25 MDL` (`Class 5` đủ điểm LiDAR).
  - Chuyển ghi chú các lỗi nhãn ngoài phạm vi 6 lệnh (`#31`, `#40` thiếu nhãn trên vật thật có `90–2159` điểm LiDAR) và ứng viên phụ nhảy hướng `178,5°` ở `#34` (`L1132`) cho P3 Nguyễn Văn Bảo (`101`) chuẩn bị T5.
- **T5–T6 (90–135′):** Dẫn chặng báo cáo và quyết định; tổng hợp toàn bộ bằng chứng định lượng của 4 thành viên (gồm phát hiện `Class 5` tụt `−40,23 đ%`, `Class 3` tụt `80,0% → 0,0%` ở `IoU ≥ 0,7`, lệch `+1` frame tại `sequence_03 f22–26`, `Weighted Recall` `83,52% [7231/8658] → 78,10% [6762/8658]`) vào [group_report.md](group_report.md), chốt bảng quyết định có điều kiện tại [ket-qua/decision.md](../../ket-qua/decision.md) và biên soạn xuất bộ **6 slide** [ket-qua/present.pdf](../../ket-qua/present.pdf) (gồm Slide 6 cho phần nâng cao `cvat_features.md` và `src/tinh-nang/track_health_audit.py`, tuyệt đối không chèn ảnh BEV/heatmap). *(Sẽ cập nhật bổ sung mục căn cứ dòng `fixes.csv` và chốt số cuối `triage.json` ngay sau khi P2 & P3 hoàn tất mốc T4/T5).*

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm chứng:**
  1. **Kiểm tra nhất quán giữa bằng chứng số liệu và phân loại trên ca `#33` (`02-miss-L1221-15`) & cặp `#38–#39`:** Ban đầu quan sát trực quan thấy xe ô tô đi gần người đi bộ ở `#33` nên nghiêng về che khuất (`SNS`), nhưng khi tự kiểm lại số liệu tổng hợp thấy hộp vẫn có trung vị `67` điểm (nhỏ nhất `26` điểm `≥ 8`) và bản `v1` vẫn khớp `5/6` frame → hiệu chỉnh lại sang **`MDL`** để nhất quán 100% với bằng chứng số. Tương tự, dù cả `#38` (`f17–20`) và `#39` (`f22–24`) đều có cờ `near_gap = true` cạnh `gap@21` của `sequence_03`, kiểm tra đối chiếu `v1` và số lượng episode đồng thời chứng minh `#38` (trước gap, `69,5` điểm trên `Class 5`) là **`MDL`**, còn `#39` (sau gap, `88` episode nổ đồng loạt `42 miss + 46 fp`) mới là **`PRC`**.
  2. **Kiểm chứng tính nhất quán báo cáo & giới hạn dùng công cụ hỗ trợ:** Tôi có dùng AI hỗ trợ viết script kiểm định cú pháp `triage_104.json`, tính lại số liệu tổng hợp và dựng khung HTML xuất PDF (tuân thủ `RULES.md`: không đưa ảnh BEV hay tọa độ từng hộp thô). Mọi con số tổng hợp (`TP/n_gt`, `Weighted Recall`, lát cắt) đều được kiểm chéo khớp 100% với kết quả chạy độc lập của P1 (`ket-qua/metrics_repro.md`, `ket-qua/slices.md`) và toàn bộ 10 episode `#31–#40` đều được tự kiểm trực tiếp trên trình xem BEV của `error_triage.html`.
- **Bài học rút ra:** Không được tin vào một cờ đơn lẻ (như `near_gap`) hay nhân thẳng tỷ lệ phân bố của mẫu ưu tiên cấu trúc (40 episode trong đó 24 ca `id/cls/yaw/size` vốn là `TP`) để quy phần suy giảm Recall; phải kết hợp cắt lát đa chiều, đối chiếu trực tiếp cặp hộp `v1 ↔ v2` và kiểm tra tính bất biến hình học của thước đo (ví dụ hộp lật hướng `178,5°` ở `#34` giữ nguyên BEV IoU nên không phải nguyên nhân gây `miss`).
