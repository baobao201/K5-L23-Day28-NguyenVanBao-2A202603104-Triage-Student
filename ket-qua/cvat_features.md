# Đề xuất tính năng CVAT · Nhóm 004

**Ưu tiên cảnh báo mất tín hiệu trước khi xóa nhãn.** Trong phần #21–30, 4/6 episode bỏ sót rơi vào vùng mất điểm trên nhiều vật cùng lúc. Thao tác xóa theo từng hộp có thể làm mất nhãn đúng của cả một đoạn.

Số thứ tự dưới đây theo [mẫu 004](sample40.json). Các phép đo ở mục #1–#5 lấy từ phần phân loại #21–30 của P2 (`103`), đối chiếu bằng `evalkit` và trình xem BEV; mục #6–#7 và Phần B do P1 (`102`) bổ sung từ số liệu tái lập, cắt lát và phần phân loại #11–#20. [Báo cáo P2](../report/team/2A202603142_VuDuyKhanh.md) và [Báo cáo P1](../report/team/2A202603090_HoTrungKien.md) giải thích cách đếm. P0 dành cho cảnh báo trước khi sửa hàng loạt hoặc xóa nhãn. P1 hỗ trợ chẩn đoán khi duyệt lỗi.

| # | Vấn đề quan sát được | Thao tác và phản hồi mong muốn trong CVAT | Ưu tiên và lý do | Chỉ số so sánh trước và sau |
| --- | --- | --- | --- | --- |
| 1 | #26, #28–30 có 29/29 lượt bỏ sót ở cả hai bản. Vùng ±5° quanh hướng vật trống điểm BEV từ 3 m trở ra, các hướng khác vẫn có điểm. | Khi người gán nhãn chọn xóa một hộp trống, tô dải góc trên BEV. Hiện số hộp lân cận cùng mất điểm trong ±15° và hai frame ở hai đầu đoạn. Nếu cả dải trống, yêu cầu kiểm tra cảm biến trước khi xác nhận. | P0 vì mất tín hiệu có thể bị hiểu là nhãn thừa. | Số đề nghị xóa sai trên 4 episode mất điểm và số cảnh báo nhầm trên 2 episode bỏ sót còn điểm (#25, #27). |
| 2 | #24 có 7/10 frame chồng nhãn khác class với IoU BEV trên 0,65. IoU trung vị ở 7 frame này là 0,935. | Khi người kiểm tra chọn track, liệt kê các cặp nhãn vượt ngưỡng, đánh dấu frame đầu và cuối chồng nhau. Bấm vào cặp để so hai quỹ đạo và số cụm LiDAR. Cảnh báo nếu định gộp hai track có frame chung. | P0 vì việc gộp sai làm thay đổi ID trên nhiều frame. | Số frame chồng được tìm đúng trên 7 frame và số frame báo nhầm trên 3 frame còn lại. Ghi thêm thời gian rà cả track. |
| 3 | #23 có bước nhảy diện tích 5,83 m². Giảm thử dài, rộng còn 80% quanh tâm vẫn giữ 172/172 lượt điểm BEV qua 5 frame. | Trước khi áp kích thước cho cả track, cho xem đường diện tích theo thời gian và số điểm nằm ngoài hộp thử ở từng frame. Bấm vào điểm thay đổi lớn nhất để so với hai frame kề. | P0 vì một thao tác đổi kích thước tác động cả track và BEV chưa cho biết chiều cao. | Thời gian phát hiện bước nhảy lớn nhất và tỷ lệ điểm BEV còn trong hộp thử trên cùng 5 frame. Đối chiếu riêng các frame còn lại của track. |
| 4 | #22 vẫn ghép được cả 3 frame. Lệch yaw trung vị so với nhãn tăng từ 1,3° lên 178,7° dù IoU trung bình ở cả hai bản là 0,709. | Người rà chọn “So hướng”. Vẽ hướng nhãn, hướng dự đoán và vector chuyển động sau bù ego. Đánh dấu khi sai lệch vượt 90°. Ẩn hướng chuyển động nếu xe đứng yên hoặc thiếu phép bù ego. | P1 vì IoU cao có thể che lỗi lật hướng. | Số frame lật được tìm trên 3 frame, số cảnh báo nhầm khi dùng v1 trên cùng đoạn và thời gian xác định phía sai. |
| 5 | #25 và #27 có 15 lượt bỏ sót class 5 trong khi v1 khớp 11/15. #21 có 10/10 lượt v2 lệch class dù IoU trung bình đạt 0,812. | Người kiểm tra chọn “So v1 và v2” trên cùng nhãn. Hiển thị trạng thái khớp, class và số điểm theo frame. Cho lọc riêng “chỉ v2 bỏ sót” và “vẫn khớp nhưng đổi class”. | P1 vì hai lỗi này cần chuyển cho hai phần khác nhau của mô hình. | Số lượt chỉ v2 bỏ sót tìm đúng trên 11, số lượt lệch class tìm đúng trên 10 và thời gian phân loại 3 episode. |
| 6 | **Lệch pha sau khoảng đứt dữ liệu (`PRC`):** Ở `sequence_03`, `gap@5` (`dt = 13,5 s`) gây 3 IDSW đồng loạt đúng tại `f5` trên cả `v1` và `v2` (`#15: 03-id-L1108-5`); `gap@21` (`dt = 2,0 s`) làm `f22–26` tụt khớp cùng frame còn `2/35 (5,7%)` ở `f22` trong khi ghép lệch `+1` frame đạt `30/35 (85,7%)` và `100%` ở `f24–26`. | Đánh dấu vạch đứt trên thanh timeline CVAT khi `dt > 1,2×` nhịp mẫu, và tự chạy kiểm tra đối chiếu `L[f]` với `P[f±1]` ngay sau mỗi khoảng đứt trước khi đóng job. | P1 vì tránh quy nhầm lỗi đồng bộ quy trình (`PRC`) sang lỗi mô hình hoặc người gán nhãn. | Tự động phát hiện **5/5 frame lệch pha** tại `sequence_03 f22–26` trong **~2,4 giây** (so với rà thủ công từng episode). |
| 7 | **Hồi quy kích thước ẩn đa ngưỡng IoU (`0,3` vs `0,7`) & nhảy vị trí / đổi class trong track:** `Class 3` (`#12, #13, #18`) đạt `80,6% (125/155)` ở `IoU = 0,3` nhưng tụt từ `80,0% (124/155)` xuống `0,0% (0/155)` ở `IoU = 0,7` do `v2` cắt ngắn ~39% chiều dài; toàn bộ 5 sequence có **12 track** tự đổi class nội bộ (`L1447` ở `#20`) và **34 cú nhảy** vị trí vượt tốc độ lân cận (`L1434` nhảy `4,32 m` ở `#14, #16`). | Khóa mặc định `cls` theo track (đổi class phải xác nhận lý do), cảnh báo bước nhảy vượt ngưỡng sau bù ego, và hỗ trợ đối chiếu nhanh `IoU 0,3` vs `0,7`. | P1 vì ngưỡng `IoU = 0,3` che mất lỗi cắt ngắn kích thước và lỗi đổi class/nhảy track nội bộ. | Phát hiện **100% hồi quy ẩn `Class 3`** (`-80,00 điểm %` tại `IoU = 0,7`), giảm **12 track** lật class nội bộ về **0** trước khi đóng job. |

## Cách thử

Dùng cùng phiên bản dữ liệu, ngưỡng IoU 0,3 và danh sách episode ở cả hai lượt. Một người dùng giao diện hiện tại trước, người còn lại dùng tính năng thử trước, sau đó đổi lượt. Tính thời gian từ lúc chọn episode đến khi lưu nhận xét. Người phản biện đối chiếu từng cảnh báo với phép đo độc lập trên máy. Chỉ lưu số đếm và thời gian tổng hợp.

Các con số trong bảng là mốc đối chiếu trên dữ liệu lab. Phần A nêu đặc tả các tính năng đề xuất tích hợp vào CVAT; phần thực thi công cụ kiểm định cục bộ chạy trực tiếp trên gói dữ liệu được trình bày ở Phần B bên dưới.

---

## Phần B · Tính năng đã làm và trình diễn (+6 điểm)

- **Tên tính năng:** `track_health_audit.py` — Công cụ kiểm định sức khỏe track & phát hiện sớm lỗi `LBL / PRC / SNS / MDL ẩn` trước khi đóng job CVAT (mở rộng `evalkit`, chạy trực tiếp trên dữ liệu `student_pack/`).
- **Mã nguồn:** [src/tinh-nang/track_health_audit.py](../src/tinh-nang/track_health_audit.py)
- **Các hạng mục trong Phần A được hiện thực tự động:**
  - Bộ phát hiện cụm mất điểm LiDAR theo cung góc (`#1`): phát hiện **49 frame** có `>= 5` hộp nhãn `0 điểm` trên 5 sequence.
  - Bộ phát hiện nhãn trùng hộp (`#2`, `BEV IoU >= 0,5`): phát hiện **33 cặp frame / 17 cặp track** trùng lặp (bao gồm `L1339 ↔ L1350` trong `#24` và `L1434 ↔ L1404` trong `#14/#16`).
  - Bộ phát hiện lệch pha sau khoảng đứt (`#6`, `PRC`): tự động phát hiện **5/5 frame lệch `+1` frame** ở `sequence_03 gap@21 f22–26` (`2/35 → 30/35`, `1/24 → 20/24`, `1/16 → 16/16`, `1/10 → 10/10`, `1/6 → 6/6`).
  - Bộ kiểm tra bất thường track & hồi quy ẩn đa ngưỡng IoU (`#5`, `#7`): phát hiện **12 track** đổi class nội bộ, **34 lần** nhảy vị trí đột ngột vượt tốc độ lân cận (`> 3,5 m`, gồm cú nhảy `4,32 m` của `L1434` từ `f55 → f56`), và gắn cờ thoái lui ẩn của **`Class 3`** (`d@0,3 = +0,00 pp` nhưng `d@0,7 = -80,00 pp`, `80,0% → 0,0%`).
- **Cách chạy (3 dòng, từ thư mục gốc repo):**

```powershell
python -m pip install -r requirements.txt
python src/tinh-nang/track_health_audit.py --seq all
python src/tinh-nang/track_health_audit.py --seq sequence_03 --json
```

- **Một con số đo hiệu quả:** Quét toàn bộ **6816 hộp nhãn** trên `5` sequence hết **`18,63 giây`** (hoặc **`~2,4 giây`** cho riêng 1 sequence như `sequence_03`), rút ngắn từ hàng chục phút rà soát thủ công trên `error_triage.html` xuống dưới `20 giây` cho cả batch và tự động phát hiện đủ 5 nhóm vấn đề trên.
- **Giới hạn hiện tại (nêu rõ những gì chưa làm được):** Script đọc dữ liệu xuất dạng CSV/JSON (`labels.csv`, `predictions*.csv`, `support.csv`, `ego.json`) chứ chưa gọi trực tiếp CVAT REST API để gắn thẻ cảnh báo lên giao diện web CVAT; chưa đọc ảnh RGB từ camera để phân biệt trực quan các trường hợp bị che khuất quang học.
- **Trình diễn trực tiếp:** Chạy `python src/tinh-nang/track_health_audit.py --seq all` trong `<= 2 phút` (Slide 6 của `present.pdf`).
