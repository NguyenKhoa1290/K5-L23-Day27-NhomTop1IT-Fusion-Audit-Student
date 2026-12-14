# Báo cáo cá nhân · Day 27 — Phạm Văn Hùng

> Cập nhật 14/12/2026 sau khóa `lock-d27` (f71bfcb) và hold-out seq05. Exit ticket do tôi tự trả lời.

## 1. Thông tin thành viên

- Họ tên: Phạm Văn Hùng
- MSSV: 2A202603161
- Bí danh: P1
- Vai trò đề xuất: Trưởng guideline — phân tích dữ liệu và lựa chọn ngưỡng.
- Email: như TEAM.md
- Tên nhóm / lớp: 168 / L2
- Ngày thực hành / nhánh A, B hoặc C: 14/12/2026 / nhánh A
- Vai trò thực tế nếu có thay đổi: không đổi; phối hợp job CVAT 85 (sequence 01) trên task 66 dùng chung theo phân công của Khoa.

## 2. Nhiệm vụ được giao và kết quả

| Mốc | Công việc đề xuất | Sản phẩm / bằng chứng cần có | Trạng thái và kết quả thực tế |
| --- | --- | --- | --- |
| T2, trước phút 40 | Đọc phân bố trên cả sequence 01–04; ghi số lượng track, khoảng giá trị và các điểm bất thường | track_health_01.csv đến track_health_04.csv; ghi chú phân bố | Xong. Đọc đủ 4 bảng, 41 track (10/10/10/11); phân bố và track bất thường ghi trong lý do của thresholds.yaml và mục 3 |
| T2–T3, trước phút 80 | Đề xuất 6 ngưỡng bắt buộc có số liệu/lý do; giữ calib_deg: 0.5; giải thích tham số phụ nếu thay đổi | ket-qua/thresholds.yaml | Xong, commit f1457aa; checkpoint thresholds trả 0; bàn giao Khoa chạy flags |
| T3, trước khóa ngưỡng | Cùng P2/P3 kiểm cờ đúng/sai và sequence không có cờ; ghi điều chỉnh ngưỡng trước tag | ket-qua/check_report.md; thresholds.yaml | Xong. 8 cờ trên seq01/03/04; 4/4 track bất thường từ track_health đều có cờ; seq02 0 cờ, near-miss cam03 f1–2 chỉ 2 frame; tôi giữ nguyên ngưỡng, P3 ghi tại check_report.md dòng 24–27 |
| T3–T5 | Cùng P4 so xe đỗ/xe chạy để tách calibration và đồng bộ; bàn giao căn cứ cho QC | check_report.md; số đo px theo track/camera/frame | Xong cho seq01. Số đo mắt cam03 (đỗ t5 ~29 px, chạy t9 19–28 px từ frame 8; cam01 ≤ 6 px) gửi Toàn, đã vào qc6.csv/decision.md (commit be935df) |

Bàn giao đề xuất: Nhận bảng sức khỏe từ P2; bàn giao thresholds.yaml và lý do cho P2 trước phút 40; phối hợp P3/P4 xác nhận trước phút 80.

## 3. Nội dung trực tiếp thực hiện

- Ngưỡng do tôi đề xuất, giá trị cũ/mới, đơn vị và lý do từ phân bố (mẫu → nhóm):
  - `moving_px` 6.0 → 3.0 px: chênh residual xe chạy − xe đỗ theo sequence chỉ 0.1 / 0.5 / 0.85 / 0.5 px.
  - `yaw_jump_deg` 120 → 90°: 40/41 track bước nhảy yaw = 0°, duy nhất seq03/track 2 = 180°.
  - `v_max_car_ms` 50 → 30 m/s: tốc độ trung vị cao nhất 13.36 m/s (seq01/track 10).
  - Giữ `calib_min_frames` 3, `size_cv` 0.05, `no_support_frames` 3, `moving_speed_ms` 1.0 (nằm trong khoảng trống 0.75 → 6.77 m/s) và `calib_deg` 0.5.
- Số lượng track/sequence làm căn cứ; vị trí số liệu đối chiếu: 41 track trong ket-qua/track_health_01–04.csv; thống kê in bằng `python scripts/p1_phan_bo_nguong.py`. Track nổi bật: seq01/track 3 size_cv 0.111; seq03/track 2 yaw 180°; seq04/track 5 dài 9.5 m, residual 8.5 px; seq04/track 90 chỉ 8 frame, speed 0, không khớp detection 2D.
- Điều chỉnh sau khi gặp sequence sạch hoặc cờ sai trước tag: không chỉnh. Các cờ seq01–04 được xác nhận đều đúng. seq02 không cờ: cam03 f1–2 chênh 4.48 / 3.66 px chỉ kéo dài 2 frame < calib_min_frames 3, các lượt xem seq02 không thấy lỗi; nâng moving_px lên 4.5 cũng không đổi cờ seq03/cam05 (8.0 px). Tôi giữ moving_px 3.0 (check_report.md dòng 27).
- Cách xác nhận giữ nguyên ngưỡng cho hold-out: `git diff f1457aa lock-d27 -- ket-qua/thresholds.yaml` rỗng; SHA-256 YAML trước/sau lần chạy seq05 trùng nhau (p2_holdout_handoff.md). Không chỉnh ngưỡng sau khi thấy 3 cờ seq05.
- Người phối hợp và ranh giới phần việc của tôi: Khoa (P2) xuất track_health, chạy flags và checkpoint; tôi đọc phân bố, chọn ngưỡng và lý do. Kết quả duyệt cờ gửi Lượng (P3) ghi audit_log.csv, tôi không ghi trực tiếp.
- Phần chưa hoàn thành, lý do và việc cần làm tiếp: P1-09 (trình bày, tự nộp LMS). Vi phạm quỹ track 9 seq01 chờ Khoa xin hướng dẫn thầy (giải trình ở mục 5.2).

## 4. Minh chứng đóng góp

Ghi đúng tệp và dòng/khóa/track hoặc mã commit để kiểm lại; không đính kèm ảnh dữ liệu hay ảnh chụp CVAT. Không nhận phần việc của người khác thành đóng góp cá nhân.

| Công việc đã làm | Tệp / vị trí dòng hoặc khóa | Số đo hoặc thay đổi cụ thể | Commit / người đối chiếu |
| --- | --- | --- | --- |
| T1: quan sát seq01/frame 0 trên CVAT job 85 | TEAM.md mục Ghi nhận T1 | Xe đỗ track 2, xe chạy track 9; cam01/03/05 khớp; LiDAR trong cuboid (track 1, 2, 7, 9) | ecd61aa / Khoa |
| Script phân tích phân bố track_health | scripts/p1_phan_bo_nguong.py | In n, trung vị, phân vị, max, khoảng trống; đếm track vượt ngưỡng thử | 95748aa / Khoa |
| Duyệt cờ calib_step cam03 và size_drift track 3 (seq01) | flags_01.csv dòng 1–2 (checked/correct = yes/yes); audit_log.csv dòng 9–16 | calib: lệch 19–29 px từ frame 8, cả xe đỗ và xe chạy; size_drift: chiều dài 4.35 → 5.44 m tại frame 10, LiDAR vẫn 4.35 m | Lượng (P3) ghi nhật ký; Khoa cập nhật flags |
| Chọn 6 ngưỡng có lý do | ket-qua/thresholds.yaml | moving_px 3.0, yaw_jump_deg 90, v_max_car_ms 30; còn lại giữ mẫu; calib_deg 0.5 | f1457aa / Khoa |

## 5. Ghi nhận học tập bắt buộc

### 5.1. Một ngưỡng tôi đề xuất hoặc tham gia thảo luận

- Tên tham số, giá trị, đơn vị: `yaw_jump_deg` = 90 độ.
- Phân bố/số lượng track làm căn cứ và tệp đối chiếu: cột max_yaw_jump_deg trong track_health_01–04.csv: 40/41 track = 0°, chỉ seq03/track 2 = 180° (track_health_03.csv).
- Ý kiến trực tiếp của tôi và kết quả nhóm thống nhất trước khóa: đặt 90° ở giữa khoảng trống 0 → 180 để bắt lật hướng mà không bắt xe rẽ; kết quả nhóm thống nhất: giữ 90° tại tag lock-d27; cờ yaw_flip seq03/track 2 frame 6–9 được xác nhận đúng (flags_03.csv).

### 5.2. Một cờ tôi đã xem trên CVAT

- Sequence / camera / track_id / frame hoặc khoảng frame: sequence_01 / cam03 (đối chứng cam01) / xe đỗ track 5, xe chạy track 9 / cờ frame 8–19; đã xem cam03 frame 5, 6, 7, 8, 9, 10, 15 và cam01 frame 10.
- Luật gắn cờ, giá trị đo và ngưỡng đối chiếu: calib_step, 1.10° so với calib_deg 0.5° (≈ 19 px so với 9 px tại fx = 1000), kéo dài ≥ calib_min_frames 3.
- Lý do chọn mở ảnh; dòng audit_log.csv tương ứng: cần tách calibration với đồng bộ bằng xe đỗ/xe chạy và tìm frame bắt đầu lệch; audit_log.csv dòng 9–16 (8 tổ hợp: track 9 = cam03 f5, f6, f9, f15 và cam01 f10; track 5 = cam03 f7, f8, f10).
- Quan sát, xác nhận đúng/sai và lý do: ĐÚNG. Frame 0–7 hộp khớp (≤ 7 px); từ frame 8 hộp của cả xe đỗ track 5 (~29 px) và xe chạy track 9 (19–28 px) tụt sang trái cùng chiều trên cam03, cam01 vẫn khớp (≤ 6 px). Xe đỗ đứng yên trên ảnh (mép trái 1817 px qua frame 7, 8, 15) mà hộp nhảy ~23 px giữa frame 7 và 8. Hạn chế: track 9 dùng vượt 3 lượt/track, đã báo P3.

**Giải trình vượt quỹ lượt (seq01/track 9: 5/3 lượt).**

- Sự việc: khi duyệt cờ calib_step cam03, tôi mở 8 tổ hợp frame/camera mới ở seq01 (audit_log.csv dòng 9–16). seq01 dùng 8/10 lượt, trong mức. Nhưng track 9 có 5 lượt (cam03 f5, f6, f9, f15; cam01 f10), vượt mức 3 lượt/track 2 lượt.
- Lý do mở: tìm frame bắt đầu lệch (f5–f9) và kiểm lệch có giữ đến cuối đoạn không (f15), đối chứng cam01. Ở f5, f6, f9 tôi chỉ đo track 9, nên không có cách gán khác hợp lệ.
- Sai sót của tôi: không đối chiếu quỹ theo track trước khi mở thêm frame; đo lần lượt từng frame thay vì chọn 1 frame trước và 1 frame sau bước nhảy.
- Cách xử lý: báo P3 ngay, P3 ghi đúng track thực tế; không xóa dòng hay gán sai track để lách. Checkpoint flags/holdout/submit báo lỗi này; Khoa xin hướng dẫn thầy.
- Rút kinh nghiệm: với calib_step chỉ cần 2–3 lượt (frame trước bước nhảy, frame sau bước nhảy, 1 camera đối chứng), chia cho xe đỗ và xe chạy, kiểm quỹ trước mỗi lượt.

### 5.3. Một lần tôi đổi ý khi thấy số liệu mới

- Giả thuyết ban đầu: ở T1 (frame 0) cả 3 camera khớp, tôi nghĩ calibration sequence_01 ổn.
- Số liệu mới và vị trí minh chứng: flags_01.csv báo calib_step cam03 1.10° từ frame 8; xem lại cam03 thấy lệch 19–29 px từ frame 8.
- Kết luận sau đó và lý do thay đổi: calibration cam03 đổi từ frame 8 (calib theo từng frame); frame 0 khớp là đúng nhưng không đại diện cả sequence, nên kiểm một frame đầu chưa đủ kết luận.

### 5.4. Dấu hiệu tôi tin nhất để phân biệt calibration và đồng bộ

- Số đo xe đỗ/xe chạy, camera, track và khoảng frame: sequence_01, cam03, frame 8–15: xe đỗ track 5 lệch ~29 px, xe chạy track 9 lệch 19–28 px, cùng chiều trái; frame 0–7 khớp ≤ 7 px; cam01 frame 10 khớp ≤ 6 px.
- Lập luận của tôi dựa trên số đo: xe đỗ lệch ngang xe chạy nên không phải đồng bộ (đồng bộ thì xe đỗ khớp, chỉ xe chạy lệch theo tốc độ); lệch xuất hiện đột ngột từ một frame rồi giữ, chỉ ở một camera → calibration cam03 (SNS).

## 6. Tự đánh giá và phối hợp

- Công việc hoàn thành tốt nhất, căn cứ: chọn ngưỡng từ phân bố 41 track; cả 4 track bất thường trong track_health đều bị gắn cờ, 2 cờ seq01 tôi duyệt đều đúng (calib_step cam03, size_drift track 3), seq02 không cờ và không có giá trị bất thường.
- Khó khăn, cách xử lý và hạn chế còn lại: (1) ở T1 chỉ kiểm frame 0 nên không thấy lệch cam03 bắt đầu từ frame 8, sau đó xem lại theo cờ; (2) khi duyệt calib_step tôi mở 8 tổ hợp frame/camera ở seq01, track 9 dùng 5 lượt, vượt mức 3 lượt/track; tôi báo trung thực cho P3, không gán sai track để lách quỹ; (3) ngưỡng moving_px 3.0 và size_cv 0.05 mới được kiểm trên 4 sequence, chưa đánh giá recall.
- Mức hoàn thành / tỷ lệ đóng góp do nhóm xác nhận (nếu dùng): chưa có xác nhận của nhóm; P5 tổng hợp.
- Công cụ AI đã dùng và cách tự kiểm lại trong phạm vi coach cho phép (hoặc “Không sử dụng”): Claude Code, trong phạm vi thầy cho phép (ghi tại KE_HOACH_NHOM.md mục 12). AI viết script phân tích, soạn nháp ngưỡng và báo cáo từ số liệu CSV; không đưa ảnh camera/CVAT vào AI. Tôi tự xem CVAT, đối chiếu lý do với CSV và chốt ngưỡng. Nhật ký chi tiết đã gửi riêng thầy.

## 7. Exit ticket — Tự trả lời đủ 3 câu

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời và giải thích: Nhiều khả năng là đồng bộ thời gian giữa camera và LiDAR (mã: lệch đồng bộ thời gian). Xe đỗ khớp chứng tỏ calibration đúng, vì nếu calibration sai thì xe đứng yên cũng lệch. Chỉ xe chạy lệch nghĩa là ảnh và point cloud được chụp ở hai thời điểm hơi khác nhau, nên xe đã đi thêm một đoạn. Trước khi chốt, cần kiểm điểm LiDAR có nằm gọn trong cuboid xe chạy không. Nếu điểm LiDAR lệch khỏi cuboid thì lỗi là cuboid gán sai vị trí, không phải đồng bộ.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để sequence 05 là lần kiểm tra độc lập. Nếu xem kết quả seq 05 rồi mới chỉnh ngưỡng, ngưỡng sẽ bị nắn cho vừa chính dữ liệu đó. Khi ấy số cờ bắt được hay bỏ sót không còn nói lên ngưỡng tốt hay không, và cũng không so được công bằng với các sequence khác.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Nguyên nhân thứ nhất: Nhảy ID (track switch). Cùng một track ID bị gán cho hai xe khác nhau ở hai frame liền nhau, nên tâm cuboid nhảy xa. 80 m/s là khoảng 288 km/h, không thể là xe con thật.
   - Nguyên nhân thứ hai: Cuboid đặt sai vị trí ở một frame. Xe vẫn đúng là xe đó, nhưng hộp ở frame đó bị kéo lệch, ví dụ keyframe gõ nhầm hoặc nội suy lỗi.
   - Lượt mở ảnh đề xuất và dấu hiệu để phân biệt: Mở ba frame quanh chỗ tốc độ nhảy (frame trước, frame bị cờ, frame sau) trên một camera thấy rõ xe, bật chế độ chỉ hiện hộp đang chọn.
     - Nếu là nhảy ID: sau cú nhảy, hộp bám sang một xe khác (khác màu, khác làn), còn xe cũ vẫn nằm ở chỗ cũ trên ảnh.
     - Nếu là cuboid đặt sai: trên ảnh xe đi liền mạch qua ba frame. Chỉ riêng frame bị cờ có hộp lệch khỏi thân xe, sang frame sau hộp lại khớp.

## 8. Xác nhận trước khi nộp

- [ ] Đã thay mọi dấu `...`, ghi trung thực việc thực hiện và việc chưa kiểm.
- [ ] Minh chứng đối chiếu được với kết quả nhóm, đủ thông tin sequence/frame/track/camera khi liên quan.
- [ ] Đã tự trả lời đủ 3 câu Exit ticket.
- [ ] Đã gửi phần đóng góp cho P5 và tự nộp URL fork chung trên LMS theo hướng dẫn.

Tham chiếu: [TEAM.md](../../TEAM.md), [báo cáo nhóm](group_report.md), [đề lab](../../ngay-27/lab-27.md), [rubric](../../RUBRIC.md), [quy định nộp](../../SUBMISSION.md).

