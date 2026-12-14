# Báo cáo cá nhân · Day 27 — Nguyễn Đăng Khoa

> MẪU CHƯA HOÀN THIỆN. Nhiệm vụ dưới đây là phân công đề xuất. Chỉ ghi hoàn thành khi có sản phẩm thật; thay mọi dấu `...` trước khi nộp. Mỗi người tự viết kết quả và Exit ticket.

## 1. Thông tin thành viên

- Họ tên: Nguyễn Đăng Khoa
- MSSV: 2A202603168
- Bí danh: P2
- Vai trò: Nhóm trưởng kiêm phụ trách kỹ thuật — chốt phân công cùng nhóm, rà soát kết quả, môi trường, kiểm tra tự động và quản lý kết quả.
- Email: khoabeoloidom@gmail.com
- Tên nhóm / lớp: 168 / L2
- Ngày thực hành / nhánh A, B hoặc C: 14/12/2026 / A
- Vai trò thực tế nếu có thay đổi: ...

## 2. Nhiệm vụ được giao và kết quả

| Mốc | Công việc đề xuất | Sản phẩm / bằng chứng cần có | Trạng thái và kết quả thực tế |
| --- | --- | --- | --- |
| T1–T6 | Chủ trì thống nhất phân công, xử lý vướng mắc và cùng nhóm rà soát kết quả cuối; nhận cập nhật tiến độ từ P5 | TEAM.md; ghi nhận phân công, xử lý vướng mắc và rà soát | ... |
| T1, trước phút 15 | Kiểm môi trường, hỗ trợ dựng task CVAT và phân phối sequence theo bố trí dùng chung Khoa yêu cầu | Kết quả check_setup.py; task 66 và job 85–88; ket-qua/cvat_setup.md | AI đã hỗ trợ nhập 80 frame/240 ảnh/41 track và nạp calib theo 80 frame dùng chung; phép chiếu được đối chiếu bằng số. Chưa quan sát T1/cờ; bộ kiểm gốc báo phiên bản 2.74.1 và checkpoint team còn placeholder |
| T2, trước phút 40 | Xuất bảng sức khỏe sequence 01–04, bàn giao P1 phân tích | ket-qua/track_health_01.csv đến track_health_04.csv | Đủ 4 bảng 10/10/10/11 track; P1 đã nhận và bàn giao ngưỡng. AI hỗ trợ Khoa chạy checkpoint thresholds đạt mã 0 lúc 11:14:55 GMT+7 ngày 14/12/2026 |
| T3, trước phút 80 | Chạy bộ kiểm tra với ngưỡng của P1; cập nhật checked/correct theo xác nhận của nhóm do P3 tập hợp | ket-qua/flags_01.csv đến flags_04.csv | Đã xuất 2/0/4/2 cờ; sau P3 đợt1, nhập yes/yes cho 2 cờ seq01 và 3 seq03, còn yaw_flip seq03 và 2 cờ seq04 chờ. Đúng 5/5 cờ đã duyệt, không ghi 8/8 |
| Phút 80 | Chạy checkpoint flags; commit, tạo và push tag lock-d27 trước hold-out | Mã commit/tag, thời điểm và kết quả checkpoint | YAML trùng f1457aa; chưa tạo tag. Checkpoint 0 trên snapshot audit 4 dòng cũ, trong khi P3 báo 15 lượt và seq01/t9 5/3; chờ nhật ký thật và xử lý vi phạm, không chốt sẵn sàng khóa từ dữ liệu cũ |
| T4, phút 80–95 | Chạy sequence 05 đúng một lần với ngưỡng khóa; không điều chỉnh lại để tối ưu kết quả | ket-qua/flags_holdout.csv | ... |
| T5, trước phút 135 | Cùng P5 kiểm hồ sơ cuối, chạy checkpoint submit và ghi kết quả thực tế | Mã thoát, lỗi đã xử lý, mã commit bài nộp | ... |

Bàn giao đề xuất: Nhận ngưỡng từ P1, kết quả duyệt từ P3; bàn giao CSV cho P4/P5. Thống nhất P3 trước mọi lượt mở ảnh; ghi mã commit/tag cho P5. Giao P5 hỗ trợ theo dõi tiến độ, soạn báo cáo/slide; nhận bản tổng hợp để cùng các thành viên rà soát trước nộp.

## 3. Nội dung trực tiếp thực hiện

- Phân công đã thống nhất, vướng mắc đã xử lý và kết quả rà soát với nhóm: ...
- Hệ điều hành, phiên bản Python/CVAT và kết quả kiểm môi trường: Windows, Python 3.11.9, CVAT 2.74.1; check_setup với dữ liệu báo sẵn sàng, kiểm phiên bản gốc chưa đạt ≥ 2.84. AI đã tích hợp calib Day 27 theo 80 frame vào overlay tùy chỉnh và đối chiếu 19.392 điểm chiếu, sai số lớn nhất khoảng 1.82e-12 px. Minh chứng tại ket-qua/cvat_setup.md mục 6; chưa xác nhận quan sát CVAT bằng mắt.
- Lệnh thực tế đã chạy, đầu vào, đầu ra và thời điểm: AI hỗ trợ xuất 4 track_health CSV khoảng 11:00–11:08 GMT+7; kiểm mẫu job86 qua API theo ngoại lệ Khoa cho phép, kết quả tại ket-qua/p2_seq02_review.md. Sau bàn giao P1, lúc 11:14:55 GMT+7 ngày 14/12/2026 đã chạy python -m labkit --checkpoint thresholds và 4 lệnh fusion_checks_l2.py dùng ket-qua/thresholds.yaml, tất cả mã thoát 0; xuất flags_01–04.csv có tổng 8 cờ. Minh chứng tại ket-qua/p2_flags_handoff.md.
- Mã commit lock-d27, thời điểm push tag, ngưỡng dùng cho hold-out và số lần chạy: chưa tạo/push lock-d27; P1 xác nhận giữ YAML f1457aa, đã đối chiếu Git blob afc9b8fa8db214f3163ba7df8626c3510f06b4bc. Chưa chạy hold-out; tình trạng khóa tại ket-qua/p2_lock_readiness.md.
- Lỗi thực tế khi chạy script/checkpoint và cách xử lý: ...
- Người phối hợp và ranh giới phần việc của tôi: ...
- Phần chưa hoàn thành, lý do và việc cần làm tiếp: còn 3/8 cờ chờ; P3 cần đồng bộ nhật ký 15 lượt và ghi rõ track9 seq01 dùng 5/3 (repo hiện chỉ có 4 lượt seq02), cập nhật check_report. Chưa tạo lock-d27/chạy hold-out hoặc kết luận Release; vẫn cần rà 5 cuboid frame task21 khác nguồn. Slide1 đã chuẩn bị cho P5 tại ket-qua/slide1_thresholds_handoff.md.

## 4. Minh chứng đóng góp

Ghi đúng tệp và dòng/khóa/track hoặc mã commit để kiểm lại; không đính kèm ảnh dữ liệu hay ảnh chụp CVAT. Không nhận phần việc của người khác thành đóng góp cá nhân.

| Công việc đã làm | Tệp / vị trí dòng hoặc khóa | Số đo hoặc thay đổi cụ thể | Commit / người đối chiếu |
| --- | --- | --- | --- |
| Khoa chuyển tiếp xác nhận P1/P3, AI cập nhật trạng thái và rà trước khóa | flags_01.csv; flags_03.csv; ket-qua/p2_lock_readiness.md; slide1_thresholds_handoff.md | 5 cờ yes/yes, 3 chờ; giữ ngưỡng f1457aa. Ghi riêng P3 báo track9 5/3 và repo audit 4 dòng cũ; chưa tạo tag từ snapshot cũ. AI không tự xem ảnh seq01/03 hoặc sửa nhật ký P3 | P1/P3 là người quan sát/xác nhận; Khoa/P3/P5 nhận bàn giao |
| Khoa giao AI kiểm ngưỡng P1 và xuất cờ T3 | ket-qua/p2_flags_handoff.md; flags_01–04.csv; local/p2_thresholds_flags_run.json | checkpoint thresholds mã 0, 4 lệnh xuất mã 0; 2/0/4/2 cờ. Giữ hash ngưỡng và calib_deg 0.5, chưa xác nhận đúng/sai | 14/12/2026 11:14:55 GMT+7; P3 nhận cờ, P1 rà ngưỡng |
| Khoa giao AI xuất số liệu và kiểm mẫu job86, cho phép xem ảnh trong phiên | ket-qua/track_health_01–04.csv; ket-qua/p2_seq02_review.md; job86 frame21/29/39 | 4 tổ hợp ảnh được xem, track7/8/10; số điểm LiDAR hỗ trợ 580/580/376/375. 5 cuboid frame21 khác nguồn được ghi riêng; annotation trước/sau phiên không đổi. Đây là phần AI hỗ trợ, không ghi là Khoa tự quan sát | P2-CVAT-02; 14/12/2026 11:08 GMT+7, chờ Khoa/P3 kiểm và tiếp nhận |
| Khoa giao AI tạo task mới, nhập dữ liệu và cuboid, chia job dùng chung | ket-qua/cvat_setup.md; task 66, job 85–88; local/cvat_168_verification.json | 80 frame, 240 ảnh, 41 track, 808 cuboid theo frame; job 86 tương ứng sequence_02. Chưa phải xác nhận cờ hoặc phép chiếu | Chưa commit; Khoa nhận bàn giao, chưa ghi xác nhận kiểm bằng mắt |
| Khoa giao AI nạp calib Day 27 vào overlay dùng chung | ket-qua/cvat_setup.md mục 6; local/day27_calibration_manifest.json; mã overlay WSL có bản sao lưu | 80 bộ theo frame/240 camera calibration, tự nạp cho task 66; đối chiếu 19.392 điểm chiếu và kiểm giữ calib task khác. Phần triển khai do AI thực hiện theo yêu cầu, chưa nhận thay quan sát cá nhân | CALIB-02; triển khai 14/12/2026 10:48:07 GMT+7, chờ Khoa tải lại trang và quan sát thực tế |
| ... | ... | ... | ... |
| ... | ... | ... | ... |

## 5. Ghi nhận học tập bắt buộc

### 5.1. Một ngưỡng tôi đề xuất hoặc tham gia thảo luận

- Tên tham số, giá trị, đơn vị: ...
- Phân bố/số lượng track làm căn cứ và tệp đối chiếu: ...
- Ý kiến trực tiếp của tôi và kết quả nhóm thống nhất trước khóa: ...

### 5.2. Một cờ tôi đã xem trên CVAT

AI hỗ trợ đã kiểm 4 mẫu job86 theo ngoại lệ được Khoa cho phép, chi tiết tại [báo cáo kiểm mẫu](../../ket-qua/p2_seq02_review.md). Phân tích nháp theo default chưa có cờ; không tự ghi một mẫu không có cờ thành cờ đúng/sai hoặc nhận quan sát AI là trải nghiệm trực tiếp của Khoa. Các trường dưới do Khoa bổ sung sau khi thực sự đối chiếu.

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
- Công cụ AI đã dùng và cách tự kiểm lại: Codex hỗ trợ cấu hình CVAT/calib, xuất bảng sức khỏe và kiểm mẫu job86. Khoa cho phép ngoại lệ AI xem 4 tổ hợp ảnh job86 trong phiên; ảnh/nhãn giữ ở local/ không commit. AI đã đối chiếu API với dữ liệu nguồn và số đo, chưa có xác nhận Khoa tự kiểm lại; Khoa bổ sung sau khi rà báo cáo.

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

