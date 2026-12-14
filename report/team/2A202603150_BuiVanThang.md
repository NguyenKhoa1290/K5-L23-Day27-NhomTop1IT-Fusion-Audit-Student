# Báo cáo cá nhân · Day 27 — Bùi Văn Thắng

**Bản làm việc · 14/12/2026**. Phần tổng hợp dựa trên tài liệu nhóm đến `d67f9f8`. Các quan sát cá nhân, tự đánh giá và Exit ticket chờ P5 tự ghi.

## 1. Thông tin thành viên

- Họ tên: Bùi Văn Thắng
- MSSV: 2A202603150
- Bí danh: P5
- Email: thangbv04@gmail.com
- Nhóm 168 · Lớp L2 · Nhánh A · Ngày 14/12/2026
- Vai trò theo [TEAM.md](../../TEAM.md) là thư ký, hỗ trợ nhóm trưởng Nguyễn Đăng Khoa (P2) theo dõi tiến độ, tổng hợp báo cáo và chuẩn bị trình bày.

## 2. Nhiệm vụ được giao và kết quả

| Mốc | Mã việc | Kết quả có thể đối chiếu | Việc còn chờ |
| --- | --- | --- | --- |
| Trước lab và phút 15 | P5-01, P5-02 | Đã cập nhật email P5 tại `7df1a3f`. P1 ghi quan sát T1 ở job 85. | Xác nhận phân công và các mốc thực tế đã báo P2. |
| Phút 40, 80, 95 | P5-02, P5-03 | Đã tổng hợp 41 track, 6 ngưỡng, 8 cờ và số đo của P4. Đã đối chiếu 4 lượt của P3 với biên bản P2. | Chờ kết quả duyệt 8 cờ, bảng precision, tag và kết quả 05. |
| Trước phút 135 | P5-03, P5-04, P5-05, P5-08 | Bản nháp nhóm đã có 15 dòng QC theo P4 và 5 đường dẫn cá nhân. | Chờ kết luận cuối, xác nhận đóng góp, minh chứng cá nhân và Exit ticket. |
| Trước phút 135 và T6 | P5-06, P5-07, P5-09 | Bản nháp 5 trang dùng số đo và điều kiện P4 bàn giao tại `7052dc0`. | Cập nhật cờ đúng/sai và hold-out, gửi rà soát rồi xác nhận nộp. |

## 3. Phạm vi tổng hợp và đối chiếu

**Đối chiếu số liệu.** Bốn bảng sức khỏe có 10 + 10 + 10 + 11 = 41 track. Trong đó 40 track có 20 frame và một track có 8 frame, khớp 808 lần cuboid xuất hiện. Các tệp cờ có 2 + 0 + 4 + 2 = 8 dòng. Cờ `yaw_flip` thuộc hàm `size_drift`, nên sáu luật đăng ký có thể xuất bảy tên cờ khác nhau.

**Điểm cần làm rõ.** Phiếu QC của P4 có 16 lượt ghi nhận theo camera nhưng cả 8 cờ trong CSV của P2 chưa điền kết quả duyệt. Một track có thể xuất hiện trên nhiều camera. Bốn dòng nhật ký hiện có đều là lượt kiểm mẫu của sequence 02. Không dùng các lượt này để tính precision của 8 cờ thuộc sequence 01, 03 và 04. Sequence 02 không có cờ và có 5 cuboid trên job 86 khác nhãn nguồn tại frame 1. Vì vậy cần xác định đúng phiên bản nhãn trước khi bàn giao.

**Quỹ kiểm ảnh.** Các dòng 2–5 của `audit_log.csv` khớp frame, camera và track trong biên bản P2. Hai lượt của track 7 tại frame 1 dùng hai camera khác nhau. Track 8 và 10 mỗi track có một lượt. Tổng hiện tại là 4/30 lượt. Quỹ còn 26 lượt, trong đó sequence 05 được dùng tối đa 10 lượt.

**Kiểm tra chéo.** Tại sequence 03, cam05, hiệu hai trung vị trong frame 0–9 là 12,48 − 1,93 = 10,55 px. Script báo 8,0 px trên frame 0–11 vì lấy trung vị của các chênh lệch theo frame. Hai con số được giữ riêng kèm cách tính ở mục 7 của báo cáo nhóm.

- Phần trực tiếp thực hiện và người phối hợp, do P5 xác nhận: ...
- Mốc thực tế, nội dung đã báo P2 và phản hồi: ...
- Phần trình bày, câu hỏi chất vấn và tình trạng nộp LMS: ...

## 4. Minh chứng đóng góp

| Nội dung tổng hợp | Nguồn | Vị trí trong báo cáo nhóm | Tình trạng xác nhận |
| --- | --- | --- | --- |
| Ánh xạ job 85–88 | [Biên bản nhập, mục 1–2](../../ket-qua/cvat_setup.md), `37cfc3e` | Mục 3, 80 frame và 240 ảnh | Chờ P5 rà với P2 |
| Số lượng track và cuboid | Cùng bảng job, track 10 + 10 + 10 + 11, cuboid 200 + 200 + 200 + 208 | Mục 3, tổng 41 và 808 | Đã cộng lại từ biên bản bằng công cụ, chờ P5 kiểm |
| Kiểm phép chiếu theo frame | [CALIB-02, mục 6](../../ket-qua/cvat_setup.md), `10e7daa` | Mục 4, 240 cấu hình và 19.392 điểm đối chiếu | P1 đã ghi T1 tại `ecd61aa` |
| Đối chiếu cờ và phiếu QC | `342104c`, `ee866dc` | Mục 6–9, 8 cờ và 15 cặp camera × sequence | Chờ P2, P3 và P4 đối chiếu xác nhận |
| Kiểm tra cấu trúc trên bản sao | `ee866dc`, 11:26 GMT+7 | Mục 11, mã thoát team / thresholds / flags là 0 / 0 / 1 | Thiếu hai tệp của P3 tại thời điểm kiểm |
| Kiểm lại sau bàn giao P3 | `d67f9f8`, 11:35 GMT+7 | Mục 6 và 11, team / thresholds / flags trả 0 / 0 / 0, kiểm quỹ trả 0 | Bảng đúng/sai vẫn là mẫu, 8 cờ chờ duyệt |
| Cờ P5 trực tiếp duyệt và kết quả | ... | Mục 6, đối chiếu với P3 | Chưa có dòng mang reviewer P5 |
| Phần báo cáo và slide đã bàn giao | ... | ... | Chờ người nhận xác nhận |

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
- Codex hỗ trợ đọc đề, đối chiếu tài liệu P1–P4, tính lại số liệu, kiểm cấu trúc và soạn báo cáo cùng PDF nháp. Đầu vào của lượt này gồm tài liệu, mã nguồn và số liệu tổng hợp. Không đưa ảnh camera hay ảnh CVAT vào AI.
- P1 ghi tại mục 12 kế hoạch rằng thầy cho phép AI hỗ trợ soạn báo cáo. P5 cần rà lại tổng theo từng job, ánh xạ frame và số đo trong CSV.
- Cách P5 đã trực tiếp kiểm lại và điều chỉnh nội dung: ...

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
- [ ] Đã tổng hợp đóng góp, gửi báo cáo/slide cho P2 cùng nhóm rà soát và tự nộp URL fork chung trên LMS theo hướng dẫn.

Tham chiếu: [TEAM.md](../../TEAM.md), [báo cáo nhóm](group_report.md), [đề lab](../../ngay-27/lab-27.md), [rubric](../../RUBRIC.md), [quy định nộp](../../SUBMISSION.md).
