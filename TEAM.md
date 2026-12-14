# Team · Day 27

## Thông tin nhóm

- Tên nhóm (mã nhóm): 168
- Lớp / Level: L2
- Nhánh thực hiện (chọn A / B / C): A
- Ngày thực hành: 14/12/2026
- Nhóm trưởng: Nguyễn Đăng Khoa — 2A202603168 (P2).
- Repo hiện tại: https://github.com/NguyenKhoa1290/K5-L23-Day27-NhomTop1IT-Fusion-Audit-Student
- Tên repo khi nộp: đối chiếu [SUBMISSION.md](SUBMISSION.md).

## Thành viên

Đây là phân công đề xuất cho 5 thành viên, chưa phải xác nhận đã hoàn thành công việc. Nhóm thống nhất vai trò trước khi làm và thay các dấu `...` bằng thông tin thực tế. Dùng bí danh P1–P5 trong cột `reviewer` của `ket-qua/audit_log.csv`.

| STT | Họ tên | MSSV | Email | Bí danh | Vai trò |
| --: | ------ | ---- | ----- | ------- | ------- |
| 1 | Phạm Văn Hùng | 2A202603161 | hungpham10122004@gmail.com | P1 | Trưởng guideline: phân tích track, chốt ngưỡng và lý do |
| 2 | Nguyễn Đăng Khoa | 2A202603168 | khoabeoloidom@gmail.com | P2 | Nhóm trưởng kiêm phụ trách kỹ thuật: chốt phân công, kiểm kết quả, môi trường, script, CSV, checkpoint và Git |
| 3 | Lê Đức Lượng | 2A202603137 | haryluong1@gmail.com | P3 | Trưởng nhật ký: audit_log.csv, ngân sách và precision |
| 4 | Trịnh Xuân Toàn | 2A202603121 | trinhtoant2005@gmail.com | P4 | Trưởng QC: nguyên nhân, qc6.csv và decision.md |
| 5 | Bùi Văn Thắng | 2A202603150 | thangbv04@gmail.com | P5 | Thư ký kiêm hỗ trợ điều phối: theo dõi tiến độ, tổng hợp báo cáo, 5 slide và hỗ trợ trình bày |

## Công việc và bàn giao

Tiến độ chính thức theo [KE_HOACH_NHOM.md](KE_HOACH_NHOM.md): mọi thành viên/AI nhận việc theo mã, ghi minh chứng và tick tại đó. AI phải đọc [AGENTS.md](AGENTS.md) trước khi làm; bảng dưới mô tả phân công, không thay thế checklist chung.

1. **P1 — Phạm Văn Hùng:** phân tích `track_health_01.csv` đến `track_health_04.csv`; điền `ket-qua/thresholds.yaml` với số liệu và lý do; giữ `calib_deg: 0.5`; bàn giao ngưỡng cho P2 trước phút 40 và cùng nhóm rà soát trước khi khóa ở phút 80.
2. **P2 — Nguyễn Đăng Khoa (nhóm trưởng):** thống nhất và chốt phân công cùng nhóm, xử lý vướng mắc, rà soát kết quả và báo cáo cuối; phụ trách kiểm môi trường, xuất bảng sức khỏe và cờ sequence 01–04; cập nhật `checked/correct` từ kết quả duyệt do P3 tập hợp; chạy checkpoint, commit/tag/push theo đề; chạy sequence 05 đúng một lần sau `lock-d27`; bàn giao CSV và mã commit cho P4/P5. P5 hỗ trợ theo dõi tiến độ và soạn báo cáo để chia tải.
3. **P3 — Lê Đức Lượng:** là người duy nhất ghi `ket-qua/audit_log.csv`, đủ sequence/frame/track/camera/reviewer/reason/finding; giữ quỹ ≤ 30 lượt toàn nhóm, ≤ 10/sequence, ≤ 3/track; tổng hợp `ket-qua/check_report.md`, precision dạng đúng/đã xem và số đo xe đỗ/xe chạy từ P1/P2/P4.
4. **P4 — Trịnh Xuân Toàn:** đối chiếu cờ với bằng chứng; xác định họ lỗi, mã LBL/MDL/SNS/PRC và phạm vi camera/track/frame; lập `ket-qua/qc6.csv` theo camera × sequence và `ket-qua/decision.md`; mọi Hold/Rework có điều kiện kiểm lại; bàn giao kết luận có số cho P5 trước phút 135.
5. **P5 — Bùi Văn Thắng (thư ký, hỗ trợ điều phối):** theo dõi mốc 15/40/80/95/135 phút và báo tiến độ/vướng mắc cho nhóm trưởng; thu báo cáo cá nhân; tổng hợp `report/team/group_report.md`; xuất 5 slide thành `ket-qua/present.pdf`; gửi P2 rà soát, hỗ trợ tổ chức trình bày 6 phút và chất vấn 3 phút theo phân công đã thống nhất.

Mọi thành viên cùng phân tích, xác nhận cờ, tự báo cáo đóng góp và trả lời 3 câu Exit ticket. Vai trò chính không thay thế trách nhiệm học và báo cáo của từng người. Phần nâng cao chỉ phân công thêm nếu nhóm chọn làm và phần chính đúng tiến độ.

## Bố trí CVAT dùng chung theo chỉ đạo nhóm trưởng

- Khoa yêu cầu dùng chung tài khoản `nguyenkhoa` trên server `http://localhost:8080`, thay cho đề xuất nhiều máy. Không lưu mật khẩu trong hồ sơ.
- Task mới: [66 — D27-168-FusionAudit-seq01-04](http://localhost:8080/tasks/66), gồm 80 frame và 4 job, tất cả đã gán cho tài khoản dùng chung.
- Sequence 01: [job 85](http://localhost:8080/tasks/66/jobs/85), frame task 0–19; P1/Hùng phối hợp.
- Sequence 02: [job 86](http://localhost:8080/tasks/66/jobs/86), frame task 20–39; P2/Khoa phối hợp.
- Sequence 03: [job 87](http://localhost:8080/tasks/66/jobs/87), frame task 40–59; P3/Lượng phối hợp.
- Sequence 04: [job 88](http://localhost:8080/tasks/66/jobs/88), frame task 60–79; P4/Toàn phối hợp. P5 hỗ trợ tổng hợp và tiến độ.
- Sequence05 đã chạy đúng1 lần sau tag lock-d27→f71bfcb; để hỗ trợ Hùng kiểm định theo yêu cầu Khoa, đã nhập riêng [task67](http://localhost:8080/tasks/67) / [job89](http://localhost:8080/tasks/67/jobs/89), frame nguồn=frame task0–19,10 track/200 cuboid và calib đúng từng frame. Codex đã xem4 ảnh theo ngoại lệ Khoa, bàn giao3 cờ đúng và4 lượt cho P3; không nhận là Hùng trực tiếp quan sát. Xem [biên bản kiểm định AI](ket-qua/seq05_ai_review_handoff.md).
- Khi ghi flags/audit_log, dùng frame nguồn của từng sequence (0–19); xem [ánh xạ và biên bản nhập](ket-qua/cvat_setup.md). Mọi người phối hợp trước khi sửa cùng job; P3 là người duy nhất ghi audit_log.csv, reviewer là người thực sự duyệt P1–P5.
- Server báo 2.74.1 nhưng UI có overlay calib tùy chỉnh (Chiếu 3D, Cam 3D, Nạp calib JSON/TXT). Đã nạp calib Day 27 đúng 80 frame cho task 66 qua script dùng chung và đối chiếu phép chiếu bằng số; mọi người nhấn Ctrl+F5 trên trang job để nhận. Bộ kiểm gốc vẫn báo điều kiện số phiên bản; chưa xác nhận quan sát T1/cờ bằng mắt. Xem [biên bản kỹ thuật](ket-qua/cvat_setup.md).

## Ghi nhận T1 · Ba nhân chứng (frame 0, sequence 01)

Người quan sát: P1 — Phạm Văn Hùng, job 85 (frame 0 của task = frame 0 của sequence_01, đã xác nhận qua overlay). Chỉ xem frame 0; không sửa cuboid, không lưu job.

- Xe đỗ track: 2. Kiểm thêm xe đỗ track 1: khớp ở cam01 và cam05, nằm ngoài khung cam03.
- Xe chạy track: 9. Track 7 (xe chạy nhanh hơn) bị track 9 che ở cam01 nên không dùng làm mốc.
- Quan sát điểm LiDAR, cuboid 3D và ảnh camera: điểm LiDAR nằm trong cuboid ở các track đã kiểm (1, 2, 7, 9). Hộp chiếu khớp thân xe ở cả cam01, cam03, cam05; riêng track 2 ở cam05 chỉ lộ một mép ở rìa trái ảnh, mép hộp trùng mép xe.
- Nhân chứng đang bất đồng (nếu có): không thấy bất đồng ở frame 0; cả xe đỗ và xe chạy đều khớp, chưa có dấu hiệu lệch calibration hay đồng bộ tại frame này. Các frame sau chưa kiểm.

## Cá nhân

Mỗi thành viên tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Đã tạo sẵn các mẫu:

- [Phạm Văn Hùng — 2A202603161](report/team/2A202603161_PhamVanHung.md).
- [Nguyễn Đăng Khoa — 2A202603168](report/team/2A202603168_NguyenDangKhoa.md).
- [Lê Đức Lượng — 2A202603137](report/team/2A202603137_LeDucLuong.md).
- [Trịnh Xuân Toàn — 2A202603121](report/team/2A202603121_TrinhXuanToan.md).
- [Bùi Văn Thắng — 2A202603150](report/team/2A202603150_BuiVanThang.md).
- [Báo cáo nhóm](report/team/group_report.md), [hướng dẫn điền](report/team/README.md).

## Chỉ đạo tiếp tục mốc khóa và hold-out — 2026-12-14T12:19:01+07:00

Khoa giao P2/Codex gắn `lock-d27` và chạy seq05 đúng một lần sau tag đã push. Checkpoint flags vẫn trả1 do seq01/track9 dùng5/3 lượt; giữ nguyên sai lệch, không nhận là coach đã miễn vi phạm. Ngưỡng giữ nguyên f1457aa. P2-07 do P2/Codex nhận độc quyền tại kế hoạch; P3 tiếp tục giữ audit_log, P4 chốt QC/decision sau khi nhận cờ tự động.

Kết quả lúc 2026-12-14T12:20:57+07:00: đã push `lock-d27` trỏ `f71bfcb`, chạy seq05 đúng1 lần lúc12:19:42–12:19:43 GMT+7, xuất3 cờ tự động chưa duyệt trong `ket-qua/flags_holdout.csv`. Không chạy lại. Checkpoint holdout trả1 do lỗi ngân sách cũ; bàn giao P3/P4 xác nhận và chốt QC/decision. Chi tiết tại [nhật ký hold-out](ket-qua/p2_holdout_handoff.md).

## Trạng thái CVAT sau sửa theo chỉ đạo Khoa — 2026-12-14T12:51:41+07:00

Khoa giao Codex hỗ trợ Hùng sửa nhãn/cuboid và calib, theo thông báo thầy cho phép AI sửa quaAPI. Đã sao lưu rồi sửa60 cuboid vàxóa8 cuboid ma: task66 hiện40 track/800 cuboid, task67 có10 track/200 cuboid. Calib seq01/cam03 từf8 vàseq05/cam01 từf12 đã phục hồi; tải lại job bằngCtrl+F5 để nhận. Giữ nguyên dữ liệu/flags/ngưỡng/tag dùng đánh giá ban đầu. Lỗi đồng bộ seq03/cam05 vàvi phạm lượt5/3 chưa được giải quyết. Xem [biên bản sửa CVAT](ket-qua/cvat_repair_report.md). Codex là người thao tác, không nhận Hùng đã tự thực hiện.

## Phương án tự xử lý vi phạm quỹ — 2026-12-14T16:07:05+07:00

Khoa truyền đạt thầy giao nhóm tự thống nhất. Theo yêu cầu Khoa, Codex lập [biên bản giải trình](ket-qua/giai_trinh_vi_pham_quy.md): giữ nguyên seq01/track9 có 5 lượt trên trần 3, công bố tiêu chí quỹ không đạt, dùng mức tự đánh giá bảo thủ 0/4 riêng phần quỹ và tiếp tục hoàn thiện hồ sơ kèm sai lệch. Không coi đây là thầy miễn giới hạn, duyệt điểm hoặc checkpoint đạt; không giả lập chữ ký cả 5 thành viên. P3 giữ audit/check_report, P5 trích quyết định vào báo cáo/slide, Khoa lưu mã thoát thực tế. Không còn yêu cầu dừng mọi việc để chờ thầy; hoàn thiện phần còn lại theo kế hoạch mục2.1.
