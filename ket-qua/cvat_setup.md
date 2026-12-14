# Bàn giao task CVAT · Nhóm 168 · Day 27

- Thời điểm nhập task: 14/12/2026, 10:31 GMT+7. Calib theo frame đã triển khai lúc **10:48:07 GMT+7** cùng ngày; xem mục 6.
- Thực hiện: Codex hỗ trợ Nguyễn Đăng Khoa theo yêu cầu tạo task/job mới.
- Server: http://localhost:8080 — CVAT **2.74.1**.
- Tài khoản sở hữu và nhận job: `nguyenkhoa`. Không lưu mật khẩu/token trong tài liệu hoặc tệp dự án.
- Task: [66 — D27-168-FusionAudit-seq01-04](http://localhost:8080/tasks/66).
- Đầu vào: `day27_practice.zip` do Khoa cung cấp, đã giải nén sequence 01–04 vào `data/`.

## 1. Kết quả nhập và chia job

Task mới có **80 frame LiDAR**, mỗi frame có 3 ảnh ngữ cảnh `cam01`, `cam03`, `cam05` (tổng **240 ảnh**). Đã nhập **41 track**, gồm **808 cuboid đang hiện diện theo frame** từ labels.json. Mỗi track có thuộc tính `track_id` nguồn và `sequence` để phân biệt các sequence; track được kết thúc ở ranh giới sequence để không kéo dài sang đoạn khác.

| Sequence | Job | Frame trong task CVAT | Frame nguồn | Phối hợp đề xuất | Track hoạt động | Cuboid theo frame |
| --- | --- | --- | --- | --- | --- | --- |
| sequence_01 | [85](http://localhost:8080/tasks/66/jobs/85) | 0–19 | 0–19 | P1 — Hùng | 10 | 200 |
| sequence_02 | [86](http://localhost:8080/tasks/66/jobs/86) | 20–39 | 0–19 | P2 — Khoa | 10 | 200 |
| sequence_03 | [87](http://localhost:8080/tasks/66/jobs/87) | 40–59 | 0–19 | P3 — Lượng | 10 | 200 |
| sequence_04 | [88](http://localhost:8080/tasks/66/jobs/88) | 60–79 | 0–19 | P4 — Toàn | 11 | 208 |

Theo yêu cầu của Khoa, cả 4 job được gán cho tài khoản dùng chung `nguyenkhoa`. Cột phối hợp là phân công trong nhóm, không phải bốn tài khoản CVAT khác nhau. P5 hỗ trợ tổng hợp và theo dõi tiến độ.

## 2. Cách đối chiếu frame và ghi nhật ký

- Bảng cờ trong `ket-qua/` và dữ liệu nguồn vẫn dùng sequence riêng với frame nguồn 0–19; không đổi script kiểm định sang số frame gộp.
- Khi CVAT hiển thị chỉ số frame của task, chuyển về nguồn bằng: frame nguồn = frame task − 20 × (số sequence − 1).
- Ví dụ: task frame 23 thuộc sequence_02, tương ứng frame nguồn 3.
- Khi chuyển sang dùng số thứ tự hiển thị bắt đầu từ 1 trên giao diện, đối chiếu chỉ số frame 0-based từ metadata/tên frame trước khi ghi; không mặc định số đang thấy là frame nguồn.
- Người duyệt gửi sequence/frame nguồn/camera/track/reason/finding cho P3. P3 là đầu mối ghi audit_log.csv; reviewer dùng P1–P5 theo người thực sự duyệt, dù đăng nhập chung.
- Việc tải dữ liệu và kiểm metadata qua API không phải xác nhận cờ bằng mắt. Chưa ghi quan sát T1 hay cờ đúng/sai từ lần nhập này.

## 3. Kiểm tra đã thực hiện và giới hạn

- API tạo task: trả 201, task ID 66; tải dữ liệu: trả 202, yêu cầu xử lý kết thúc ở trạng thái `finished`.
- Metadata: task `dimension=3d`, size 80; thứ tự frame khớp ánh xạ và cả 80 frame đều có 3 ảnh ngữ cảnh.
- API annotation: 41 track tổng; kiểm từng job có đúng sequence, 10/10/10/11 track hoạt động và 200/200/200/208 cuboid. Cả 4 job đã gán cho `nguyenkhoa`.
- Đã đóng gói 240 sidecar calibration `.jpg.json` theo build_cvat_task.py. **Bản đang chạy có overlay calib tùy chỉnh dù API server báo 2.74.1**; xem mục 5. Đã tích hợp calib Day 27 theo 80 frame và đối chiếu phép chiếu bằng số liệu ở mục 6; chưa xác nhận quan sát ảnh/cờ bằng mắt.
- `python -X utf8 check_setup.py --data data`: báo “Sẵn sàng” cho script/dữ liệu.
- `python -X utf8 check_setup.py --data data --cvat-url http://localhost:8080`: bộ kiểm gốc chưa đạt do điều kiện số phiên bản 2.74.1 < 2.84; bộ kiểm này không phát hiện overlay tùy chỉnh. Không sửa bộ kiểm để bỏ qua lỗi; bổ sung minh chứng khả năng của bản tùy chỉnh ở mục 5.
- `python -X utf8 -m labkit --checkpoint team`: chưa đạt vì TEAM.md còn placeholder (email P5 và ghi nhận T1 chưa hoàn thiện).
- Chưa thay đổi phiên bản server, chưa kiểm định cờ, chưa tạo tag lock-d27 và chưa chạy sequence_05.

## 4. Vị trí tệp và bước tiếp theo

- Dữ liệu giải nén: `data/` — đã bị Git bỏ qua.
- Zip nhập CVAT và zip từng sequence: thư mục `../d27-cvat/` ngoài repo.
- Ánh xạ frame, payload nhãn và kết quả kiểm API: `local/cvat_168_frame_map.csv`, `local/cvat_168_annotations.json`, `local/cvat_168_verification.json` — không commit.
- Đã kiểm `git check-ignore` xác nhận dữ liệu/nhãn cục bộ và zip gốc bị bỏ qua; tài liệu này chỉ ghi số tổng hợp và liên kết task/job.
- Khoa có thể mở job 86; nhóm dùng job 85 cho phần làm quen T1. Hoàn thiện email P5 và quan sát T1 bằng kết quả thực tế, rồi kiểm checkpoint team.
- Calib Day 27 đã được nạp theo frame ở mục 6. Người dùng tải lại toàn bộ trang job để nhận script mới rồi thực hiện quan sát T1; checkpoint team vẫn cần thông tin/quan sát thực tế. Bộ kiểm version gốc vẫn báo < 2.84, không sửa checker để che kết quả này.

## 5. Kiểm tra chức năng calib tùy chỉnh đang chạy

Theo câu hỏi của Khoa sau khi bàn giao, đã kiểm mã/config trong container UI và nội dung HTTP phục vụ trực tiếp:

- Image UI: `cvat/ui:local-intensity-fix`. Nginx mount và phục vụ `vf-cuboid-overlay.js`; trang gốc có script `/vf-cuboid-overlay.js`. Bản HTTP trùng bản trong container, SHA-256 `fda6beec859a678d69262b7d175ea1ff1743f590b6939dfc3e53c9c56c98a5da`.
- Có chức năng chiếu cuboid 3D lên camera, bật/tắt “Chiếu 3D”, lưới “Cam 3D” và nút tùy chọn “Nạp calib (json / txt)”.
- Parser hỗ trợ JSON kiểu VF/ONCE, camera JSON tổng quát và KITTI TXT; có xử lý nội/ngoại tham số và distortion. Phạm vi calib: task, project hoặc global.
- Cơ chế nạp thủ công ban đầu lưu calib trong **localStorage của trình duyệt theo origin**, không theo tài khoản trên server. Tích hợp ở mục 6 bổ sung bundle task 66 được phân phối qua script dùng chung, để mỗi origin/trình duyệt tự nhận đúng bản quản lý khi tải trang.
- Trước CALIB-02, parser từ chối calib_log.json gốc vì cấu trúc `intrinsic`, `image_size`, `cam_to_velo_by_frame`. CALIB-02 đã chuyển đúng dữ liệu nguồn sang bundle theo frame và bổ sung parser/resolver, không dùng calib tĩnh cho toàn task.
- Thử chuyển một frame thành JSON camera chuẩn **chỉ trong bộ nhớ**: parser nhận đúng cam01/cam03/cam05. Không xuất/nạp calib tĩnh một frame để dùng cho toàn bộ task 80 frame.
- Task 66 gộp 4 sequence: bản tích hợp hiện chọn calibration theo chỉ số task frame, ánh xạ đúng sequence/frame nguồn. Không đọc hoặc xác nhận các quan sát ảnh mà Khoa thực hiện trong trình duyệt.
- Đây là kiểm mã/parser và đường phục vụ, chưa kiểm hình ảnh hoặc kết luận phép chiếu của task 66 đã đúng.

Minh chứng cục bộ không commit: `local/vf-cuboid-overlay.running.js` (parser từ dòng 201, scope từ dòng 300, điều khiển từ dòng 819), `local/cvat-index.running.html`, `local/cvat-nginx.running.conf`, `local/cvat_calib_custom_check.json`.

## 6. Đã nạp calib dùng chung cho task 66 — CALIB-02

- Triển khai: **14/12/2026 10:48:07 GMT+7**. Task/job và annotation giữ nguyên; chỉ tích hợp calib vào overlay đang được phục vụ.
- Nguồn: calib_log.json của sequence 01–04 cùng frame map đã dùng khi nhập task. Có **80 bộ theo frame, mỗi bộ đủ cam01/cam03/cam05**, tổng 240 camera calibration; giữ nguyên calibration được bàn giao, không tự hiệu chỉnh lỗi của bài.
- Bundle `day27-frame-calibration-v1` chứa task ID 66 và ánh xạ task frame → sequence/frame nguồn. Đã bổ sung parser và resolver để thay calibration khi đổi frame, gồm các ranh giới 19→20, 39→40 và 59→60.
- Script được server phục vụ kèm bundle quản lý theo task. Khi tải lại trang, trình duyệt tại localhost hoặc domain public được forward cùng server tự nhận và lưu scope `task:66`; không phải nạp tay trên từng máy. Calib task/project khác được giữ nguyên. Sau khi cài bản quản lý, các thay thế thủ công do người dùng nạp riêng vẫn được giữ khi tải lại trang.
- Quy ước LiDAR Day 27 được áp dụng riêng cho bundle này: yaw offset 0°, không đảo dài/rộng. Hai điều khiển tương ứng bị khóa khi dùng bundle Day 27; cài đặt của các dataset khác không bị ghi đè. Nội tham số và nghịch đảo ngoại tham số lấy từ dữ liệu nguồn; không áp dụng méo ống kính cho gói tổng hợp.
- Không cần khởi động lại Docker hoặc thay phiên bản CVAT; đã ghi vào tệp bind mount của UI nên có hiệu lực sau khi tải trang mới và tồn tại khi container được tạo lại với cấu hình mount hiện tại.

### Kiểm tra trước và sau triển khai

- Toàn bộ JavaScript qua kiểm cú pháp; resolver chọn đúng 80 frame, chặn frame ngoài phạm vi và không áp calib sang task khác.
- So sánh **19.392 điểm góc cuboid** với mã hình học của bài: 18.920 điểm được chiếu, 472 điểm được loại bởi mặt phẳng gần; sai số lớn nhất **1.8189894035458565e-12 px**.
- So sánh 808 bộ góc cuboid: sai số lớn nhất **1.7763568394002505e-15 m**, kể cả khi mô phỏng tùy chọn trục của dataset khác đã được lưu trước đó.
- Kiểm nạp lại localStorage, giữ calib của task khác, fallback tên frame và cài đặt từ bộ nhớ trống đều đạt.
- Sau triển khai, HTTP trả 200 và nội dung script có SHA-256 **6e42a71d329e8c5e2f090e2a82a4621e55a3d0efeea77bf726914ee54f0b2e3a**, trùng bản đã kiểm. Script đang phục vụ tự chọn đúng calib tại frame 0/20/40/60 của 4 job trong kiểm tra cô lập.
- Đây là kiểm mã, dữ liệu và phép chiếu bằng số; chưa mở ảnh để xác nhận cờ/quan sát T1. Không phát sinh xác nhận đúng/sai hoặc dòng audit_log do phiên nạp calib này.

### Cách dùng và khôi phục

1. Mở [job 86 của Khoa](http://localhost:8080/tasks/66/jobs/86), nhấn **Ctrl+F5** để tải lại toàn bộ giao diện.
2. Bật **Chiếu 3D**, mở **Cam 3D** hoặc ảnh ngữ cảnh. Trong tùy chọn, nguồn calib phải ghi dạng `Day27 task:66 sequence_02 frame:0 (CVAT:20)` tại đầu job 86 và đổi theo frame khi chuyển.
3. Các thành viên mở job 85/87/88 và tải lại trang tương tự; domain public dùng cùng đường dẫn job. Người thực sự quan sát phối hợp P3 để ghi lượt theo đề, không suy ra quan sát từ kiểm kỹ thuật.

Đường dẫn nguồn đang chạy trong WSL: `/home/nguyenkhoa/cvat-day2/sam3-ui/vf-cuboid-overlay.js`. Bản sao lưu trước tích hợp: `/home/nguyenkhoa/cvat-day2/sam3-ui/vf-cuboid-overlay.before-day27-20261214-104807.js`. Có thể khôi phục nội dung từ bản sao lưu rồi tải lại trang nếu cần; không tác động task/annotation.

Minh chứng cục bộ không commit: `local/day27_task66_calibration.json`, `local/day27_calibration_manifest.json`, `local/day27_calibration_test_result.json`, `local/prepare_day27_calibration.py`, `local/vf-cuboid-overlay.day27.js`. Không đưa ma trận calibration/payload dữ liệu lên Git.

Tham chiếu: [kế hoạch nhóm](../KE_HOACH_NHOM.md), [TEAM.md](../TEAM.md), [sổ lab](../ngay-27/lab-27.md).

## 7. Sửa nhãn và calib đã xác nhận — 2026-12-14T12:51:41+07:00

Theo chỉ đạo mới Khoa, Codex đã sửa qua API đúng60 cuboid, xóa8 cuboid của track ma; task66 hiện40 track/800 cuboid, task67 có10/200. Bundle calib task66/cam03 f8–19 vàtask67/cam01 f12–19 đã phục hồi từ đoạn trước lỗi vàđổi revision để tải mới. Các số đếm/calib nguồn ở mục trước là lịch sử lúc nhập; không còn mô tả trạng thái hiện tại sau sửa. Đã sao lưu vàđọc lại toàn bộ API, kiểmHTTP/cú pháp/hình học; tải lại trangCtrl+F5 để nhận calib. Chi tiết, giới hạn sync/chưađạt checkpoint vàminh chứng tại [cvat_repair_report.md](cvat_repair_report.md).
