# P2 — Nhật ký khóa và chạy hold-out

- Thành viên: Nguyễn Đăng Khoa — 2A202603168 (P2); Codex thực hiện theo yêu cầu mới của Khoa.
- Chuẩn bị lúc: **2026-12-14T12:19:01+07:00**; chưa có lần chạy seq05, chưa có flags_holdout.csv hoặc tag local/remote khi kiểm.
- Ngưỡng giữ nguyên **f1457aa**, Git blob **afc9b8fa8db214f3163ba7df8626c3510f06b4bc**. Seq01–04 đã xác nhận đủ8/8 cờ.
- Checkpoint flags trước khóa: **mã1**, lỗi `sequence_01 track 9 dùng 5 lượt (tối đa 3)`. Khoa yêu cầu tiếp tục gắn tag/chạy sau khi được báo lỗi; không xem đây là checkpoint đạt hoặc coach đã miễn vi phạm.
- Dự kiến tạo tag trên commit chứa nhật ký chuẩn bị này; chỉ giải nén và chạy seq05 khi đối chiếu tag remote trùng commit local.
- File đầu vào sẵn có: `day27_holdout_seq05.zip` tại gốc repo, đang được Git ignore. Chưa đọc dữ liệu hold-out ở bước chuẩn bị.
- Lệnh duy nhất sẽ chạy: `python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv`.
- Không chạy lại nếu lệnh lỗi, không ghi đè output, không đổi tag. Kết quả cờ ban đầu chưa được kiểm bằng mắt; P3 giữ nhật ký, P4 giữ QC/decision.

Kết quả thực hiện sẽ bổ sung sau; phần này chưa xác nhận chạy thành công.
