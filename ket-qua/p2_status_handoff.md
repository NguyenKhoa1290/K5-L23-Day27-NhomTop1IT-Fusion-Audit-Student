# Đầu vào P2 bàn giao P5 — báo cáo và slide

## Cập nhật xử lý vi phạm quỹ — 2026-12-14T16:07:05+07:00

Khoa truyền đạt thầy giao nhóm tự thống nhất; đã ghi [biên bản giải trình](giai_trinh_vi_pham_quy.md) theo yêu cầu Khoa. Phương án: giữ nguyên5 lượt thật của seq01/track9 (trần3), công bố quỹ không đạt, tự đánh giá bảo thủ0/4 riêng phần quỹ; hoàn thiện hồ sơ kèm giải trình. **Không còn chờ thầy để tiếp tục các việc khác**, nhưng không tự nhận thầy đã duyệt điểm/miễn giới hạn hoặc checker đạt. Gate ngân sách vẫn không đạt; giữ tagf71bfcb và ngưỡngf1457aa.

Submit kiểm lại trả1 với3 lỗi: quỹ5/3 và placeholder trong báo cáo Lượng/Thắng. P3 cần nhận4 lượt kiểm định seq05 rồi cập nhật nhật ký/precision; P2 cập nhật cột xác nhận theo bàn giao; P4/P5 chốt hồ sơ. Các đoạn “chờ coach xử lý” bên dưới là lịch sử trước chỉ đạo mới này.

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

## 2. Kết quả khóa và lần chạy duy nhất — 2026-12-14T12:20:57+07:00

- Tag **lock-d27** đã push, trỏ commit **f71bfcb99cf80ff516ef2f2d9e83e52b9b993375**; đã đối chiếu commit remote trước khi chạy. Chú thích tag ghi rõ lỗi ngân sách còn tồn tại. Ngưỡng giữ nguyên P1 tạif1457aa.
- Seq05 chạy **đúng1 lần**, từ **2026-12-14T12:19:42+07:00** đến **2026-12-14T12:19:43+07:00**, lệnh xuất cờ **mã0**. SHA-256 YAML trước/sau đều **3d033cc90b6add9cdf44c65fa0905a2a9472d53585fc351f919a1d7972237f41**.
- `flags_holdout.csv` có **3 cờ tự động**, chưa kiểm bằng mắt; giữ trống checked/correct:

| Luật | Camera / track | Frame nguồn | Giá trị | Trạng thái |
| --- | --- | --- | --- | --- |
| calib_step | cam01 | 12–19 | 0.75 deg | Chưa xác nhận |
| implied_speed | track3 | 14–15 | 95 m/s | Chưa xác nhận |
| implied_speed | track8 | 14–15 | 91 m/s | Chưa xác nhận |

- SHA-256 CSV: **ce6487f69e9eca6cb0b5c95f2936fe99d534343726dd9d67a7030a9a00c18b9f**. Không chạy lại/ghi đè tệp, không đổi tag hoặc chỉnh ngưỡng sau khi thấy hold-out.
- `python -m labkit --checkpoint holdout` trả **1**, chỉ lỗi cũ `audit_log.csv: sequence_01 track 9 dùng 5 lượt (tối đa 3)`. Không ghi checkpoint đạt. Nhật ký vẫn18/30; chưa phát sinh lượt ảnh mới; quỹ tổng còn12 nhưng seq05 tối đa10 và mỗi track tối đa3.
- **P4/Toàn:** nhận CSV để kiểm định và chốt3 dòng seq05 trong QC/decision; các cờ chưa xác nhận không tự chuyển thành lỗi chắc chắn. **P3/Lượng:** giữ đầu mối ghi audit nếu mở ảnh và tính precision sau xác nhận. **P5/Thắng:** slide4 có thể ghi “Seq05:3 cờ tự động, chưa duyệt; chạy1 lần sau tag f71bfcb; checkpoint còn lỗi ngân sách seq01/t9”.
- Không sửa audit_log, check_report, qc6 hoặc decision của người khác. Vi phạm5/3 vẫn cần nhóm/coach xử lý; chỉ đạo tiếp tục tag/chạy không đồng nghĩa coach đã miễn vi phạm.
- Nhật ký cục bộ: `local/p2_holdout_execution.json` (ghi trước khi gọi lệnh, kết quả và hash); không chứa ảnh/mật khẩu. Những nội dung chưa khóa/chưa chạy bên dưới là lịch sử trước lần cập nhật này.

## 3. Hồ sơ cá nhân

Báo cáo P2 đã cập nhật kết quả thực tế. Phần tự đánh giá chưa có ý Khoa vẫn chờ; Exit ticket ghi đúng nguồn ý Khoa và phần AI hỗ trợ. P2-06 xong phần tạo/push tag, G-T3-07/P2-05 chưa đạt checkpoint; P2-07 còn phần kiểm định/đối chiếu theo quỹ.
