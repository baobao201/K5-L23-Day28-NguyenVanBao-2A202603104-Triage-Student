# Tái lập số liệu — Nhóm 004

Lệnh đã chạy (dán nguyên văn):

```
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --iou 0.5 --v1
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --iou 0.7 --v1
python -m evalkit --metrics all --iou 0.7
python -m evalkit --metrics all --consecutive-idsw --v1
python -m evalkit --metrics all --consecutive-idsw
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% (`0,8338`) | 83,38% | 0,0 điểm % (`-0,003%`) | `5683 / 6816` | Khớp hoàn toàn về tử số/mẫu số (`TP=5683`, `GT=6816`); sai khác nhỏ hơn `0,01%` chỉ do làm tròn hiển thị |
| Recall | v2 | 79,8% (`0,7978`) | 79,78% | 0,0 điểm % (`+0,003%`) | `5438 / 6816` | Khớp hoàn toàn về tử số/mẫu số (`TP=5438`, `GT=6816`); tổng cộng v2 giảm `-3,59 điểm %` (`-245 TP`) |
| Precision | v1 | 96,8% (`0,9683`) | 96,83% | 0,0 điểm % (`+0,001%`) | `5683 / 5869` | Khớp hoàn toàn (`TP=5683`, `n_pred=5869`, `FP=186`); sai khác nhỏ hơn `0,01%` do làm tròn |
| Precision | v2 | 95,9% (`0,9586`) | 95,86% | 0,0 điểm % (`-0,002%`) | `5438 / 5673` | Khớp hoàn toàn (`TP=5438`, `n_pred=5673`, `FP=235`); v2 giảm `-0,97 điểm %` (`+49 FP`) |
| IDSW | v1 | 49 | 49 | 0 | `49` lần đổi ID | Đếm trên từng track nhãn: số lần `pred_id` khớp hiện tại khác `pred_id` của lần khớp gần nhất trước đó (`consecutive_idsw=False`) |
| IDSW | v2 | 94 | 94 | 0 | `94` lần đổi ID | Cùng cách đếm; v2 tăng `+45` lần (`+91,8%`, gần gấp đôi v1) |
| Frag | v1 | 207 | 207 | 0 | `207` lần phân mảnh | Tổng `(số đoạn khớp liên tiếp - 1)` trên các track nhãn có ít nhất 1 lần khớp |
| Frag | v2 | 225 | 225 | 0 | `225` lần phân mảnh | Cùng cách đếm; v2 tăng `+18` lần (`+8,7%`) |

Recall = `TP / số hộp nhãn`. Precision = `TP / số hộp dự đoán`. IDSW và Frag là số đếm sự kiện cộng dồn trên cả 5 sequence.

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `sequence_01` | 1662 | 1450 | 1431 | 86,10% (`1431/1662`) | 98,69% (`1431/1450`) | 18 | 57 |
| `sequence_02` | 1079 | 987 | 987 | 91,47% (`987/1079`) | 100,00% (`987/987`) | 0 | 26 |
| `sequence_03` | 1155 | 1006 | 869 | 75,24% (`869/1155`) | 86,38% (`869/1006`) | 12 | 33 |
| `sequence_04` | 1422 | 1125 | 1110 | 78,06% (`1110/1422`) | 98,67% (`1110/1125`) | 10 | 50 |
| `sequence_05` | 1498 | 1301 | 1286 | 85,85% (`1286/1498`) | 98,85% (`1286/1301`) | 9 | 41 |
| **Gộp (pooled)** | **6816** | **5869** | **5683** | **83,38%** | **96,83%** | **49** | **207** |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `sequence_01` | 1662 | 1378 | 1350 | 81,23% (`1350/1662`) | 97,97% (`1350/1378`) | 25 | 62 |
| `sequence_02` | 1079 | 941 | 931 | 86,28% (`931/1079`) | 98,94% (`931/941`) | 11 | 32 |
| `sequence_03` | 1155 | 969 | 825 | 71,43% (`825/1155`) | 85,14% (`825/969`) | 22 | 34 |
| `sequence_04` | 1422 | 1099 | 1071 | 75,32% (`1071/1422`) | 97,45% (`1071/1099`) | 20 | 54 |
| `sequence_05` | 1498 | 1286 | 1261 | 84,18% (`1261/1498`) | 98,06% (`1261/1286`) | 16 | 43 |
| **Gộp (pooled)** | **6816** | **5673** | **5438** | **79,78%** | **95,86%** | **94** | **225** |

*(Cả 5 sequence ở v1 và v2 đều khớp chính xác từng số nguyên `TP`, `n_gt`, `n_pred`, `IDSW`, `Frag` với `student_pack/model_report.json`.)*

## Giao thức đã kiểm

- **Ngưỡng IoU:** `BEV IoU >= 0,3` (bỏ qua `z` và `h`).
- **Cách khớp:** Khớp tham lam (greedy) 1-1 theo từng frame, cặp có IoU BEV cao nhất được nhận trước.
- **Có xét class không:** Không (`class_agnostic: true`). Do không xét class, các lỗi nhầm class hoặc cắt ngắn kích thước vẫn được tính là `TP` nếu `BEV IoU >= 0,3`.
- **Cách gộp sequence:** Cộng tử số và mẫu số của 5 sequence rồi mới chia (`pooled`). So sánh với trung bình cộng đều 5 sequence (`macro-average`): `v1 Recall = 83,34%`, `v2 Recall = 79,69%` (chênh `-3,66 điểm %`); `v1 Precision = 96,52%`, `v2 Precision = 95,51%` — xu hướng không đổi.
- **Kiểm tra độ nhạy ngưỡng IoU và cách đếm IDSW:**

| Phép thử giao thức | v1 Recall | v2 Recall | Chênh Recall (v2−v1) | v1 Prec | v2 Prec | v1 IDSW | v2 IDSW | v1 Frag | v2 Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Mặc định (`IoU >= 0,3`, `consec=False`) | 83,38% (`5683/6816`) | 79,78% (`5438/6816`) | `-3,59 điểm %` | 96,83% | 95,86% | 49 | 94 | 207 | 225 |
| `--iou 0.1` | 83,69% (`5704/6816`) | 80,09% (`5459/6816`) | `-3,59 điểm %` | 97,19% | 96,23% | 51 | 96 | 204 | 222 |
| `--iou 0.5` | 82,13% (`5598/6816`) | 78,62% (`5359/6816`) | `-3,51 điểm %` | 95,38% | 94,47% | 48 | 92 | 221 | 233 |
| `--iou 0.7` | 70,31% (`4792/6816`) | 66,15% (`4509/6816`) | **`-4,15 điểm %`** | 81,65% | 79,48% | 47 | 87 | 345 | 329 |
| `--iou 0.3 --consecutive-idsw` | 83,38% (`5683/6816`) | 79,78% (`5438/6816`) | `-3,59 điểm %` | 96,83% | 95,86% | 27 | 51 | 207 | 225 |

- **Phát hiện quan trọng từ phép thử độ nhạy:**
  1. Ở `--iou 0.3` và `--iou 0.5`, mức suy giảm `v2 − v1` giữ ổn định quanh `-3,5 đến -3,6 điểm %` và IDSW gần như tăng gấp đôi ở mọi ngưỡng.
  2. Khi nâng lên **`--iou 0.7`**, chênh lệch recall nới rộng thành **`-4,15 điểm %`**, riêng **Class 3 (xe buýt/xe lớn)** sụp đổ từ **`80,0% (124/155)` ở v1 xuống `0,0% (0/155)` ở v2** (do v2 cắt ngắn ~39% chiều dài hộp nên IoU chỉ còn ~0,50–0,60, lọt qua ngưỡng dễ `0,3` nhưng rớt hoàn toàn ở `0,7`). Điều này bác bỏ trực tiếp tuyên bố *"v2 ổn định hơn ở xe lớn"* của đội mô hình.
  3. Khi bật **`--consecutive-idsw`** (chỉ đếm đổi ID khi lần khớp trước ở đúng frame liền kề `f-1`), số IDSW giảm gần một nửa ở cả hai bản (`v1: 49 → 27`, `v2: 94 → 51`), nhưng tỷ lệ tăng ở v2 vẫn giữ nguyên (`+88,9%`), chứng tỏ v2 suy giảm cả ở theo dõi liên frame lẫn khả năng nối lại ID sau khi mất dấu/qua khoảng đứt.
