# Báo cáo cá nhân · Day 27 — Phạm Văn Hùng

> BẢN NHÁP (cập nhật 14/12/2026). Mục 1–4, 5.1 đã điền theo việc thực tế đến T2. Mục 5.2–5.4, 6 (một phần) và Exit ticket chờ T3–T5; Exit ticket do tôi tự trả lời.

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
| T3, trước khóa ngưỡng | Cùng P2/P3 kiểm cờ đúng/sai và sequence không có cờ; ghi điều chỉnh ngưỡng trước tag | ket-qua/check_report.md; thresholds.yaml | Đang chờ flags_01–04.csv từ Khoa |
| T3–T5 | Cùng P4 so xe đỗ/xe chạy để tách calibration và đồng bộ; bàn giao căn cứ cho QC | check_report.md; số đo px theo track/camera/frame | Chưa làm. Mới có số tổng theo track: chênh residual xe chạy − xe đỗ 0.1–0.85 px mỗi sequence |

Bàn giao đề xuất: Nhận bảng sức khỏe từ P2; bàn giao thresholds.yaml và lý do cho P2 trước phút 40; phối hợp P3/P4 xác nhận trước phút 80.

## 3. Nội dung trực tiếp thực hiện

- Ngưỡng do tôi đề xuất, giá trị cũ/mới, đơn vị và lý do từ phân bố (mẫu → nhóm):
  - `moving_px` 6.0 → 3.0 px: chênh residual xe chạy − xe đỗ theo sequence chỉ 0.1 / 0.5 / 0.85 / 0.5 px.
  - `yaw_jump_deg` 120 → 90°: 40/41 track bước nhảy yaw = 0°, duy nhất seq03/track 2 = 180°.
  - `v_max_car_ms` 50 → 30 m/s: tốc độ trung vị cao nhất 13.36 m/s (seq01/track 10).
  - Giữ `calib_min_frames` 3, `size_cv` 0.05, `no_support_frames` 3, `moving_speed_ms` 1.0 (nằm trong khoảng trống 0.75 → 6.77 m/s) và `calib_deg` 0.5.
- Số lượng track/sequence làm căn cứ; vị trí số liệu đối chiếu: 41 track trong ket-qua/track_health_01–04.csv; thống kê in bằng `python scripts/p1_phan_bo_nguong.py`. Track nổi bật: seq01/track 3 size_cv 0.111; seq03/track 2 yaw 180°; seq04/track 5 dài 9.5 m, residual 8.5 px; seq04/track 90 chỉ 8 frame, speed 0, không khớp detection 2D.
- Điều chỉnh sau khi gặp sequence sạch hoặc cờ sai trước tag: chờ flags_01–04.csv.
- Cách xác nhận giữ nguyên ngưỡng cho hold-out: chưa đến T4; sẽ đối chiếu thresholds.yaml tại tag lock-d27 với bản dùng chạy sequence 05.
- Người phối hợp và ranh giới phần việc của tôi: Khoa (P2) xuất track_health, chạy flags và checkpoint; tôi đọc phân bố, chọn ngưỡng và lý do. Kết quả duyệt cờ gửi Lượng (P3) ghi audit_log.csv, tôi không ghi trực tiếp.
- Phần chưa hoàn thành, lý do và việc cần làm tiếp: P1-04 đến P1-09, chờ flags; tiếp theo rà cờ theo luật, chỉnh ngưỡng trước tag nếu cần, cùng Toàn (P4) đo xe đỗ/xe chạy theo camera.

## 4. Minh chứng đóng góp

Ghi đúng tệp và dòng/khóa/track hoặc mã commit để kiểm lại; không đính kèm ảnh dữ liệu hay ảnh chụp CVAT. Không nhận phần việc của người khác thành đóng góp cá nhân.

| Công việc đã làm | Tệp / vị trí dòng hoặc khóa | Số đo hoặc thay đổi cụ thể | Commit / người đối chiếu |
| --- | --- | --- | --- |
| T1: quan sát seq01/frame 0 trên CVAT job 85 | TEAM.md mục Ghi nhận T1 | Xe đỗ track 2, xe chạy track 9; cam01/03/05 khớp; LiDAR trong cuboid (track 1, 2, 7, 9) | ecd61aa / Khoa |
| Script phân tích phân bố track_health | scripts/p1_phan_bo_nguong.py | In n, trung vị, phân vị, max, khoảng trống; đếm track vượt ngưỡng thử | 95748aa / Khoa |
| Chọn 6 ngưỡng có lý do | ket-qua/thresholds.yaml | moving_px 3.0, yaw_jump_deg 90, v_max_car_ms 30; còn lại giữ mẫu; calib_deg 0.5 | f1457aa / Khoa |

## 5. Ghi nhận học tập bắt buộc

### 5.1. Một ngưỡng tôi đề xuất hoặc tham gia thảo luận

- Tên tham số, giá trị, đơn vị: `yaw_jump_deg` = 90 độ.
- Phân bố/số lượng track làm căn cứ và tệp đối chiếu: cột max_yaw_jump_deg trong track_health_01–04.csv: 40/41 track = 0°, chỉ seq03/track 2 = 180° (track_health_03.csv).
- Ý kiến trực tiếp của tôi và kết quả nhóm thống nhất trước khóa: đặt 90° ở giữa khoảng trống 0 → 180 để bắt lật hướng mà không bắt xe rẽ; kết quả nhóm thống nhất: chờ rà cờ trước tag lock-d27.

### 5.2. Một cờ tôi đã xem trên CVAT

- Sequence / camera / track_id / frame hoặc khoảng frame: ...
- Luật gắn cờ, giá trị đo và ngưỡng đối chiếu: ...
- Lý do chọn mở ảnh; dòng audit_log.csv tương ứng: ...
- Quan sát, xác nhận đúng/sai và lý do: ...

### 5.3. Một lần tôi đổi ý khi thấy số liệu mới

- Giả thuyết ban đầu: ...
- Số liệu mới và vị trí minh chứng: ...
- Kết luận sau đó và lý do thay đổi: ...

### 5.4. Dấu hiệu tôi tin nhất để phân biệt calibration và đồng bộ

- Số đo xe đỗ/xe chạy, camera, track và khoảng frame: ...
- Lập luận của tôi dựa trên số đo: ...

## 6. Tự đánh giá và phối hợp

- Công việc hoàn thành tốt nhất, căn cứ: ...
- Khó khăn, cách xử lý và hạn chế còn lại: ...
- Mức hoàn thành / tỷ lệ đóng góp do nhóm xác nhận (nếu dùng): ...
- Công cụ AI đã dùng và cách tự kiểm lại trong phạm vi coach cho phép (hoặc “Không sử dụng”): Claude Code, trong phạm vi thầy cho phép (ghi tại KE_HOACH_NHOM.md mục 12). AI viết script phân tích, soạn nháp ngưỡng và báo cáo từ số liệu CSV; không đưa ảnh camera/CVAT vào AI. Tôi tự xem CVAT, đối chiếu lý do với CSV và chốt ngưỡng. Nhật ký chi tiết đã gửi riêng thầy.

## 7. Exit ticket — Tự trả lời đủ 3 câu

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời và giải thích: ...
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: ...
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Nguyên nhân thứ nhất: ...
   - Nguyên nhân thứ hai: ...
   - Lượt mở ảnh đề xuất và dấu hiệu để phân biệt: ...

## 8. Xác nhận trước khi nộp

- [ ] Đã thay mọi dấu `...`, ghi trung thực việc thực hiện và việc chưa kiểm.
- [ ] Minh chứng đối chiếu được với kết quả nhóm, đủ thông tin sequence/frame/track/camera khi liên quan.
- [ ] Đã tự trả lời đủ 3 câu Exit ticket.
- [ ] Đã gửi phần đóng góp cho P5 và tự nộp URL fork chung trên LMS theo hướng dẫn.

Tham chiếu: [TEAM.md](../../TEAM.md), [báo cáo nhóm](group_report.md), [đề lab](../../ngay-27/lab-27.md), [rubric](../../RUBRIC.md), [quy định nộp](../../SUBMISSION.md).

