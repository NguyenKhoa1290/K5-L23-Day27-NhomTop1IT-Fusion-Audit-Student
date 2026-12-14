# P2 — Nhật ký khóa và chạy hold-out

## Kết quả khóa và lần chạy duy nhất — 2026-12-14T12:20:57+07:00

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

- Thành viên: Nguyễn Đăng Khoa — 2A202603168 (P2); Codex thực hiện theo yêu cầu mới của Khoa.
- Chuẩn bị lúc: **2026-12-14T12:19:01+07:00**; chưa có lần chạy seq05, chưa có flags_holdout.csv hoặc tag local/remote khi kiểm.
- Ngưỡng giữ nguyên **f1457aa**, Git blob **afc9b8fa8db214f3163ba7df8626c3510f06b4bc**. Seq01–04 đã xác nhận đủ8/8 cờ.
- Checkpoint flags trước khóa: **mã1**, lỗi `sequence_01 track 9 dùng 5 lượt (tối đa 3)`. Khoa yêu cầu tiếp tục gắn tag/chạy sau khi được báo lỗi; không xem đây là checkpoint đạt hoặc coach đã miễn vi phạm.
- Dự kiến tạo tag trên commit chứa nhật ký chuẩn bị này; chỉ giải nén và chạy seq05 khi đối chiếu tag remote trùng commit local.
- File đầu vào sẵn có: `day27_holdout_seq05.zip` tại gốc repo, đang được Git ignore. Chưa đọc dữ liệu hold-out ở bước chuẩn bị.
- Lệnh duy nhất sẽ chạy: `python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv`.
- Không chạy lại nếu lệnh lỗi, không ghi đè output, không đổi tag. Kết quả cờ ban đầu chưa được kiểm bằng mắt; P3 giữ nhật ký, P4 giữ QC/decision.

Kết quả thực hiện sẽ bổ sung sau; phần này chưa xác nhận chạy thành công.
