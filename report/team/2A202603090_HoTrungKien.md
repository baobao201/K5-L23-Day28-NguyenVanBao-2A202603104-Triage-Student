# Báo cáo cá nhân · Day 28

- **MSSV:** `2A202603090`
- **Họ và tên:** Hồ Trung Kiên (`@TrungKien0905` · ID nội bộ `102`)
- **Mã nhóm và vai trò:** Mã nhóm `004` (Nhóm 004) — **P1: Trưởng đánh giá**

## Việc đã thực hiện

- **T1 (0–10′):** Cài đặt môi trường, giải nén `student_pack`, kiểm tra sẵn sàng bằng `python check_setup.py`.
- **T2 (10–30′):** Dẫn chặng tái lập số liệu v1 và v2 gộp & theo từng sequence bằng `evalkit`, kiểm thử nhạy ngưỡng (`--iou`, `--consecutive-idsw`), hoàn thiện `ket-qua/metrics_repro.md`.
- **T3 (30–45′):** Dẫn chặng cắt lát (khoảng cách, class 1–5, `< 8` điểm LiDAR, gần khoảng đứt dữ liệu, vị trí trong sequence) với đầy đủ tử số/mẫu số cho cả v1 và v2, hoàn thiện `ket-qua/slices.md`.
- **T4 (45–90′):** Phân loại 10 episode (`#11–#20`) trong mẫu 40 (`004`), phản biện chéo 5 episode (`#01–#05`) của Nguyễn Văn Bảo, xuất gửi P2 hợp nhất vào `ket-qua/triage.json`.
- **T5–T6 (90–135′):** Tính **Recall có trọng số theo class** (v1 và v2, đầy đủ tử số/mẫu số có trọng số) và đối chiếu IDSW riêng cho `report/team/group_report.md`.

> *(Cập nhật thêm chi tiết số liệu tổng hợp thực tế sau khi hoàn thành T2–T6.)*

## Kiểm chứng và điều đã học

*(Điền sau khi hoàn thành T2–T6: nêu 1 kết quả đã kiểm bằng `evalkit` hoặc script cắt lát, cách kiểm, và 1 bài học rút ra. Chỉ dùng số liệu tổng hợp, không dán ảnh/số liệu từng hộp VinFast.)*
