# Báo cáo gửi đội mô hình — Nhóm 004

Một trang. Chỉ ghi số tổng hợp; không dán ảnh, nhãn hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Nhóm 004 **khuyến nghị Rework mô hình v2**: Recall gộp giảm **−3,59 điểm %** (`5683/6816 → 5438/6816`), `IDSW` tăng gần gấp đôi (`49 → 94`), riêng **Class 5** sụp **−40,23 điểm %** (`441/522 → 231/522`, chiếm **85,7%** lượng TP mất) trên hộp có `≥ 8` điểm LiDAR và **Class 3** tụt từ `80,0% (124/155)` xuống `0,0% (0/155)` tại `IoU ≥ 0,7` do cắt ngắn ~39% chiều dài — bác bỏ giả thuyết suy giảm do nhãn hay “ổn định hơn ở xe lớn”. Song song, nhóm tách bạch các lỗi nền không do v2 gồm vùng mất cung góc LiDAR (`SNS`), lỗi nhãn (`LBL`) và lệch pha `+1` frame sau `gap@21` tại `sequence_03` (`PRC`).

## Suy giảm recall và phân loại nguyên nhân

Giao thức chuẩn (`BEV IoU ≥ 0,3`, greedy, class-agnostic, cộng tử/mẫu 5 sequence): **Recall v1 = 83,38% (5683/6816)**, **v2 = 79,78% (5438/6816)** (**−3,59 đ%**, −245 TP); Precision `96,83% (5683/5869) → 95,86% (5438/5673)`; `IDSW`: `49 → 94` (`--consecutive-idsw`: `27 → 51`); `Frag`: `207 → 225`.

| Nguyên nhân | Số episode trong mẫu v2 *(tổng hợp 4 phần `SEED 004`)* | Mẫu số |
| --- | ---: | ---: |
| MDL | 19 | 40 |
| LBL | 10 | 40 |
| SNS | 9 | 40 |
| PRC | 2 | 40 |

*(Sẽ đối chiếu chốt cuối ngay khi hợp nhất `ket-qua/triage.json`).*

**Giới hạn quy phần suy giảm recall:** Chưa đủ chứng cứ để nhân thẳng tỉ lệ mẫu 40 vào mức giảm `−3,59 đ%` vì mẫu ưu tiên lấy trước **24/40 episode cấu trúc** (`13 id, 7 size, 3 cls, 1 yaw` — đều là hộp `TP`) và chỉ mô tả v2. Đối chiếu trực tiếp cùng cặp hộp `(seq, frame, track)` trên `6816` hộp nhãn: `5438` `TP→TP`, **`245` `TP→FN`**, `0` `FN→TP`, `1133` `FN→FN`. Trong `245` `TP→FN`, **`210/245` (85,7%) là `Class 5`** và **`243/245` (99,2%) có `≥ 8` điểm LiDAR** (`433/458 → 225/458`) → suy giảm mới chủ yếu do **`MDL`**; còn `815/1133` (71,9%) lỗi nền có `< 8` điểm LiDAR (`603` hộp `0` điểm).

## Căn cứ sửa nhãn

*(Bổ sung số thứ tự dòng cụ thể từ `ket-qua/fixes.csv` và điểm khôi phục từ Coach sau tag `fixes-d28` của P3).* Nguyên tắc sửa (`≤ 30` thao tác) chỉ dựa trên điểm LiDAR: thu gọn kích thước nhãn phình bất thường, xử lý cặp nhãn trùng hộp/tráo ID và track đổi class nội bộ; **không** xóa nhãn vùng mất cung góc `SNS` và **không** sửa ăn theo v2. Các ca thiếu nhãn vật thật ngoài 6 lệnh chuyển thành khuyến nghị rà CVAT.

## Phát hiện

| # | Nguyên nhân gốc | Bằng chứng (số tổng hợp) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | :---: |
| 1 | **MDL** (Class 5, Class 3 & IDSW v2) | `Class 5` tụt `−40,23 đ%` (`441/522 → 231/522`); `243/245` `TP→FN` có `≥ 8` điểm LiDAR; `Class 3@IoU 0,7` tụt `80,0% (124/155) → 0,0% (0/155)`; `IDSW` `49 → 94`. | Chặn phát hành v2 (**Rework**); sửa phát hiện `Class 5`, kích thước `Class 3` và association tracker. | **P0** |
| 2 | **LBL** (Trùng hộp, kích thước, class & thiếu nhãn) | `10/40` ep mẫu sơ bộ thuộc `LBL`; toàn cục `17` cặp track trùng hộp (`IoU ≥ 0,5`), `12` track đổi class nội bộ, nhảy kích thước lớn và `fp` dài trên vật thật. | Áp dụng `fixes.csv`, bổ sung gán nhãn vật sót trên CVAT và chạy `track_health_audit.py` trước khi đóng job. | **P1** |
| 3 | **PRC & SNS** (Lệch `+1f` sau gap & mất cung góc) | `sequence_03 f22–26` (sau `gap@21`): khớp lệch `+1f` tăng `6/91 → 82/91` (Precision `seq_03` chỉ `86,4%` v1 / `85,1%` v2). Lát `< 8` điểm đạt `8,2% (73/888)` v1 & `8,0% (71/888)` v2 (`49` frame mất cung góc). | Sửa đồng bộ quanh khoảng đứt (`PRC`); tách báo cáo lát `≥ 8` điểm và cấm xóa nhãn vùng mất cung góc (`SNS`). | **P2** |

## Recall có trọng số theo class

**Trọng số dương (dùng chung v1 & v2):** `Class 1, 2, 3 = 1`; **`Class 4, 5 = 2`** (ưu tiên an toàn gấp đôi cho nhóm dễ tổn thương VRU: người đi bộ, xe hai bánh).

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số |
| --- | ---: | ---: | ---: |
| v1 | 7231 | 8658 | **83,52%** |
| v2 | 6762 | 8658 | **78,10%** |

Mức suy giảm **mở rộng từ −3,59 đ% lên −5,42 đ%** (`−469` đv trọng số TP) do hồi quy đánh vào `Class 5` (`w = 2`). **IDSW (báo riêng):** `49 → 94` (`+91,8%`; `Class 4`: `2 → 11`, `Class 5`: `0 → 7`).

## Quyết định: **Rework** mô hình v2 & **Rework** bộ nhãn lỗi — điều kiện: `Class 5 ≥ 84,5%`, `Class 3@IoU 0,7 ≥ 80,0%`, Weighted Recall `≥ 83,5%` và `IDSW ≤ 49` trên bộ nhãn đã làm sạch.

Chi tiết trong `ket-qua/decision.md`.
