# Đầu vào P2 bàn giao P5 — báo cáo và slide

Cập nhật theo repo sau commit **f4916f1** và xác nhận của Khoa trong phiên, ngày 14/12/2026 khoảng **11:58 GMT+7**. Phụ trách: Nguyễn Đăng Khoa — 2A202603168; Codex hỗ trợ đối chiếu và cập nhật.

## 1. Cờ và bằng chứng đã có

| Sequence | Cờ tự động | Đã xác nhận đúng | Chờ xác nhận | Nguồn xác nhận |
| --- | --- | --- | --- | --- |
| 01 | 2 | 2 | 0 | P1/P3 bàn giao qua Khoa: calib_step cam03, size_drift t3 |
| 02 | 0 | 0 | 0 | Không có cờ; 4 lượt AI kiểm mẫu chưa xác nhận lỗi, xem p2_seq02_review.md |
| 03 | 4 | 3 | 1 | P3: moving_only cam05, implied_speed t4/t6; yaw_flip t2 f6–9 còn chờ |
| 04 | 2 | 2 | 0 | Toàn trực tiếp xác nhận ở job88/task frame64; báo cáo cá nhân mục5.2 tại f4916f1 |
| Tổng | 8 | 7 | 1 | 7 đúng/7 đã xác nhận, không ghi thành 8/8 |

Đã cập nhật checked=yes/correct=yes cho 7 cờ trong flags_01/03/04.csv. P2 không sửa audit_log.csv hoặc check_report.md của P3; các chỉ số precision chính thức và tổng lượt do P3 chốt từ nhật ký.

Ví dụ cho slide 2/3/5:

- Cờ đúng calibration: seq01/cam03/f8–19; P1 thấy xe đỗ t5 lệch khoảng 29 px, xe chạy t9 khoảng 19–28 px cùng phía, cam01 vẫn khớp ≤6 px.
- Cờ đúng đồng bộ: seq03/cam05; P3 tại f5 thấy xe đỗ t3 khớp và xe chạy t8 lệch.
- Cờ đúng nhãn/box ma: Toàn xác nhận seq04/t5 dài 9.50 m vươn khỏi thân xe và t90 không có vật thể/điểm LiDAR tại frame nguồn4.
- Chưa có cờ được xác nhận sai trong 7 cờ đã duyệt. Không dựng ví dụ cờ sai; ghi rõ phần còn chờ hoặc chọn ví dụ chưa đủ bằng chứng với nhãn phù hợp.

## 2. Ngưỡng, tag và hold-out

- Ngưỡng P1: **f1457aa**, giữ nguyên YAML; Git blob **afc9b8fa8db214f3163ba7df8626c3510f06b4bc**. Không dùng mã này thay mã commit mà tag lock-d27 trỏ tới.
- **Commit khóa ngưỡng: chưa có** — chưa thấy tag lock-d27 local hoặc remote trong lần kiểm này. Nguyên nhân và báo cáo ngân sách tại [p2_lock_readiness.md](p2_lock_readiness.md).
- **Hold-out: chưa chạy**, chưa có data/sequence_05 hoặc flags_holdout.csv trong workspace. Không ghi “0 cờ hold-out”, vì chưa có lần chạy nào.
- Checkpoint flags trên snapshot đang đồng bộ trả 0, nhưng audit mới chỉ có 4 dòng seq02; không phản ánh P3 báo 15 lượt và seq01/t9 5/3. Cần nhật ký thật và xử lý vi phạm trước khi xác nhận sẵn sàng khóa theo kế hoạch.

Đề xuất dòng slide 4 hiện tại: **“Sequence 05 chưa chạy — đang chờ hoàn tất mốc khóa và dữ liệu hold-out.”** Sau khi chạy hợp lệ, P2 bàn giao mã commit khóa, thời điểm/lệnh duy nhất, CSV và kết quả checkpoint để P5 thay dòng này.

## 3. Báo cáo cá nhân P2

- Phần kỹ thuật, minh chứng, trạng thái 7/8 cờ và việc chờ đã cập nhật trong [báo cáo P2](../report/team/2A202603168_NguyenDangKhoa.md).
- Khoa đã cung cấp ý câu 1 và 3 của Exit ticket, yêu cầu AI hỗ trợ viết câu 2; bản báo cáo ghi rõ cách AI rà soát/diễn đạt, không nhận quan sát của P1/P3/P4 thành thao tác trực tiếp của Khoa.
- Các phần trải nghiệm/ý kiến cá nhân chưa được Khoa cung cấp vẫn để chờ bổ sung; chưa tick toàn bộ hồ sơ cá nhân hoàn tất.

## 4. Đầu việc cần nhận tiếp

- P3: kết luận yaw_flip, nhật ký thực tế và precision theo luật; giữ trung thực vi phạm lượt; gộp xác nhận mới của Toàn.
- P4: đọc flags_04 đã cập nhật để chốt phần thực hành, sau đó bổ sung seq05 vào QC/decision khi có kết quả hợp lệ.
- P5: dùng bảng 7/8 ở trên cho bản nháp, ghi rõ trạng thái khóa/hold-out; slide1 đã có tại [slide1_thresholds_handoff.md](slide1_thresholds_handoff.md).
- P2: nhận các đầu vào trên để hoàn thành xác nhận, mốc khóa và lần chạy seq05 duy nhất; không chạy trước hoặc ghi đè kết quả hold-out.

Minh chứng cục bộ: local/p2_status_handoff_check.json (nguồn commit P4, thống kê cờ, kết quả checkpoint và kiểm sự hiện diện của tag/dữ liệu).
