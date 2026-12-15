# Báo cáo cá nhân · Day 28

- **Vũ Duy Khanh** · MSSV `2A202603142` · GitHub `@o0DzeroK0o`
- Nhóm `004` · Thành viên `103` · **P2 – Trưởng phân loại**

## Việc đã thực hiện

**T1 – Chốt mẫu dùng chung.** Tôi chạy `python check_setup.py` và `python -m evalkit --sample 004` trên 5 sequence. Cả 40 mã và thứ tự trong [mẫu nhóm](../../ket-qua/sample40.json) trùng với kết quả của CLI và tệp xuất từ [công cụ phân loại](../../error_triage.html). Với v2 và IoU BEV ≥ 0,3, nhóm lấy 40 trong 1.009 episode. Bốn phần lần lượt là #01–10, #11–20, #21–30 và #31–40.

**T2–T3 – Tìm dấu hiệu lỗi theo thời gian.** Tôi đếm mỗi track trên từng phía nhãn hoặc dự đoán một lần trong mỗi frame có lỗi, kể cả khi có nhiều loại lỗi. Với khoảng đứt trước frame g, tôi xét từ g−2 đến g+1 và gộp các cửa sổ chồng nhau. Ở sequence 03, v2 có trung bình 13,13 track lỗi/frame gần khoảng đứt (105/8), so với 8,19 ở phần còn lại (426/52). V1 cũng tăng từ 6,73 (350/52) lên 11,00 (88/8). Tôi thử lại phép dịch thời gian của [P1](../../ket-qua/slices.md) trên đoạn 22–26. Ghép nhãn với dự đoán v2 của frame kế tiếp tăng số cặp khớp từ 6/91 lên 82/91. Đây là dấu hiệu lệch đồng bộ cần kiểm tra, không dùng để thay đổi điểm chuẩn.

**T4 – Phân loại #21–30.** Tôi mở cả 5 bản đồ nhiệt, kiểm các frame lỗi và lân cận trên trình xem BEV, rồi đối chiếu v1 và v2 trên cùng hộp nhãn. Sau khi nhập, tải lại trang và xuất lại, 10/10 mục trùng nội dung và có số trong bằng chứng. Phần 103 có **4 MDL, 2 LBL, 4 SNS và 0 PRC**. [Phản biện của Điệp](2A202603057_NguyenTuanDiep.md) đồng ý 5/5 mã ở #21–25.

- Trong 6 episode `miss`, 2 episode class 5 có ít nhất 8 điểm LiDAR ở cả 15 lượt lỗi. V1 khớp 11/15 lượt, còn v2 bỏ cả 15. Trên cả 5 sequence, recall class 5 giảm 40,23 điểm phần trăm (441/522 → 231/522). Khi chỉ xét nhãn class 5 có ít nhất 8 điểm, recall giảm 45,41 điểm (433/458 → 225/458). Điểm thưa chưa giải thích được mức giảm này.
- Ở 4 episode `miss` còn lại, cả hai bản cùng bỏ 29/29 lượt. Trên mỗi lượt, vùng ±5° quanh hướng vật từ 3 m trở ra trống điểm BEV trong khi các vùng khác vẫn có điểm. Xóa nhãn ở đây có thể che mất sự cố cảm biến.
- Hai ứng viên LBL có dấu hiệu nhãn phình và nhãn khác class chồng nhau. Tôi kiểm tra thêm cả hai trước khi đề xuất thao tác cho P3.

**Phản biện #11–15.** Tôi đo độc lập 5 mục. [Kiên](2A202603090_HoTrungKien.md) đã ghi nhận phản biện và thống nhất cách phân biệt lỗi kích thước của v2 với lỗi nhãn trùng. Ở hai episode lỗi kích thước, tỷ số chiều dài dự đoán so với nhãn có trung vị 0,99 ở v1 và 0,61 ở v2. Hộp v2 chỉ phủ 1.104/2.296 lượt điểm BEV nằm trong nhãn trên 16 frame lỗi. Tôi đề nghị kiểm tra mô hình trước khi sửa nhãn. Tôi cũng thấy nhiều track cùng đổi ID ngay sau khoảng đứt trên cả hai phiên bản nên đề nghị kiểm tra cách khởi tạo lại tracker.

**T4 – Hợp nhất mẫu 004.** Tôi đã nhập đủ bốn bản xuất gốc của Bảo, Kiên, tôi và Điệp. Cả 10 mã của Kiên khớp với kết quả tôi đo độc lập ở #11–20, gồm 5 mục phản biện. Bản hợp nhất giữ nguyên câu bằng chứng của từng thành viên.

Tôi xuất `ket-qua/triage.json` trước và sau khi tải lại trình xem. Hai lần xuất cho cùng nội dung. Cả 40 mục đúng thứ tự mẫu, 40/40 có số trong bằng chứng, không trùng hay xung đột. Kết quả **19 MDL, 10 LBL, 9 SNS và 2 PRC** khớp [báo cáo nhóm](group_report.md) và [slide 4](../../ket-qua/present.pdf). Tôi đã lọc 10 ứng viên LBL cho P3 và chuẩn bị hai tệp T4 để gửi qua kênh nội bộ theo [hướng dẫn nộp bài](../../SUBMISSION.md).

**T5 – Cách kiểm tra trước khi sửa nhãn.** Tôi kiểm tra các ứng viên LBL của mình trên toàn track. Tôi đếm điểm BEV bằng hai cách, xoay tọa độ về hệ trục của hộp và kiểm tra điểm nằm phía trong cả bốn cạnh. Hai cách cho cùng kết quả.

- Với `set_size`, tôi lấy riêng trung vị chiều dài và chiều rộng của các nhãn trong đoạn lỗi, nhân mỗi trung vị với 0,8 rồi thử cùng cặp kích thước đó trên toàn track, giữ nguyên tâm và hướng từng hộp. **Thu còn 80% nghĩa là giảm 20% mỗi chiều.** Tôi đếm số điểm ban đầu còn nằm trong hộp thử, đối chiếu với phương án lấy kích thước từ ngoài đoạn lỗi. Đây là phép thử trên BEV. P3 cần kiểm thêm chiều cao trước khi áp dụng.
- Với nhãn chồng nhau, tôi so số điểm chung với số điểm riêng của từng hộp rồi kiểm tra quỹ đạo ở hai đầu đoạn chồng khi có frame liền kề. Hai track có frame chung không đáp ứng điều kiện của `merge`. Chỉ dựa vào IoU cao cũng chưa đủ để quyết định xóa nhãn.

**Đối chiếu [bản sửa của P3](../../ket-qua/fixes.csv) tại tag `fixes-d28` (`7333cda`).** Tôi nhập tệp vào thẻ 4, tải lại và xuất lại. Cả 30 dòng hợp lệ và giữ nguyên thứ tự, nội dung. Đây là kiểm tra định dạng và thứ tự áp dụng. Điểm cải thiện chất lượng nhãn do coach chấm.

- **Phạm vi xóa.** Tôi đếm mỗi bộ (sequence, ID nhãn, frame) một lần, tính cả hai đầu khoảng xóa. Cả dữ liệu nhãn gốc và trình xem đều cho **28 hộp trong 12 lệnh**. Bảo đã cập nhật [báo cáo nhóm](group_report.md) và [báo cáo cá nhân](2A202603104_NguyenVanBao.md) theo kết quả đối chiếu tại `7640303`.
- **Độ chồng lấn khi xóa.** Với mỗi hộp bị xóa, tôi lấy IoU BEV lớn nhất với các hộp còn lại cùng sequence và frame. Trên 28 hộp, khoảng này là **0,717–0,995**, trong đó 27/28 đạt ít nhất 0,82. Nếu lấy trung bình theo từng lệnh xóa rồi so 12 giá trị, khoảng là **0,826–0,995**. Cả hai phép đếm đều cho kết quả như nhau trước và sau sáu lệnh `set_size`. Tôi kiểm tra chéo bằng `evalkit` và Shapely. Khi trình bày cần nêu rõ đơn vị tính.
- **Thay kích thước.** Tính gộp trên 5/6 track có điểm chiếu nằm trong hộp gốc, kích thước trong tệp giữ 587/598 lượt điểm BEV (98,16%). Tôi chỉ tính tỷ lệ khi mẫu số dương. Số điểm LiDAR trong `support.csv` và số điểm chiếu trong trình xem là hai phép đếm riêng.

**Nâng cao.** Tôi đề xuất [5 tính năng CVAT đầu tiên](../../ket-qua/cvat_features.md) kèm cách đo trước và sau. Trong đó, cảnh báo vùng mất điểm giúp người rà kiểm tra các vật lân cận trước khi xóa nhãn.

## Kiểm chứng và điều đã học

| Cách đếm trên cùng mẫu v2 | id | miss | size | cls | fp | yaw | Tổng |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Episode | 13 | 13 | 7 | 3 | 3 | 1 | 40 |
| Lượt lỗi theo frame | 18 | 73 | 27 | 13 | 13 | 3 | 147 |

Tôi đếm các frame thực sự có lỗi trong `frames` của từng episode và kiểm lại với `evalkit`. Cộng cả khoảng từ đầu đến cuối cho 157 lượt, thừa 10 do quy tắc nối các lỗi cách nhau tối đa 2 frame trống. Có 147 lượt lỗi trên 117 cặp (sequence, frame) phân biệt vì một frame có thể chứa nhiều lỗi.

Trong mẫu, `id` và `miss` cùng chiếm 13/40 episode. Nếu đếm theo lượt lỗi, `miss` chiếm 73/147 còn `id` chỉ chiếm 18/147. Cách đếm theo episode tránh để một lỗi kéo dài lấn át các sự cố khác. Mẫu ưu tiên 24 episode `id/cls/yaw/size`, nên tỷ lệ này chưa đủ để phân bổ mức giảm recall cho từng nguyên nhân.

Tôi dùng AI hỗ trợ viết các phép đếm, sau đó đối chiếu mẫu CLI với giao diện, đếm lại từ danh sách frame lỗi, kiểm tra bằng chứng bằng dữ liệu cục bộ và chạy `python -m pytest -q tests` (9/9 đạt).
