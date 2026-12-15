# Báo cáo cá nhân · Day 28

- **Vũ Duy Khanh** · MSSV `2A202603142` · GitHub `@o0DzeroK0o`
- Nhóm `004` · Thành viên `103` · **P2 – Trưởng phân loại**

## Việc đã thực hiện

**T1 – Chốt mẫu dùng chung.** Tôi chạy `python check_setup.py` và `python -m evalkit --sample 004` trên 5 sequence. Cả 40 mã và thứ tự trong [mẫu nhóm](../../ket-qua/sample40.json) trùng với kết quả của CLI và hàm lấy mẫu trong [công cụ phân loại](../../error_triage.html). Với v2 và IoU BEV ≥ 0,3, nhóm lấy 40 trong 1.009 episode. Bốn phần lần lượt là #01–10, #11–20, #21–30 và #31–40.

**T2–T3 – Tìm dấu hiệu lỗi theo thời gian.** Tôi đếm mỗi track trên từng phía nhãn hoặc dự đoán một lần trong mỗi frame có lỗi, kể cả khi có nhiều loại lỗi. Với khoảng đứt trước frame g, tôi xét từ g−2 đến g+1 và gộp các cửa sổ chồng nhau. Ở sequence 03, v2 có trung bình 13,13 track lỗi/frame gần khoảng đứt (105/8), so với 8,19 ở phần còn lại (426/52). V1 cũng tăng từ 6,73 (350/52) lên 11,00 (88/8). Đây là lý do để kiểm tra đồng bộ dữ liệu trước khi quy lỗi cho riêng v2.

## Kiểm chứng và điều đã học

| Cách đếm trên cùng mẫu v2 | id | miss | size | cls | fp | yaw | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Episode | 13 | 13 | 7 | 3 | 3 | 1 | 40 |
| Lượt lỗi theo frame | 18 | 73 | 27 | 13 | 13 | 3 | 147 |

Tôi đếm các frame thực sự có lỗi trong `frames` của từng episode và kiểm lại với `evalkit`. Cộng cả khoảng từ đầu đến cuối cho 157 lượt, thừa 10 do quy tắc nối các lỗi cách nhau tối đa 2 frame trống. Một frame có thể đóng góp nhiều lượt lỗi trên các track khác nhau.

Trong mẫu, `id` và `miss` cùng chiếm 13/40 episode. Nếu đếm theo lượt lỗi, `miss` chiếm 73/147 còn `id` chỉ chiếm 18/147. Cách đếm theo episode tránh để một lỗi kéo dài lấn át các sự cố khác. Mẫu ưu tiên 24 episode `id/cls/yaw/size`, nên tỷ lệ này chưa đủ để phân bổ mức giảm recall cho từng nguyên nhân.

Tôi dùng AI hỗ trợ viết phép đếm và kiểm tra lại trên máy bằng cách đối chiếu hai cách lấy mẫu, đếm lại từ danh sách frame lỗi và chạy `python -m pytest -q tests` (9/9 đạt).
