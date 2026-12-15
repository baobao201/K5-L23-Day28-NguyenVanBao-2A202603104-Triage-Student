# Báo cáo cá nhân · Day 28

- **Vũ Duy Khanh** · MSSV `2A202603142` · GitHub `@o0DzeroK0o`
- Nhóm `004` · Thành viên `103` · **P2 – Trưởng phân loại**

## Việc đã thực hiện

**T1 – Chốt mẫu dùng chung.** Tôi chạy `python check_setup.py` và `python -m evalkit --sample 004` trên 5 sequence. Cả 40 mã và thứ tự trong [mẫu nhóm](../../ket-qua/sample40.json) trùng với kết quả của CLI và tệp xuất từ [công cụ phân loại](../../error_triage.html). Với v2 và IoU BEV ≥ 0,3, nhóm lấy 40 trong 1.009 episode. Bốn phần lần lượt là #01–10, #11–20, #21–30 và #31–40.

**T2–T3 – Tìm dấu hiệu lỗi theo thời gian.** Tôi đếm mỗi track trên từng phía nhãn hoặc dự đoán một lần trong mỗi frame có lỗi, kể cả khi có nhiều loại lỗi. Với khoảng đứt trước frame g, tôi xét từ g−2 đến g+1 và gộp các cửa sổ chồng nhau. Ở sequence 03, v2 có trung bình 13,13 track lỗi/frame gần khoảng đứt (105/8), so với 8,19 ở phần còn lại (426/52). V1 cũng tăng từ 6,73 (350/52) lên 11,00 (88/8). Đây là lý do để kiểm tra đồng bộ dữ liệu trước khi quy lỗi cho riêng v2.

**T4 – Phân loại #21–30.** Tôi mở cả 5 bản đồ nhiệt, kiểm các frame lỗi và lân cận trên trình xem BEV, rồi đối chiếu v1 và v2 trên cùng hộp nhãn. Sau khi nhập, tải lại trang và xuất lại, 10/10 mục trùng nội dung và có số trong bằng chứng. Phân bố sơ bộ của riêng phần 103 là **4 MDL, 2 LBL, 4 SNS và 0 PRC**.

- Trong 6 episode `miss`, 2 episode class 5 có đủ điểm ở cả 15 lượt lỗi. V1 khớp 11/15 lượt, còn v2 bỏ cả 15. Trên cả 5 sequence, nếu chỉ xét nhãn class 5 có ít nhất 8 điểm, v1 khớp 433/458 và v2 khớp 225/458. Tôi ưu tiên kiểm tra bộ phát hiện class 5.
- Ở 4 episode `miss` còn lại, cả hai bản cùng bỏ 29/29 lượt. Trên mỗi lượt, vùng ±5° quanh hướng vật từ 3 m trở ra trống điểm BEV trong khi các vùng khác vẫn có điểm. Xóa nhãn ở đây có thể che mất sự cố cảm biến.
- Hai ứng viên LBL cần P3 kiểm thêm là kích thước nhãn tăng bất thường và nhãn khác class chồng nhau. Với trường hợp đầu, khi giảm thử chiều dài và rộng còn 80% quanh tâm, vẫn giữ 172/172 lượt điểm BEV trong 5 frame. Với trường hợp sau, IoU giữa các nhãn chồng nhau có trung vị 0,935 trên 7 frame. Cần kiểm toàn track và số cụm điểm độc lập trước khi sửa.

## Kiểm chứng và điều đã học

| Cách đếm trên cùng mẫu v2 | id | miss | size | cls | fp | yaw | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Episode | 13 | 13 | 7 | 3 | 3 | 1 | 40 |
| Lượt lỗi theo frame | 18 | 73 | 27 | 13 | 13 | 3 | 147 |

Tôi đếm các frame thực sự có lỗi trong `frames` của từng episode và kiểm lại với `evalkit`. Cộng cả khoảng từ đầu đến cuối cho 157 lượt, thừa 10 do quy tắc nối các lỗi cách nhau tối đa 2 frame trống. Một frame có thể đóng góp nhiều lượt lỗi trên các track khác nhau.

Trong mẫu, `id` và `miss` cùng chiếm 13/40 episode. Nếu đếm theo lượt lỗi, `miss` chiếm 73/147 còn `id` chỉ chiếm 18/147. Cách đếm theo episode tránh để một lỗi kéo dài lấn át các sự cố khác. Mẫu ưu tiên 24 episode `id/cls/yaw/size`, nên tỷ lệ này chưa đủ để phân bổ mức giảm recall cho từng nguyên nhân.

Tôi dùng AI hỗ trợ viết các phép đếm, sau đó đối chiếu mẫu CLI với giao diện, đếm lại từ danh sách frame lỗi, kiểm tra bằng chứng bằng dữ liệu cục bộ và chạy `python -m pytest -q tests` (9/9 đạt).
