# Báo cáo cá nhân · Day 27 — Bùi Văn Thắng

**14/12/2026** · Đối chiếu hồ sơ đến `64754b2`.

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
| Phút 40, 80, 95 | P5-02, P5-03 | Đã tổng hợp 41 track, 6 luật, 8 cờ đúng trên 01–04 và 3 cờ đúng trên 05. | Giữ 5/3 lượt và mức tự đánh giá 0/4 phần quỹ theo biên bản nhóm. |
| Trước phút 135 | P5-03, P5-04, P5-05, P5-08 | Có 15 dòng QC và 5 báo cáo cá nhân. P1, P3 và P4 đã điền đủ 3 câu Exit ticket. P2 có bản trả lời chờ xác nhận. | Chờ nhóm rà minh chứng và xác nhận đóng góp cá nhân. |
| Trước phút 135 và T6 | P5-06, P5-07, P5-09 | Đã xuất [PDF 5 trang](../../ket-qua/present.pdf) và kiểm bố cục. | Chờ nhóm rà soát, phân công trình bày và xác nhận nộp. |

## 3. Phạm vi tổng hợp và đối chiếu

**Đối chiếu số liệu.** Bốn bảng sức khỏe có 10 + 10 + 10 + 11 = 41 track. Trong đó 40 track có 20 frame và một track có 8 frame, khớp 808 lần cuboid xuất hiện. Các tệp cờ có 2 + 0 + 4 + 2 = 8 dòng. Cờ `yaw_flip` thuộc hàm `size_drift`, nên sáu luật đăng ký có thể xuất bảy tên cờ khác nhau.

**Đối chiếu giữa các tệp.** CSV của P2 đã khớp 8/8 cờ đúng theo P3, kể cả cờ lật hướng trên 03. Sau khi khóa tại `f71bfcb`, P2 chạy 05 đúng một lần. Trang 4 ghi riêng cờ cam01 ở 0,75° và hai cờ tốc độ 95 và 91 m/s. Theo [biên bản của P2](../../ket-qua/seq05_ai_review_handoff.md), AI đã xem bốn ảnh và đánh giá ba cờ đều đúng. P3 ghi bốn lượt tại dòng 20–23. P2 cập nhật ba cờ thành `yes/yes`. P4 chốt Rework cho cam01 và cam05 của 05, giữ cam03 ở mức Hold.

**Quỹ kiểm ảnh.** Nhật ký có 22 dòng với 21 tổ hợp ảnh riêng biệt. Hai dòng 18–19 cùng mô tả frame 4, cam01 của sequence 04, theo dõi hai track khác nhau. Báo cáo P4 còn nhắc cam05, cần P3 đối chiếu lại. Track 9 của sequence 01 có 5 lượt, vượt giới hạn 2 lượt. Đây là lý do checkpoint flags trả mã 1 khi kiểm lại với nhật ký mới.

**Kiểm tra chéo.** Tại sequence 03, cam05, hiệu hai trung vị trong frame 0–9 là 12,48 − 1,93 = 10,55 px. Script báo 8,0 px trên frame 0–11 vì lấy trung vị của các chênh lệch theo frame. Hai con số được giữ riêng kèm cách tính ở mục 7 của báo cáo nhóm.

**Bàn giao.** P5 phụ trách tổng hợp ngưỡng của P1, kết quả chạy của P2, nhật ký của P3 và quyết định QC của P4. Commit `eaea47e` lúc 12:27 GMT+7 đã đưa hai báo cáo và bản trình bày lên nhánh chung. Bản cập nhật tách kết quả 01–04 và 05, đồng thời phân biệt QC bộ gốc với kết quả sau sửa trên CVAT. Chưa có xác nhận về phản hồi của P2, phần trình bày, chất vấn hay nộp LMS của P5.

## 4. Minh chứng đóng góp

| Nội dung tổng hợp | Nguồn | Vị trí trong báo cáo nhóm | Tình trạng xác nhận |
| --- | --- | --- | --- |
| Ánh xạ job 85–88 | [Biên bản nhập, mục 1–2](../../ket-qua/cvat_setup.md), `37cfc3e` | Mục 3, 80 frame và 240 ảnh | Chờ P5 rà với P2 |
| Số lượng track và cuboid | Cùng bảng job, track 10 + 10 + 10 + 11, cuboid 200 + 200 + 200 + 208 | Mục 3, tổng 41 và 808 | Đã cộng lại từ biên bản bằng công cụ, chờ P5 kiểm |
| Kiểm phép chiếu theo frame | [CALIB-02, mục 6](../../ket-qua/cvat_setup.md), `10e7daa` | Mục 4, 240 cấu hình và 19.392 điểm đối chiếu | P1 đã ghi T1 tại `ecd61aa` |
| Đối chiếu cờ và phiếu QC | `0d5d9ef`, `64754b2` | Mục 9, khớp 15/15 quyết định. Có 21 lượt ghi nhận theo camera cho 11 dòng cờ. | 10 Rework, 4 Release, 1 Hold tại 05/cam03 |
| Kiểm tra cấu trúc trên bản sao | `ee866dc`, 11:26 GMT+7 | Mục 11, mã thoát team / thresholds / flags là 0 / 0 / 1 | Thiếu hai tệp của P3 tại thời điểm kiểm |
| Kiểm lại sau bàn giao P3 | `d67f9f8`, 11:35 GMT+7 | Mục 6 và 11, team / thresholds / flags trả 0 / 0 / 0, kiểm quỹ trả 0 | Lúc 11:35 chưa có xác nhận trong CSV |
| Đối chiếu xác nhận đợt 1 | `d1c80c7`, `f4916f1`, `be935df` | Mục 6–9, tách 5 cờ trong CSV, 2 xác nhận của P4 và 1 cờ chưa kết luận | Đợt 1, đã có cập nhật mới bên dưới |
| Kiểm hồ sơ tại repo | `f310c69`, 12:03 GMT+7 | Checkpoint flags trả 0 với 4 lượt đã ghi. Số liệu P3 bàn giao nhiều hơn nhật ký 11 lượt. | Kết quả cũ của đợt 1 |
| Đối chiếu sau đợt hai | `9c5129a`, 12:06 GMT+7 | 8/8 theo P3, 7/7 trên CSV. Mục 6 và 11 ghi 18 dòng, 17 tổ hợp ảnh và kết quả flags = 1. | P2 bổ sung kết quả từ dòng 17 tại `f436610` |
| Bàn giao bản trình bày và báo cáo | `eaea47e`, đối chiếu tiếp `7815516` | Tính lại tốc độ từ tọa độ tâm, khớp 95 và 91 m/s. Cập nhật trang 4–5. | P3 đã ghi 4 lượt tại `5731d03`, P2 cập nhật CSV tại `801c797` |
| Kiểm thuộc tính cuboid | Task 66, job 88, frame 60, track 5, bảng DETAILS | Kích thước khớp [dòng 2 của flags_04.csv](../../ket-qua/flags_04.csv) | Chỉ đọc số liệu. Dòng 18 nhật ký thuộc P4. |
| Báo cáo nhóm và 5 slide | [Mục 8–10](group_report.md), [PDF](../../ket-qua/present.pdf) | Tám cột phát hiện khớp bản xuất lần đầu. Đã đối chiếu 15 dòng QC | Chờ nhóm xác nhận bàn giao |

## 5. Ghi nhận học tập bắt buộc

### 5.1. Ngưỡng phân loại xe đỗ và xe chạy

P1 bàn giao `moving_speed_ms = 1,0 m/s`. Trong bốn bảng `track_health_01…04.csv`, 25 track có tốc độ không quá 0,75 m/s và 16 track đạt ít nhất 6,77 m/s. Ngưỡng 1,0 m/s nằm giữa hai nhóm, tách được cả 41 track trong mẫu thực hành. Nhóm giữ giá trị này tại tag `lock-d27`. P5 tổng hợp căn cứ trên trang 1. Phần ý kiến cá nhân trước khi khóa cần P5 xác nhận.

### 5.2. Kiểm tra cờ kích thước tại job 88

**Đối chiếu thuộc tính trước sửa.** Lúc 12:50 GMT+7, theo yêu cầu của P5, Codex đọc bảng `DETAILS` trên tab Chrome đang mở tại task 66, job 88. Tệp `000060/000060.pcd` ứng với frame nguồn 0 của `sequence_04` theo [bảng ánh xạ](../../ket-qua/cvat_setup.md). Giao diện hiển thị 10 đối tượng và bật chiếu 3D. Đối tượng Car có thuộc tính `track_id=5`.

| Kích thước | CVAT và CSV | Khoảng cho phép | Kết quả |
| --- | --- | --- | --- |
| Dài | 9,50 m | 3,00–6,00 m | Vượt 3,50 m, tương đương 58,3% so với cận trên |
| Rộng | 1,77 m | 1,40–2,30 m | Đạt |
| Cao | 1,50 m | 1,20–2,20 m | Đạt |

**Căn cứ kết luận.** Chỉ chiều dài vượt [ngưỡng của lớp Car](../../ket-qua/thresholds.yaml). Cờ `size_plausible` ở [dòng 2](../../ket-qua/flags_04.csv) áp dụng cho frame nguồn 0–19 và đã được nhóm ghi `yes/yes`. [Bảng sức khỏe, dòng 6](../../ket-qua/track_health_04.csv) ghi chiều dài trung bình 9,50 m và `size_cv = 0`. Hộp có kích thước ổn định suốt 20 frame nhưng dài bất hợp lý.

**Phạm vi minh chứng.** P4 đã đối chiếu thân xe trên cam01 tại frame nguồn 4, tức frame 64 của task, và ghi nhận hộp vượt thân xe ở [dòng 18 của nhật ký](../../ket-qua/audit_log.csv). Lượt kiểm thuộc tính của Codex giữ nguyên frame 60, không mở ảnh mới, không sửa nhãn. Chưa có dòng nhật ký mang reviewer P5.

**Sau sửa.** [Biên bản CVAT lúc 12:51:41](../../ket-qua/cvat_repair_report.md) ghi chiều dài track 5 được chỉnh về 4,89 m, vẫn bao đủ điểm LiDAR phía trên nền. Track 90 đã bị xóa. Do đó số 9,50 m trong CSV mô tả lỗi ở bản gốc. Kiểm tra lại trên phiên bản mới phải dùng mốc 4,89 m.

### 5.3. Thay đổi nhận định khi đối chiếu thêm số liệu

Trong bản `eaea47e`, căn cứ cho sequence 05 là ba cờ tự động chưa có đánh giá. Biên bản `7815516` bổ sung vị trí tâm của hai track và kết quả kiểm bốn ảnh do AI thực hiện. Tốc độ tính lại từ tọa độ tâm lần lượt là 94,59 và 90,90 m/s. Hai ID đổi xe trong cùng bước 14→15, củng cố giả thuyết tráo ID. Sau khi P3 ghi bốn lượt và P2 xác nhận cả ba cờ, trang 4 ghi precision 3/3. Trang 5 chuyển cam01 và cam05 từ Hold sang Rework. Cam03 vẫn thiếu bằng chứng.

### 5.4. Dấu hiệu phân biệt calibration và đồng bộ

So sánh xe đỗ và xe chạy trên cùng camera giúp tách sai lệch chung khỏi sai lệch phụ thuộc chuyển động. Trên 01/cam03, frame 8–19, trung vị của hai nhóm là 18,71 và 20,53 px. Hai nhóm cùng lệch lớn, phù hợp với lỗi calibration. Trên 03/cam05, frame 0–9, xe đỗ chỉ lệch 1,93 px còn xe chạy lệch 12,48 px. Chênh lệch 10,55 px gợi ý kiểm đồng bộ thời gian. P3 đối chiếu track 3 đứng yên và track 8 chuyển động ở frame 5. Các số đo và cách gộp mẫu nằm ở [mục 7 báo cáo nhóm](group_report.md).

## 6. Tự đánh giá và phối hợp

- **Công việc hoàn thành tốt nhất và căn cứ.** Tôi tổng hợp ngưỡng của Hùng, kết quả chạy của Khoa, nhật ký của Lượng và quyết định QC của Toàn vào [báo cáo nhóm](group_report.md) và [5 slide](../../ket-qua/present.pdf). Tôi tách kết quả 8/8 cờ đúng trên bốn chuỗi thực hành khỏi 3/3 cờ đúng trên chuỗi 05. Bảng quyết định trong báo cáo khớp cả 15 dòng của [phiếu QC](../../ket-qua/qc6.csv), gồm 10 Rework, 4 Release và 1 Hold.
- **Khó khăn, cách xử lý và hạn chế còn lại.** Khi tổng hợp chuỗi 05, tôi thấy con số 3/3 dễ khiến người đọc hiểu rằng nhóm đã kiểm đủ ba camera. Đối chiếu dòng 20–23 của [nhật ký](../../ket-qua/audit_log.csv) cho thấy cả bốn lượt đều thuộc cam01 và cam05. Vì vậy, tôi trình bày kết quả xác nhận cờ ở slide 4 và ghi riêng ở slide 5 lý do cam03 còn Hold. Nhóm cần kiểm lại hình chiếu trên camera này sau khi sửa ID 3 và 8.
- **Mức hoàn thành và tỷ lệ đóng góp.** Tôi đã hoàn thành phần tổng hợp báo cáo và chuẩn bị tài liệu thuyết trình. Nhóm chưa thống nhất tỷ lệ đóng góp. Checkpoint `submit` còn báo track 9 của chuỗi 01 dùng 5 lượt trên giới hạn 3 lượt. Nhóm giữ nguyên nhật ký và [tự đánh giá 0/4 phần quỹ ảnh](../../ket-qua/giai_trinh_vi_pham_quy.md).
- **Công cụ AI và cách kiểm lại.** Tôi dùng Codex để tổng hợp số liệu, soạn báo cáo (gồm mục 7) và dựng PDF. Kết quả so sánh [tệp cờ hold-out](../../ket-qua/flags_holdout.csv) bằng Git giữa hai commit `57dc872` và `801c797` cho thấy tám cột phát hiện và thứ tự ba dòng giữ nguyên. P2 chỉ cập nhật sáu ô `checked` và `correct`, khớp với kết luận của Lượng trong [báo cáo kiểm định](../../ket-qua/check_report.md).

## 7. Exit ticket

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**

   Tôi sẽ kiểm tra đồng bộ thời gian giữa camera và LiDAR trước, mã `PRC`. Nếu hai cảm biến ghi nhận ở hai thời điểm khác nhau, xe đỗ gần như giữ nguyên vị trí, còn xe chạy đã đi thêm một đoạn. Tôi sẽ đối chiếu timestamp và hướng lệch ở vài xe chạy trước khi quyết định có cần chỉnh ngoại tham số.

2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**

   Tôi coi 05 là dữ liệu kiểm tra độc lập. Nếu thấy kết quả rồi mới chỉnh ngưỡng, nhóm đã dùng chính dữ liệu kiểm tra để tối ưu luật. Khi đó khó biết luật có hoạt động tốt trên chuỗi mới hay không. Tag `lock-d27` lưu phiên bản đã chốt để đối chiếu với lần chạy duy nhất.

3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**

   Tôi nghi ID bị gán sang xe khác hoặc tâm cuboid bị đặt sai ở một frame. Với khoảng cách thời gian 0,1 giây, 80 m/s tương ứng bước nhảy 8 m. Tôi dùng quỹ đạo 3D ở frame trước để dự đoán vị trí rồi mở đúng một ảnh ở frame sau, chọn camera thấy cả vị trí dự đoán và vị trí bị gắn cờ. Nếu hộp ôm khít xe khác và hai ID đổi vị trí cho nhau, tôi nghi tráo ID. Nếu hộp lệch khỏi thân xe và không khớp xe nào, tôi nghi sai tâm. Nếu xe bị che, tôi giữ trạng thái chưa đủ bằng chứng.

## 8. Xác nhận trước khi nộp

- [ ] Đã thay mọi dấu `...`, ghi trung thực việc thực hiện và việc chưa kiểm.
- [ ] Minh chứng đối chiếu được với kết quả nhóm, đủ thông tin sequence/frame/track/camera khi liên quan.
- [ ] Đã tự trả lời đủ 3 câu Exit ticket.
- [ ] Đã tổng hợp đóng góp, gửi báo cáo/slide cho P2 cùng nhóm rà soát và tự nộp URL fork chung trên LMS theo hướng dẫn.

Tham chiếu: [TEAM.md](../../TEAM.md), [báo cáo nhóm](group_report.md), [đề lab](../../ngay-27/lab-27.md), [rubric](../../RUBRIC.md), [quy định nộp](../../SUBMISSION.md).
