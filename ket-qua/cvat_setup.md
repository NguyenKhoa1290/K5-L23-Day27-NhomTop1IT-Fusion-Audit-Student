# Bàn giao task CVAT · Nhóm 168 · Day 27

- Thời điểm kiểm tra: 14/12/2026, 10:31 GMT+7.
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
- Đã đóng gói 240 sidecar calibration `.jpg.json` theo build_cvat_task.py. **CVAT 2.74.1 thấp hơn bản ≥ 2.84 mà đề yêu cầu cho chiếu cuboid 3D lên ảnh camera.** Nhập được point cloud, ảnh ngữ cảnh và cuboid chưa chứng minh chức năng chiếu đã dùng được; lần kiểm này không quan sát hình ảnh hoặc xác nhận phép chiếu trên giao diện.
- `python -X utf8 check_setup.py --data data`: báo “Sẵn sàng” cho script/dữ liệu.
- `python -X utf8 check_setup.py --data data --cvat-url http://localhost:8080`: chưa đạt vì CVAT 2.74.1; không báo thiếu dữ liệu như lần kiểm trước.
- `python -X utf8 -m labkit --checkpoint team`: chưa đạt vì TEAM.md còn placeholder (email P5 và ghi nhận T1 chưa hoàn thiện).
- Chưa thay đổi phiên bản server, chưa kiểm định cờ, chưa tạo tag lock-d27 và chưa chạy sequence_05.

## 4. Vị trí tệp và bước tiếp theo

- Dữ liệu giải nén: `data/` — đã bị Git bỏ qua.
- Zip nhập CVAT và zip từng sequence: thư mục `../d27-cvat/` ngoài repo.
- Ánh xạ frame, payload nhãn và kết quả kiểm API: `local/cvat_168_frame_map.csv`, `local/cvat_168_annotations.json`, `local/cvat_168_verification.json` — không commit.
- Đã kiểm `git check-ignore` xác nhận dữ liệu/nhãn cục bộ và zip gốc bị bỏ qua; tài liệu này chỉ ghi số tổng hợp và liên kết task/job.
- Khoa có thể mở job 86; nhóm dùng job 85 cho phần làm quen T1. Hoàn thiện email P5 và quan sát T1 bằng kết quả thực tế, rồi kiểm checkpoint team.
- Để làm chức năng chiếu cuboid theo đề, cần xử lý chênh lệch phiên bản CVAT và kiểm lại khả năng calibration. Không tick G-T1-01/P2-02 chỉ từ việc nhập xong task.

Tham chiếu: [kế hoạch nhóm](../KE_HOACH_NHOM.md), [TEAM.md](../TEAM.md), [sổ lab](../ngay-27/lab-27.md).
