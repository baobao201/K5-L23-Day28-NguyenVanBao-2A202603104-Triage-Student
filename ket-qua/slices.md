# Cắt lát — Nhóm 004

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số (`a/b`), dùng cùng tập hộp nhãn cho v1 và v2 (`BEV IoU >= 0,3`, hộp khớp khi `lab_match >= 0`). Mọi lát chính bên dưới đều có mẫu số từ `155` trở lên (không có lát `< 30` mẫu); các lát phụ kiểm chứng từng frame đơn lẻ có mẫu số `< 30` được ghi chú rõ **"ít mẫu"**.

## 1. Bảng cắt lát tổng hợp (v1 vs v2)

| Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Chênh (v2−v1) | Nhận xét |
| --- | --- | ---: | ---: | ---: | --- |
| **Toàn bộ (gộp)** | Mọi hộp nhãn trên 5 sequence | 83,4% (5683/6816) | 79,8% (5438/6816) | `-3,59 điểm %` | Mất 245 TP (`5683 → 5438`) |
| **Khoảng cách 0–10 m** | `hypot(x, y) < 10 m` | 92,3% (492/533) | 91,2% (486/533) | `-1,13 điểm %` | Cao ở cả hai bản; mất ít ở vùng gần |
| **Khoảng cách 10–30 m** | `10 <= hypot(x, y) < 30 m` | 86,9% (2121/2441) | 79,9% (1950/2441) | **`-7,01 điểm %`** | Suy giảm mạnh nhất theo cự ly (`-171 TP`) |
| **Khoảng cách 30–50 m** | `30 <= hypot(x, y) < 50 m` | 83,2% (1985/2386) | 80,4% (1919/2386) | `-2,77 điểm %` | Giảm nhẹ hơn dải 10–30 m |
| **Khoảng cách ≥ 30 m** | `hypot(x, y) >= 30 m` | 79,9% (3070/3842) | 78,1% (3002/3842) | `-1,77 điểm %` | Chênh v1→v2 nhỏ dù mẫu số lớn |
| **Khoảng cách ≥ 50 m** | `hypot(x, y) >= 50 m` | 74,5% (1085/1456) | 74,4% (1083/1456) | `-0,14 điểm %` | Thấp ở cả hai bản (giới hạn tầm xa/cảm biến) |
| **Class 1 (xe con)** | `cls = 1` (trung vị `4,42×1,80×1,55 m`) | 82,8% (3808/4597) | 82,4% (3787/4597) | `-0,46 điểm %` | Gần như đi ngang (`-21 TP`) |
| **Class 2 (xe tải/van vừa)** | `cls = 2` (trung vị `5,99×2,36×2,43 m`) | 91,0% (202/222) | 91,0% (202/222) | `0,00 điểm %` | Không đổi giữa v1 và v2 |
| **Class 3 (xe lớn/buýt)** | `cls = 3` (trung vị `12,00×2,90×3,23 m`) | 80,6% (125/155) | 80,6% (125/155) | `0,00 điểm %` | Tại `IoU≥0,3` không đổi, nhưng ở `IoU≥0,7` tụt `80,0% (124/155) → 0,0% (0/155)` do v2 cắt ngắn chiều dài ~39% |
| **Class 4 (xe 2 bánh)** | `cls = 4` (trung vị `2,30×0,80×1,40 m`) | 83,9% (1107/1320) | 82,8% (1093/1320) | `-1,06 điểm %` | Giảm nhẹ (`-14 TP`) |
| **Class 5 (người đi bộ)** | `cls = 5` (trung vị `0,80×0,80×1,70 m`) | **84,5% (441/522)** | **44,3% (231/522)** | **`-40,23 điểm %`** | **Tâm điểm suy giảm:** mất `210 TP`, chiếm **`85,7%`** tổng 245 TP bị mất của toàn v2 |
| **0 điểm LiDAR** | `n_points = 0` (`src=label`) | 7,1% (46/649) | 6,9% (45/649) | `-0,15 điểm %` | Cực thấp ở cả v1 và v2 (hộp mù/bị che/nhãn ma) |
| **1–7 điểm LiDAR** | `1 <= n_points < 8` (`src=label`) | 11,3% (27/239) | 10,9% (26/239) | `-0,42 điểm %` | Cực thấp ở cả hai bản (thiếu tín hiệu cảm biến) |
| **`< 8` điểm LiDAR (gộp)** | `n_points < 8` (`src=label`) | 8,2% (73/888) | 8,0% (71/888) | `-0,23 điểm %` | Gần như đồng nhất giữa v1 và v2 (không phải lỗi riêng v2) |
| **8–19 điểm LiDAR** | `8 <= n_points < 20` (`src=label`) | 93,8% (1010/1077) | 91,5% (985/1077) | `-2,32 điểm %` | Bắt đầu xuất hiện suy giảm trên v2 |
| **`≥ 8` điểm LiDAR (gộp)** | `n_points >= 8` (`src=label`) | 94,6% (5610/5928) | 90,5% (5367/5928) | **`-4,10 điểm %`** | Toàn bộ 243/245 TP bị mất ở v2 nằm trên các hộp **đủ điểm LiDAR** (`≥ 8` điểm) |
| **`≥ 20` điểm LiDAR** | `n_points >= 20` (`src=label`) | 94,8% (4600/4851) | 90,3% (4382/4851) | **`-4,49 điểm %`** | Mất `218 TP` ngay trên vùng vật thể rất rõ nét |
| **Gần khoảng đứt (`±1` frame)** | Trong vòng `±1` frame quanh `ego=null` | 89,9% (968/1077) | 85,7% (923/1077) | `-4,18 điểm %` | Chịu tác động lớn hơn chút so với vùng xa gap |
| **Gần khoảng đứt (`±2` frame)** | Trong vòng `±2` frame quanh `ego=null` | 89,2% (1333/1495) | 85,2% (1274/1495) | `-3,95 điểm %` | `Recall` tổng vẫn cao hơn vùng ngoài gap do `seq03 f22–24` lệch ở frame `+1..+3` |
| **Ngoài khoảng đứt (`> 2` frame)** | Cách mọi gap `> 2` frame | 81,8% (4350/5321) | 78,3% (4164/5321) | `-3,50 điểm %` | Chiếm 78% tổng số hộp nhãn; xu hướng tụt v2 giữ nguyên |
| **Đầu sequence (frame 0–19)** | `frame < 20` | 88,0% (2427/2758) | 83,8% (2310/2758) | `-4,24 điểm %` | Chênh lệch lớn hơn vì tập trung nhiều Class 5 và mật độ hộp dày |
| **Giữa sequence (frame 20–39)** | `20 <= frame < 40` | 83,2% (1808/2174) | 79,2% (1722/2174) | `-3,96 điểm %` | Bị kéo tụt mạnh bởi sự cố lệch frame sau gap ở `sequence_03` |
| **Cuối sequence (frame 40–59)** | `frame >= 40` | 76,9% (1448/1884) | 74,6% (1406/1884) | `-2,23 điểm %` | Thấp ở cả hai bản do mất điểm LiDAR vùng xa/che khuất ở `seq01, 03, 05` |

## 2. Phân tích theo thời gian và khoảng đứt dữ liệu (`ego.json = null`)

| Sequence | Khoảng đứt (`frame`, `dt`) | Dấu hiệu tập trung lỗi đồng thời trên nhiều track (v2 vs v1) |
| --- | --- | --- |
| `sequence_01` | Không có gap | Không có cụm đứt quãng; nhưng ở `f40–52` có `5–7` hộp nhãn/frame mất trắng điểm LiDAR (`0 pts`) ở cung góc `68°–171°` khiến cả v1 và v2 cùng bỏ sót. |
| `sequence_02` | `f28 (1501 ms)`, `f49 (1500 ms)`, `f52 (1501 ms)` | Quanh các gap nhỏ `1,5 s` chỉ có `1–3` episode/frame; phần lớn suy giảm v2 dồn vào đoạn đầu `f2–13` (`6–13` episode/frame) và `f15–23` do bỏ sót người đi bộ (Class 5) dù có `26–293` điểm LiDAR. |
| `sequence_03` | `f5 (13500 ms)`, `f21 (2000 ms)` | **Hai cụm PRC rõ rệt:** (1) Tại `f5` sau khoảng đứt `13,5 s`, **3 track** đồng loạt đổi ID ở cả v1 và v2 (trong khi `f4, f6` có `0` IDSW). (2) Sau `gap@21`, tại **`f22–26`** bùng phát đồng thời **`67` episode ở `f22`** (`v1=71`), `52` ở `f23` (`v1=53`), `34` ở `f24` (`v1=34`); Recall `f22` chỉ còn `5,7% (2/35)` và `FP=34`. |
| `sequence_04` | `f4 (1499 ms)`, `f7 (2001 ms)` | Không bùng nổ quanh `gap@4,7`, nhưng có cụm mất điểm LiDAR nghiêm trọng kéo dài **`f10–24`** với `8–28` hộp `0 điểm`/frame (góc `11°–113°`), gây đồng loạt `10–28` episode lỗi ở **cả v1 và v2**; ngoài ra có cụm Class 5 bị v2 bỏ sót ở `f21–24`. |
| `sequence_05` | `f3 (2999 ms)`, `f20 (13499 ms)`, `f26 (1499 ms)`, `f29 (1499 ms)`, `f36 (1500 ms)` | Quanh `gap@26` (`f24–27`) có `9–11` episode/frame (gồm cả lỗi đổi ID ở `f27` và cắt kích thước `Class 3`); `f42–47` có cụm `7–19` hộp `0 điểm`/frame ở góc `69°–179°` giống nhau trên cả v1 và v2. |

- **Kiểm chứng định lượng độ lệch frame (`PRC`) tại `sequence_03` (`f22–26`):** Khi đối chiếu `labels[f]` với `preds[f+1]` ở `IoU >= 0,3` trên v2, số hộp khớp tăng vọt từ khớp cùng frame lên khớp lệch `+1` frame:
  - `f22`: cùng frame `2/35 (5,7%)` → lệch `+1` frame `30/35 (85,7%)`
  - `f23` *(ít mẫu)*: cùng frame `1/24 (4,2%)` → lệch `+1` frame `20/24 (83,3%)`
  - `f24` *(ít mẫu)*: cùng frame `1/16 (6,3%)` → lệch `+1` frame `16/16 (100,0%)`
  - `f25` *(ít mẫu)*: cùng frame `1/10 (10,0%)` → lệch `+1` frame `10/10 (100,0%)`
  - `f26` *(ít mẫu)*: cùng frame `1/6 (16,7%)` → lệch `+1` frame `6/6 (100,0%)`
  - Điều này giải thích đồng thời việc Precision của `sequence_03` thấp kỷ lục ở cả hai bản (`86,4%` v1, `85,1%` v2) vì cả dự đoán lẫn nhãn ở đoạn `f22–26` bị lệch pha `1` frame sau khoảng đứt `gap@21`.

## Lát nào suy giảm nhiều nhất từ v1 sang v2?

1. **Lát làm thay đổi hoàn toàn kết luận chung là `Class 5` (người đi bộ):** Recall sụp đổ **`-40,23 điểm %`** từ `84,5% (441/522)` ở v1 xuống `44,3% (231/522)` ở v2. Chỉ riêng lát này chiếm **`210/245 = 85,7%`** tổng lượng TP bị mất của toàn bộ mô hình v2, kéo theo lát **khoảng cách 10–30 m (`-7,01 điểm %`)** và lát **hộp đủ điểm LiDAR `≥ 20 điểm` (`-4,49 điểm %`)** tụt mạnh. Vì tập hộp nhãn giữa v1 và v2 là **hoàn toàn giống nhau** và v1 vẫn đạt `84,5%` trên chính những nhãn Class 5 có ≥ 20 điểm LiDAR, kết luận *"suy giảm recall do lỗi nhãn"* của đội mô hình bị bác bỏ.
2. **Lát lỗi ẩn `Class 3` (xe lớn) khi siết ngưỡng `IoU >= 0,7`:** Dù ở `IoU >= 0,3` cả v1 và v2 cùng đạt `80,6% (125/155)`, tại `IoU >= 0,7` v2 rớt từ **`80,0% (124/155)` xuống `0,0% (0/155)`** (`-80,00 điểm %`) do cắt ngắn chiều dài xe lớn ~39%, bác bỏ tuyên bố *"ổn định hơn ở xe lớn"*.

## Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

1. **Lát `< 8` điểm LiDAR trong hộp nhãn:** Recall chỉ đạt **`8,2% (73/888)` ở v1 và `8,0% (71/888)` ở v2** (riêng `0 điểm` chỉ `7,1% 46/649` vs `6,9% 45/649`). Khoảng `817` hộp `FN` trong lát này lặp lại giống hệt nhau trên cả hai phiên bản và tập trung thành từng mảng mất điểm theo cung góc ở `sequence_01, 03, 04, 05` — bắt nguồn từ giới hạn cảm biến/che khuất (`SNS`) hoặc hộp nhãn còn sót ở vùng không có điểm (`LBL`), không phải thoái lui của v2.
2. **Khoảng xa `≥ 50 m` và cuối sequence (`f40–59`):** Recall thấp đều ở cả v1 và v2 (`74,5% 1085/1456` vs `74,4% 1083/1456` ở `≥ 50 m`, chênh chỉ `-0,14 điểm %`), phản ánh suy giảm mật độ tia LiDAR theo cự ly.
3. **Đoạn `f22–26` sau `gap@21` ở `sequence_03`:** Cả v1 (`f22: 2/35`) và v2 (`f22: 2/35`) cùng sụp recall và tăng vọt FP do lệch pha `+1` frame giữa nhãn và dự đoán (`PRC`).

## 3. Đối chiếu từng cặp hộp `(seq, frame, track)` & IDSW theo class

- **Chuyển trạng thái từng hộp nhãn giữa v1 và v2 (trên toàn bộ `6816` hộp nhãn):**
  - `TP(v1) → TP(v2)`: **`5438`** hộp
  - `TP(v1) → FN(v2)`: **`245`** hộp (`FN→TP = 0`), trong đó **`210/245` (85,7%)** là `Class 5` và **`243/245` (99,2%)** có **`≥ 8` điểm LiDAR**
  - `FN(v1) → FN(v2)`: **`1133`** hộp (lỗi nền ở cả hai bản), trong đó **`815/1133` (71,9%)** có `< 8` điểm LiDAR (`603` hộp `0 điểm`)
- **Lát giao `Class 5` có `≥ 8` điểm LiDAR:** `v1 = 94,5% (433/458)` → `v2 = 49,1% (225/458)` (`-45,41 điểm %`), khẳng định sụp đổ của `Class 5` xảy ra ngay trên vùng có tín hiệu LiDAR đầy đủ.
- **Phân bố IDSW theo class (`v1 → v2`):** `Class 1: 39 → 66`, `Class 2: 8 → 10`, `Class 3: 0 → 0`, `Class 4: 2 → 11`, `Class 5: 0 → 7` (tổng `49 → 94`, `+91,8%`).
