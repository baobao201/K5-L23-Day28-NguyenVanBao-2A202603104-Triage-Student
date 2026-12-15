# Guideline Cá Nhân · Vũ Duy Khanh (ID: 103 · P2)

- **Họ và tên:** Vũ Duy Khanh
- **MSSV:** `2A202603142`
- **GitHub:** `@o0DzeroK0o`
- **ID nội bộ:** `103`
- **Vai trò:** **P2 — Trưởng phân loại**
- **Mã nhóm / SEED:** `004`
- **Chặng dẫn chính:** T4 (45–90′) — Giữ `ket-qua/sample40.json` và `ket-qua/triage.json` (30 điểm Rubric!)

---

## 1. Danh sách tệp bạn trực tiếp tạo / giữ

| Tệp | Mục đích | Mốc xong |
| --- | --- | --- |
| `ket-qua/sample40.json` | Danh sách cố định 40 episode theo SEED `004` | Phút 10–15 |
| `ket-qua/triage.json` | Bản hợp nhất cuối 40/40 episode đủ mã + bằng chứng có số | Phút 90 *(MỐC NỘP T4)* |
| Danh sách ứng viên `LBL` | Lọc từ `triage.json` kèm số liệu LiDAR gửi Bảo (`101`) | Phút 90 |
| `report/team/2A202603142_VuDuyKhanh.md` | Báo cáo cá nhân của bạn *(đã tạo sẵn khung)* | Phút 125 |

---

## 2. Chuẩn bị môi trường & Xuất `sample40.json` (Chặng T1 · Phút 0–10 · `[SONG SONG]`)

Chạy trong PowerShell tại thư mục gốc repo:

```powershell
# 1. Cài phụ thuộc Python (>= 3.10)
python -m pip install -r requirements.txt

# 2. Giải nén student_pack.zip ngay tại thư mục gốc repo
Expand-Archive -Path ".\student_pack.zip" -DestinationPath "." -Force

# 3. Kiểm tra môi trường (phải in ra: "Sẵn sàng.")
python check_setup.py

# 4. Sinh tệp mẫu 40 episode cố định với mã nhóm (SEED) = 004
python -m evalkit --sample 004
```

**Xác minh ngay sau bước 4 (`[BÀN GIAO → Toàn nhóm]`):**
1. Lệnh `python -m evalkit --sample 004` sẽ tạo ra tệp **`ket-qua/sample40.json`** và in số lượng từng loại episode (`miss`, `fp`, `id`, `cls`, `yaw`, `size`).
2. Mở `error_triage.html` bằng trình duyệt → nhập Mã nhóm **`004`** → bấm **Lấy mẫu 40 episode**.
3. Đối chiếu vài mã episode đầu & cuối giữa `error_triage.html` và `ket-qua/sample40.json` đảm bảo **trùng khớp 100%**.
4. Báo cho cả nhóm biết danh sách 40 episode đã chốt để mọi người bám đúng phân đoạn:
   - Bảo (`101`): `#01` – `#10`
   - Kiên (`102`): `#11` – `#20`
   - Khanh (`103` — bạn): `#21` – `#30`
   - Điệp (`104`): `#31` – `#40`

---

## 3. Chặng T2–T3 · Rà bản đồ nhiệt & Chuẩn bị T4 (Phút 10–45 · `[SONG SONG]` với Kiên P1)

Trong lúc Kiên (`102`) chạy `metrics_repro.md` và `slices.md`, bạn làm song song các việc sau để nhóm bước vào T4 thật nhanh:
1. **Task:** `T2T3-HeatmapScan-103`
2. Mở `error_triage.html` → Thẻ **2 · Bản đồ nhiệt** → duyệt lần lượt `sequence_01` đến `sequence_05`.
3. Ghi chú nhanh các **hình dạng nghi ngờ** theo từng sequence:
   - **Nghi `PRC`:** Nhiều track cùng báo lỗi đồng loạt quanh vạch đỏ (khoảng đứt `ego.json = null`). Kiểm tra đối chiếu với v1:
     ```powershell
     python -m evalkit --episodes sequence_02 --v1
     ```
   - **Nghi `LBL`:** Một track bị `fp`, `size`, `cls` hoặc `yaw` kéo dài suốt track.
   - **Nghi `SNS`:** `miss` thành đoạn dài khi vật ở xa / ít điểm LiDAR.
   - **Nghi `MDL`:** `miss` bật/tắt trên vật gần có nhiều điểm LiDAR, hoặc đổi ID (`id`) trên vật rõ.
4. **Từ phút 30–45:** Bạn có thể bắt đầu phân loại trước vài episode đầu trong phần `#21–#30` của mình.

---

## 4. Chặng T4 · Dẫn phân loại & Hợp nhất `triage.json` (Phút 45–90 · `[DẪN CHẶNG]`)

> **Lưu ý đầu chặng:** Nghe nhanh 1 phút kết quả `slices.md` của Kiên (`102`) lúc phút 45 để biết lát nào suy giảm mạnh nhất.

### Bước 4.1 — Phân loại phần của bạn (Phút 45–70 · `[SONG SONG]`)
- **Task:** `T4-Triage-103`
- Trong `error_triage.html` (mã nhóm `004`, Thẻ 3), phân loại **10 episode: `#21` đến `#30`**.
- **Nguyên tắc chấm 30 điểm (Rubric):**
  - Không bao giờ gán hàng loạt theo loại lỗi (`id` ≠ luôn là `MDL`; `miss` ≠ luôn là `SNS`).
  - Mọi `evidence` **BẮT BUỘC** có ít nhất 1 con số (dùng nút **"Chèn số liệu"** rồi viết lại thành câu lập luận rõ ràng).
  - Nếu có 2 giả thuyết cùng khớp, chọn mã tạm và ghi rõ cả 2 giả thuyết + con số đã đo + phép đo phân biệt.

### Bước 4.2 — Phản biện chéo (Phút 70–80 · `[PHỤ THUỘC Kiên xong #11–#15]`)
- **Task:** `T4-CrossReview-103`
- Kiểm tra chéo **5 episode `#11–#15`** của Kiên (`102`).
- Đồng thời trao đổi nhanh với Điệp (`104`) về 5 episode `#21–#25` của bạn mà Điệp phản biện.

### Bước 4.3 — Hợp nhất 4 file & Xuất bản cuối (Phút 80–90 · `[PHỤ THUỘC Bảo, Kiên, Điệp]`)
- **Task:** `T4-MergeTriage-103`
- Thu 3 file tạm từ các bạn: `triage_101.json` (Bảo), `triage_102.json` (Kiên), `triage_104.json` (Điệp).
- Trong `error_triage.html` (mã `004`, Thẻ 3), dùng nút **Nhập (Import)** để nạp lần lượt từng file vào bản của bạn.
- **Xử lý xung đột:** Nếu công cụ báo trùng/xung đột mục nào, họp nhanh 2 phút với người làm mục đó để chốt mã và câu bằng chứng tốt nhất.
- **Kiểm tra 3 tiêu chí bắt buộc trước khi xuất:**
  1. Hiển thị đúng **"Đã gán 40/40"**.
  2. Hiển thị đúng **"có số 40/40"** (không còn bất kỳ `evidence` nào thiếu số).
  3. Không còn cảnh báo xung đột.
- Bấm **Xuất `triage.json`**, lưu đúng đường dẫn **`ket-qua/triage.json`**.
- Kiểm tra nhanh tệp JSON bằng PowerShell:

```powershell
python -c "
import json, re
s40 = json.loads(open('ket-qua/sample40.json', encoding='utf-8').read())['sample']
tr = json.loads(open('ket-qua/triage.json', encoding='utf-8').read())
eps = [x['ep'] for x in tr]
missing = set(s40) - set(eps)
no_num = [x['ep'] for x in tr if not re.search(r'\d', x.get('evidence', ''))]
bad_rc = [x['ep'] for x in tr if x.get('root_cause') not in ('LBL','MDL','SNS','PRC')]
from collections import Counter
print('Tong:', len(tr), '| Thieu:', len(missing), '| Thieu so:', no_num, '| Sai ma:', bad_rc)
print('Phan bo:', dict(Counter(x['root_cause'] for x in tr)))
"
```

- **Bàn giao đúng phút 90 (`[BÀN GIAO → Coach, Bảo 101, Điệp 104]`):**
  1. Gửi `ket-qua/triage.json` và `ket-qua/sample40.json` qua kênh nội bộ Coach thông báo.
  2. Gửi bảng phân bố số lượng (`MDL`, `LBL`, `SNS`, `PRC`) cho Điệp (`104`) đưa vào `group_report.md` và Slide 4.
  3. Gửi danh sách tất cả các episode mang mã **`LBL`** cho Bảo (`101`) để bắt đầu ngay T5!

---

## 5. Chặng T5 · Hỗ trợ lọc ứng viên sửa nhãn (Phút 90–110 · `[PHỐI HỢP Bảo P3]`)

- **Task:** `T5-SupportFixes-103`
- Chạy nhanh lệnh lọc các episode `LBL` từ `ket-qua/triage.json` để cùng Bảo (`101`) chọn 30 thao tác có bằng chứng LiDAR chắc chắn nhất:

```powershell
python -c "
import json
tr = json.loads(open('ket-qua/triage.json', encoding='utf-8').read())
lbls = [x for x in tr if x.get('root_cause') == 'LBL']
print(f'Co {len(lbls)} episode LBL:')
for i, x in enumerate(lbls, 1):
    print(f'{i:2d}. {x[\"ep\"]} -> {x[\"evidence\"]}')
"
```

- Cùng Bảo kiểm tra BEV/LiDAR của các track `LBL` trong Thẻ 4 `error_triage.html` để đảm bảo không sửa nhãn theo dự đoán v2.

---

## 6. Chặng T6–T7 · Báo cáo cá nhân, Trình bày & Exit Ticket (Phút 110–180)

1. **Phút 110–125 (`[SONG SONG]`):** Hoàn thiện tệp **`report/team/2A202603142_VuDuyKhanh.md`** rồi báo Bảo (`101`) trước phút 125 để kịp tag `nop-d28`.
   - *(Tùy chọn nâng cao nếu dư giờ)*: tổng hợp `ket-qua/cvat_features.md` (≥ 5 tính năng từ vấn đề thực tế gặp ở T4).
2. **Phút 135–175:** Trình bày **Slide 4** (Kết quả phân loại 40 episode & bằng chứng tiêu biểu cho từng nguyên nhân gốc, ~1.5 phút) và trả lời chất vấn về `triage.json`.
3. **Phút 175–180:** Tự hoàn thành Exit ticket (3 câu) và nộp URL repo nhóm lên LMS.
