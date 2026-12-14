# Kiểm định Camera–LiDAR · Nhóm 168

**Day 27 · L2 · Nhánh A · 14/12/2026**

**Kết quả trên bộ gốc tại `64754b2`.** Nhóm xác nhận đúng **8/8 cờ thực hành** trên 01–04 và **3/3 cờ hold-out** trên 05. Trên 15 cặp camera và sequence, nhóm chọn **10 Rework, 4 Release và 1 Hold**. Chỉ cam03 của 05 còn Hold vì chưa có đối chiếu trực quan và cần kiểm sai lệch chiếu sau sửa ID.

**Vướng mắc khi nộp.** Track 9 của sequence 01 dùng 5 lượt ảnh, vượt giới hạn 3 lượt. P2 đã khóa ngưỡng và chạy hold-out theo chỉ đạo ghi trong [TEAM.md](../../TEAM.md). Checkpoint `holdout` vẫn trả mã 1. Theo [biên bản giải trình](../../ket-qua/giai_trinh_vi_pham_quy.md), nhóm giữ đủ 5 lượt và tự đánh giá **0/4 riêng phần quỹ ảnh**. Đây là mức tự đánh giá của nhóm. Coach chưa xác nhận điểm hoặc miễn vi phạm.

## 1. Thông tin nhóm

| Hạng mục | Thông tin |
| --- | --- |
| Nhóm / lớp / nhánh / ngày | 168 / L2 / A / 14/12/2026 theo [TEAM.md](../../TEAM.md) |
| Nhóm trưởng / phụ trách tổng hợp | Nguyễn Đăng Khoa (P2) / Bùi Văn Thắng (P5) |
| Coach | Hồ sơ nhóm chưa ghi tên coach. |
| Kho hiện tại | [Fork nhóm](https://github.com/NguyenKhoa1290/K5-L23-Day27-NhomTop1IT-Fusion-Audit-Student) |
| Tên theo mẫu nộp | `K5-L2-DAY27-168-FusionAudit` nếu 168 là tên nộp. P2 cần xác nhận tên và quyền truy cập công khai. |
| Commit tại `lock-d27` / commit nộp cuối | `f71bfcb` / chờ P2 chốt phiên bản nộp. |

## 2. Thành viên và kết quả phân công

| Thành viên | MSSV | Phụ trách | Bằng chứng đã có và phần còn chờ |
| --- | --- | --- | --- |
| P1 · Phạm Văn Hùng | 2A202603161 | Ngưỡng và phân bố | Giữ nguyên ngưỡng `f1457aa`, xác nhận hai cờ sequence 01 và bàn giao báo cáo cá nhân (P1-08). |
| P2 · Nguyễn Đăng Khoa | 2A202603168 | Kỹ thuật, Git, checkpoint | [Biên bản nhập và kiểm calibration](../../ket-qua/cvat_setup.md), `37cfc3e`, `5f556a2`, `10e7daa`. Đã đồng bộ 8 cờ tại `f436610`, khóa tại `f71bfcb` và xuất hold-out tại `57dc872`. Cập nhật 3 xác nhận tại `801c797`. |
| P3 · Lê Đức Lượng | 2A202603137 | Nhật ký và precision | Đã ghi 22 lượt, tổng hợp precision riêng cho 01–04 và 05, bổ sung báo cáo cá nhân tại `5731d03`. |
| P4 · Trịnh Xuân Toàn | 2A202603121 | Nguyên nhân và quyết định | Chốt QC và quyết định cho 05 tại `0d5d9ef`, đồng bộ xác nhận với CSV tại `64754b2`. |
| P5 · Bùi Văn Thắng | 2A202603150 | Tiến độ, báo cáo và trình bày | Đã bổ sung email tại `7df1a3f`. Đối chiếu các nguồn ở mục 5–9 và chuẩn bị [5 slide](../../ket-qua/present.pdf). |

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
| T3 · 80 phút | Cờ 01–04, nhật ký, báo cáo xác nhận, tag | 8/8 cờ đã ghi nhận. Đã khóa tại `f71bfcb`, còn lỗi vượt quỹ ảnh. |
| T4 · 95 phút | `flags_holdout.csv` và checkpoint | Chạy một lần lúc 12:19:42 GMT+7. P3 ghi 4 lượt, P2 xác nhận đúng 3/3 cờ. Checkpoint trả 1. |
| T5 · 135 phút | QC, quyết định, báo cáo, PDF và checkpoint cuối | Đã có QC, quyết định và PDF 5 trang. Đủ 5 báo cáo. Checkpoint submit còn lỗi 5/3 lượt. |
| T6 · 180 phút | Trình bày 6 phút, chất vấn 3 phút, nộp LMS | Chờ phân công trình bày và từng thành viên xác nhận nộp. |

## 4. Kết quả T1 — Ba nhân chứng

**Môi trường P2.** [Báo cáo P2](2A202603168_NguyenDangKhoa.md) ghi Windows, Python 3.11.9 và CVAT 2.74.1. Kiểm tra script và dữ liệu đạt trên máy P2. Bộ kiểm CVAT gốc yêu cầu phiên bản từ 2.84 nên bước kiểm phiên bản chưa đạt.

**Kiểm tra phép chiếu theo frame.** Theo [biên bản P2](../../ket-qua/cvat_setup.md) tại `10e7daa`, mục 6 (CALIB-02), công cụ chiếu trên task 66 đã dùng đúng bộ tham số nguồn cho từng frame từ 10:48:07 GMT+7. Có 80 bộ theo frame × 3 camera, tổng cộng 240 cấu hình. Việc tích hợp giữ nguyên tham số được giao, kể cả sai lệch có thể có trong dữ liệu.

Trong 19.392 điểm góc dùng để đối chiếu với mã hình học của đề, 18.920 điểm được chiếu và 472 điểm bị loại ở mặt phẳng gần. Chênh lệch lớn nhất giữa hai cách tính là khoảng **1,82 × 10⁻¹² px**. Số này đo mức nhất quán của hai phép tính. Phần đánh giá độ khớp với vật thể dựa trên quan sát T1 và các phép đo ở mục 7.

**Điều kiện truy cập.** Biên bản ghi nhận bốn job gán cho một tài khoản dùng chung. [RULES.md](../../RULES.md) yêu cầu CVAT local và tài khoản riêng. Nhóm cần làm rõ với coach về cách truy cập đã sử dụng.

**Quan sát tại frame 0.** Theo [ghi nhận T1 của P1](../../TEAM.md) trên job 85, sequence 01, điểm LiDAR nằm trong cuboid của các track 1, 2, 7 và 9. Hình chiếu khớp với phần xe nhìn thấy trên ba camera. Đây là lượt làm quen ngoài quỹ xác nhận.

| Đối tượng | Track | Quan sát và giới hạn |
| --- | --- | --- |
| Xe đỗ | 2, kiểm thêm 1 | Track 2 chỉ lộ một mép ở rìa trái cam05, mép hộp trùng mép xe. Track 1 khớp ở cam01 và cam05, ngoài khung cam03. |
| Xe chạy | 9 | P1 dùng track 9 làm mốc vì xe này che khuất track 7 trên cam01. |

Kết quả khớp tại frame 0 phù hợp với cờ calibration chỉ bắt đầu ở frame 8. Cần kiểm thêm các frame sau bước nhảy.

## 5. Ngưỡng kiểm tra và lý do lựa chọn

P2 xuất 10, 10, 10 và 11 track trên bốn sequence. Trong 41 track, 40 track có đủ 20 frame. Track 90 của sequence 04 có 8 frame. Tổng số lần xuất hiện là **40 × 20 + 8 = 808**, khớp biên bản nhập CVAT.

P1 xác nhận giữ nguyên bộ ngưỡng tại `f1457aa` đã dùng sinh cờ tại `342104c`. Kết quả đối chiếu với [biên bản P2](../../ket-qua/p2_lock_readiness.md) cho thấy mã Git của YAML vẫn là `afc9b8f`. YAML tại tag `lock-d27` và bản sau hold-out có cùng mã Git. Tiêu chí cố định `calib_deg = 0.5°` tương ứng khoảng **8,73 px** ở tâm ảnh với tiêu cự 1.000 px.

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

### Kết quả duyệt và precision

Các sequence 01–04 có **2 / 0 / 4 / 2 cờ**. Mỗi luật sinh dưới ba cờ nên nhóm đã duyệt cả 8. Bảng sau dùng kết quả P3 tổng hợp tại `ad0ee78`. Cờ `yaw_flip` thuộc luật `size_drift` và được tách riêng để đối chiếu.

| Loại cờ | Sequence | Đã xem | Đúng | Sai | Precision | Bằng chứng và dòng trong `audit_log.csv` |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| `calib_step` | 01 | 1 | 1 | 0 | 1/1 | Hai nhóm xe cùng lệch trái từ frame 8 trên cam03 (9–16). |
| `size_drift` | 01 | 1 | 1 | 0 | 1/1 | Hộp track 3 dài từ 4,35 lên 5,44 m, phần dư không có điểm LiDAR. P1 kiểm bằng 3D, không mở thêm ảnh. |
| `moving_only` | 03 | 1 | 1 | 0 | 1/1 | Frame 5 trên cam05, xe đỗ 3 khớp, xe chạy 8 lệch (6). |
| `implied_speed` | 03 | 2 | 2 | 0 | 2/2 | Track 4 và 6 tráo ID trên cam03 giữa frame 11 và 12 (7–8). |
| `yaw_flip` | 03 | 1 | 1 | 0 | 1/1 | P3 thấy đầu hộp track 2 tại frame 7 đảo 180° so với frame 5 (17). |
| `size_plausible` | 04 | 1 | 1 | 0 | 1/1 | P4 thấy hộp track 5 dài 9,50 m vươn quá thân xe khoảng 4,5 m (18). |
| `no_support` | 04 | 1 | 1 | 0 | 1/1 | Hộp track 90 trên mặt đường trống, 0 điểm hỗ trợ sau khi loại mặt đường (19). |
| **Tổng theo P3** | **01–04** | **8** | **8** | **0** | **8/8** | **Chỉ tính các cờ của bộ thực hành.** |

**Kiểm tra kích thước tại job 88 trước sửa.** Ở frame 60 của task 66 (frame nguồn 0), Codex hỗ trợ P5 đọc thuộc tính Car, `track_id=5`, trong bảng `DETAILS`. Kích thước 9,50 × 1,77 × 1,50 m khớp [tệp cờ 04](../../ket-qua/flags_04.csv). Chiều dài vượt cận 6,00 m dù `size_cv = 0`. Kiểm tra này chỉ dùng thuộc tính, giữ nguyên frame và không phát sinh lượt mở ảnh. Bằng chứng trực quan của P4 thuộc frame 64, dòng 18 nhật ký.

**Đối chiếu CSV.** P2 đã bổ sung `checked=yes, correct=yes` cho `yaw_flip` tại [dòng 3](../../ket-qua/flags_03.csv) trong commit `f436610`, khớp dòng 17 của nhật ký. Precision trên 8 cờ đã duyệt đạt 100%. Chỉ số này chưa đo được lỗi bỏ sót hay độ chính xác trên 05.

**Sequence 02.** Tệp `flags_02.csv` chỉ có tiêu đề. Theo P4, cam03 có chênh lệch 4,48 và 3,66 px tại frame 1–2. Cả hai vượt ngưỡng 3 px nhưng chuỗi chỉ dài hai frame, ngắn hơn yêu cầu ba frame. Trường hợp sát ngưỡng này chưa sinh cờ. P4 đề xuất thử 4,5–5,0 px. P1 xác nhận giữ 3,0 px theo [bàn giao ngưỡng](../../ket-qua/slide1_thresholds_handoff.md).

### Đối chiếu nhật ký và quỹ ảnh

Các dòng 2–5 của nhật ký khớp với các mã P2-AI-01 đến P2-AI-04 trong `p2_seq02_review.md`. Cả bốn lượt đều thuộc job 86, dùng để kiểm mẫu sequence không có cờ và không tính vào mẫu số precision. Hai lượt đầu cùng frame nhưng khác camera nên tính riêng.

| Dòng nhật ký | Frame nguồn / task | Camera | Track | Độ lệch (px) | Giới hạn khi diễn giải |
| --- | --- | --- | ---: | ---: | --- |
| 2 | 1 / 21 | cam05 | 7 | 6,001 | Track 9 che một phần |
| 3 | 1 / 21 | cam03 | 7 | 8,097 | Hai xe chồng hình gần mép ảnh |
| 4 | 9 / 29 | cam03 | 8 | 9,084 | Phần dưới hộp nằm ngoài ảnh |
| 5 | 19 / 39 | cam03 | 10 | 7,820 | Trung vị xe đỗ và chạy lần lượt là 3,420 và 3,286 px |

**Đối chiếu quỹ ảnh.** [Nhật ký tại `5731d03`](../../ket-qua/audit_log.csv) có **22 dòng và 21 tổ hợp sequence, frame, camera riêng biệt**. P3 tính quỹ theo 22 dòng. Dòng 18 và 19 ghi hai track trên cùng tổ hợp của 04.

| Sequence | Dòng nhật ký | Tổ hợp ảnh duy nhất | Số lượt theo track |
| --- | ---: | ---: | --- |
| 01 | 8 | 8 | Track 5 dùng 3 lượt. Track 9 dùng **5/3 lượt**, vượt 2. |
| 02 | 4 | 4 | Track 7 dùng 2 lượt. Track 8 và 10 mỗi track 1 lượt. |
| 03 | 4 | 4 | Track 8, 4, 6 và 2 mỗi track 1 lượt. |
| 04 | 2 | 1 | Dòng 18 và 19 cùng frame 4, cam01, lần lượt ghi track 5 và 90. |
| 05 | 4 | 4 | Dòng 20–23 ghi cam01 và cam05 tại frame 14 và 15. Track 3 và 8 mỗi track 2 lượt. |
| **Tổng** | **22** | **21** | **Một track vượt giới hạn.** |

Theo [báo cáo P4, mục 5.2](2A202603121_TrinhXuanToan.md), P4 còn đối chiếu cam05. P3 cần kiểm tra đó có phải lượt ảnh mới để ghi đúng camera và số lượt. Chưa suy ra số ảnh thực tế chỉ từ số dòng.

Checkpoint `flags` trả mã 1 trên hồ sơ nhóm do sequence 01, track 9 vượt 2 lượt. Công cụ P3 cũng cảnh báo trùng ảnh ở dòng 18–19. Giữ nguyên lịch sử lượt xem, áp dụng phương án tự đánh giá trong biên bản của nhóm.

## 7. Phân biệt calibration và đồng bộ thời gian

P4 tính trung vị trên các quan sát ghép được, tách xe đỗ và xe chạy theo tốc độ. Bảng chọn các khoảng cần phân biệt, với số mẫu trong ngoặc. Nguồn là `p4_seq04_review.md`, mục 3 và 5, commit `7052dc0`.

| Sequence / camera | Frame | Xe đỗ, px (n) | Xe chạy, px (n) | Chạy trừ đỗ | Nhận định |
| --- | --- | ---: | ---: | ---: | --- |
| 01 / cam03 | 0–7 | 1,37 (32) | 2,89 (32) | 1,52 px | Trước bước nhảy |
| 01 / cam03 | 8–19 | 18,71 (48) | 20,53 (37) | 1,82 px | Cả hai nhóm cùng lệch, P1 xác nhận calibration |
| 03 / cam05 | 0–9 | 1,93 (50) | 12,48 (35) | 10,55 px | Xe chạy lệch nhiều hơn, P3 xác nhận đồng bộ |
| 03 / cam05 | 10–19 | 2,13 (50) | 4,98 (26) | 2,85 px | Chênh lệch giảm ở nửa sau |

**Calibration trên 01/cam03.** Theo [quan sát P1](2A202603161_PhamVanHung.md), xe đỗ track 5 lệch khoảng 29 px và xe chạy track 9 lệch 19–28 px cùng về trái. Mép xe đứng yên trong ảnh nhưng mép hộp nhảy khoảng 23 px giữa frame 7 và 8. Tại frame 10, cam01 vẫn khớp trong 6 px. Diễn biến này phù hợp với lỗi ngoại tham số riêng trên cam03 từ frame 8.

**Đồng bộ trên 03/cam05.** P3 xác nhận ở frame 5, track 3 đứng yên khớp ảnh trong khi track 8 đang chạy bị lệch. Chênh lệch giữa hai nhóm lớn nhất trong đoạn đầu rồi giảm dần. Khi xe che nhau, phép ghép theo tâm detection gần nhất có thể sai, nên cần đối chiếu thêm quan sát của người duyệt.

**Vì sao có hai số cho cam05?** Chênh 10,55 px là hiệu hai trung vị gộp của frame 0–9. Cờ 8,0 px là trung vị của các chênh lệch tính riêng từng frame trên đoạn 0–11. Hai phép tính dùng khoảng thời gian và cách gộp khác nhau.

## 8. Kết quả sequence 05 (hold-out)

Theo [nhật ký P2](../../ket-qua/p2_holdout_handoff.md), P2 đã đối chiếu tag remote `lock-d27` trỏ tới `f71bfcb` trước khi chạy **một lần từ 12:19:42 đến 12:19:43 GMT+7 ngày 14/12/2026**. Lệnh xuất cờ trả 0. YAML tại tag và phiên bản hiện tại giống nhau. Đối chiếu [CSV sau xác nhận](../../ket-qua/flags_holdout.csv) tại `801c797` với bản xuất `57dc872` cho thấy thứ tự ba dòng và tám cột phát hiện giữ nguyên. P2 chỉ điền `yes` vào sáu ô `checked` và `correct`. SHA-256 của hai bản với xuống dòng CRLF lần lượt là `affa2a40…9890d5b3` và `ce6487f6…00c18b9f`.

| Dòng CSV | Luật | Đối tượng | Frame | Số đo | Ngưỡng | Kết luận và dòng nhật ký |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | `calib_step` | cam01 | 12–19 | 0,75° | 0,50° | Đúng (20, 22) |
| 3 | `implied_speed` | track 3 | 14–15 | 95 m/s | 30 m/s | Đúng (20–23) |
| 4 | `implied_speed` | track 8 | 14–15 | 91 m/s | 30 m/s | Đúng (20–23) |

### Bằng chứng và phạm vi kiểm tra

Theo [biên bản bàn giao lúc 12:38:58 GMT+7](../../ket-qua/seq05_ai_review_handoff.md), Codex đã xem bốn tổ hợp ảnh qua API của task 67, job 89 theo yêu cầu của P2. Phạm vi gồm frame 14 và 15 trên cam01 và cam05. Cam03 chưa được xem. P1 và P2 không trực tiếp quan sát trong lượt này.

- **Calibration (SNS).** Trên cam01, sai lệch trung vị của xe đỗ tăng từ 2,31 lên 13,40 px, của xe chạy tăng từ 2,08 lên 12,41 px khi so frame 0–11 với 12–19. Cả hai nhóm cùng lệch, trong khi cam05 gần khớp. Mốc bắt đầu ở frame 12 dựa trên số đo theo frame. Ảnh chỉ được xem ở frame 14–15.
- **Tốc độ (LBL).** AI ghi nhận hai ID 3 và 8 đổi xe cho nhau tại bước 14→15. Từ tọa độ tâm đã làm tròn trong biên bản, lấy khoảng cách trên mặt phẳng chia cho 0,1 giây được 94,59 và 90,90 m/s, khớp 95 và 91 m/s khi làm tròn. Biên bản sửa CVAT xác định phạm vi cần sửa là frame 15–19.
- **Precision của hold-out.** Theo [bảng xác nhận của P3, mục 1.1](../../ket-qua/check_report.md), nhóm ghi nhận 1/1 cờ calibration và 2/2 cờ tốc độ đúng, tổng **3/3**, không có cờ sai. Hai cờ tốc độ cùng xuất phát từ một lần tráo ID. Mẫu này chưa cho biết số lỗi bị bỏ sót.

**Quỹ ảnh.** P3 ghi bốn lượt tại dòng 20–23 cho hai camera, mỗi camera hai frame. Tổng cộng nhóm đã dùng 22/30 lượt, trong đó 05 dùng 4/10 lượt. Track 3 và 8 trên 05 mỗi track dùng 2/3 lượt. Quỹ toàn nhóm còn 8 lượt nhưng vi phạm trên 01 vẫn giữ nguyên.

## 9. QC 6, nguyên nhân và quyết định bàn giao

P4 cập nhật [quyết định bàn giao](../../ket-qua/decision.md) tại `0d5d9ef` và [phiếu QC](../../ket-qua/qc6.csv) tại `64754b2`. Trên 05, cam01 cần sửa hiệu chuẩn và nhãn, cam05 chỉ cần sửa nhãn. Cam03 chưa đủ bằng chứng để bàn giao. Các quyết định dưới đây áp dụng cho bộ gốc.

| Seq | Camera | Phạm vi và căn cứ chính | Mã chính | Quyết định | Điều kiện kiểm lại | Cờ xác nhận |
| --- | --- | --- | --- | --- | --- | ---: |
| 01 | cam01 | Track 3, frame 10–19, dài 4,35 → 5,44 m | LBL | Rework | Khớp lại chiều dài, CV ≤ 0,05 | 1 |
| 01 | cam03 | Frame 8–19, cờ 1,10° | SNS | Rework | Kiểm ngoại tham số, trung vị ≤ 0,5° | 1 |
| 01 | cam05 | Track 3, frame 10–19, tăng 25% | LBL | Rework | Sửa nhãn chung, hết cờ trôi kích thước | 1 |
| 02 | cam01 | Frame 0–19, đỗ/chạy 1,70/2,31 px | — | Release | Giới hạn ở nhãn nguồn | 0 |
| 02 | cam03 | Frame 0–19, đỗ/chạy 1,60/3,06 px | — | Release | Rà khác biệt trước khi xuất nhãn CVAT | 0 |
| 02 | cam05 | Frame 0–19, đỗ/chạy 2,07/2,50 px | — | Release | Rà khác biệt trước khi xuất nhãn CVAT | 0 |
| 03 | cam01 | Track 2 lật 180° và track 4/6 tráo ID | LBL | Rework | Sửa yaw 6–9 và ID từ frame 12, kiểm hết cờ | 3 |
| 03 | cam03 | Cùng ba track 2, 4 và 6 | LBL | Rework | Kiểm lại bước 11–12 dưới 2 m/s và yaw ổn định | 3 |
| 03 | cam05 | Frame 0–11, cờ chênh 8,0 px | SNS | Rework | Đồng bộ timestamp, kiểm chênh ≤ 3 px và ID 4/6 | 3 |
| 04 | cam01 | Track 5 dài 9,50 m, track 90 thiếu điểm | LBL | Rework | Khớp lại hộp 5, kiểm hộp 90, hết hai cờ | 2 |
| 04 | cam03 | Frame 0–19, đỗ/chạy 1,79/2,92 px | — | Release | Giới hạn ở vùng quan sát cam03 | 0 |
| 04 | cam05 | Track 90 có 0 điểm trên mặt đường ở frame 4–11 | MDL | Rework | Loại hộp ma 90 và sửa track 5, kiểm hết cờ | 2 |
| 05 | cam01 | Góc lệch 0,75° ở frame 12–19 và tráo ID 3, 8 ở bước 14–15 | SNS | Rework | Hiệu chỉnh về ≤ 0,5° và kiểm ID từ frame 15 | 3 |
| 05 | cam03 | Chưa mở ảnh, không có cờ cảm biến tự động | chua_kiem | Hold | Đối chiếu sai lệch chiếu và kiểm ID 3, 8 sau sửa | 0 |
| 05 | cam05 | Cảm biến khớp, ID 3 và 8 đổi xe giữa frame 14 và 15 | LBL | Rework | Trả đúng ID và kiểm tính liên tục qua frame 15–19 | 2 |

**Cách đọc phiếu QC.** Tổng cột cờ xác nhận là 21 lượt theo camera. Trong đó 01–04 có 16 lượt cho 8 cờ, còn 05 có 5 lượt cho 3 cờ. Hai cờ tráo ID trên 05 xuất hiện ở cả cam01 lẫn cam05. Khi tính precision, mỗi dòng trong tệp cờ chỉ tính một lần. Giá trị 0 ở cam03 của 05 cho biết chưa có xác nhận trên camera này.

Đề xuất Release sequence 02 áp dụng cho `labels.json` gốc. P2 ghi nhận 5 cuboid trên CVAT khác nhãn nguồn tại frame 1 (task 21), thuộc track 1, 2, 6, 8 và 10. Trước khi xuất nhãn từ job 86, cần rà các thay đổi này và phạm vi bốn lượt kiểm mẫu. Chưa có xác nhận bàn giao cả job.

### Đối chiếu bản CVAT sau sửa

Theo [biên bản sửa lúc 12:51:41 GMT+7](../../ket-qua/cvat_repair_report.md), Codex thao tác theo yêu cầu của P2. Đã sửa 60 cuboid, xóa 8 cuboid ma và cập nhật 20/300 tổ hợp camera–frame. Task 66 từ 41 track và 808 cuboid còn 40 track và 800 cuboid. Task 67 giữ 10 track và 200 cuboid. Bản gốc, tag và kết quả hold-out được giữ nguyên. Danh sách CVAT lúc 16:09 hiển thị 4 job trên task 66 và 1 job trên task 67, cả năm ở trạng thái `annotating`. Trạng thái này chưa xác nhận nghiệm thu.

| Chuỗi | Thay đổi đã ghi nhận | Kết quả kiểm sau sửa và giới hạn |
| --- | --- | --- |
| 01 | Sửa chiều dài track 3 từ frame 10 và ngoại tham số cam03 từ frame 8 | Dài 5,44 → 4,35 m. Góc lớn nhất theo frame còn 0,196°, dưới 0,5°. |
| 02 | Giữ các thay đổi đã có trên CVAT | Release áp dụng cho nhãn gốc. Rà 5 hộp khác nguồn ở frame 1 trước khi xuất. |
| 03 | Sửa yaw track 2 và trả lại ID 4, 6 | Bước nhảy yaw còn 0°. **Cam05 vẫn Rework** ở frame 0–11. Trong frame 0–9 xe đỗ lệch 1,93 px, xe chạy 12,48 px. Cần kiểm timestamp và đo lại sau đồng bộ. |
| 04 | Chỉnh track 5 từ 9,50 xuống 4,89 m và xóa 8 hộp của track 90 | Chiều dài đạt chuẩn, giữ đủ điểm hỗ trợ phía trên nền. Còn 10 track, 200 cuboid. |
| 05 | Hiệu chỉnh cam01 từ frame 12, sửa ID 3 và 8 từ frame 15–19 | Góc lớn nhất 0,166°. Tốc độ bước lớn nhất lần lượt 0,964 và 7,748 m/s. Cam03 còn Hold đến khi kiểm lại sai lệch chiếu và ID. |

## 10. Trình bày, khó khăn và phần nâng cao

Bài trình bày có 6 phút và 3 phút chất vấn. Dự kiến xuất 5 trang tại `ket-qua/present.pdf` trước phút 135. Mỗi kết luận cần có số liệu và vị trí đối chiếu. Chỉ dùng bảng, biểu đồ hoặc sơ đồ.

| Trang | Câu hỏi cần trả lời | Bằng chứng | Đầu mối |
| --- | --- | --- | --- |
| 1 | Vì sao chọn các ngưỡng này? | Phân bố trên 4 sequence và YAML tại `f1457aa`, khớp tag khóa | P1 |
| 2 | Khi nào cờ đúng, khi nào cờ sai? | Cờ đúng trên 01/cam03, trạng thái cờ sai và giới hạn của mẫu | P2, P3 |
| 3 | Sai lệch đến từ camera hay thời gian? | Trung vị px xe đỗ và xe chạy, camera, track và khoảng frame | P1, P4 |
| 4 | Ngưỡng đã khóa cho kết quả gì trên 05? | Số cờ theo luật, phạm vi đã kiểm và dòng CSV | P2, P3 |
| 5 | Bàn giao được phần nào? | Tổng hợp 15 tổ hợp QC, phạm vi giữ lại, điều kiện kiểm lại | P4 |

[Bản trình bày 5 trang](../../ket-qua/present.pdf) dùng số liệu P1–P4. Trang 2 minh họa cờ đúng và trường hợp sát ngưỡng trên 02 vì mẫu đã duyệt không có cờ sai. Trang 4 ghi riêng precision 3/3 của 05, nguồn kiểm tra và lỗi quỹ ảnh. Trang 5 đặt quyết định QC gốc cạnh số đo sau sửa. Chờ P2 phân công trình bày. Nhánh B và C không áp dụng. Chưa có xác nhận tham gia phần cộng điểm CVAT.

**Sử dụng AI.** P1 dùng Claude Code để phân tích phân bố. P2 dùng Codex hỗ trợ nhập dữ liệu, kiểm calibration và xuất cờ. P3 dùng Antigravity hỗ trợ đối chiếu kế hoạch, lập nhật ký và kiểm quỹ ảnh. P4 dùng Antigravity phân tích số đo và điều hướng CVAT. P5 dùng Codex rà tài liệu, tính lại số tổng từ CSV, đối chiếu ngưỡng và hỗ trợ soạn báo cáo, biểu đồ và PDF. Cần từng người xác nhận cách kiểm lại trước khi nộp.

P1 ghi nhận coach cho phép hỗ trợ soạn báo cáo. Hai biên bản của P2 ghi AI đã xem bốn ảnh trên 02 và bốn ảnh trên 05 theo chỉ đạo của nhóm trưởng. [Quy định bài lab](../../RULES.md) giới hạn đầu vào AI ở mã và số liệu. Nhóm cần báo coach về tám lượt này và xin hướng dẫn xác nhận lại. Chưa có bằng chứng coach chấp thuận ngoại lệ xem ảnh.

## 11. Báo cáo cá nhân và kiểm tra trước khi nộp

- [Phạm Văn Hùng — 2A202603161](2A202603161_PhamVanHung.md).
- [Nguyễn Đăng Khoa — 2A202603168](2A202603168_NguyenDangKhoa.md).
- [Lê Đức Lượng — 2A202603137](2A202603137_LeDucLuong.md).
- [Trịnh Xuân Toàn — 2A202603121](2A202603121_TrinhXuanToan.md).
- [Bùi Văn Thắng — 2A202603150](2A202603150_BuiVanThang.md).

P1 đã bàn giao báo cáo cá nhân và ba câu Exit ticket. P4 đã bổ sung cả ba câu tại `f310c69`. P2 đã bổ sung phần kỹ thuật và bản trả lời, còn chờ xác nhận cá nhân. P3 bổ sung báo cáo và ba câu Exit ticket tại `5731d03`. Báo cáo P5 đã có đủ ba câu trả lời.

| Checkpoint | Mã thoát / kết quả thực tế | Người kiểm | Commit / thời điểm |
| --- | --- | --- | --- |
| team | 0 sau khi bổ sung T1 và email | Codex hỗ trợ P5 kiểm bản sao hồ sơ | `ee866dc`, 11:26 GMT+7 |
| thresholds | 0 | P2 lúc 11:14:55 và kiểm lại trên bản sao | `342104c`, `ee866dc` |
| flags (lần đầu) | 1, thiếu `audit_log.csv` và `check_report.md` | Codex hỗ trợ P5 kiểm bản sao hồ sơ | `ee866dc`, 11:26 GMT+7 |
| team, thresholds, flags (kiểm lại) | 0 / 0 / 0 sau khi P3 bổ sung hai tệp | Codex hỗ trợ P5 kiểm bản sao hồ sơ | `d67f9f8`, 11:35 GMT+7 |
| `p3_audit_helper.py --check` | 0, có 4 lượt hợp lệ về cấu trúc và 0 cờ được đánh dấu đã xem | Codex hỗ trợ P5 kiểm bản sao hồ sơ | `d67f9f8`, 11:35 GMT+7 |
| flags (sau đợt 1) | 0 trên nhật ký 4 lượt. Công cụ P3 tính 5 đúng trên 5 đã xem. | Codex hỗ trợ P5, kiểm tại repo | `f310c69`, 12:03 GMT+7 |
| team, thresholds, flags | 0 / 0 / 1. Lỗi duy nhất của flags là track 9 dùng 5 lượt, tối đa 3. | Codex hỗ trợ P5 kiểm bản sao | `9c5129a`, 12:06 GMT+7 |
| `p3_audit_helper.py --check` | 1 do vượt trần track. Có thêm cảnh báo cùng ảnh ở dòng 18–19. | Codex hỗ trợ P5 kiểm bản sao | `9c5129a`, 12:06 GMT+7 |
| holdout | 1 do sequence 01, track 9 dùng 5/3 lượt | P2 ghi trong nhật ký hold-out | `57dc872` |
| team, thresholds, flags, holdout | 0 / 0 / 1 / 1. Cả hai lỗi đều do 5/3 lượt ở track 9 của 01. | Codex hỗ trợ P5 kiểm cấu trúc tại repo | 12:25 GMT+7, nền `a001364` |
| submit | 1. Vượt quỹ theo track, báo cáo P3 và P5 còn chỗ chưa điền. | Codex hỗ trợ P5 kiểm sau khi xuất PDF | 12:25 GMT+7, nền `a001364` |
| team, thresholds, flags, holdout, submit | 0 / 0 / 1 / 1 / 1. Submit báo 5/3 lượt và báo cáo P3 còn trống. Bản P5 qua kiểm tra cấu trúc, chờ tác giả duyệt. | Codex hỗ trợ P5 kiểm tại repo | 16:11 GMT+7, bản làm việc |
| team, thresholds, flags, holdout, submit | 0 / 0 / 1 / 1 / 1. Ba lệnh cuối chỉ báo 5/3 lượt ở track 9 của 01. | Kiểm trên hồ sơ nhóm | 17:08 GMT+7, nền `64754b2` |

**Kết quả mới nhất.** Sau khi P3 cập nhật báo cáo, `submit` không còn báo lỗi chỗ trống. Lỗi duy nhất là 5 lượt ở track 9 của 01, vượt 2 lượt. Mã 0 của lệnh xuất cờ chỉ xác nhận lệnh chạy thành công. Checkpoint nộp vẫn trả 1.

- [ ] TEAM.md đủ thông tin, vai trò đã thống nhất; không còn dấu `...` trong hồ sơ nộp.
- [ ] Đủ 5 báo cáo cá nhân, mỗi người tự trả lời 3 câu Exit ticket.
- [ ] Số liệu báo cáo khớp CSV/YAML; quỹ lượt đúng giới hạn; kết luận có số và vị trí đối chiếu.
- [ ] Tag lock-d27 đã push trước sequence 05; đã ghi commit khóa và commit cuối.
- [ ] `python -m labkit --checkpoint submit` trả về 0 sau khi đủ sản phẩm thật.
- [ ] Không commit dữ liệu, ảnh camera/ảnh chụp CVAT, zip task hoặc thông tin đăng nhập.
- [ ] Repo public, tên đúng quy định; từng người tự nộp URL fork lên LMS đúng hạn coach công bố.

**Rà bản đã push.** Tại thời điểm rà, nhánh `origin/main` ở `64754b2`. Bản P5 đã push tại `6375112`. Tag `lock-d27` trên remote vẫn trỏ `f71bfcb`. P1 bổ sung giải trình ở `b68a0bd` về năm lượt của track 9 trên 01 gồm cam03 tại frame 5, 6, 9, 15 và cam01 tại frame 10. Chưa có xác nhận coach miễn vi phạm. Phần sửa CVAT không thay đổi số lượt đã mở.

## 12. Tài liệu căn cứ

- [Đề và quy trình thực hành](../../ngay-27/lab-27.md).
- [Tiêu chí chấm](../../RUBRIC.md), [các checkpoint](../../CHECKPOINTS.md).
- [Quy định dữ liệu và làm bài](../../RULES.md), [quy định nộp](../../SUBMISSION.md).
- [Mẫu xác nhận cờ](../../templates/check_report.md), [mẫu quyết định](../../templates/decision.md).
