# Đầu vào P2 bàn giao P5 — báo cáo và slide

Cập nhật **14/12/2026 12:09:45 GMT+7**, sau bàn giao P3 tại **9c5129a**. Phụ trách: **Nguyễn Đăng Khoa — 2A202603168 (P2)**; Codex hỗ trợ đối chiếu CSV/checkpoint/tài liệu, không xem ảnh mới.

## 1. Kết quả xác nhận

| Sequence | Cờ tự động | Đã xem | Đúng | Sai | Nguồn |
| --- | ---: | ---: | ---: | ---: | --- |
| 01 | 2 | 2 | 2 | 0 | P1/P3: calib_step cam03, size_drift t3 |
| 02 | 0 | 0 | 0 | 0 | Không có cờ; 4 lượt kiểm mẫu chưa xác nhận lỗi, không tính vào precision |
| 03 | 4 | 4 | 4 | 0 | P3: moving_only cam05, implied_speed t4/t6, yaw_flip t2 |
| 04 | 2 | 2 | 2 | 0 | P4: size_plausible t5, no_support t90 |
| **Tổng** | **8** | **8** | **8** | **0** | **Precision 8/8 trên các cờ đã duyệt** |

Đã đủ `checked=yes, correct=yes` trong flags01/03/04; flags02 hợp lệ với0 cờ. Cờ cuối yaw_flip t2 f6–9 căn cứ audit_log dòng17: P3 thấy đầu hộp lật180° giữa f5 và f7 trên Job87. Precision từng luật và số đo xe đỗ/xe chạy lấy từ [check_report.md](check_report.md) của P3. 8/8 không phải recall hoặc bằng chứng toàn bộ dữ liệu sạch.

Ví dụ cờ đúng cho slide: calib_step seq01/cam03/f8–19 (xe đỗ t5 ~29px, xe chạy t9 19–28px cùng lệch trái; cam01 ≤6px); moving_only seq03/cam05 (xe đỗ t3 khớp, xe chạy t8 lệch tại f5); yaw_flip seq03/t2; hộp dài9.50m seq04/t5 và box ma t90. Chưa có cờ được xác nhận sai; không dựng ví dụ cờ sai.

## 2. Ngưỡng, ngân sách và mốc khóa

- Ngưỡng P1 giữ nguyên tại **f1457aa**; Git blob **afc9b8fa8db214f3163ba7df8626c3510f06b4bc**; `calib_deg: 0.5`.
- Audit **18/30 dòng**, seq01–04 = **8/4/4/2**. Quỹ tổng còn **12**, nhưng seq05 vẫn **≤10 lượt**, mỗi track **≤3**. Hai dòng seq04 ghi hai cờ xem cùng ảnh, giữ nguyên bản P3 bàn giao.
- Seq01/track9 **5/3**, vượt2 lượt. Checkpoint `python -m labkit --checkpoint flags` trả **1** lúc **14/12/2026 12:09:45 GMT+7**, đúng lỗi vượt trần này. Kết quả0 trên snapshot nhật ký4 dòng cũ đã được thay bằng kết quả kiểm mới.
- **Chưa có commit/tag khóa lock-d27 đã push.** Điều kiện checkpoint đạt trước tag tại CHECKPOINTS.md và G-T3-07 chưa đáp ứng; cần nhóm/coach xác định cách xử lý vi phạm đã xảy ra. Giữ nguyên nhật ký và checker.
- **Hold-out chưa chạy**, chưa có dữ liệu sequence05 hoặc flags_holdout.csv. Không ghi “0 cờ hold-out”.

Dòng slide4: **“Sequence05 chưa chạy; mốc khóa đang chờ xử lý lỗi vượt lượt seq01/track9.”** Xem [tình trạng khóa](p2_lock_readiness.md) và [slide1](slide1_thresholds_handoff.md).

## 3. Bàn giao tiếp

- P3: đã nhận đủ audit/check_report và xác nhận cuối ở9c5129a; P2 không sửa hai tệp P3 giữ.
- P4: dùng bảng8/8 cho QC seq01–04; bổ sung seq05 khi có kết quả hợp lệ.
- P5: dùng số8/8 và precision từng luật từ check_report; ghi rõ vi phạm5/3 và trạng thái chưa khóa/chưa hold-out.
- P2: **P2-04 hoàn tất**; P2-05/P2-06 còn chặn ở checkpoint ngân sách. [Báo cáo P2](../report/team/2A202603168_NguyenDangKhoa.md) đã cập nhật kỹ thuật; phần tự đánh giá chưa có ý Khoa vẫn chờ. Exit ticket ghi đúng nguồn ý Khoa và phần AI hỗ trợ theo yêu cầu.

Minh chứng cục bộ: `local/p2_final_flags_check.json` ghi lệnh/mã thoát, thống kê CSV, Git blob ngưỡng và tình trạng tag/hold-out.
