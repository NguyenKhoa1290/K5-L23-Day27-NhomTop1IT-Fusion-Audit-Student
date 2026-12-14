# P2 — Xác nhận cờ và tình trạng chuẩn bị lock-d27

## Cập nhật xử lý vi phạm quỹ — 2026-12-14T16:07:05+07:00

Khoa truyền đạt thầy giao nhóm tự thống nhất; đã ghi [biên bản giải trình](giai_trinh_vi_pham_quy.md) theo yêu cầu Khoa. Phương án: giữ nguyên5 lượt thật của seq01/track9 (trần3), công bố quỹ không đạt, tự đánh giá bảo thủ0/4 riêng phần quỹ; hoàn thiện hồ sơ kèm giải trình. **Không còn chờ thầy để tiếp tục các việc khác**, nhưng không tự nhận thầy đã duyệt điểm/miễn giới hạn hoặc checker đạt. Gate ngân sách vẫn không đạt; giữ tagf71bfcb và ngưỡngf1457aa.

Submit kiểm lại trả1 với3 lỗi: quỹ5/3 và placeholder trong báo cáo Lượng/Thắng. P3 cần nhận4 lượt kiểm định seq05 rồi cập nhật nhật ký/precision; P2 cập nhật cột xác nhận theo bàn giao; P4/P5 chốt hồ sơ. Các đoạn “chờ coach xử lý” bên dưới là lịch sử trước chỉ đạo mới này.

## Kết quả khóa và lần chạy duy nhất — 2026-12-14T12:20:57+07:00

- Tag **lock-d27** đã push, trỏ commit **f71bfcb99cf80ff516ef2f2d9e83e52b9b993375**; đã đối chiếu commit remote trước khi chạy. Chú thích tag ghi rõ lỗi ngân sách còn tồn tại. Ngưỡng giữ nguyên P1 tạif1457aa.
- Seq05 chạy **đúng1 lần**, từ **2026-12-14T12:19:42+07:00** đến **2026-12-14T12:19:43+07:00**, lệnh xuất cờ **mã0**. SHA-256 YAML trước/sau đều **3d033cc90b6add9cdf44c65fa0905a2a9472d53585fc351f919a1d7972237f41**.
- `flags_holdout.csv` có **3 cờ tự động**, chưa kiểm bằng mắt; giữ trống checked/correct:

| Luật | Camera / track | Frame nguồn | Giá trị | Trạng thái |
| --- | --- | --- | --- | --- |
| calib_step | cam01 | 12–19 | 0.75 deg | Chưa xác nhận |
| implied_speed | track3 | 14–15 | 95 m/s | Chưa xác nhận |
| implied_speed | track8 | 14–15 | 91 m/s | Chưa xác nhận |

- SHA-256 CSV: **ce6487f69e9eca6cb0b5c95f2936fe99d534343726dd9d67a7030a9a00c18b9f**. Không chạy lại/ghi đè tệp, không đổi tag hoặc chỉnh ngưỡng sau khi thấy hold-out.
- `python -m labkit --checkpoint holdout` trả **1**, chỉ lỗi cũ `audit_log.csv: sequence_01 track 9 dùng 5 lượt (tối đa 3)`. Không ghi checkpoint đạt. Nhật ký vẫn18/30; chưa phát sinh lượt ảnh mới; quỹ tổng còn12 nhưng seq05 tối đa10 và mỗi track tối đa3.
- **P4/Toàn:** nhận CSV để kiểm định và chốt3 dòng seq05 trong QC/decision; các cờ chưa xác nhận không tự chuyển thành lỗi chắc chắn. **P3/Lượng:** giữ đầu mối ghi audit nếu mở ảnh và tính precision sau xác nhận. **P5/Thắng:** slide4 có thể ghi “Seq05:3 cờ tự động, chưa duyệt; chạy1 lần sau tag f71bfcb; checkpoint còn lỗi ngân sách seq01/t9”.
- Không sửa audit_log, check_report, qc6 hoặc decision của người khác. Vi phạm5/3 vẫn cần nhóm/coach xử lý; chỉ đạo tiếp tục tag/chạy không đồng nghĩa coach đã miễn vi phạm.
- Nhật ký cục bộ: `local/p2_holdout_execution.json` (ghi trước khi gọi lệnh, kết quả và hash); không chứa ảnh/mật khẩu. Những nội dung chưa khóa/chưa chạy bên dưới là lịch sử trước lần cập nhật này.

## Cập nhật cuối từ P3 — 14/12/2026 12:09:45 GMT+7

- Đã đồng bộ **9c5129a** và đối chiếu `audit_log.csv` dòng **17**: P3 xác nhận đầu hộp track2 lật 180° giữa f5 và f7 trên Job87.
- Đã cập nhật cờ `seq03 / yaw_flip / track2 / f6–9` thành **checked=yes, correct=yes**. Tổng **8/8 cờ đúng**, 0 cờ sai; theo seq01–04 là **2/0/4/2**. AI chỉ cập nhật theo bàn giao, không xem ảnh mới.
- Nhật ký **18/30 dòng**, seq01–04 = **8/4/4/2**; seq01/track9 = **5/3 lượt**, vượt2. Giữ nguyên audit_log/check_report của P3.
- `python -m labkit --checkpoint flags` trả **1** lúc **14/12/2026 12:09:45 GMT+7**, đúng một lỗi: `audit_log.csv: sequence_01 track 9 dùng 5 lượt (tối đa 3)`.
- YAML giữ nguyên tại **f1457aa**, Git blob **afc9b8fa8db214f3163ba7df8626c3510f06b4bc**. **Chưa tạo/push lock-d27**: điều kiện checkpoint đạt trước tag theo `CHECKPOINTS.md` và G-T3-07 chưa đáp ứng. Cần nhóm/coach chốt cách xử lý vi phạm; không xóa lượt, đổi track hoặc sửa checker để vượt kiểm tra.
- Seq05 **chưa chạy**, chưa có dữ liệu hoặc `flags_holdout.csv`. Quỹ tổng còn **12**, nhưng seq05 vẫn **≤10 lượt**, **≤3/track**.
- Minh chứng cục bộ: `local/p2_final_flags_check.json`; số liệu mới cho P5 tại [p2_status_handoff.md](p2_status_handoff.md). Các mục dưới là lịch sử trước lần cập nhật này.

## Cập nhật sau đợt 1 — 14/12/2026 khoảng 11:58 GMT+7

- Đã đồng bộ **f4916f1**: Toàn xác nhận trực tiếp cả size_plausible t5 và no_support t90 ở job88/frame64, ghi trong báo cáo cá nhân mục5.2. P2 đã cập nhật flags_04.csv thành yes/yes cho cả 2 dòng.
- Trạng thái mới: **7/8 cờ đúng đã xác nhận**, chỉ còn yaw_flip seq03/t2/f6–9 chờ. Bảng 5 cờ ở mục đợt1 bên dưới là lịch sử bàn giao trước đó.
- Tag lock-d27 và kết quả hold-out vẫn chưa có; chưa thấy data/sequence_05 trong workspace. Nhật ký hiện đồng bộ vẫn 4 dòng seq02, chưa phản ánh P3 báo 15 lượt/track9 5/3; điểm chặn khóa chưa được giải quyết.
- Bàn giao tổng hợp cho P5: [p2_status_handoff.md](p2_status_handoff.md).

## Ngưỡng P1 đã xác nhận giữ nguyên

- Khoa chuyển tiếp xác nhận của Hùng (P1): giữ nguyên `ket-qua/thresholds.yaml` tại commit **f1457aa**, không dùng seq05 để chỉnh ngưỡng sau khóa.
- Đã đối chiếu Git blob tại commit và tệp làm việc, cùng giá trị **afc9b8fa8db214f3163ba7df8626c3510f06b4bc**. Không thay giá trị hoặc lý do trong YAML.
- Chưa có tag `lock-d27` tại lúc kiểm tra. Nội dung ngưỡng được chốt không đồng nghĩa tag đã được tạo/push.

## Cập nhật checked/correct theo P3

Nguồn: thông báo đợt 1 P3 do Khoa chuyển tiếp trong phiên 14/12/2026, sau 11:51 GMT+7. Các quan sát dưới đây do **P1/P3 thực hiện**, AI chỉ cập nhật trạng thái theo bàn giao, không tự nhận đã xem các ảnh sequence_01/03.

| Tệp | Cờ | Frame nguồn | checked | correct | Căn cứ bàn giao |
| --- | --- | --- | --- | --- | --- |
| flags_01.csv | calib_step, cam03 | 8–19 | yes | yes | P1: xe đỗ t5 khoảng 29 px, xe chạy t9 khoảng 19–28 px cùng lệch trái từ f8; cam01 khớp ≤ 6 px |
| flags_01.csv | size_drift, track 3 | 10–19 | yes | yes | P1: dài 4.35 → 5.44 m, phần dư không có điểm LiDAR; xác nhận bằng dữ liệu 3D, không phát sinh lượt ảnh |
| flags_03.csv | moving_only, cam05 | 0–11 | yes | yes | P3: f5, xe đỗ t3 khớp, xe chạy t8 lệch |
| flags_03.csv | implied_speed, track 4 | 11–12 | yes | yes | P3: tráo ID giữa f11 và f12 trên cam03 |
| flags_03.csv | implied_speed, track 6 | 11–12 | yes | yes | P3: tráo ID giữa f11 và f12 trên cam03 |

- Tổng: **5/8 cờ đã xác nhận đúng**, 0 cờ được báo sai ở đợt này; **3 cờ còn chờ**: yaw_flip seq03/t2 và 2 cờ seq04. Precision trên phần đã xem là **5/5**, không phải 8/8.
- Các dòng chưa xác nhận giữ nguyên checked/correct trống; không chạy lại script để làm mất các kết quả đã nhập.
- Bảng này là bàn giao trạng thái, không thay audit_log.csv/check_report.md do P3 giữ.

## Ngân sách — phân biệt báo cáo mới với bản Git đang đồng bộ

**P3 báo qua Khoa:** 15/30 lượt, gồm seq01 = 8/10, seq02 = 4/10, seq03 = 3/10. Riêng seq01/track 9 = **5/3 lượt**, vượt 2 lượt. Giữ nguyên lịch sử thật; không xóa lượt, không đổi reviewer/track hoặc quy đổi thành lượt miễn phí để tránh lỗi.

Sau `git fetch origin` và fast-forward tới **be935df**, bản audit_log.csv trong repo tại lần kiểm vẫn chỉ có **4 lượt seq02**, còn check_report.md là khung chưa điền. Do đó:

- Checkpoint thresholds và flags **đều trả 0 trên snapshot cục bộ này**.
- Kết quả flags = 0 ở snapshot 4 dòng **không phản ánh báo cáo mới 15 lượt** và không xác nhận vượt quỹ đã được xử lý.
- Theo code `labkit.check_audit`, nếu nhật ký thực tế ghi seq01/track9 có 5 dòng, checkpoint flags sẽ báo lỗi `sequence_01 track 9 dùng 5 lượt (tối đa 3)` và trả **1**, không chỉ là cảnh báo không chặn.
- P3 cần đồng bộ đủ 15 lượt và bảng đúng/sai/precision, kèm ghi nhận vượt lượt. Chỉ P3 chỉnh nhật ký; P2 không tự thêm các frame/camera chưa được bàn giao đầy đủ.

## Trạng thái khóa và bàn giao

- **Chưa tạo/push tag lock-d27** trong phiên cập nhật đợt 1 này; không tick G-T3-06/G-T3-07/P2-06 từ một snapshot nhật ký cũ.
- Việc còn chờ: P3 đồng bộ nhật ký/bảng kiểm thực tế và nhóm làm rõ cách xử lý vi phạm 5/3 với coach theo quy định. Không sửa checker hoặc điều chỉnh lịch sử để có mã thoát 0.
- Khi có hồ sơ cập nhật, chạy lại checkpoint flags, ghi đúng kết quả rồi tiếp tục bước khóa trong phạm vi được giao. Không chạy seq05 khi trạng thái khóa chưa được xác nhận.
- Nội dung slide 1 cho Thắng đã chuẩn bị tại [slide1_thresholds_handoff.md](slide1_thresholds_handoff.md). Slide dùng “seq02 không có cờ/chưa thấy lỗi ở mẫu kiểm”, tránh khẳng định toàn sequence được bảo chứng sạch.

Minh chứng kỹ thuật cục bộ: `local/p2_review_batch1_result.json` (lệnh, mã thoát, Git blob, số cờ và ngân sách snapshot); không chứa mật khẩu hay ảnh.
