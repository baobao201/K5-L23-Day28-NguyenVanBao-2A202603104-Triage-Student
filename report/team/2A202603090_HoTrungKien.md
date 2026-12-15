# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603090`
- **Họ và tên:** Hồ Trung Kiên (`@TrungKien0905` · ID nội bộ `102`)
- **Mã nhóm và vai trò:** Mã nhóm `004` (Nhóm 004) — **P1: Trưởng đánh giá**

## Việc đã thực hiện

- **T1 (0–10′):** Cài đặt môi trường (`Python 3.12.3`, `numpy 2.3.5`), giải nén `student_pack` (nằm ngoài Git), kiểm tra sẵn sàng bằng `python check_setup.py` (kết quả: `Sẵn sàng.`) và chạy toàn bộ bộ kiểm thử `python -m pytest -q tests` (`9 passed`).
- **T2 (10–30′):** Dẫn chặng tái lập số liệu và hoàn thiện [ket-qua/metrics_repro.md](ket-qua/metrics_repro.md). Đối chiếu đầy đủ cả `v1` và `v2` trên 5 sequence và gộp theo đúng giao thức (`BEV IoU >= 0,3`, greedy, class-agnostic, cộng tử số/mẫu số): `v1 Recall = 83,38% (5683/6816)`, `v2 Recall = 79,78% (5438/6816)` (`-3,59 điểm %`), `Precision = 96,83% → 95,86%`, `IDSW = 49 → 94` (`+91,8%`), `Frag = 207 → 225`; khớp 100% tử số/mẫu số với `model_report.json`. Thực hiện kiểm thử độ nhạy `--iou 0.1 / 0.5 / 0.7` và `--consecutive-idsw`.
- **T3 (30–45′):** Dẫn chặng cắt lát và hoàn thiện [ket-qua/slices.md](ket-qua/slices.md) với đầy đủ tử số/mẫu số `(a/b)` theo cự ly BEV, class `1–5`, số điểm LiDAR (`0`, `1–7`, `< 8`, `8–19`, `≥ 8`, `≥ 20`), vị trí đầu/giữa/cuối sequence, vùng gần khoảng đứt dữ liệu (`±1` và `±2` frame) và phân tích cụm lỗi đồng thời theo thời gian.
- **T4 (45–90′):** Phân loại chi tiết 10 episode (`#11–#20`) trong mẫu 40 cố định của mã nhóm `004` (lưu cục bộ tại `triage_102.json` ngoài Git: `4 LBL`, `4 MDL`, `1 SNS`, `1 PRC`, 10/10 câu bằng chứng có số liệu định lượng và đối chiếu `v1`/`v2`), thực hiện phản biện chéo 5 episode `#01–#05` cho Nguyễn Văn Bảo (`101`) và chuyển các ứng viên nhãn trùng lặp sang T5.
- **T5–T6 (90–135′):** Tính **Recall có trọng số theo class** cho `v1` và `v2` với bộ trọng số ưu tiên đối tượng dễ tổn thương (VRU: `Class 4 = 2`, `Class 5 = 2`; `Class 1–3 = 1`): `v1 = 83,52% (7231/8658)` → `v2 = 78,10% (6762/8658)` (`-5,42 điểm %`), báo IDSW riêng (`49 → 94`), sẵn sàng tích hợp vào `report/team/group_report.md` và Slide 5.
- **Phần nâng cao (+10 điểm cộng):** Đóng góp đặc tả tính năng CVAT trong [ket-qua/cvat_features.md](ket-qua/cvat_features.md) và cài đặt công cụ kiểm định tự động [src/tinh-nang/track_health_audit.py](src/tinh-nang/track_health_audit.py) chạy trực tiếp trên `student_pack/` (phát hiện nhãn trùng hộp, bước nhảy/lật class trên track, lệch frame sau khoảng đứt, mất điểm LiDAR theo cung góc và hồi quy ẩn theo ngưỡng IoU).

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm chứng:** Bằng phép cắt lát theo class và kiểm thử độ nhạy `--iou 0.7`, đã phát hiện hai bằng chứng số liệu phản biện trực tiếp tuyên bố của đội mô hình:
  1. `Class 5` (người đi bộ) tụt **`-40,23 điểm %`** (`84,5% [441/522]` ở v1 → `44,3% [231/522]` ở v2), chiếm **`210/245 (85,7%)`** tổng lượng TP bị mất, trong khi các hộp `≥ 8` điểm LiDAR vẫn giảm `-4,10 điểm %` (`5610/5928 → 5367/5928`) dù dùng cùng bộ nhãn — bác bỏ kết luận suy giảm do nhãn.
  2. Ở `IoU >= 0,3`, `Class 3` (xe lớn) cùng đạt `80,6% (125/155)` trên cả hai bản, nhưng khi nâng lên `IoU >= 0,7`, `v2` tụt từ `80,0% (124/155)` xuống **`0,0% (0/155)`** do cắt ngắn ~39% chiều dài hộp — bác bỏ tuyên bố *"v2 ổn định hơn ở xe lớn"*.
  3. Ngoài ra, tại `sequence_03` ngay sau khoảng đứt `f21` (`f22–26`), kiểm tra ghép lệch `+1` frame nâng tỷ lệ khớp từ `5,7% (2/35)` lên `85,7% (30/35)` ở `f22` và `100%` ở `f24–26`, chứng minh cụm lỗi này là lỗi quy trình (`PRC`) ảnh hưởng cả v1 lẫn v2.
- **Bài học rút ra:** Một chỉ số gộp ở một ngưỡng duy nhất (`Recall` ở `IoU >= 0,3`) có thể che khuất hoàn toàn lỗi thoái lui cục bộ theo class (`Class 5`) lẫn lỗi hồi quy kích thước (`Class 3`). Phải luôn cắt lát đa chiều kèm tử số/mẫu số và kiểm chứng độ nhạy giao thức trước khi kết luận nguyên nhân gốc.
