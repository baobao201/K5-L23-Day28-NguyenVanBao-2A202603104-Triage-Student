# Báo cáo gửi đội mô hình — Nhóm 004

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Nhóm 004 **từ chối đề xuất phát hành v2 (Rework mô hình v2)**: tái lập độc lập xác nhận Recall v2 giảm **−3,59 điểm %** (`5683/6816 → 5438/6816`) và `IDSW` tăng gần gấp đôi (`49 → 94`), trong đó riêng **Class 5 (người đi bộ)** sụp đổ **−40,23 điểm %** (`441/522 → 231/522`, chiếm **85,7%** lượng TP mất) trên các vật thể có đủ `≥ 8` điểm LiDAR, còn **Class 3 (xe lớn)** rớt từ `80,0% (124/155)` xuống `0,0% (0/155)` ở `IoU ≥ 0,7` do cắt ngắn ~39% chiều dài hộp — bác bỏ hoàn toàn giả thuyết suy giảm do nhãn hay “v2 ổn định hơn ở xe lớn”. Song song, nhóm ghi nhận các lỗi nền không do v2 gồm mất điểm LiDAR theo cung góc (`SNS`), nhãn trùng hộp/trôi kích thước/thiếu nhãn (`LBL`) và lệch pha `+1` frame sau khoảng đứt `gap@21` ở `sequence_03` (`PRC`) cần khắc phục đồng bộ.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp (`BEV IoU ≥ 0,3`, greedy, class-agnostic): **v1 = 83,38% (5683 / 6816)**, **v2 = 79,78% (5438 / 6816)**; chênh lệch (`v2 − v1`) = **−3,59 điểm %** (làm tròn −3,6 điểm %, mất ròng **245** hộp TP). Precision giảm từ **96,83% (5683 / 5869)** xuống **95,86% (5438 / 5673)**; `IDSW` tăng **49 → 94** (+91,8%; đếm `--consecutive-idsw`: **27 → 51**); `Frag` tăng **207 → 225**.

| Nguyên nhân | Số episode trong mẫu v2 *(tổng hợp 4 phần cá nhân `SEED 004`)* | Số đã phân loại dùng làm mẫu số |
| --- | ---: | ---: |
| MDL | 19 *(7 P3 + 4 P1 + 4 P2 + 4 P4)* | 40 |
| LBL | 10 *(2 P3 + 4 P1 + 2 P2 + 2 P4)* | 40 |
| SNS | 9 *(1 P3 + 1 P1 + 4 P2 + 3 P4)* | 40 |
| PRC | 2 *(0 P3 + 1 P1 + 0 P2 + 1 P4)* | 40 |

*(Ghi chú: Số liệu bảng trên tổng hợp từ 4 tệp phân loại cá nhân đã hoàn thành `#01–#40`; sẽ đối chiếu lại 1 lần cuối ngay khi P2 hợp nhất tệp `ket-qua/triage.json` chính thức).*

**Giới hạn khi quy phần suy giảm recall cho từng nguyên nhân:**
- **Chưa đủ chứng cứ để nhân thẳng tỉ lệ % của mẫu 40 episode vào mức giảm −3,59 điểm % Recall.** Mẫu 40 (`SEED = 004` trên 1009 episode v2) ưu tiên lấy trước **24/40 episode cấu trúc** (`13 id, 7 size, 3 cls, 1 yaw` — đều là hộp **đã khớp TP** nên không làm giảm Recall) rồi mới lấy **16/40** ca `miss (13)` và `fp (3)` dài `≥ 3` frame; ngoài ra mẫu chỉ mô tả v2 chứ chưa phản ánh độ lệch v1 → v2.
- **Đối chiếu trực tiếp cùng cặp hộp `(sequence, frame, track_id)` giữa v1 và v2 trên cả `6816` hộp nhãn:** Có `5438` hộp khớp ở cả hai bản (`TP → TP`), **`245` hộp v1 bắt được nhưng v2 bỏ sót (`TP → FN`)**, `0` hộp v2 bắt thêm (`FN → TP`), và `1133` hộp cả hai cùng trượt (`FN → FN`). Trong `245` hộp làm tụt Recall của v2, **`210/245` (85,7%) thuộc `Class 5`** và **`243/245` (99,2%) có `≥ 8` điểm LiDAR** (`433/458 → 225/458` ở lát Class 5 `≥ 8` điểm) — khẳng định phần suy giảm mới của v2 chủ yếu do **`MDL`**. Ngược lại, trong `1133` hộp cả hai bản cùng trượt, **`815/1133` (71,9%) có `< 8` điểm LiDAR** (`603` hộp `0` điểm) gắn với mất tia cảm biến theo cung góc (`SNS`), lệch pha `+1` frame ở `sequence_03 f22–26` (`PRC`) hoặc lỗi nhãn (`LBL`).

## Căn cứ sửa nhãn

*(P4 sẽ ghép danh sách số thứ tự thao tác chính xác từ `ket-qua/fixes.csv` và điểm khôi phục từ Coach ngay sau mốc tag `fixes-d28` của P3 Nguyễn Văn Bảo. Các nhóm lỗi nhãn đã xác nhận bằng điểm LiDAR để P3 đưa vào tối đa 30 thao tác gồm: (i) thu gọn kích thước bị phình nhảy `5,83 m²` như `#23` `L1294` — thu nhỏ 80% vẫn giữ `172/172` điểm BEV; (ii) xử lý cặp hộp nhãn trùng nhau IoU trung vị `0,935` như `#24` `L1339 ↔ L1350`, `L1434 ↔ L1404` và các track tráo ID / đổi class nội bộ. Các lỗi thiếu nhãn trên vật thể thật `90–2159` điểm như `#31`, `#40` không thuộc 6 lệnh của `fixes.csv` nên chuyển thành khuyến nghị rà soát lại trên CVAT).*

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | **MDL** (Hồi quy phát hiện Class 5, cắt ngắn xe lớn Class 3 & nhảy ID v2) | Recall `Class 5` tụt `−40,23 đ%` (`441/522 → 231/522`, chiếm `210/245` TP mất); `243/245` hộp `TP→FN` có `≥ 8` điểm LiDAR; `Class 3` ở `IoU ≥ 0,7` tụt `80,0% (124/155) → 0,0% (0/155)` do cắt ngắn ~39% chiều dài; `IDSW` tăng `49 → 94` (`+91,8%`, tăng ở cả 5 sequence; `--consecutive-idsw`: `27 → 51`). | Chặn phát hành v2 (**Rework**); kiểm tra dữ liệu huấn luyện/loss/ngưỡng của `Class 5`, nhánh hồi quy kích thước `Class 3` và thuật toán association tracker v2. | **P0** |
| 2 | **LBL** (Trùng hộp, trôi kích thước, nhảy/lật class & thiếu nhãn vật thật) | `10/40` episode mẫu sơ bộ thuộc `LBL`; `17` cặp track trùng hộp (`BEV IoU ≥ 0,5`, gồm `L1339 ↔ L1350` IoU `0,935`), `12` track tự đổi class nội bộ, bước nhảy diện tích `5,83 m²` (`#23`), và các ca thiếu nhãn trên vật thật có `90–2159` điểm LiDAR (`#31`, `#40`). | Áp dụng `ket-qua/fixes.csv` (dựa trên LiDAR), bổ sung gán nhãn các vật thật bị bỏ sót ngoài phạm vi 6 lệnh và tích hợp công cụ cảnh báo `track_health_audit.py` trước khi đóng job CVAT. | **P1** |
| 3 | **PRC & SNS** (Lệch pha `+1` frame sau khoảng đứt & vùng mất điểm LiDAR) | Tại `sequence_03` sau `gap@21` (`f22–26`), ghép lệch `+1` frame nâng khớp từ `2/35 (5,7%) → 30/35 (85,7%)` ở `f22` và `100%` ở `f24–26` (kéo Precision `seq_03` xuống `86,4%` v1 / `85,1%` v2). Lát `< 8` điểm LiDAR chỉ đạt `8,2% (73/888)` v1 & `8,0% (71/888)` v2 do 49 frame mất điểm theo cung góc (`seq_01, 04, 05`). | Chỉnh lại đồng bộ timestamp/ego-motion quanh khoảng đứt (`PRC`) và tách báo cáo đánh giá theo lát `≥ 8` điểm LiDAR để không lẫn giới hạn cảm biến (`SNS`) với lỗi mô hình; cấm xóa nhãn tự động trong vùng mất cung góc. | **P2** |

## Recall có trọng số theo class

- **Trọng số dương đã chọn (dùng chung cho v1 và v2):** `Class 1 = 1`, `Class 2 = 1`, `Class 3 = 1`, **`Class 4 = 2`**, **`Class 5 = 2`**.
- **Lý do chọn:** Ưu tiên nhóm đối tượng tham gia giao thông dễ tổn thương (VRU — người đi bộ, xe hai bánh ở `Class 4–5`) có mức độ nghiêm trọng an toàn cao hơn khi bị bỏ sót so với nhóm phương tiện cơ giới (`Class 1–3`).

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | ---: | ---: | ---: |
| v1 | 7231 | 8658 | **83,52%** |
| v2 | 6762 | 8658 | **78,10%** |

- **So với recall thường & Báo IDSW riêng:** Mức suy giảm từ v1 sang v2 **mở rộng mạnh từ −3,59 điểm %** (recall thường: `83,38% → 79,78%`) lên **−5,42 điểm %** trên recall có trọng số (`83,52% → 78,10%`, mất `469` đơn vị trọng số TP), vì hồi quy tập trung đúng vào `Class 5` (`w = 2`). **IDSW (báo riêng):** tăng từ **49** (v1) lên **94** (v2), tăng **+45 lần (+91,8%)** (riêng `Class 4` tăng `2 → 11`, `Class 5` tăng `0 → 7`).

## Quyết định: **Rework** mô hình v2 & **Rework** bộ nhãn lỗi có bằng chứng LiDAR — điều kiện: Mô hình v2 phải khôi phục Recall `Class 5 ≥ 84,5%`, `Class 3` ở `IoU ≥ 0,7 ≥ 80,0%`, Weighted Recall `≥ 83,5%` và `IDSW ≤ 49` trên bộ nhãn đã kiểm định.

Chi tiết trong `ket-qua/decision.md`.
