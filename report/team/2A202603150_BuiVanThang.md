# Báo cáo cá nhân · Day 27 — Bùi Văn Thắng

**Bản làm việc · 14/12/2026**. Phần tổng hợp dựa trên tài liệu nhóm đến `a001364`. Các quan sát cá nhân, tự đánh giá và Exit ticket chờ P5 tự ghi.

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
| Phút 40, 80, 95 | P5-02, P5-03 | Đã tổng hợp 41 track, 6 luật, 8 cờ đúng trên 01–04 và 3 cờ chưa duyệt trên 05. | Chờ hướng dẫn xử lý vượt quỹ ảnh. |
| Trước phút 135 | P5-03, P5-04, P5-05, P5-08 | Có 15 dòng QC và 5 báo cáo cá nhân. P1 và P4 đã điền đủ 3 câu Exit ticket. P2 có bản trả lời chờ xác nhận. | Chờ kết luận cuối, xác nhận đóng góp, minh chứng cá nhân và Exit ticket. |
| Trước phút 135 và T6 | P5-06, P5-07, P5-09 | Đã xuất [PDF 5 trang](../../ket-qua/present.pdf) và kiểm bố cục. | Chờ nhóm rà soát, phân công trình bày và xác nhận nộp. |

## 3. Phạm vi tổng hợp và đối chiếu

**Đối chiếu số liệu.** Bốn bảng sức khỏe có 10 + 10 + 10 + 11 = 41 track. Trong đó 40 track có 20 frame và một track có 8 frame, khớp 808 lần cuboid xuất hiện. Các tệp cờ có 2 + 0 + 4 + 2 = 8 dòng. Cờ `yaw_flip` thuộc hàm `size_drift`, nên sáu luật đăng ký có thể xuất bảy tên cờ khác nhau.

**Đối chiếu giữa các tệp.** CSV của P2 đã khớp 8/8 cờ đúng theo P3, kể cả cờ lật hướng trên 03. Sau khi khóa tại `f71bfcb`, P2 chạy 05 đúng một lần. Trang 4 ghi riêng cờ cam01 ở 0,75° và hai cờ tốc độ 95 và 91 m/s. Chưa có bằng chứng duyệt mắt nên cả ba camera tiếp tục Hold.

**Quỹ kiểm ảnh.** Nhật ký có 18 dòng với 17 tổ hợp ảnh riêng biệt. Hai dòng 18–19 cùng mô tả frame 4, cam01 của sequence 04, theo dõi hai track khác nhau. Báo cáo P4 còn nhắc cam05, cần P3 đối chiếu lại. Track 9 của sequence 01 có 5 lượt, vượt giới hạn 2 lượt. Đây là lý do checkpoint flags trả mã 1 khi kiểm lại với nhật ký mới.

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
| Đối chiếu cờ và phiếu QC | `a001364` | Mục 9, khớp 15/15 quyết định. Có 16 lượt ghi nhận theo camera cho 8 cờ riêng biệt. | P4 giữ ba dòng Hold trên 05 |
| Kiểm tra cấu trúc trên bản sao | `ee866dc`, 11:26 GMT+7 | Mục 11, mã thoát team / thresholds / flags là 0 / 0 / 1 | Thiếu hai tệp của P3 tại thời điểm kiểm |
| Kiểm lại sau bàn giao P3 | `d67f9f8`, 11:35 GMT+7 | Mục 6 và 11, team / thresholds / flags trả 0 / 0 / 0, kiểm quỹ trả 0 | Lúc 11:35 chưa có xác nhận trong CSV |
| Đối chiếu xác nhận đợt 1 | `d1c80c7`, `f4916f1`, `be935df` | Mục 6–9, tách 5 cờ trong CSV, 2 xác nhận của P4 và 1 cờ chưa kết luận | Đợt 1, đã có cập nhật mới bên dưới |
| Kiểm hồ sơ tại repo | `f310c69`, 12:03 GMT+7 | Checkpoint flags trả 0 với 4 lượt đã ghi. Số liệu P3 bàn giao nhiều hơn nhật ký 11 lượt. | Kết quả cũ của đợt 1 |
| Đối chiếu sau đợt hai | `9c5129a`, 12:06 GMT+7 | 8/8 theo P3, 7/7 trên CSV. Mục 6 và 11 ghi 18 dòng, 17 tổ hợp ảnh và kết quả flags = 1. | P2 bổ sung kết quả từ dòng 17 tại `f436610` |
| Cờ P5 trực tiếp duyệt và kết quả | ... | Mục 6, đối chiếu với P3 | Chưa có dòng mang reviewer P5 |
| Báo cáo nhóm và 5 slide | [Mục 8–10](group_report.md), [PDF](../../ket-qua/present.pdf) | Khớp SHA-256 của CSV với biên bản P2 và đối chiếu 15 dòng QC | Chờ nhóm xác nhận bàn giao |

## 5. Ghi nhận học tập bắt buộc

**Dữ liệu tham khảo cho phần tự ghi.** P1 chọn `moving_speed_ms = 1,0 m/s` vì 25 track có tốc độ tối đa trong nhóm là 0,75 m/s và 16 track còn lại đạt từ 6,77 m/s. Trên 01/cam03 ở frame 8–19, sai lệch trung vị xe đỗ và xe chạy là 18,71 và 20,53 px. Trên 03/cam05 ở frame 0–9, hai số tương ứng là 1,93 và 12,48 px. Phần này dùng số liệu nhóm tại [mục 5 và 7](group_report.md). Nhật ký hiện chưa ghi nhận P5 trực tiếp duyệt ảnh.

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
- Khó khăn khi tổng hợp là các tệp cập nhật khác thời điểm. Bản nháp ghi riêng số liệu trong CSV và số liệu bàn giao, kèm nguồn để P2, P3 và P4 đối chiếu trước khi nộp.
- Mức hoàn thành / tỷ lệ đóng góp do nhóm xác nhận (nếu dùng): ...
- Codex hỗ trợ đọc đề, đối chiếu tài liệu P1–P4, tính lại số liệu, kiểm cấu trúc và soạn báo cáo cùng PDF nháp. Đã đối chiếu hash CSV, số trang, ba cờ mới và kết quả checkpoint ở mục 11 báo cáo nhóm. Đầu vào của lượt này gồm tài liệu, mã nguồn và số liệu tổng hợp. Không đưa ảnh camera hay ảnh CVAT vào AI.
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
