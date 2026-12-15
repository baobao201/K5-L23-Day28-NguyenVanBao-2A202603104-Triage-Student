# Đề xuất tính năng CVAT · Nhóm 004

**Ưu tiên cảnh báo mất tín hiệu trước khi xóa nhãn.** Trong phần #21–30, 4/6 episode bỏ sót rơi vào vùng mất điểm trên nhiều vật cùng lúc. Thao tác xóa theo từng hộp có thể làm mất nhãn đúng của cả một đoạn.

Số thứ tự dưới đây theo [mẫu 004](sample40.json). Các phép đo lấy từ phần phân loại #21–30 của P2, đối chiếu bằng `evalkit` và trình xem BEV. [Báo cáo P2](../report/team/2A202603142_VuDuyKhanh.md) giải thích cách đếm. P0 dành cho cảnh báo trước khi sửa hàng loạt hoặc xóa nhãn. P1 hỗ trợ chẩn đoán khi duyệt lỗi.

| # | Vấn đề quan sát được | Thao tác và phản hồi mong muốn trong CVAT | Ưu tiên và lý do | Chỉ số so sánh trước và sau |
| --- | --- | --- | --- | --- |
| 1 | #26, #28–30 có 29/29 lượt bỏ sót ở cả hai bản. Vùng ±5° quanh hướng vật trống điểm BEV từ 3 m trở ra, các hướng khác vẫn có điểm. | Khi người gán nhãn chọn xóa một hộp trống, tô dải góc trên BEV. Hiện số hộp lân cận cùng mất điểm trong ±15° và hai frame ở hai đầu đoạn. Nếu cả dải trống, yêu cầu kiểm tra cảm biến trước khi xác nhận. | P0 vì mất tín hiệu có thể bị hiểu là nhãn thừa. | Số đề nghị xóa sai trên 4 episode mất điểm và số cảnh báo nhầm trên 2 episode bỏ sót còn điểm (#25, #27). |
| 2 | #24 có 7/10 frame chồng nhãn khác class với IoU BEV trên 0,65. IoU trung vị ở 7 frame này là 0,935. | Khi người kiểm tra chọn track, liệt kê các cặp nhãn vượt ngưỡng, đánh dấu frame đầu và cuối chồng nhau. Bấm vào cặp để so hai quỹ đạo và số cụm LiDAR. Cảnh báo nếu định gộp hai track có frame chung. | P0 vì việc gộp sai làm thay đổi ID trên nhiều frame. | Số frame chồng được tìm đúng trên 7 frame và số frame báo nhầm trên 3 frame còn lại. Ghi thêm thời gian rà cả track. |
| 3 | #23 có bước nhảy diện tích 5,83 m². Giảm thử dài, rộng còn 80% quanh tâm vẫn giữ 172/172 lượt điểm BEV qua 5 frame. | Trước khi áp kích thước cho cả track, cho xem đường diện tích theo thời gian và số điểm nằm ngoài hộp thử ở từng frame. Bấm vào điểm thay đổi lớn nhất để so với hai frame kề. | P0 vì một thao tác đổi kích thước tác động cả track và BEV chưa cho biết chiều cao. | Thời gian phát hiện bước nhảy lớn nhất và tỷ lệ điểm BEV còn trong hộp thử trên cùng 5 frame. Đối chiếu riêng các frame còn lại của track. |
| 4 | #22 vẫn ghép được cả 3 frame. Lệch yaw trung vị so với nhãn tăng từ 1,3° lên 178,7° dù IoU trung bình ở cả hai bản là 0,709. | Người rà chọn “So hướng”. Vẽ hướng nhãn, hướng dự đoán và vector chuyển động sau bù ego. Đánh dấu khi sai lệch vượt 90°. Ẩn hướng chuyển động nếu xe đứng yên hoặc thiếu phép bù ego. | P1 vì IoU cao có thể che lỗi lật hướng. | Số frame lật được tìm trên 3 frame, số cảnh báo nhầm khi dùng v1 trên cùng đoạn và thời gian xác định phía sai. |
| 5 | #25 và #27 có 15 lượt bỏ sót class 5 trong khi v1 khớp 11/15. #21 có 10/10 lượt v2 lệch class dù IoU trung bình đạt 0,812. | Người kiểm tra chọn “So v1 và v2” trên cùng nhãn. Hiển thị trạng thái khớp, class và số điểm theo frame. Cho lọc riêng “chỉ v2 bỏ sót” và “vẫn khớp nhưng đổi class”. | P1 vì hai lỗi này cần chuyển cho hai phần khác nhau của mô hình. | Số lượt chỉ v2 bỏ sót tìm đúng trên 11, số lượt lệch class tìm đúng trên 10 và thời gian phân loại 3 episode. |

## Cách thử

Dùng cùng phiên bản dữ liệu, ngưỡng IoU 0,3 và danh sách episode ở cả hai lượt. Một người dùng giao diện hiện tại trước, người còn lại dùng tính năng thử trước, sau đó đổi lượt. Tính thời gian từ lúc chọn episode đến khi lưu nhận xét. Người phản biện đối chiếu từng cảnh báo với phép đo độc lập trên máy. Chỉ lưu số đếm và thời gian tổng hợp.

Các con số trong bảng là mốc đối chiếu trên dữ liệu lab. Đây là đề xuất phần A, chưa có kết quả đo hiệu quả sau khi tích hợp vào CVAT.
