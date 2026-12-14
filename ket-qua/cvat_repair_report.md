# Sửa nhãn/cuboid và calib trên CVAT local

- Mã việc: **CVAT-REPAIR-01**; hoàn tất phần nhãn/cuboid/calib lúc **2026-12-14T12:51:41+07:00**.
- Người giao: Nguyễn Đăng Khoa — **2A202603168 (P2)**, hỗ trợ Phạm Văn Hùng — **2A202603161 (P1)**. Khoa truyền đạt thầy cho phép AI sửa qua API và chốt phạm vi “Sửa nhãn/cuboid và calib đã xác nhận lỗi trên CVAT”. **Codex trực tiếp thực hiện**, không ghi Hùng đã tự thao tác.
- Đích: [task66](http://localhost:8080/tasks/66) (job85–88, seq01–04) và [task67/job89](http://localhost:8080/tasks/67/jobs/89) (seq05). Dữ liệu đọc lại sau PATCH là căn cứ hoàn tất, không chỉ dựa vào phản hồi HTTP200.
- Giữ nguyên dữ liệu lab trong `data/`, ngưỡng, audit_log, các flags trước sửa, kết quả lần chạy hold-out duy nhất và tag. Báo cáo/QC cũ mô tả bộ dữ liệu gốc; bản sửa CVAT là trạng thái mới sau kiểm định, không thay bằng chứng đánh giá gốc.

## 1. Các sửa đã áp dụng và kiểm đọc lại

| Sequence / phạm vi | Sửa trên CVAT | Kết quả sau sửa |
| --- | --- | --- |
| seq01, track3, f10–19 (task10–19) | Khôi phục chiều dài theo10 frame ổn định trước lỗi: **5.43960851→4.35168681m**, giữ tâm/rộng/cao/hướng | CV chiều dài toàn20 frame **≈0** (2.04e−16) |
| seq03, track2, f6–9 (task46–49) | Khôi phục yaw theo frame5, đảo180° bị sai; giữ các trường còn lại | Bước nhảy yaw sau quy đổi góc **0°** |
| seq03, track4 và6, f12–19 (task52–59) | Hoán trả hình học về đúng ID, giữ ID track/shape và metadata | Tốc độ từng bước lớn nhất **0.990/1.135m/s**, dưới2m/s |
| seq04, track5, f0–19 (task60–79) | Thu chiều dài **9.50→4.89m** theo LiDAR; không đổi tâm/rộng/cao/yaw | Giữ nguyên toàn bộ số điểm hỗ trợ phía trên nền; residual trung vị cam01/cam05 **1.236/1.585px**, dưới3.5px |
| seq04, track90, f4–11 (task64–71) | Xóa track ma đã xác nhận, gồm8 cuboid nhìn thấy | Không còn track90 trong API; seq04 còn200 cuboid/10 track |
| seq05, track3 và8, f15–19 (task15–19) | Hoán trả hình học từ sau bước chuyểnf14→15. Đối chiếu toàn chuỗi bằng tọa độ/timestamp để xác định đoạn đổi ID | Tốc độ từng bước lớn nhất **0.964/7.748m/s**, dưới2/30m/s |

**Căn cứ chiều dài4.89m:** chọn chiều dài nhỏ nhất, làm tròn lên0.01m, vẫn bao toàn bộ điểm LiDAR phía trên nền tại tâm/hướng hiện có qua20 frame. Đây là số đo từ point cloud, không lấy ước lượng trực quan4.5m làm chiều dài cố định. Sau sửa số điểm hỗ trợ từng frame không giảm; luật kích thước [3,6]m được đáp ứng.

Đã PATCH update5 track của task66, delete riêng track90, update2 track của task67. Đọc lại xác nhận **50+10=60 cuboid nhìn thấy được sửa đúng dự kiến**, **8 cuboid ma bị xóa**; task66 hiện **40 track/800 cuboid**, task67 **10 track/200 cuboid**. **35 track còn lại của task66 và8 track còn lại của task67 giữ nguyên**, bao gồm các chỉnh sửa sẵn có trên seq02. CVAT tự chuẩn hóa3 keyframe `outside=true` tại ranh giới segment theo hình học keyframe trước; đã kiểm và ghi riêng, không tính thành cuboid nhìn thấy mới.

## 2. Calib đã sửa và triển khai

| Phạm vi | Cách sửa có căn cứ | Kiểm sau triển khai |
| --- | --- | --- |
| Task66, seq01/cam03, f8–19 | Khôi phục mount của đoạn trước lỗi; các mountf0–7 giống hệt nhau, dùngf7 làm tham chiếu. Cập nhật cả cam_to_velo và ma trận nghịch đảo | Góc từ trung vị residual lớn nhất theo frame **0.19594°**, dưới0.5° |
| Task67, seq05/cam01, f12–19 | Khôi phục mount của đoạn trước lỗi; các mountf0–11 giống hệt nhau, dùngf11 làm tham chiếu | Góc từ trung vị residual lớn nhất theo frame **0.16592°**, dưới0.5° |

Calib của bản CVAT này được overlay tùy chỉnh quản lý, không có trường calib trong endpoint annotation dùng để PATCH cuboid. Vì vậy **nhãn sửa bằng REST API**, còn **calib được sửa trong bundle theo task/frame của overlay đang phục vụ**, không gọi một endpoint calib không tồn tại. Đã đổi revision để các trình duyệt nhận bản mới khi tải lại trang. Đúng **20/300 tổ hợp camera–frame** được sửa; nội tham số, distortion,280 tổ hợp khác và calib của task khác được giữ nguyên.

- Tệp đang phục vụ: `/vf-cuboid-overlay.js`; HTTP200, byte-for-byte khớp bản đã kiểm cú pháp `node --check`.
- SHA-256 đang phục vụ: **6bf3cce0707c1709dc32ca269e02a6616a01cca7f92b974acd430a6ac0b6eaa2**.
- Sai số lớn nhất khi nhân mount với nghịch đảo: **4.813e-17**.
- Người dùng nhấn **Ctrl+F5** khi mở job85 hoặc89 để nhận calib mới. Kết quả residual ở trên kiểm bằng cuboid đọc lại từ API và calib đã được server phục vụ; chưa có lượt xem ảnh mới sau sửa.

## 3. Phần còn lỗi và giới hạn của kết quả

- **Seq03/cam05 là lỗi đồng bộ thời gian**, không phải hai lỗi calib ở trên. Sau sửa nhãn, residual f0–9 vẫn **xe đỗ1.930px / xe chạy12.480px**. Không đổi mount để che dấu hiệu này; vẫn cần xác định offset và cặp timestamp/frame có căn cứ hoặc dữ liệu đồng bộ lại trước khi Release. Không tuyên bố mọi lỗi trên CVAT đã hết.
- Chạy `python -m labkit --checkpoint flags` và `--checkpoint holdout` sau sửa: **cả hai mã1**, cùng lỗi lịch sử `sequence_01 track9 dùng5 lượt (tối đa3)`. API sửa nhãn/calib không đảo ngược số lượt mở ảnh. Không xóa/đổi track trong audit, không sửa checker/ngưỡng để có mã0.
- Tag local và remote **lock-d27→f71bfcb99cf80ff516ef2f2d9e83e52b9b993375** vẫn khớp. Đây là tag đã tạo trước hold-out, không thay bằng tag mới sau khi đã xem/sửaseq05.
- `flags_holdout.csv` giữ nguyên hash **ce6487f69e9eca6cb0b5c95f2936fe99d534343726dd9d67a7030a9a00c18b9f**; không chạy lại bộ sinh cờseq05. Chỉ tính trực tiếp residual/tốc độ/hỗ trợ để kiểm sửa; không biến lần kiểm sửa thành kết quả hold-out mới.
- Không mở thêm ảnh trong lượt sửa này.4 lượt AI kiểm định trước vẫn đang bàn giao P3; audit chính hiện18 dòng, tổng sau P3 ghi đủ sẽ22/30.

## 4. Sao lưu và bàn giao

- Bản gốc và bản đọc lại: `local/cvat_repair/task66_before.json`, `task67_before.json`, `task66_after.json`, `task67_after.json`.
- Payload và danh sách thay đổi: `task66_update.json`, `task66_delete.json`, `task67_update.json`, `geometry_changes.json`; dữ liệu thô được Git ignore, không commit.
- Bản sao overlay trước sửa: `local/cvat_repair/overlay_before.js` và bản backup cùng thư mục WSL của script đang chạy. Metadata đường dẫn backup trong `local/cvat_repair/calibration_deployment.json`.
- Kiểm tra thực tế: `api_apply_log.json`, `api_readback_verification.json`, `post_repair_verification.json`, `overlay_change_manifest.json`, `overlay_served.js` trong `local/cvat_repair/`.
- Nếu cần khôi phục, trước hết kiểm không có người khác sửa sau snapshot `after`, rồi khôi phục annotation từ `before` và overlay backup; không tự ghi đè công việc mới.
- P1/Hùng và P2/Khoa nhận trạng thái CVAT đã sửa; P4/Toàn dùng biên bản để kiểm mở lại đúng phạm vi, không tự Release seq03/cam05 hoặc coi checkpoint đã đạt. P3 giữ nhật ký; P5 dùng số liệu sửa thực tế và ghi rõ lỗi còn lại.
