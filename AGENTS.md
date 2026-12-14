# Hướng dẫn dành cho AI làm việc trong repo

## Phong cách và căn cứ

- Giao tiếp bằng tiếng Việt, chuyên nghiệp, ngắn gọn; hạn chế biểu tượng cảm xúc và lời khen không cần thiết.
- Người dùng là lập trình viên fullstack. Giải thích kỹ thuật ở mức cần thiết và tóm tắt việc đã làm sau khi hoàn tất.
- Chỉ kết luận từ tài liệu, mã nguồn và kết quả thực tế có thể đối chiếu. Không bịa số liệu, thao tác, kết quả kiểm tra hoặc đóng góp cá nhân.

## Kế hoạch bắt buộc

1. Trước khi nhận việc, đọc [KE_HOACH_NHOM.md](KE_HOACH_NHOM.md), [TEAM.md](TEAM.md) và các tài liệu căn cứ liên quan tới nhiệm vụ. Nguyễn Đăng Khoa — 2A202603168 (P2) là nhóm trưởng.
2. Tuân theo kế hoạch tổng, kế hoạch cá nhân, thứ tự phụ thuộc và quy tắc cập nhật trong KE_HOACH_NHOM.md. Đây là nơi theo dõi tiến độ chính; không tạo một checklist tiến độ riêng thay thế.
3. Xác định thành viên đang được hỗ trợ và mã nhiệm vụ được giao. Trước khi sửa sản phẩm chung, cập nhật bảng nhận việc trong kế hoạch; không đồng thời sửa tệp đã có người/AI nhận mà chưa phối hợp.
4. Chỉ đổi `- [ ]` thành `- [x]` khi đạt điều kiện hoàn thành và có bản ghi minh chứng: mã việc, người/AI thực hiện, thời điểm GMT+7, tệp/vị trí, kiểm tra thực tế, người nhận bàn giao. Không tick chỉ vì đã tạo mẫu, viết mã hoặc dự định chạy.
5. Việc chưa làm xong hoặc bị chặn phải để `[ ]`, ghi rõ trạng thái, lý do và bước tiếp theo. Nếu kết quả bị sửa hoặc minh chứng không còn đúng, mở lại ô và ghi lý do; không xóa lịch sử của người khác.
6. Chỉ tick kế hoạch tổng khi sản phẩm liên quan đã được đối chiếu. Không suy ra toàn chặng hoàn thành chỉ từ một nhiệm vụ cá nhân.
7. Không tự đổi vai trò, chọn nhánh, chuyển chủ nhiệm vụ hoặc thay yêu cầu bài tập. Nếu có chỉ đạo mới của người dùng/nhóm trưởng, cập nhật đồng bộ kế hoạch, TEAM.md và báo cáo liên quan. Không cần hỏi lại cho thao tác thường lệ đã được giao.

## Ràng buộc của bài tập

- Tuân thủ [RULES.md](RULES.md), [SUBMISSION.md](SUBMISSION.md), [RUBRIC.md](RUBRIC.md) và [ngay-27/lab-27.md](ngay-27/lab-27.md). Kế hoạch tổ chức công việc, không thay đổi tiêu chí chấm.
- AI hỗ trợ mã nguồn, số liệu và soạn thảo trong phạm vi coach cho phép; không đưa ảnh camera/ảnh chụp CVAT vào AI. Ghi công cụ AI và cách con người kiểm lại trong nhật ký sử dụng AI của kế hoạch và báo cáo liên quan.
- P3 là đầu mối duy nhất ghi audit_log.csv. AI hỗ trợ thành viên khác gửi kết quả cho P3, không tự ghi nhật ký chung hoặc bịa quan sát CVAT.
- Giữ `calib_deg: 0.5`; quỹ mở ảnh ≤ 30 toàn nhóm, ≤ 10/sequence, ≤ 3/track. Ghi theo đúng cách đếm trong đề.
- Không chạy sequence 05 trước `lock-d27`; chỉ chạy đúng một lần với ngưỡng đã khóa. Kiểm nhật ký thực hiện trước khi chạy để tránh AI khác chạy trùng. Không ghi đè flags_holdout.csv hoặc sửa tag để che việc chạy lại.
- Không sửa bộ checkpoint, tiêu chí chấm hoặc quy định để bài đạt kiểm tra; không tick kiểm tra thành công nếu lệnh chưa chạy hoặc trả lỗi.
- Không commit dữ liệu, ảnh, zip task, mật khẩu hoặc API key. Không ghi đè phần đang làm của người khác, không reset/xóa thay đổi hoặc viết lại lịch sử Git để đồng bộ checklist.
- Báo cáo cá nhân phản ánh việc thực tế của người đó; 3 câu Exit ticket do từng thành viên tự trả lời. AI có thể giải thích và rà soát, không tự nhận là thành viên đã xem ảnh/thực hiện thao tác.

## Khi kết thúc một lượt làm việc

- Cập nhật nhiệm vụ, minh chứng, nhận việc/bàn giao và việc còn vướng trong KE_HOACH_NHOM.md.
- Tóm tắt ngắn: mã việc đã xong, tệp đã sửa, kiểm tra đã chạy, mục còn chờ. Không tự bắt đầu các chặng lab chỉ vì kế hoạch đã được tạo.
