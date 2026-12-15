# Thành viên và phân công · Day 28

- **Tên nhóm:** Nhóm 004
- **Mã nhóm (SEED) dùng cho `evalkit` và `error_triage.html`:** `004`

## Danh sách thành viên & phân công vai trò

| ID nội bộ | Họ và tên | MSSV | GitHub | Vai trò | Dẫn chặng | Phần việc chính |
| :---: | --- | --- | --- | --- | --- | --- |
| `101` | **Nguyễn Văn Bảo** *(Lead)* | `2A202603104` | `@baobao201` | **P3 + P5** · Trưởng sửa nhãn kiêm Điều phối | T1 (0–10′), T5 (90–110′) & cả buổi | Giữ `TEAM.md`, giữ giờ & quy tắc bảo mật (`RULES.md`), quản lý repo/tag (`fixes-d28`, `nop-d28`); dẫn T5 & giữ `ket-qua/fixes.csv` (≤ 30 thao tác có bằng chứng LiDAR); triage 10 episode (`#01–#10`), phản biện chéo 5 episode (`#31–#35`). |
| `102` | **Hồ Trung Kiên** | `2A202603090` | `@TrungKien0905` | **P1** · Trưởng đánh giá | T2–T3 (10–45′) | Chạy `evalkit`, chốt giao thức đo, giữ `ket-qua/metrics_repro.md` (T2) và `ket-qua/slices.md` (T3) đủ tử số/mẫu số; tính **Recall có trọng số theo class** cho T6; triage 10 episode (`#11–#20`), phản biện chéo 5 episode (`#01–#05`). |
| `103` | **Vũ Duy Khanh** | `2A202603142` | `@o0DzeroK0o` | **P2** · Trưởng phân loại | T4 (45–90′) | Xuất/kiểm `ket-qua/sample40.json` (SEED `004`), rà heatmap 5 sequence; điều phối T4, hợp nhất 4 file `triage.json`, xử lý xung đột, giữ `ket-qua/triage.json` (40/40 có mã + số); lọc danh sách `LBL` chuyển sang T5; triage 10 episode (`#21–#30`), phản biện chéo 5 episode (`#11–#15`). |
| `104` | **Nguyễn Tuấn Điệp** | `2A202603057` | `@diepnguyentuan` | **P4** · Trưởng báo cáo | T6 (110–135′) | Soạn khung báo cáo & slide sớm; giữ `report/team/group_report.md`, `ket-qua/decision.md`, `ket-qua/present.pdf` (5 slide, hoặc 6 nếu làm nâng cao); hỗ trợ đối chiếu lát T3; triage 10 episode (`#31–#40`), phản biện chéo 5 episode (`#21–#25`). |

## Bảng định nghĩa vai trò chuẩn (nhóm 4 người)

| Mã | Vai trò | Dẫn chặng | Việc chính |
| --- | --- | --- | --- |
| P1 | Trưởng đánh giá | T2–T3 (10–45′) | Chạy `evalkit`, giữ `ket-qua/metrics_repro.md` và `ket-qua/slices.md`; mọi số đều có tử số và mẫu số |
| P2 | Trưởng phân loại | T4 (45–90′) | Giữ `ket-qua/triage.json` và `ket-qua/sample40.json`; mỗi nguyên nhân gốc có bằng chứng bằng số |
| P3 | Trưởng sửa nhãn | T5 (90–110′) | Giữ `ket-qua/fixes.csv`; mỗi thao tác sửa có bằng chứng LiDAR ghi kèm |
| P4 | Trưởng báo cáo | T6 (110–135′) | Giữ `report/team/group_report.md`, `ket-qua/decision.md`, `ket-qua/present.pdf` |
| P5 | Điều phối *(kiêm bởi P3)* | Cả buổi | Giữ giờ, kiểm mốc nộp và tag (`fixes-d28`, `nop-d28`), giữ quy tắc bảo mật dữ liệu (`RULES.md`) |

> Nhóm 4 người giao **Trưởng sửa nhãn (P3 — Nguyễn Văn Bảo)** kiêm **Điều phối (P5)**. Ở T4, chia 40 episode thành 4 phần bằng nhau (10 episode/người) và phản biện chéo vòng tròn 5 episode/người.

## Kế hoạch phối hợp song song & phụ thuộc theo chặng (180 phút)

| Chặng (Phút) | Công việc làm SONG SONG | Công việc PHỤ THUỘC (phải đợi) | Tệp đầu ra & Người giữ |
| --- | --- | --- | --- |
| **T1** (0–10′) | Cả 4 thành viên cùng clone repo, cài `requirements.txt`, giải nén `student_pack.zip` → `student_pack/`, chạy `python check_setup.py`, mở `error_triage.html` nhập mã `004`. | Bảo chốt `TEAM.md`; Khanh chạy `python -m evalkit --sample 004` để chốt danh sách 40 episode trước khi sang T4. | `TEAM.md` (Bảo), `ket-qua/sample40.json` (Khanh) |
| **T2** (10–30′) | **Kiên (P1):** chạy `evalkit --metrics` v1/v2, thử `--iou`, `--consecutive-idsw`, viết `metrics_repro.md`.<br>**Khanh (P2):** xem bản đồ nhiệt 5 sequence ở Thẻ 2 `error_triage.html`, ghi nhận giả thuyết sơ bộ (PRC/LBL/SNS/MDL).<br>**Điệp (P4):** dựng khung `group_report.md`, `decision.md`, khung 5 slide `present.pdf`.<br>**Bảo (P3+P5):** kiểm tra tiến độ T1, rà quyền đọc của coach trên repo, chuẩn bị bảng chia 40 episode từ `sample40.json`. | Điệp cần số liệu từ `metrics_repro.md` của Kiên (xong phút 30) để điền bảng T2 vào `group_report.md` và Slide 2. | `ket-qua/metrics_repro.md` (Kiên) |
| **T3** (30–45′) | **Kiên (P1):** viết script cắt lát (khoảng cách, class 1–5, `< 8` điểm LiDAR, gần khoảng đứt, vị trí sequence), viết `slices.md`.<br>**Điệp (P4):** đối chiếu số liệu `metrics_repro.md` vừa có, điền trước Slide 1–2, hỗ trợ Kiên kiểm tra mẫu số lát.<br>**Khanh (P2) & Bảo (P3):** có thể bắt đầu xem trước các episode đầu tiên thuộc phần mình trong mẫu 40 (`004`) để tiết kiệm thời gian cho T4. | Toàn nhóm chờ `slices.md` của Kiên (phút 45) để biết lát nào suy giảm mạnh nhất trước khi chốt kết luận T4. | `ket-qua/slices.md` (Kiên) |
| **T4** (45–90′) | **45–70′ (Song song 4 người):**<br>• Bảo (`101`): `#01–#10`<br>• Kiên (`102`): `#11–#20`<br>• Khanh (`103`): `#21–#30`<br>• Điệp (`104`): `#31–#40`<br>**70–80′ (Phản biện chéo song song):**<br>• Kiên kiểm `#01–#05` (Bảo)<br>• Khanh kiểm `#11–#15` (Kiên)<br>• Điệp kiểm `#21–#25` (Khanh)<br>• Bảo kiểm `#31–#35` (Điệp) | **80–90′ (Phụ thuộc):** Cả nhóm xuất file `triage_<id>.json` gửi Khanh.<br>Khanh nhập 4 file vào `error_triage.html`, giải quyết xung đột cùng nhóm, kiểm `40/40` đủ mã + có số, xuất `ket-qua/triage.json` & gửi kênh nội bộ lúc phút 90. | `ket-qua/triage.json`, `ket-qua/sample40.json` (Khanh) |
| **T5** (90–110′) | **Bảo (P3+P5) + Khanh (P2):** lọc các track `LBL` có bằng chứng LiDAR rõ từ `triage.json`, nhập tối đa 30 thao tác vào Thẻ 4 `error_triage.html`, kiểm lỗi thứ tự, xuất `ket-qua/fixes.csv` và ghi căn cứ sửa từng dòng.<br>**Kiên (P1) (song song):** tính **Recall có trọng số theo class** (v1 & v2, tử số/mẫu số có trọng số) + báo IDSW riêng.<br>**Điệp (P4) (song song):** điền xong phần T2, T3, T4 vào `report/team/group_report.md` và Slide 1–4. | **Phút 110 (Mốc cứng #1):** Bảo phụ thuộc danh sách `LBL` từ T4; sau khi xuất `ket-qua/fixes.csv` không lỗi, **Bảo commit + tạo & push tag `fixes-d28`** (chỉ nộp 1 lần). | `ket-qua/fixes.csv` + tag `fixes-d28` (Bảo) |
| **T6** (110–135′) | **110–125′:**<br>• **Điệp (P4):** ghép căn cứ sửa nhãn (từ Bảo) + Recall có trọng số (từ Kiên) vào `group_report.md`, hoàn thiện `ket-qua/decision.md` và xuất `ket-qua/present.pdf`.<br>• **Cả 4 thành viên (song song):** hoàn thiện báo cáo cá nhân `report/team/<MSSV>_<HoTen>.md`.<br>• *(Tùy chọn nâng cao nếu dư giờ):* `ket-qua/cvat_features.md` + `src/tinh-nang/`. | **125–135′ (Mốc cứng #2):** Bảo tổng kiểm `git status --short` & `git diff --cached --name-only` theo `SUBMISSION.md`, commit hồ sơ cuối, **tạo & push tag `nop-d28`** và `git push origin HEAD`. | `report/team/group_report.md`, `ket-qua/decision.md`, `ket-qua/present.pdf` (Điệp); 4 báo cáo cá nhân; tag `nop-d28` (Bảo) |
| **T7** (135–180′) | **135–175′:** Trình bày 6′ bằng `present.pdf` + chất vấn 2′ (phân chia slide trong `guidelines/00_TONG_QUAN_PHAN_CONG.md`).<br>**175–180′ (Song song):** Cả 4 thành viên tự làm Exit ticket (3 câu) và nộp URL repo lên LMS. | Phụ thuộc `present.pdf` đã nộp ở T6. | Exit ticket & Link LMS (cả 4 thành viên) |

## Danh sách báo cáo cá nhân (`report/team/`)

- `report/team/2A202603104_NguyenVanBao.md` — Nguyễn Văn Bảo (`101`, P3 + P5 Lead)
- `report/team/2A202603090_HoTrungKien.md` — Hồ Trung Kiên (`102`, P1)
- `report/team/2A202603142_VuDuyKhanh.md` — Vũ Duy Khanh (`103`, P2)
- `report/team/2A202603057_NguyenTuanDiep.md` — Nguyễn Tuấn Điệp (`104`, P4)

> Hướng dẫn chi tiết từng bước (tên file, tên task, lệnh chạy, thời điểm) cho từng thành viên nằm trong thư mục `guidelines/`.
