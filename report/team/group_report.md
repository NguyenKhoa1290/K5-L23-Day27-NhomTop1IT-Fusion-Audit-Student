# Kiểm định Camera–LiDAR · Nhóm 168

**Day 27 · L2 · Nhánh A · 14/12/2026**

**Bản làm việc theo hồ sơ [d67f9f8](https://github.com/NguyenKhoa1290/K5-L23-Day27-NhomTop1IT-Fusion-Audit-Student/tree/d67f9f8fd68227ffbbadd2baefc7ff539686c3cc/ket-qua).** Sáu luật phát hiện **8 cờ trên 41 track** của bốn sequence thực hành. Hai dấu hiệu cần ưu tiên kiểm tra là bước nhảy trên cam03 của sequence 01 từ frame 8 và độ lệch riêng ở xe chạy trên cam05 của sequence 03.

P3 đã ghi **4/30 lượt** kiểm mẫu, đều thuộc sequence 02. Sequence này không có cờ. Cả 8 cờ ở các sequence còn lại đều trống `checked` và `correct`. Chưa thể tính precision. Phiếu QC của P4 vẫn là bản đề xuất.

## 1. Thông tin nhóm

| Hạng mục | Thông tin |
| --- | --- |
| Nhóm / lớp / nhánh / ngày | 168 / L2 / A / 14/12/2026 theo [TEAM.md](../../TEAM.md) |
| Nhóm trưởng / phụ trách tổng hợp | Nguyễn Đăng Khoa (P2) / Bùi Văn Thắng (P5) |
| Coach | ... |
| Kho hiện tại | [Fork nhóm](https://github.com/NguyenKhoa1290/K5-L23-Day27-NhomTop1IT-Fusion-Audit-Student) |
| Tên theo mẫu nộp | `K5-L2-DAY27-168-FusionAudit` nếu 168 là tên nộp. P2 cần xác nhận tên và quyền truy cập công khai. |
| Commit tại `lock-d27` / commit nộp cuối | Chờ P2 cung cấp sau từng mốc. |

## 2. Thành viên và kết quả phân công

| Thành viên | MSSV | Phụ trách | Bằng chứng đã có và phần còn chờ |
| --- | --- | --- | --- |
| P1 · Phạm Văn Hùng | 2A202603161 | Ngưỡng và phân bố | Quan sát T1 tại `ecd61aa`, phân tích 41 track và đề xuất 6 ngưỡng tại `f1457aa`. |
| P2 · Nguyễn Đăng Khoa | 2A202603168 | Kỹ thuật, Git, checkpoint | [Biên bản nhập và kiểm calibration](../../ket-qua/cvat_setup.md), `37cfc3e`, `5f556a2`, `10e7daa`. Đã xuất 4 bảng sức khỏe và 4 bảng cờ tại `50c2e77`, `342104c`. |
| P3 · Lê Đức Lượng | 2A202603137 | Nhật ký và precision | Đã ghi 4 lượt kiểm mẫu của P2 và phân công duyệt 8 cờ tại `7d81b2e`. Chờ kết quả duyệt để điền bảng đúng/sai. |
| P4 · Trịnh Xuân Toàn | 2A202603121 | Nguyên nhân và quyết định | Đã lập bản QC 15 dòng, đối chiếu 8 cờ với số đo và chuẩn bị căn cứ trang 3, 5 tại `7052dc0`. Chờ duyệt ảnh và kết quả 05. |
| P5 · Bùi Văn Thắng | 2A202603150 | Tiến độ, báo cáo và trình bày | Đã bổ sung email tại `7df1a3f`. Bản thảo tổng hợp các ngưỡng, cờ, số đo và quyết định sơ bộ ở mục 5–9. |

Các thành viên cần xác nhận đóng góp thực tế khi bàn giao báo cáo cá nhân. Chưa có tỷ lệ đóng góp được nhóm thống nhất.

## 3. Mục tiêu, phạm vi và tiến độ

Nhóm đối chiếu điểm LiDAR, cuboid 3D và ảnh để xác định nguyên nhân, camera hoặc track liên quan và khoảng frame chịu ảnh hưởng. Vì không có nhãn chuẩn, nhóm dùng xác nhận trực tiếp trên CVAT để đánh giá các cờ trong mẫu đã xem.

Nhánh A dùng sáu luật có sẵn. Nhóm chọn ngưỡng trên sequence 01–04 và dành riêng sequence 05 để đánh giá sau khóa. Cả ba camera `cam01`, `cam03`, `cam05` đều thuộc phạm vi kiểm.

### Dữ liệu thực hành đã nhập

Theo [biên bản của P2, mục 1–3](../../ket-qua/cvat_setup.md), mỗi job chứa 20 frame nguồn, đánh số 0–19.

| Sequence | Job | Frame task 66 | Quy đổi về frame nguồn | Track | Cuboid theo frame |
| --- | ---: | --- | --- | ---: | ---: |
| 01 | 85 | 0–19 | Giữ nguyên | 10 | 200 |
| 02 | 86 | 20–39 | Trừ 20 | 10 | 200 |
| 03 | 87 | 40–59 | Trừ 40 | 10 | 200 |
| 04 | 88 | 60–79 | Trừ 60 | 11 | 208 |
| **Tổng** | **4 job** | **80 frame** | **3 ảnh/frame** | **41** | **808** |

Khi ghép cờ với nhật ký, nhóm dùng số frame nguồn tính từ 0. Cần đối chiếu metadata nếu giao diện hiển thị thứ tự từ 1. Tổng 808 là số cuboid cộng dồn qua các frame, một track có thể xuất hiện nhiều lần.

### Các mốc bàn giao

| Mốc | Hồ sơ cần đối chiếu | Tình trạng theo hồ sơ |
| --- | --- | --- |
| T1 · 15 phút | `TEAM.md` và task 66 | P1 đã quan sát frame 0. Hồ sơ có đủ email và qua kiểm tra cấu trúc. |
| T2 · 40 phút | `track_health_01.csv` đến `track_health_04.csv`, `thresholds.yaml` | P1 đã bàn giao ngưỡng. P2 kiểm tra cấu trúc đạt lúc 11:14:55 GMT+7. |
| T3 · 80 phút | Cờ 01–04, nhật ký, báo cáo xác nhận, tag | Checkpoint cấu trúc đạt. Chờ P1, P3 và P4 duyệt 8 cờ, P3 điền bảng đúng/sai và P2 cập nhật CSV trước khi khóa. |
| T4 · 95 phút | `flags_holdout.csv` và checkpoint | Chờ tag đã push và gói kiểm tra từ coach. |
| T5 · 135 phút | QC, quyết định, báo cáo, PDF và checkpoint cuối | P4 đã lập bản QC đầu tiên. Chờ duyệt cờ, kết quả 05 và xác nhận của từng người. |
| T6 · 180 phút | Trình bày 6 phút, chất vấn 3 phút, nộp LMS | Chờ phân công trình bày và từng thành viên xác nhận nộp. |

## 4. Kết quả T1 — Ba nhân chứng

**Môi trường P2.** [Báo cáo P2](2A202603168_NguyenDangKhoa.md) ghi Windows, Python 3.11.9 và CVAT 2.74.1. Kiểm tra script và dữ liệu đạt trên máy P2. Bộ kiểm CVAT gốc yêu cầu phiên bản từ 2.84 nên bước kiểm phiên bản chưa đạt.

**Kiểm tra phép chiếu theo frame.** Theo [biên bản P2](../../ket-qua/cvat_setup.md) tại `10e7daa`, mục 6 (CALIB-02), công cụ chiếu trên task 66 đã dùng đúng bộ tham số nguồn cho từng frame từ 10:48:07 GMT+7. Có 80 bộ theo frame × 3 camera, tổng cộng 240 cấu hình. Việc tích hợp giữ nguyên tham số được giao, kể cả sai lệch có thể có trong dữ liệu.

Trong 19.392 điểm góc dùng để đối chiếu với mã hình học của đề, 18.920 điểm được chiếu và 472 điểm bị loại ở mặt phẳng gần. Chênh lệch lớn nhất giữa hai cách tính là khoảng **1,82 × 10⁻¹² px**. Số này đo mức nhất quán của hai phép tính. Để đánh giá độ khớp của cuboid với vật thể trên ảnh, nhóm vẫn cần quan sát T1 và số đo ở mục 7.

**Điều kiện truy cập.** Biên bản ghi nhận bốn job gán cho một tài khoản dùng chung. [RULES.md](../../RULES.md) yêu cầu CVAT local và tài khoản riêng. P2 cần thống nhất cách truy cập phù hợp với coach trước khi cả nhóm duyệt ảnh.

**Quan sát tại frame 0.** Theo [ghi nhận T1 của P1](../../TEAM.md) trên job 85, sequence 01, điểm LiDAR nằm trong cuboid của các track 1, 2, 7 và 9. Hình chiếu khớp với phần xe nhìn thấy trên ba camera. Đây là lượt làm quen ngoài quỹ xác nhận.

| Đối tượng | Track | Quan sát và giới hạn |
| --- | --- | --- |
| Xe đỗ | 2, kiểm thêm 1 | Track 2 chỉ lộ một mép ở rìa trái cam05, mép hộp trùng mép xe. Track 1 khớp ở cam01 và cam05, ngoài khung cam03. |
| Xe chạy | 9 | P1 dùng track 9 làm mốc vì xe này che khuất track 7 trên cam01. |

Kết quả khớp tại frame 0 phù hợp với cờ calibration chỉ bắt đầu ở frame 8. Cần kiểm thêm các frame sau bước nhảy.

## 5. Ngưỡng kiểm tra và lý do lựa chọn

P2 xuất 10, 10, 10 và 11 track trên bốn sequence. Trong 41 track, 40 track có đủ 20 frame. Track 90 của sequence 04 có 8 frame. Tổng số lần xuất hiện là **40 × 20 + 8 = 808**, khớp biên bản nhập CVAT.

Bảng sau ghi giá trị dùng để sinh cờ tại `342104c`. Nhóm chưa khóa ngưỡng bằng tag. Tiêu chí cố định `calib_deg = 0.5°` tương ứng khoảng **8,73 px** ở tâm ảnh với tiêu cự 1.000 px.

| Tham số | Giá trị đang dùng | Căn cứ từ bốn bảng sức khỏe và cách áp dụng |
| --- | ---: | --- |
| `calib_min_frames` | 3 frame | Cần vượt ngưỡng liên tiếp trong 15% chiều dài sequence để bỏ qua các đợt chỉ kéo dài 1–2 frame. |
| `moving_px` | 3,0 px | Chênh trung vị residual theo track giữa nhóm chạy và đỗ lần lượt là 0,10 / 0,50 / 0,85 / 0,50 px. Luật thực tế so sánh hai nhóm trên cùng camera và frame. |
| `size_cv` | 0,05 | 38/41 track có CV bằng 0. Hai track có CV xấp xỉ 0,021. Track 3 của sequence 01 đạt 0,1111. Luật kiểm thay đổi kích thước trên 10% so với trung vị ba frame đầu. |
| `yaw_jump_deg` | 90° | 40/41 track có bước nhảy lớn nhất 0°. Riêng track 2 của sequence 03 nhảy 180°. |
| `v_max_car_ms` | 30 m/s | Tốc độ trung vị cao nhất theo track là 13,36 m/s. Luật kiểm tốc độ giữa các lần ghi nhận liên tiếp để phát hiện bước nhảy vị trí. |
| `no_support_frames` | 3 frame | Cần dưới 10 điểm hỗ trợ liên tục trong 3 frame. P4 ghi nhận track 90 của sequence 04 có 0 điểm sau khi loại mặt đường trong cả 8 frame. |

Ngưỡng phân nhóm xe là 1,0 m/s. Có 25 track từ 0 đến 0,75 m/s và 16 track từ 6,77 đến 13,36 m/s. Giới hạn ghép detection là 120 px. Khoảng chiều dài, rộng và cao của xe con lần lượt là 3,0–6,0 m, 1,4–2,3 m và 1,2–2,2 m.

**Nguồn đối chiếu.** `track_health_01.csv` đến `track_health_04.csv`, `thresholds.yaml`, `p2_flags_handoff.md` và [mã kiểm định](../../scripts/fusion_checks_l2.py). SHA-256 của YAML khi dùng xuống dòng CRLF khớp giá trị P2 ghi cho bốn lần xuất cờ.

## 6. Xác nhận cờ và quản lý lượt mở ảnh

| Luật đăng ký | Cờ | Sequence, đối tượng và frame nguồn | Số đo | Dòng CSV |
| --- | ---: | --- | --- | --- |
| `calib_step` | 1 | 01 · cam03 · 8–19 | 1,10° so với 0,50° | `flags_01.csv` dòng 2 |
| `moving_only` | 1 | 03 · cam05 · 0–11 | Chênh 8,0 px so với 3,0 px | `flags_03.csv` dòng 2 |
| `size_plausible` | 1 | 04 · track 5 · 0–19 | Dài 9,50 m, vượt cận trên 3,50 m | `flags_04.csv` dòng 2 |
| `size_drift` | 2 | 01 · track 3 · 10–19 và 03 · track 2 · 6–9 | Dài tăng 25% và cờ con `yaw_flip` với bước nhảy 180° | `flags_01.csv` dòng 3 và `flags_03.csv` dòng 3 |
| `implied_speed` | 2 | 03 · track 4 và 6 · 11–12 | Cả hai cờ báo 84 m/s, ngưỡng 30 m/s | `flags_03.csv` dòng 4–5 |
| `no_support` | 1 | 04 · track 90 · 4–11 | Dưới 10 điểm trong 8 frame | `flags_04.csv` dòng 3 |

Các sequence 01–04 có **2 / 0 / 4 / 2 cờ**. Mỗi luật sinh dưới ba cờ nên cần duyệt cả 8. Với cả sáu luật, số cờ có `checked=yes` hiện bằng 0. **Chưa đánh giá được số đúng, số sai hoặc precision.** Khi nhận kết quả, ghi đúng/đã xem theo từng luật, kèm dòng nhật ký cho từng ví dụ đúng và sai nếu có.

**Sequence 02.** Tệp `flags_02.csv` chỉ có tiêu đề. Theo P4, cam03 có chênh lệch 4,48 và 3,66 px tại frame 1–2. Cả hai vượt ngưỡng 3 px nhưng chuỗi chỉ dài hai frame, ngắn hơn yêu cầu ba frame. Trường hợp sát ngưỡng này chưa sinh cờ. P4 đề xuất thử 4,5–5,0 px. Chưa có bằng chứng P1/P2 thay đổi ngưỡng.

### Đối chiếu nhật ký và quỹ ảnh

Bốn dòng trong [nhật ký P3](https://github.com/NguyenKhoa1290/K5-L23-Day27-NhomTop1IT-Fusion-Audit-Student/blob/d67f9f8fd68227ffbbadd2baefc7ff539686c3cc/ket-qua/audit_log.csv#L2-L5) khớp với các mã P2-AI-01 đến P2-AI-04 trong `p2_seq02_review.md`. Cả bốn lượt đều thuộc job 86. Hai lượt đầu cùng frame nhưng khác camera nên tính riêng.

| Dòng nhật ký | Frame nguồn / task | Camera | Track | Độ lệch (px) | Giới hạn khi diễn giải |
| --- | --- | --- | ---: | ---: | --- |
| 2 | 1 / 21 | cam05 | 7 | 6,001 | Track 9 che một phần |
| 3 | 1 / 21 | cam03 | 7 | 8,097 | Hai xe chồng hình gần mép ảnh |
| 4 | 9 / 29 | cam03 | 8 | 9,084 | Phần dưới hộp nằm ngoài ảnh |
| 5 | 19 / 39 | cam03 | 10 | 7,820 | Trung vị xe đỗ và chạy lần lượt là 3,420 và 3,286 px |

**Thực tế theo nhật ký.** Có 4 tổ hợp sequence, frame và camera riêng biệt. Nhóm còn 26/30 lượt. Sequence 02 đã dùng 4/10 lượt, track 7 dùng 2/3, track 8 và 10 mỗi track dùng 1/3. Không có lượt nào trong bốn dòng này dùng để xác nhận cờ của sequence 01, 03 hoặc 04.

**Kế hoạch duyệt theo P3-03.** P1 nhận 2 cờ của sequence 01, P3 nhận 4 cờ của sequence 03 và P4 nhận 2 cờ của sequence 04. P3 dự trù thêm lần lượt 4, 5 và 2 lượt. Nếu dùng đủ 11 lượt này, quỹ chung còn 15 lượt. Riêng sequence 05 vẫn giới hạn **10 lượt** và mỗi track tối đa 3 lượt. Hai cờ của sequence 04 có thể cùng kiểm ở cam01, frame nguồn 4 (task 64). Nếu người duyệt dùng cùng một ảnh, P3 chỉ tính một lượt và ghi nhận cả hai phát hiện.

## 7. Phân biệt calibration và đồng bộ thời gian

P4 tính trung vị trên các quan sát ghép được, tách xe đỗ và xe chạy theo tốc độ. Bảng chọn các khoảng cần phân biệt, với số mẫu trong ngoặc. Nguồn là `p4_seq04_review.md`, mục 3 và 5, commit `7052dc0`.

| Sequence / camera | Frame | Xe đỗ, px (n) | Xe chạy, px (n) | Chạy trừ đỗ | Nhận định |
| --- | --- | ---: | ---: | ---: | --- |
| 01 / cam03 | 0–7 | 1,37 (32) | 2,89 (32) | 1,52 px | Trước bước nhảy |
| 01 / cam03 | 8–19 | 18,71 (48) | 20,53 (37) | 1,82 px | Cả hai nhóm cùng lệch, nghi calibration |
| 03 / cam05 | 0–9 | 1,93 (50) | 12,48 (35) | 10,55 px | Xe chạy lệch nhiều hơn, nghi đồng bộ |
| 03 / cam05 | 10–19 | 2,13 (50) | 4,98 (26) | 2,85 px | Chênh lệch giảm ở nửa sau |

Tại 01/cam03, P4 đối chiếu xe đỗ 2, 5 và xe chạy 7, 9. Tại 03/cam05, xe đỗ 3, 5 đều lệch khoảng 1,6 px, còn xe chạy 8, 10 có độ lệch lớn hơn. Cần xác nhận bằng mắt vì bộ kiểm ghép tâm hình chiếu với detection 2D mô phỏng gần nhất, có thể ghép nhầm khi xe che nhau.

**Vì sao có hai số cho cam05?** Chênh 10,55 px là hiệu hai trung vị gộp của frame 0–9. Cờ 8,0 px là trung vị của các chênh lệch tính riêng từng frame trên đoạn 0–11. Hai phép tính dùng khoảng thời gian và cách gộp khác nhau.

## 8. Kết quả sequence 05 (hold-out)

Chưa thấy tag `lock-d27` hoặc `flags_holdout.csv` tại thời điểm rà hồ sơ. P2 phụ trách duy nhất lần chạy sau khi khóa. Trước khi chạy cần kiểm nhật ký thực hiện, xác nhận tag đã push và coach đã phát dữ liệu. Không dùng kết quả 05 để chỉnh lại ngưỡng.

| Bằng chứng từ P2 | Giá trị |
| --- | --- |
| Commit tại tag và thời điểm push (GMT+7) | ... |
| Thời điểm nhận gói, lệnh thực tế, thời điểm chạy và bản ghi số lần chạy | ... |
| Tệp kết quả và checkpoint | Chờ `ket-qua/flags_holdout.csv` và kết quả `holdout`. |
| So sánh với 01–04, quỹ ảnh và phạm vi chưa xác nhận | ... |

| Luật | Camera / track | Khoảng frame | Giá trị đo | Đã xác nhận / chưa kiểm | Dòng CSV / bằng chứng |
| --- | --- | --- | --- | --- | --- |
| ... | ... | ... | ... | ... | ... |

## 9. QC 6, nguyên nhân và quyết định bàn giao

Theo bản đầu của P4 tại `ee866dc`, `qc6.csv` có **8 Rework, 4 Release và 3 Hold** trên 15 cặp camera × sequence. `decision.md` khoanh phạm vi cần sửa theo camera, track và frame. Đây là đề xuất dựa trên số đo, chờ P2/P3 đối chiếu cờ và P4 chốt lại.

| Seq | Camera | Phạm vi và căn cứ chính | Mã dự kiến | Đề xuất | Điều kiện kiểm lại |
| --- | --- | --- | --- | --- | --- |
| 01 | cam01 | Track 3, frame 10–19, dài 4,35 → 5,44 m | LBL | Rework | Khớp lại chiều dài, CV ≤ 0,05 |
| 01 | cam03 | Frame 8–19, cờ 1,10° | SNS | Rework | Kiểm ngoại tham số, trung vị ≤ 0,5° |
| 01 | cam05 | Track 3, frame 10–19, tăng 25% | LBL | Rework | Sửa nhãn chung, hết cờ trôi kích thước |
| 02 | cam01 | Frame 0–19, đỗ/chạy 1,70/2,31 px | — | Release | Giới hạn ở nhãn nguồn |
| 02 | cam03 | Frame 0–19, đỗ/chạy 1,60/3,06 px | — | Release | Rà khác biệt trước khi xuất nhãn CVAT |
| 02 | cam05 | Frame 0–19, đỗ/chạy 2,07/2,50 px | — | Release | Rà khác biệt trước khi xuất nhãn CVAT |
| 03 | cam01 | Track 2 lật 180° và track 4/6 nghi đổi ID | LBL | Rework | Sửa yaw 6–9 và ID từ frame 12, kiểm hết cờ |
| 03 | cam03 | Cùng ba track 2, 4 và 6 | LBL | Rework | Kiểm lại bước 11–12 dưới 2 m/s và yaw ổn định |
| 03 | cam05 | Frame 0–11, cờ chênh 8,0 px | SNS hoặc PRC | Rework | Đồng bộ timestamp, kiểm chênh ≤ 3 px và ID 4/6 |
| 04 | cam01 | Track 5 dài 9,50 m, track 90 thiếu điểm | LBL | Rework | Khớp lại hộp 5, kiểm hộp 90, hết hai cờ |
| 04 | cam03 | Frame 0–19, đỗ/chạy 1,79/2,92 px | — | Release | Giới hạn ở vùng quan sát cam03 |
| 04 | cam05 | Track 90 có 0 điểm trên mặt đường ở frame 4–11 | MDL hoặc LBL | Rework | Xác minh box ma và sửa track 5, kiểm hết cờ |
| 05 | cam01 | Chưa kiểm | chua_kiem | Hold | Sau khóa, kiểm cờ và phạm vi cam01 |
| 05 | cam03 | Chưa kiểm | chua_kiem | Hold | Sau khóa, kiểm cờ và phạm vi cam03 |
| 05 | cam05 | Chưa kiểm | chua_kiem | Hold | Sau khóa, kiểm cờ và phạm vi cam05 |

**Hai điểm cần đối chiếu trước khi chốt.** Cộng cột `flags_confirmed` theo camera cho ra 16, vì một lỗi nhãn có thể ảnh hưởng nhiều camera. Không dùng tổng này để tính precision của 8 cờ. P4 cần đối chiếu các giá trị xác nhận với nhật ký của P3 và hai cột duyệt của P2.

Đề xuất Release sequence 02 áp dụng cho `labels.json` gốc. P2 ghi nhận 5 cuboid trên CVAT khác nhãn nguồn tại frame 1 (task 21), thuộc track 1, 2, 6, 8 và 10. Trước khi xuất nhãn từ job 86, cần rà các thay đổi này và phạm vi bốn lượt kiểm mẫu. Chưa có xác nhận bàn giao cả job.

## 10. Trình bày, khó khăn và phần nâng cao

Bài trình bày có 6 phút và 3 phút chất vấn. Dự kiến xuất 5 trang tại `ket-qua/present.pdf` trước phút 135. Mỗi kết luận cần có số liệu và vị trí đối chiếu. Chỉ dùng bảng, biểu đồ hoặc sơ đồ.

| Trang | Câu hỏi cần trả lời | Bằng chứng | Đầu mối |
| --- | --- | --- | --- |
| 1 | Vì sao chọn các ngưỡng này? | Phân bố trên 4 sequence và YAML tại tag | P1 |
| 2 | Khi nào cờ đúng, khi nào cờ sai? | Hai trường hợp đã duyệt, giá trị đo và dòng nhật ký | P2, P3 |
| 3 | Sai lệch đến từ camera hay thời gian? | Trung vị px xe đỗ và xe chạy, camera, track và khoảng frame | P1, P4 |
| 4 | Ngưỡng đã khóa cho kết quả gì trên 05? | Số cờ theo luật, phạm vi đã kiểm và dòng CSV | P2, P3 |
| 5 | Bàn giao được phần nào? | Tổng hợp 15 tổ hợp QC, phạm vi giữ lại, điều kiện kiểm lại | P4 |

Bản PDF nháp đã có 5 trang. P4 cung cấp số đo và điều kiện cho trang 3 và 5 tại `7052dc0`. Trang 2 chờ bằng chứng duyệt cờ, trang 4 chờ kết quả 05 và trang 5 chờ quyết định cuối. Chờ P2 chốt người trình bày. Nhánh B và C không áp dụng. Chưa có xác nhận tham gia phần cộng điểm CVAT.

**Sử dụng AI.** P1 dùng Claude Code để phân tích phân bố. P2 dùng Codex hỗ trợ nhập dữ liệu, kiểm calibration và xuất cờ. P3 dùng Antigravity hỗ trợ đối chiếu kế hoạch, lập nhật ký và kiểm quỹ ảnh. P4 dùng Antigravity phân tích số đo và điều hướng CVAT. P5 dùng Codex rà tài liệu, tính lại số tổng từ CSV, đối chiếu ngưỡng và hỗ trợ soạn báo cáo, biểu đồ và PDF. Cần từng người xác nhận cách kiểm lại trước khi nộp.

P1 truyền đạt việc thầy cho phép hỗ trợ viết báo cáo. Biên bản `p2_seq02_review.md` ghi AI đã xem bốn tổ hợp ảnh theo ngoại lệ của nhóm trưởng. [Quy định bài lab](../../RULES.md) giới hạn đầu vào AI ở mã và số liệu. Nhóm cần làm rõ với coach phạm vi ngoại lệ và cách xác nhận lại bốn lượt này. Chưa dùng các lượt đó để tính precision.

## 11. Báo cáo cá nhân và kiểm tra trước khi nộp

- [Phạm Văn Hùng — 2A202603161](2A202603161_PhamVanHung.md).
- [Nguyễn Đăng Khoa — 2A202603168](2A202603168_NguyenDangKhoa.md).
- [Lê Đức Lượng — 2A202603137](2A202603137_LeDucLuong.md).
- [Trịnh Xuân Toàn — 2A202603121](2A202603121_TrinhXuanToan.md).
- [Bùi Văn Thắng — 2A202603150](2A202603150_BuiVanThang.md).

| Checkpoint | Mã thoát / kết quả thực tế | Người kiểm | Commit / thời điểm |
| --- | --- | --- | --- |
| team | 0 sau khi bổ sung T1 và email | Codex hỗ trợ P5 kiểm bản sao hồ sơ | `ee866dc`, 11:26 GMT+7 |
| thresholds | 0 | P2 lúc 11:14:55 và kiểm lại trên bản sao | `342104c`, `ee866dc` |
| flags (lần đầu) | 1, thiếu `audit_log.csv` và `check_report.md` | Codex hỗ trợ P5 kiểm bản sao hồ sơ | `ee866dc`, 11:26 GMT+7 |
| team, thresholds, flags (kiểm lại) | 0 / 0 / 0 sau khi P3 bổ sung hai tệp | Codex hỗ trợ P5 kiểm bản sao hồ sơ | `d67f9f8`, 11:35 GMT+7 |
| `p3_audit_helper.py --check` | 0, có 4 lượt hợp lệ về cấu trúc và 0 cờ được đánh dấu đã xem | Codex hỗ trợ P5 kiểm bản sao hồ sơ | `d67f9f8`, 11:35 GMT+7 |
| holdout | Chưa có kết quả | Chờ P2 | Sau khi push tag |
| submit | Chưa có kết quả | Chờ P2 | Sau khi đủ hồ sơ |

Tại `d67f9f8`, `check_report.md` mới có bảng mẫu. P3 cần bổ sung số liệu sau khi duyệt cờ, kể cả nhận xét về sequence 02 và so sánh xe đỗ với xe chạy.

Lần kiểm của P5 dùng bản sao các tệp văn bản tại commit nêu trên trong thư mục tạm. Phạm vi chỉ gồm cấu trúc hồ sơ, chưa kiểm tệp theo dõi trong Git của bản nộp cuối.

- [ ] TEAM.md đủ thông tin, vai trò đã thống nhất; không còn dấu `...` trong hồ sơ nộp.
- [ ] Đủ 5 báo cáo cá nhân, mỗi người tự trả lời 3 câu Exit ticket.
- [ ] Số liệu báo cáo khớp CSV/YAML; quỹ lượt đúng giới hạn; kết luận có số và vị trí đối chiếu.
- [ ] Tag lock-d27 đã push trước sequence 05; đã ghi commit khóa và commit cuối.
- [ ] `python -m labkit --checkpoint submit` trả về 0 sau khi đủ sản phẩm thật.
- [ ] Không commit dữ liệu, ảnh camera/ảnh chụp CVAT, zip task hoặc thông tin đăng nhập.
- [ ] Repo public, tên đúng quy định; từng người tự nộp URL fork lên LMS đúng hạn coach công bố.

## 12. Tài liệu căn cứ

- [Đề và quy trình thực hành](../../ngay-27/lab-27.md).
- [Tiêu chí chấm](../../RUBRIC.md), [các checkpoint](../../CHECKPOINTS.md).
- [Quy định dữ liệu và làm bài](../../RULES.md), [quy định nộp](../../SUBMISSION.md).
- [Mẫu xác nhận cờ](../../templates/check_report.md), [mẫu quyết định](../../templates/decision.md).
