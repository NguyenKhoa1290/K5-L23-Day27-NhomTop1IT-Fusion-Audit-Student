# Báo cáo cá nhân · Day 27 — Lê Đức Lượng

> MẪU CHƯA HOÀN THIỆN. Nhiệm vụ dưới đây là phân công đề xuất. Chỉ ghi hoàn thành khi có sản phẩm thật; thay mọi dấu `...` trước khi nộp. Mỗi người tự viết kết quả và Exit ticket.

## 1. Thông tin thành viên

- Họ tên: Lê Đức Lượng
- MSSV: 2A202603137
- Bí danh: P3
- Vai trò đề xuất: Trưởng nhật ký — quản lý lượt mở ảnh và tổng hợp xác nhận cờ.
- Email: haryluong1@gmail.com
- Tên nhóm / lớp: 168 / L2
- Ngày thực hành / nhánh A, B hoặc C: 14/12/2026 / A
- Vai trò thực tế nếu có thay đổi: Không đổi vai trò Trưởng nhật ký (P3); theo bố trí CVAT dùng chung tại ket-qua/cvat_setup.md, P3 phối hợp job 87 (sequence_03, frame task 40–59 → frame nguồn 0–19) thay vì dựng máy riêng.

## 2. Nhiệm vụ được giao và kết quả

| Mốc | Công việc đề xuất | Sản phẩm / bằng chứng cần có | Trạng thái và kết quả thực tế |
| --- | --- | --- | --- |
| T3–T4 | Là người duy nhất ghi audit_log.csv; ghi đủ seq/frame/track/cam/reviewer/reason/finding cho lượt mở ảnh | ket-qua/audit_log.csv | ... |
| T3–T4 | Theo dõi quỹ ≤ 30 lượt toàn nhóm, ≤ 10 lượt/sequence và ≤ 3 lượt/track; tránh đếm trùng ảnh đã mở | Bảng đếm từ audit_log.csv | ... |
| T3, trước phút 80 | Phối hợp xem ≥ 3 cờ mỗi luật hoặc tất cả nếu ít hơn; gửi kết quả đúng/sai cho P2 cập nhật cờ | Dòng audit_log.csv đối chiếu flags_01.csv đến flags_04.csv | ... |
| T3–T5 | Tổng hợp precision dạng đúng/đã xem và số đo xe đỗ/xe chạy do nhóm cung cấp; cập nhật lượt hold-out nếu có | ket-qua/check_report.md; audit_log.csv | ... |

Bàn giao đề xuất: Nhận reason/finding và số đo của người duyệt; gửi đúng/sai cho P2, số liệu precision/quỹ lượt cho P4/P5. Chỉ P3 ghi nhật ký chung.

## 3. Nội dung trực tiếp thực hiện

- Cách tính lượt và nhận biết ảnh đã mở theo sequence/frame/camera: ...
- Tổng lượt cả nhóm, theo từng sequence và track có số lượt lớn nhất: ...
- Số cờ đã xem/đúng/sai của từng luật; precision dạng phân số: ...
- Trường hợp thiếu/trùng nhật ký đã phát hiện và cách đối chiếu: ...
- Người phối hợp và ranh giới phần việc của tôi: ...
- Phần chưa hoàn thành, lý do và việc cần làm tiếp: ...

## 4. Minh chứng đóng góp

Ghi đúng tệp và dòng/khóa/track hoặc mã commit để kiểm lại; không đính kèm ảnh dữ liệu hay ảnh chụp CVAT. Không nhận phần việc của người khác thành đóng góp cá nhân.

| Công việc đã làm | Tệp / vị trí dòng hoặc khóa | Số đo hoặc thay đổi cụ thể | Commit / người đối chiếu |
| --- | --- | --- | --- |
| ... | ... | ... | ... |
| ... | ... | ... | ... |

## 5. Ghi nhận học tập bắt buộc

### 5.1. Một ngưỡng tôi đề xuất hoặc tham gia thảo luận

- Tên tham số, giá trị, đơn vị: ...
- Phân bố/số lượng track làm căn cứ và tệp đối chiếu: ...
- Ý kiến trực tiếp của tôi và kết quả nhóm thống nhất trước khóa: ...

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
- Công cụ AI đã dùng và cách tự kiểm lại trong phạm vi coach cho phép (hoặc “Không sử dụng”): ...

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

