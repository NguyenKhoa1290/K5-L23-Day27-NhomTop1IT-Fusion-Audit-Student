# Báo cáo nhóm · Day 27 — Kiểm định hợp nhất Camera–LiDAR

> MẪU CHƯA HOÀN THIỆN. Phân công dưới đây là đề xuất; kết quả phải điền từ tệp kỹ thuật và lượt kiểm thực tế. Thay mọi dấu `...` trước khi nộp. Mục chưa kiểm ghi rõ tình trạng và điều kiện kiểm thêm; không tự ghi số 0 hoặc kết luận Release.

## 1. Thông tin nhóm

- Tên nhóm: ...
- Lớp / Level: ...
- Ngày thực hành: ...
- Giảng viên / Coach: ...
- Nhánh thực hiện (A / B / C): ...
- Repo: https://github.com/NguyenKhoa1290/K5-L23-Day27-NhomTop1IT-Fusion-Audit-Student
- Commit khóa ngưỡng tại `lock-d27`: ...
- Commit bài nộp cuối: ...
- Nhóm trưởng: Nguyễn Đăng Khoa — 2A202603168 (P2).
- Người tổng hợp đề xuất: Bùi Văn Thắng — 2A202603150.

## 2. Thành viên và kết quả phân công

Chi tiết bàn giao: [TEAM.md](../../TEAM.md). Kết quả và minh chứng chỉ điền sau khi thực hiện; nếu ghi tỷ lệ đóng góp, cả nhóm phải thống nhất.

| Bí danh | Họ tên | MSSV | Nhiệm vụ chính đề xuất | Kết quả / minh chứng | Hoàn thành / đóng góp |
| --- | --- | --- | --- | --- | --- |
| P1 | Phạm Văn Hùng | 2A202603161 | Phân tích track, lựa chọn và giải thích ngưỡng | ... | ... |
| P2 | Nguyễn Đăng Khoa | 2A202603168 | Nhóm trưởng: chốt phân công, rà soát kết quả; phụ trách script, CSV, checkpoint, khóa ngưỡng và hold-out | ... | ... |
| P3 | Lê Đức Lượng | 2A202603137 | Nhật ký mở ảnh, ngân sách, precision và check_report.md | ... | ... |
| P4 | Trịnh Xuân Toàn | 2A202603121 | Phân tích nguyên nhân, QC 6 và quyết định bàn giao | ... | ... |
| P5 | Bùi Văn Thắng | 2A202603150 | Thư ký, hỗ trợ theo dõi tiến độ, tổng hợp báo cáo và 5 slide | ... | ... |

## 3. Mục tiêu, phạm vi và tiến độ

- Mục tiêu: kiểm định tính nhất quán giữa ảnh camera, điểm LiDAR và cuboid 3D; đề xuất Release / Hold / Rework dựa trên bằng chứng.
- Phạm vi: sequence 01–04 để chọn ngưỡng/xác nhận; sequence 05 kiểm sau khóa ngưỡng. Camera: `cam01`, `cam03`, `cam05`.
- Môi trường thực tế (hệ điều hành, Python, phiên bản CVAT): ...
- Cách bố trí máy CVAT và phối hợp duyệt: ...
- Nhánh chọn và nội dung bổ sung tương ứng (A: chỉnh ngưỡng; B: thêm 2 luật và bảng xe đỗ/xe chạy; C: CUSUM, hồi quy và recall có mẫu số): ...

| Chặng | Thời gian theo đề | Người chính đề xuất | Sản phẩm cần có | Tình trạng thực tế |
| --- | --- | --- | --- | --- |
| T1 | 0–15 phút | P2 chủ trì, P5 hỗ trợ; cả nhóm tham gia | TEAM.md, ghi nhận ba nhân chứng | ... |
| T2 | 15–40 phút | P1, P2 | track_health_01–04.csv, thresholds.yaml | ... |
| T3 | 40–80 phút | P2, P3; P1/P4 cùng duyệt | flags_01–04.csv, audit_log.csv, check_report.md, tag lock-d27 | ... |
| T4 | 80–95 phút | P2; P3 ghi lượt duyệt | flags_holdout.csv chạy một lần với ngưỡng khóa | ... |
| T5 | 95–135 phút | P4 lập QC; P5 tổng hợp; P2 cùng nhóm rà soát | qc6.csv, decision.md, present.pdf, báo cáo nhóm/cá nhân | ... |
| T6 | 135–180 phút | Cả nhóm | Trình bày 6 phút, chất vấn 3 phút | ... |

## 4. Kết quả T1 — Ba nhân chứng

- Sequence / frame khảo sát: sequence 01 / frame 0.
- Track xe đỗ / xe chạy đã chọn: ...
- Quan sát LiDAR, cuboid, ảnh camera: ...
- Nguồn bất đồng và giả thuyết ban đầu: ...
- Căn cứ để kiểm tiếp: ...

## 5. Ngưỡng kiểm tra và lý do lựa chọn

Nguồn: `ket-qua/track_health_01.csv` đến `track_health_04.csv` và `ket-qua/thresholds.yaml`. Ghi phân bố hoặc số lượng track làm căn cứ.

| Tham số | Giá trị khóa | Đơn vị | Số liệu / lý do | Tệp, track hoặc dòng đối chiếu |
| --- | --- | --- | --- | --- |
| calib_deg | 0.5 (cố định theo đề) | độ | Tiêu chí lô, không điều chỉnh | scripts/thresholds.yaml |
| calib_min_frames | ... | frame | ... | ... |
| moving_px | ... | px | ... | ... |
| size_cv | ... | tỷ lệ | ... | ... |
| yaw_jump_deg | ... | độ | ... | ... |
| v_max_car_ms | ... | m/s | ... | ... |
| no_support_frames | ... | frame | ... | ... |

- Tham số phụ đã dùng/thay đổi, giá trị và lý do: ...
- Sequence không có cờ (nếu có), cách kiểm xem ngưỡng có quá lỏng: ...
- Điều chỉnh trước khóa và ảnh hưởng đến cờ đúng/sai: ...
- Thời điểm khóa, mã commit và bằng chứng tag đã push: ...

## 6. Xác nhận cờ và quản lý lượt mở ảnh

Nguồn: `flags_01.csv` đến `flags_04.csv`, `audit_log.csv`, `check_report.md` trong `ket-qua/`. Mỗi luật xem ít nhất 3 cờ hoặc tất cả nếu ít hơn; precision ghi dạng đúng/đã xem. Nếu chưa xem cờ nào, ghi “Chưa đánh giá”, không chia cho 0.

| Luật | Tổng cờ | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Minh chứng |
| --- | --- | --- | --- | --- | --- | --- |
| calib_step | ... | ... | ... | ... | ... | ... |
| moving_only | ... | ... | ... | ... | ... | ... |
| size_plausible | ... | ... | ... | ... | ... | ... |
| size_drift | ... | ... | ... | ... | ... | ... |
| implied_speed | ... | ... | ... | ... | ... | ... |
| no_support | ... | ... | ... | ... | ... | ... |

- Lượt đã dùng cả nhóm, gồm lượt xác nhận hold-out nếu có: ... / 30.
- Số lượt theo sequence 01 / 02 / 03 / 04 / 05: ...
- Track có số lượt lớn nhất, số lượt và cách tính: ...
- Kết quả rà soát ≤ 10 lượt/sequence, ≤ 3 lượt/track, đủ reason/finding: ...
- Một cờ đúng (seq / cam / track / frame / số đo / dòng tệp): ...
- Một cờ sai và nguyên nhân (seq / cam / track / frame / số đo / dòng tệp): ...

## 7. Phân biệt calibration và đồng bộ thời gian

Điền số đo xe đỗ/xe chạy trên cùng camera, nêu rõ track và khoảng frame. Thêm dòng cho các sequence/camera đã kiểm. Đây là bảng minh chứng, chưa phải kết luận sẵn.

| Sequence | Camera | Frame | Track xe đỗ / xe chạy | Lệch xe đỗ (trung vị px) | Lệch xe chạy (trung vị px) | Kết luận và căn cứ |
| --- | --- | --- | --- | --- | --- | --- |
| ... | cam01 | ... | ... | ... | ... | ... |
| ... | cam03 | ... | ... | ... | ... | ... |
| ... | cam05 | ... | ... | ... | ... | ... |

- Frame bắt đầu và phạm vi ảnh hưởng đã xác nhận: ...
- Bằng chứng còn thiếu hoặc giả thuyết cạnh tranh: ...

## 8. Kết quả sequence 05 (hold-out)

- Mã commit/tag ngưỡng dùng để chạy: ...
- Thời điểm nhận dữ liệu và chạy sau `lock-d27`: ...
- Xác nhận số lần chạy và căn cứ: ...
- Lệnh thực tế đã chạy: ...
- Tệp đầu ra: `ket-qua/flags_holdout.csv`.

| Luật | Camera / track | Khoảng frame | Giá trị đo | Đã xác nhận / chưa kiểm | Dòng CSV / bằng chứng |
| --- | --- | --- | --- | --- | --- |
| ... | ... | ... | ... | ... | ... |

- Kết quả so với dự kiến từ sequence 01–04: ...
- Hạn chế và phạm vi chưa kiểm: ...

Không chỉnh ngưỡng hoặc chạy lại sequence 05 để tối ưu kết quả. Chưa được phát dữ liệu thì ghi đúng tình trạng.

## 9. QC 6, nguyên nhân và quyết định bàn giao

`ket-qua/qc6.csv` có một dòng cho từng camera × sequence; bảng dưới tổng hợp đủ 15 tổ hợp. Phạm vi quyết định chi tiết theo camera/track/đoạn frame ghi trong `ket-qua/decision.md`. Mã gốc: LBL (nhãn), MDL (tiền gán nhãn), SNS (cảm biến), PRC (quy trình); chỉ gán mã khi có căn cứ.

| Sequence | Camera | Track / phạm vi frame | Lỗi, số đo và mã gốc | Release / Hold / Rework | Điều kiện / bằng chứng |
| --- | --- | --- | --- | --- | --- |
| 01 | cam01 | ... | ... | ... | ... |
| 01 | cam03 | ... | ... | ... | ... |
| 01 | cam05 | ... | ... | ... | ... |
| 02 | cam01 | ... | ... | ... | ... |
| 02 | cam03 | ... | ... | ... | ... |
| 02 | cam05 | ... | ... | ... | ... |
| 03 | cam01 | ... | ... | ... | ... |
| 03 | cam03 | ... | ... | ... | ... |
| 03 | cam05 | ... | ... | ... | ... |
| 04 | cam01 | ... | ... | ... | ... |
| 04 | cam03 | ... | ... | ... | ... |
| 04 | cam05 | ... | ... | ... | ... |
| 05 | cam01 | ... | ... | ... | ... |
| 05 | cam03 | ... | ... | ... | ... |
| 05 | cam05 | ... | ... | ... | ... |

- Mọi Hold/Rework: chỉ rõ cần sửa/kiểm gì, số đo cần đạt và phạm vi kiểm lại.
- Sequence chưa kiểm xong: `sync_signature=chua_kiem`, chọn Hold, ghi điều kiện; `main_root_cause` để trống hoặc `chua_kiem` theo đề.
- Kết luận bàn giao chung và phạm vi còn giữ lại: ...

## 10. Trình bày, khó khăn và phần nâng cao

- 5 slide trong `ket-qua/present.pdf`: (1) ngưỡng và lý do; (2) cờ đúng/cờ sai có số; (3) calibration hay đồng bộ; (4) hold-out; (5) quyết định và điều kiện.
- Người trình bày từng phần: ...
- Khó khăn thực tế, cách xử lý và hạn chế còn lại: ...
- Phần nâng cao (ghi “Không thực hiện” nếu không làm): ...
- Nếu làm nâng cao: người phụ trách, ≥ 3 thẻ có căn cứ, tính năng đã chạy, lệnh tái lập, số đo trước/sau có mẫu số; tham chiếu `ket-qua/cvat_features.md` và `ket-qua/tinh-nang/`: ...
- Công cụ AI đã dùng, phạm vi coach cho phép và cách kiểm lại gợi ý (hoặc “Không sử dụng”): ...

## 11. Báo cáo cá nhân và kiểm tra trước khi nộp

- [Phạm Văn Hùng — 2A202603161](2A202603161_PhamVanHung.md).
- [Nguyễn Đăng Khoa — 2A202603168](2A202603168_NguyenDangKhoa.md).
- [Lê Đức Lượng — 2A202603137](2A202603137_LeDucLuong.md).
- [Trịnh Xuân Toàn — 2A202603121](2A202603121_TrinhXuanToan.md).
- [Bùi Văn Thắng — 2A202603150](2A202603150_BuiVanThang.md).

| Checkpoint | Mã thoát / kết quả thực tế | Người kiểm | Commit / thời điểm |
| --- | --- | --- | --- |
| team | ... | ... | ... |
| thresholds | ... | ... | ... |
| flags (trước tag) | ... | ... | ... |
| holdout | ... | ... | ... |
| submit | ... | ... | ... |

- [ ] TEAM.md đủ thông tin, vai trò đã thống nhất; không còn dấu `...` trong hồ sơ nộp.
- [ ] Đủ 5 báo cáo cá nhân, mỗi người tự trả lời 3 câu Exit ticket.
- [ ] Số liệu báo cáo khớp CSV/YAML; quỹ lượt đúng giới hạn; kết luận có số và vị trí đối chiếu.
- [ ] Tag lock-d27 đã push trước sequence 05; đã ghi commit khóa và commit cuối.
- [ ] `python -m labkit --checkpoint submit` trả về 0 sau khi đủ sản phẩm thật.
- [ ] Không commit dữ liệu, ảnh camera/ảnh chụp CVAT, zip task hoặc thông tin đăng nhập.
- [ ] Repo public, tên đúng quy định; từng người tự nộp URL fork lên LMS đúng hạn coach công bố.

## 12. Tài liệu căn cứ

- [Đề và quy trình thực hành](../../ngay-27/lab-27.md).
- [Tiêu chí chấm](../../RUBRIC.md), [các checkpoint](../../CHECKPOINTS.md).
- [Quy định dữ liệu và làm bài](../../RULES.md), [quy định nộp](../../SUBMISSION.md).
- [Mẫu xác nhận cờ](../../templates/check_report.md), [mẫu quyết định](../../templates/decision.md).
