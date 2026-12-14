# Bàn giao cờ tự động · P2 → P1/P3/P4

## Cập nhật cuối từ P3 — 14/12/2026 12:09:45 GMT+7

- Đã đồng bộ **9c5129a** và đối chiếu `audit_log.csv` dòng **17**: P3 xác nhận đầu hộp track2 lật 180° giữa f5 và f7 trên Job87.
- Đã cập nhật cờ `seq03 / yaw_flip / track2 / f6–9` thành **checked=yes, correct=yes**. Tổng **8/8 cờ đúng**, 0 cờ sai; theo seq01–04 là **2/0/4/2**. AI chỉ cập nhật theo bàn giao, không xem ảnh mới.
- Nhật ký **18/30 dòng**, seq01–04 = **8/4/4/2**; seq01/track9 = **5/3 lượt**, vượt2. Giữ nguyên audit_log/check_report của P3.
- `python -m labkit --checkpoint flags` trả **1** lúc **14/12/2026 12:09:45 GMT+7**, đúng một lỗi: `audit_log.csv: sequence_01 track 9 dùng 5 lượt (tối đa 3)`.
- YAML giữ nguyên tại **f1457aa**, Git blob **afc9b8fa8db214f3163ba7df8626c3510f06b4bc**. **Chưa tạo/push lock-d27**: điều kiện checkpoint đạt trước tag theo `CHECKPOINTS.md` và G-T3-07 chưa đáp ứng. Cần nhóm/coach chốt cách xử lý vi phạm; không xóa lượt, đổi track hoặc sửa checker để vượt kiểm tra.
- Seq05 **chưa chạy**, chưa có dữ liệu hoặc `flags_holdout.csv`. Quỹ tổng còn **12**, nhưng seq05 vẫn **≤10 lượt**, **≤3/track**.
- Minh chứng cục bộ: `local/p2_final_flags_check.json`; số liệu mới cho P5 tại [p2_status_handoff.md](p2_status_handoff.md). Các mục dưới là lịch sử trước lần cập nhật này.

- Người phụ trách: Nguyễn Đăng Khoa — 2A202603168 (P2); Codex hỗ trợ chạy theo bàn giao ngưỡng P1 do Khoa gửi.
- Hoàn thành: **14/12/2026 11:14:55 GMT+7**.
- Đầu vào: `data/sequence_01` đến `sequence_04`, nhãn nguồn và `ket-qua/thresholds.yaml` do P1 bàn giao. Không lấy các thay đổi cuboid trên CVAT ghi đè dữ liệu nguồn.
- Checkpoint `python -m labkit --checkpoint thresholds`: **mã thoát 0**. Kết quả này xác nhận cấu trúc hồ sơ, không thay thế đánh giá nội dung.
- Giữ nguyên tệp ngưỡng trong cả 4 lần chạy; SHA-256: `3d033cc90b6add9cdf44c65fa0905a2a9472d53585fc351f919a1d7972237f41`.
- Cả 4 lệnh xuất cờ đều trả **0**. CSV đúng 10 cột; `checked/correct` để trống, chưa xác nhận đúng/sai.

## 1. Kết quả xuất tệp

**Cập nhật sau f4916f1 (14/12/2026 khoảng 11:58 GMT+7):** Toàn đã xác nhận trực tiếp 2 cờ seq04, P2 cập nhật flags_04.csv yes/yes. Tổng hiện tại **7 cờ đúng đã xác nhận / 1 cờ yaw_flip chờ**, xem [bàn giao P2 cho P5](p2_status_handoff.md). Các bảng “0 đã xác nhận” và danh sách “chờ” bên dưới giữ như snapshot ban đầu lúc xuất cờ.

**Cập nhật P3 đợt 1 (14/12/2026, sau 11:51 GMT+7):** đã nhập checked=yes/correct=yes cho 2 cờ seq01 và 3 cờ seq03 theo bàn giao qua Khoa; tổng 5/8 cờ đúng, còn 3 chờ. Bảng/danh sách “chờ” bên dưới phản ánh thời điểm xuất cờ ban đầu; trạng thái mới nhất và các điểm chặn khóa xem [p2_lock_readiness.md](p2_lock_readiness.md). Không chạy lại để ghi đè xác nhận này.

| Sequence | Tệp | Cờ tự động | Đã xác nhận theo ngưỡng nhóm |
| --- | --- | --- | --- |
| 01 | [flags_01.csv](flags_01.csv) | 2 | 0 |
| 02 | [flags_02.csv](flags_02.csv) | 0 | Không có cờ để đánh đúng/sai |
| 03 | [flags_03.csv](flags_03.csv) | 4 | 0 |
| 04 | [flags_04.csv](flags_04.csv) | 2 | 0 |
| Tổng | 4 tệp | 8 | 0 |

flags_02.csv chỉ có dòng tiêu đề là kết quả hợp lệ cho lần chạy này, không phải lỗi xuất tệp. Sequence không có cờ vẫn cần được nhắc trong check_report.md để kiểm khả năng ngưỡng quá lỏng.

## 2. Danh sách cần xác nhận

Các dòng dưới là phát hiện của script, chưa được gán thành lỗi đã xác nhận hoặc mã nguyên nhân cuối. Frame nguồn luôn tính trong từng sequence 0–19; frame task là ánh xạ dùng cho task 66.

| Seq / job | Camera | Track | Frame nguồn | Frame task | Luật / giá trị báo | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- |
| 01 / 85 | cam03 | Theo camera | 8–19 | 8–19 | calib_step: 1.10 deg | Chờ xác nhận |
| 01 / 85 | Chọn camera phù hợp | 3 | 10–19 | 10–19 | size_drift: 25% so với đầu track | Chờ xác nhận |
| 03 / 87 | cam05 | Theo camera | 0–11 | 40–51 | moving_only: moving−static 8.0 px | Chờ xác nhận |
| 03 / 87 | Chọn camera phù hợp | 2 | 6–9 | 46–49 | yaw_flip: bước nhảy hướng vượt ngưỡng | Chờ xác nhận |
| 03 / 87 | Chọn camera phù hợp | 4 | 11–12 | 51–52 | implied_speed: 84 m/s | Chờ xác nhận |
| 03 / 87 | Chọn camera phù hợp | 6 | 11–12 | 51–52 | implied_speed: 84 m/s | Chờ xác nhận |
| 04 / 88 | Chọn camera phù hợp | 5 | 0–19 | 60–79 | size_plausible: l=9.50, w=1.77, h=1.50 m | Chờ xác nhận |
| 04 / 88 | Chọn camera phù hợp | 90 | 4–11 | 64–71 | no_support: dưới 10 điểm | Chờ xác nhận |

yaw_flip được phát ra trong hàm luật size_drift của script; nhóm vẫn đang dùng 6 luật đăng ký của nhánh A. Những cờ không có camera trong CSV cần chọn camera nhìn thấy đối tượng trước khi dùng lượt ảnh. Cờ theo camera cần gắn track cụ thể khi lập dòng audit_log.

## 3. Bàn giao tiếp theo

- **P1 — Hùng:** rà lại ngưỡng khi có cờ đúng/sai và sequence không có cờ. Nếu đổi ngưỡng trước khóa, ghi lý do và phối hợp P2 xuất lại; không tự làm mất kết quả xác nhận đã có.
- **P3 — Lượng:** nhận 8 cờ để lập ưu tiên duyệt, quản lý lượt, ghi audit_log.csv và check_report.md. Nhận thêm 4 lượt AI hỗ trợ sequence_02 từ [báo cáo kiểm mẫu P2](p2_seq02_review.md), kiểm trùng trước khi gộp vào quỹ.
- **P2 — Khoa:** chỉ cập nhật checked/correct sau khi nhận xác nhận từ P3/nhóm. P2-04 chưa hoàn thành toàn bộ vì còn phần xác nhận này.
- **P4 — Toàn:** dùng bằng chứng đã xác nhận để gán mã nguyên nhân và QC; không lấy các dòng tự động làm kết luận Rework trực tiếp.

Chưa tạo/push tag lock-d27, chưa chạy sequence_05. Cần hoàn thiện xác nhận, nhật ký và check_report trước khi khóa theo đề.

Minh chứng lệnh và mã thoát cục bộ: `local/p2_thresholds_flags_run.json` (không chứa dữ liệu ảnh hoặc mật khẩu). Kết quả chính thức để bàn giao là 4 CSV và tệp ngưỡng trong ket-qua/.
