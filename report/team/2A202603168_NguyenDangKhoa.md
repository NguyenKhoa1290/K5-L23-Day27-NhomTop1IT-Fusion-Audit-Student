# Báo cáo cá nhân · Day 27 — Nguyễn Đăng Khoa

> BẢN ĐANG HOÀN THIỆN. Phần kỹ thuật đã cập nhật theo minh chứng; phần quan sát của AI/P1/P3/P4 được ghi đúng nguồn. Exit ticket được diễn đạt từ ý Khoa cung cấp và hỗ trợ theo yêu cầu; các phần tự đánh giá chưa được Khoa xác nhận vẫn để chờ bổ sung.

## 1. Thông tin thành viên

- Họ tên: Nguyễn Đăng Khoa
- MSSV: 2A202603168
- Bí danh: P2
- Vai trò: Nhóm trưởng kiêm phụ trách kỹ thuật — chốt phân công cùng nhóm, rà soát kết quả, môi trường, kiểm tra tự động và quản lý kết quả.
- Email: khoabeoloidom@gmail.com
- Tên nhóm / lớp: 168 / L2
- Ngày thực hành / nhánh A, B hoặc C: 14/12/2026 / A
- Vai trò thực tế nếu có thay đổi: không đổi; nhóm trưởng kiêm phụ trách kỹ thuật P2, phối hợp job86/sequence_02 và chạy công cụ chung cho sequence_01–04.

## 2. Nhiệm vụ được giao và kết quả

| Mốc | Công việc đề xuất | Sản phẩm / bằng chứng cần có | Trạng thái và kết quả thực tế |
| --- | --- | --- | --- |
| T1–T6 | Chủ trì thống nhất phân công, xử lý vướng mắc và cùng nhóm rà soát kết quả cuối; nhận cập nhật tiến độ từ P5 | TEAM.md; ghi nhận phân công, xử lý vướng mắc và rà soát | Đã chốt vai trò P1–P5, bố trí task66 dùng chung theo yêu cầu Khoa; tiếp nhận bàn giao P1/P3/P4 để cập nhật kỹ thuật. Đã chạy hold-out một lần ra 3 cờ; còn chờ kiểm định và hoàn thiện báo cáo/slide cuối |
| T1, trước phút 15 | Kiểm môi trường, hỗ trợ dựng task CVAT và phân phối sequence theo bố trí dùng chung Khoa yêu cầu | Kết quả check_setup.py; task 66 và job 85–88; ket-qua/cvat_setup.md | AI hỗ trợ nhập 80 frame/240 ảnh/41 track, nạp calib theo frame và đối chiếu phép chiếu bằng số. Ghi nhận T1 chung do Hùng quan sát và điền TEAM.md; P2/AI chỉ kiểm mẫu job86 trong phạm vi ngoại lệ. Bộ kiểm phiên bản gốc vẫn báo 2.74.1 |
| T2, trước phút 40 | Xuất bảng sức khỏe sequence 01–04, bàn giao P1 phân tích | ket-qua/track_health_01.csv đến track_health_04.csv | Đủ 4 bảng 10/10/10/11 track; P1 đã nhận và bàn giao ngưỡng. AI hỗ trợ Khoa chạy checkpoint thresholds đạt mã 0 lúc 11:14:55 GMT+7 ngày 14/12/2026 |
| T3, trước phút 80 | Chạy bộ kiểm tra với ngưỡng của P1; cập nhật checked/correct theo xác nhận của nhóm do P3 tập hợp | ket-qua/flags_01.csv đến flags_04.csv | Đã xuất2/0/4/2 cờ; nhận P3 tại9c5129a và cập nhật yaw_flip t2 f6–9. Tổng8/8 cờ yes/yes; người quan sát là P1/P3/P4 |
| Phút 80 | Chạy checkpoint flags; commit, tạo và push tag lock-d27 trước hold-out | Mã commit/tag, thời điểm và kết quả checkpoint | Đã tạo/push lock-d27 trỏ f71bfcb theo yêu cầu mới của Khoa; YAML giữ nguyênf1457aa. Checkpoint flags mã1 do seq01/t9 dùng5/3; giữ vi phạm, không nhận checkpoint đạt |
| T4, phút 80–95 | Chạy sequence 05 đúng một lần với ngưỡng khóa; không điều chỉnh lại để tối ưu kết quả | ket-qua/flags_holdout.csv | Đã chạy đúng1 lần sau đối chiếu tag remote, ngày14/12/2026 12:19:42–12:19:43 GMT+7; xuất3 cờ tự động mã0, checked/correct trống. Holdout checkpoint mã1 do lỗi ngân sách seq01/t9 |
| T5, trước phút 135 | Cùng P5 kiểm hồ sơ cuối, chạy checkpoint submit và ghi kết quả thực tế | Mã thoát, lỗi đã xử lý, mã commit bài nộp | Đã chuẩn bị ket-qua/p2_status_handoff.md và nội dung slide1; submit chưa hoàn tất do chờ xử lý vi phạm ngân sách, kiểm định3 cờ seq05 và phần hồ sơ cá nhân cần bổ sung |

Bàn giao đề xuất: Nhận ngưỡng từ P1, kết quả duyệt từ P3; bàn giao CSV cho P4/P5. Thống nhất P3 trước mọi lượt mở ảnh; ghi mã commit/tag cho P5. Giao P5 hỗ trợ theo dõi tiến độ, soạn báo cáo/slide; nhận bản tổng hợp để cùng các thành viên rà soát trước nộp.

## 3. Nội dung trực tiếp thực hiện

- Phân công đã thống nhất, vướng mắc đã xử lý và kết quả rà soát với nhóm: vai trò P1–P5 tại TEAM.md; Khoa yêu cầu dùng chung task66/job85–88, nhắc có calib tùy chỉnh và giao AI nạp đúng 80 frame. Đã đối chiếu bàn giao các thành viên để cập nhật cờ; các điểm chưa đủ đầu vào ghi trong p2_status_handoff.md.
- Hệ điều hành, phiên bản Python/CVAT và kết quả kiểm môi trường: Windows, Python 3.11.9, CVAT 2.74.1; check_setup với dữ liệu báo sẵn sàng, kiểm phiên bản gốc chưa đạt ≥ 2.84. AI đã tích hợp calib Day 27 theo 80 frame vào overlay tùy chỉnh và đối chiếu 19.392 điểm chiếu, sai số lớn nhất khoảng 1.82e-12 px. Minh chứng tại ket-qua/cvat_setup.md mục 6; chưa xác nhận quan sát CVAT bằng mắt.
- Lệnh thực tế đã chạy, đầu vào, đầu ra và thời điểm: AI hỗ trợ xuất 4 track_health CSV khoảng 11:00–11:08 GMT+7; kiểm mẫu job86 qua API theo ngoại lệ Khoa cho phép, kết quả tại ket-qua/p2_seq02_review.md. Sau bàn giao P1, lúc 11:14:55 GMT+7 ngày 14/12/2026 đã chạy python -m labkit --checkpoint thresholds và 4 lệnh fusion_checks_l2.py dùng ket-qua/thresholds.yaml, tất cả mã thoát 0; xuất flags_01–04.csv có tổng 8 cờ. Minh chứng tại ket-qua/p2_flags_handoff.md.
- Mã commit lock-d27 và lần chạy hold-out: tag đã push trỏ f71bfcb99cf80ff516ef2f2d9e83e52b9b993375; đã so remote trước lần chạy duy nhất lúc12:19:42 GMT+7. Ngưỡngf1457aa giữ nguyên SHA-256 trước/sau; flags_holdout.csv có3 cờ chưa duyệt. Chi tiết tại ket-qua/p2_holdout_handoff.md.
- Lỗi thực tế khi chạy script/checkpoint và cách xử lý: Ban đầu thiếu dữ liệu và CVAT chưa kết nối; sau khi Khoa cung cấp zip/tài khoản, đã nhập dữ liệu hợp lệ. Bộ kiểm version gốc chưa xét overlay tùy chỉnh nên bổ sung kiểm mã và phép chiếu bằng số, không sửa checker. Khi công cụ không khôi phục được Chrome thu nhỏ, chuyển sang đọc API đúng job86 và ghi rõ phương thức. Đã nhận audit18 dòng và check_report tại9c5129a; điểm chặn hiện tại là checkpoint flags trả1 do vượt quỹ5/3; không xóa lượt để đạt kiểm tra.
- Người phối hợp và ranh giới phần việc của tôi: P1 chọn/chốt ngưỡng; P3 ghi nhật ký và kết luận duyệt seq03; P4 xác nhận seq04, lập QC/decision; P5 tổng hợp báo cáo/slide. P2 chạy công cụ, cập nhật cờ từ xác nhận của người quan sát và quản lý mốc Git/hold-out; AI hỗ trợ không nhận quan sát của thành viên khác thành thao tác trực tiếp của Khoa.
- Phần chưa hoàn thành và bước tiếp: cần P3/P4 xác nhận3 cờ hold-out để chốt QC/decision, và xử lý vi phạm seq01/t9=5/3 khiến checkpoint flags/holdout mã1. Tag đã push, seq05 đã chạy1 lần; không chạy lại hoặc chỉnh ngưỡng. Vẫn cần rà5 cuboid frame task21 khác nguồn và hồ sơ cuối.

## 4. Minh chứng đóng góp

Ghi đúng tệp và dòng/khóa/track hoặc mã commit để kiểm lại; không đính kèm ảnh dữ liệu hay ảnh chụp CVAT. Không nhận phần việc của người khác thành đóng góp cá nhân. Bảng dưới giữ từng mốc bàn giao trước đây; trạng thái hiện tại là dòng mới nhất 8/8.

| Công việc đã làm | Tệp / vị trí dòng hoặc khóa | Số đo hoặc thay đổi cụ thể | Commit / người đối chiếu |
| --- | --- | --- | --- |
| Khóa phiên bản và chạy hold-out đúng1 lần | lock-d27→f71bfcb; flags_holdout.csv; p2_holdout_handoff.md; local/p2_holdout_execution.json | Lệnh xuất mã0,3 cờ chưa duyệt; YAML hash trước/sau không đổi. Checkpoint holdout mã1 do vi phạm ngân sách cũ | 14/12/2026 12:19:42–12:19:43 GMT+7; Codex theo chỉ đạo Khoa; P3/P4/P5 nhận |
| Nhận bàn giao cuối P3 và kiểm mốc khóa | flags_03.csv yaw_flip t2 f6–9; audit_log dòng17 tại9c5129a; local/p2_final_flags_check.json | Tổng8/8 yes/yes, audit18/30; flags checkpoint mã1 do seq01/t9 5/3. YAML không đổi, chưa tag/chạy seq05 | 14/12/2026 12:09:45 GMT+7; P3 quan sát, P2/Codex cập nhật và kiểm; P4/P5 nhận |
| Nhận xác nhận mắt P4 và cập nhật đầu vào P5 | flags_04.csv; báo cáo P4 mục5.2 tại f4916f1; ket-qua/p2_status_handoff.md | Cả size_plausible t5 và no_support t90 thành yes/yes; tổng 7/8 cờ đúng đã xác nhận, 1 chờ. Chưa có commit khóa/hold-out để báo P5 | P4 trực tiếp quan sát; P2/AI cập nhật trạng thái và tệp bàn giao |
| Khoa chuyển tiếp xác nhận P1/P3, AI cập nhật trạng thái và rà trước khóa | flags_01.csv; flags_03.csv; ket-qua/p2_lock_readiness.md; slide1_thresholds_handoff.md | 5 cờ yes/yes, 3 chờ; giữ ngưỡng f1457aa. Ghi riêng P3 báo track9 5/3 và repo audit 4 dòng cũ; chưa tạo tag từ snapshot cũ. AI không tự xem ảnh seq01/03 hoặc sửa nhật ký P3 | P1/P3 là người quan sát/xác nhận; Khoa/P3/P5 nhận bàn giao |
| Khoa giao AI kiểm ngưỡng P1 và xuất cờ T3 | ket-qua/p2_flags_handoff.md; flags_01–04.csv; local/p2_thresholds_flags_run.json | checkpoint thresholds mã 0, 4 lệnh xuất mã 0; 2/0/4/2 cờ. Giữ hash ngưỡng và calib_deg 0.5, chưa xác nhận đúng/sai | 14/12/2026 11:14:55 GMT+7; P3 nhận cờ, P1 rà ngưỡng |
| Khoa giao AI xuất số liệu và kiểm mẫu job86, cho phép xem ảnh trong phiên | ket-qua/track_health_01–04.csv; ket-qua/p2_seq02_review.md; job86 frame21/29/39 | 4 tổ hợp ảnh được xem, track7/8/10; số điểm LiDAR hỗ trợ 580/580/376/375. 5 cuboid frame21 khác nguồn được ghi riêng; annotation trước/sau phiên không đổi. Đây là phần AI hỗ trợ, không ghi là Khoa tự quan sát | P2-CVAT-02; 14/12/2026 11:08 GMT+7, chờ Khoa/P3 kiểm và tiếp nhận |
| Khoa giao AI tạo task mới, nhập dữ liệu và cuboid, chia job dùng chung | ket-qua/cvat_setup.md; task 66, job 85–88; local/cvat_168_verification.json | 80 frame, 240 ảnh, 41 track, 808 cuboid theo frame; job 86 tương ứng sequence_02. Chưa phải xác nhận cờ hoặc phép chiếu | Chưa commit; Khoa nhận bàn giao, chưa ghi xác nhận kiểm bằng mắt |
| Khoa giao AI nạp calib Day 27 vào overlay dùng chung | ket-qua/cvat_setup.md mục 6; local/day27_calibration_manifest.json; mã overlay WSL có bản sao lưu | 80 bộ theo frame/240 camera calibration, tự nạp cho task 66; đối chiếu 19.392 điểm chiếu và kiểm giữ calib task khác. Phần triển khai do AI thực hiện theo yêu cầu, chưa nhận thay quan sát cá nhân | CALIB-02; triển khai 14/12/2026 10:48:07 GMT+7, chờ Khoa tải lại trang và quan sát thực tế |

## 5. Ghi nhận học tập bắt buộc

### 5.1. Một ngưỡng tôi đề xuất hoặc tham gia thảo luận

- Tên tham số, giá trị, đơn vị: moving_px = 3.0 px, do P1 đề xuất và chốt trong thresholds.yaml tại f1457aa; P2 tiếp nhận và đối chiếu để chạy bộ kiểm.
- Phân bố/số lượng track làm căn cứ và tệp đối chiếu: Theo phân tích P1 trên 41 track, chênh residual trung vị xe chạy − xe đỗ theo sequence là 0.1/0.5/0.85/0.5 px, dưới ngưỡng 3.0 px; giữ moving_speed_ms = 1.0 m/s để tách 25 track ≤0.75 m/s và 16 track ≥6.77 m/s. Căn cứ tại thresholds.yaml và track_health_01–04.csv, không diễn giải các trung vị này là mọi residual từng frame.
- Ý kiến trực tiếp của tôi và kết quả nhóm thống nhất trước khóa: Phần P2 là kiểm cấu trúc, tính nhất quán tệp và chạy cờ, không nhận là người tự chọn ngưỡng. Khoa đã chuyển tiếp xác nhận giữ nguyên YAML của Hùng; kết quả nhóm giữ moving_px 3.0 px, không dùng seq05 để điều chỉnh; tag lock-d27 đã push trỏ f71bfcb trước lần chạy hold-out.

### 5.2. Một cờ tôi đã xem trên CVAT

AI hỗ trợ đã kiểm 4 mẫu job86 theo ngoại lệ được Khoa cho phép, chi tiết tại [báo cáo kiểm mẫu](../../ket-qua/p2_seq02_review.md). Khoa chưa cung cấp quan sát trực tiếp để nhận là tự xem một cờ; ghi trung thực mẫu hỗ trợ dưới đây và để Khoa đối chiếu, không gán mẫu không có cờ thành cờ đúng/sai.

- Sequence / camera / track_id / frame hoặc khoảng frame: Mẫu AI hỗ trợ sequence_02/cam03/track8/frame nguồn9 (task frame29).
- Luật gắn cờ, giá trị đo và ngưỡng đối chiếu: Không có cờ ở seq02 theo YAML nhóm; mẫu được chọn vì residual riêng 9.084 px, cần kiểm mức lệch nổi bật dù trung vị theo track thấp.
- Lý do chọn mở ảnh; dòng audit_log.csv tương ứng: P2-AI-03, dòng thứ4 của audit_log.csv tại snapshot 4 lượt seq02 (dòng có sequence_02/frame9/track8/cam03); theo dõi bằng khóa này nếu thứ tự nhật ký thay đổi.
- Quan sát, xác nhận đúng/sai và lý do: AI thấy hình chiếu theo khối ở tiền cảnh, phần dưới ra ngoài ảnh; 376 điểm LiDAR hỗ trợ. Chưa thấy hộp ma/lệch lớn rõ từ mẫu; không ghi correct=yes vì không có dòng cờ tương ứng. Đây là quan sát AI theo yêu cầu Khoa, chưa thay cho phần Khoa tự xem/xác nhận.

### 5.3. Một lần tôi đổi ý khi thấy số liệu mới

- Giả thuyết ban đầu: Trong phần kỹ thuật có AI hỗ trợ, AI từng cho rằng cần nâng cấp CVAT vì API báo 2.74.1 dưới mức 2.84 trong đề; đây là nhận định ban đầu của công cụ, không gán thành suy nghĩ riêng của Khoa.
- Số liệu mới và vị trí minh chứng: Khoa nhắc đã có chức năng calib tùy chỉnh. Kiểm mã đang phục vụ cho thấy vf-cuboid-overlay.js có nạp JSON/TXT và phép chiếu; sau tích hợp theo yêu cầu, kiểm đủ 80 frame/240 calibration và 19.392 điểm chiếu, sai số tối đa khoảng 1.82e-12 px. Minh chứng tại ket-qua/cvat_setup.md mục5–6.
- Kết luận sau đó và lý do thay đổi: Điều chỉnh cách xử lý trong phần P2: dùng overlay hiện có, bổ sung bundle calib đúng frame thay vì nâng cấp theo số phiên bản đơn thuần. Vẫn ghi lỗi version của checker gốc và giới hạn kiểm bằng số; không tự khẳng định mọi ảnh/cờ đã được xác nhận.

### 5.4. Dấu hiệu tôi tin nhất để phân biệt calibration và đồng bộ

- Số đo xe đỗ/xe chạy, camera, track và khoảng frame: Theo bàn giao P1, seq01/cam03/f8–19 có xe đỗ t5 lệch khoảng29 px và xe chạy t9 lệch19–28 px cùng phía, cam01 vẫn khớp≤6 px; theo bàn giao P3, seq03/cam05/f5 có xe đỗ t3 khớp nhưng xe chạy t8 lệch. Các quan sát này thuộc P1/P3; P2 dùng làm căn cứ cập nhật cờ, không nhận là tự xem ảnh đó.
- Lập luận của tôi dựa trên số đo: Dấu hiệu phân biệt là xe đứng yên có cùng bị lệch hay không. Cả xe đỗ lẫn xe chạy cùng lệch trên một camera gợi calibration; xe đỗ khớp còn xe chạy lệch gợi đồng bộ thời gian/frame. Đây cũng là cách AI rà soát ý “lệch frame” Khoa cung cấp ở Exit ticket câu1; cần giữ số đo và nguồn quan sát để kiểm lại.

## 6. Tự đánh giá và phối hợp

- Công việc hoàn thành tốt nhất, căn cứ: Phần chuẩn bị kỹ thuật có minh chứng rõ: task66/4 job, calib theo80 frame, 4 bảng sức khỏe, 8 cờ và đủ 8 trạng thái đã cập nhật từ xác nhận thành viên. Các bước chạy/tích hợp có AI hỗ trợ theo yêu cầu Khoa, chứng cứ tại ket-qua/cvat_setup.md, p2_flags_handoff.md và p2_status_handoff.md.
- Khó khăn, cách xử lý và hạn chế còn lại: Phân biệt số frame task với nguồn, định dạng calib theo frame và version CVAT tùy chỉnh; khắc phục bằng ánh xạ, bản sao lưu và kiểm số trước/sau triển khai. Đã chốt8/8 cờ và audit18/30; còn lỗi vượt quỹ5/3 làm checkpoint trả1, đã push tag/chạy seq05 đúng1 lần,3 cờ còn chờ kiểm; không ghi checkpoint đạt khi mã1.
- Mức hoàn thành / tỷ lệ đóng góp do nhóm xác nhận (nếu dùng): Chờ cả nhóm xác nhận cuối T5; chưa tự gán tỷ lệ hoặc điểm đóng góp.
- Công cụ AI đã dùng và cách tự kiểm lại: Codex hỗ trợ cấu hình CVAT/calib, xuất bảng sức khỏe và kiểm mẫu job86. Khoa cho phép ngoại lệ AI xem 4 tổ hợp ảnh job86 trong phiên; ảnh/nhãn giữ ở local/ không commit. AI đã đối chiếu API với dữ liệu nguồn và số đo, chưa có xác nhận Khoa tự kiểm lại; Khoa bổ sung sau khi rà báo cáo.

## 7. Exit ticket — Tự trả lời đủ 3 câu

Khoa cung cấp ý ban đầu cho câu1 (“lệch calib, lệch frame”) và câu3 (“lệch frame hoặc lệch ID”), yêu cầu AI hỗ trợ viết câu2. AI rà soát câu1 theo dấu hiệu xe đỗ/xe chạy trong đề, làm rõ loại lệch frame ở câu3 và bổ sung cách kiểm tra; phần này không mô tả một lượt quan sát thực tế mới.

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời và giải thích: Nghiêng về lệch đồng bộ thời gian/frame giữa ảnh camera và dữ liệu LiDAR/nhãn, mã SNS hoặc PRC. Xe đỗ không đổi vị trí nên vẫn khớp, còn xe chạy đã di chuyển trong khoảng lệch thời gian nên hộp trượt khỏi ảnh. Lỗi calibration thường tác động cả xe đỗ lẫn xe chạy; cần thêm số đo để xác nhận, không kết luận calibration chỉ từ dấu hiệu này.
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời (AI hỗ trợ diễn đạt theo yêu cầu Khoa): Để sequence05 giữ vai trò kiểm tra độc lập, không bị dùng để chọn lại ngưỡng theo kết quả đã thấy. Nhóm chốt ngưỡng từ sequence01–04, lưu phiên bản bằng tag lock-d27, rồi chạy sequence05 đúng một lần bằng phiên bản đó để đánh giá khả năng áp dụng trên dữ liệu giữ lại.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Nguyên nhân thứ nhất: Sai ánh xạ/thứ tự frame hoặc timestamp trong nhãn track làm ghép sai hai vị trí liên tiếp hoặc tính sai khoảng thời gian. Cần phân biệt với lệch thời gian camera đơn thuần, vì implied_speed được tính từ vị trí và timestamp của nhãn 3D.
   - Nguyên nhân thứ hai: Track bị nhầm/tráo ID, khiến hai vị trí của hai xe khác nhau bị nối thành chuyển động của một xe.
   - Lượt mở ảnh đề xuất và dấu hiệu để phân biệt: Chọn frame ngay sau bước nhảy trên camera nhìn rõ đối tượng, chẳng hạn cam03/f12 ở cặp t4/t6 của seq03; kiểm ID/hộp đang bám đúng xe nào và đối chiếu tọa độ, timestamp của f11–12 bằng bảng nhãn đã có (không tốn thêm lượt ảnh). Nếu ID chuyển sang xe khác thì nghi tráo ID; nếu danh tính vẫn đúng, kiểm thứ tự frame/timestamp và độ dài bước thời gian. Đây là lượt kiểm đề xuất, không tự ghi là Khoa đã mở thêm ảnh.

## 8. Xác nhận trước khi nộp

- [ ] Đã thay mọi dấu `...`, ghi trung thực việc thực hiện và việc chưa kiểm.
- [ ] Minh chứng đối chiếu được với kết quả nhóm, đủ thông tin sequence/frame/track/camera khi liên quan.
- [ ] Đã tự trả lời đủ 3 câu Exit ticket.
- [ ] Đã gửi phần đóng góp cho P5 và tự nộp URL fork chung trên LMS theo hướng dẫn.

Tham chiếu: [TEAM.md](../../TEAM.md), [báo cáo nhóm](group_report.md), [đề lab](../../ngay-27/lab-27.md), [rubric](../../RUBRIC.md), [quy định nộp](../../SUBMISSION.md).

