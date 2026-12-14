# Báo cáo cá nhân · Day 27 — Lê Đức Lượng

> Bản hoàn thiện hồ sơ cá nhân của P3 đến sau T4–T5 (`sequence_05` hold-out và phương án `BUDGET-RES-01`). Còn bước trình bày nhóm và tự nộp URL fork lên LMS ở T6.

## 1. Thông tin thành viên

- Họ tên: Lê Đức Lượng
- MSSV: 2A202603137
- Bí danh: P3
- Vai trò đề xuất: Trưởng nhật ký — quản lý lượt mở ảnh và tổng hợp xác nhận cờ.
- Email: haryluong1@gmail.com
- Tên nhóm / lớp: 168 / L2
- Ngày thực hành / nhánh A, B hoặc C: 14/12/2026 / A
- Vai trò thực tế nếu có thay đổi: Không đổi vai trò Trưởng nhật ký (P3); theo bố trí CVAT dùng chung tại `ket-qua/cvat_setup.md`, P3 phối hợp job 87 (`sequence_03`, frame task 40–59 → frame nguồn 0–19) thay vì dựng máy riêng.

## 2. Nhiệm vụ được giao và kết quả

| Mốc | Công việc đề xuất | Sản phẩm / bằng chứng cần có | Trạng thái và kết quả thực tế |
| --- | --- | --- | --- |
| T3–T4 | Là người duy nhất ghi `audit_log.csv`; ghi đủ `seq/frame/track/cam/reviewer/reason/finding` cho lượt mở ảnh | `ket-qua/audit_log.csv` | Hoàn thành (`P3-02`, `P3-04`, `P3-07`): đã khởi tạo đúng 7 cột mẫu và ghi đủ 22 lượt mở ảnh thật (`seq01=8`, `seq02=4`, `seq03=4`, `seq04=2`, `seq05=4` do AI/Codex kiểm theo ngoại lệ Khoa bàn giao tại `ket-qua/seq05_ai_review_handoff.md`). |
| T3–T4 | Theo dõi quỹ ≤ 30 lượt toàn nhóm, ≤ 10 lượt/sequence và ≤ 3 lượt/track; tránh đếm trùng ảnh đã mở | Bảng đếm từ `audit_log.csv` | Hoàn thành (`P3-05`, `P3-07`): tổng **22/30** (dư 8 lượt toàn nhóm, seq05 còn 6 theo trần 10), mọi sequence ≤ 10 (`8/4/4/2/4`); phát hiện và báo cáo trung thực sự cố `seq01/track 9` dùng 5/3 lượt (vượt 2 lượt do P1 dò biên f5–f8), áp dụng phương án minh bạch `BUDGET-RES-01` (`ket-qua/giai_trinh_vi_pham_quy.md`), không xóa lượt thật hay gán sai track; viết `scripts/p3_audit_helper.py` để kiểm quỹ và tránh nhầm frame task. |
| T3, trước phút 80 | Phối hợp xem ≥ 3 cờ mỗi luật hoặc tất cả nếu ít hơn; gửi kết quả đúng/sai cho P2 cập nhật cờ | Dòng `audit_log.csv` đối chiếu `flags_01.csv` đến `flags_04.csv` | Hoàn thành (`P3-03`, `P3-04`): phối hợp P1 lập ưu tiên duyệt toàn bộ 8/8 cờ (mỗi luật có 1–2 cờ < 3); trực tiếp xem đủ 4/4 cờ của `sequence_03` trên CVAT Job 87 (`moving_only`, `yaw_flip`, 2 cờ `implied_speed`); bàn giao đủ 8/8 `checked=yes, correct=yes` cho P2 cập nhật (`f436610`). |
| T3–T5 | Tổng hợp precision dạng đúng/đã xem và số đo xe đỗ/xe chạy do nhóm cung cấp; cập nhật lượt hold-out nếu có | `ket-qua/check_report.md`; `audit_log.csv` | Hoàn thành (`P3-06`, `P3-07`, `P3-08`): tách riêng `seq01–04` (**8/8**) và hold-out `seq05` (**3/3** — `calib_step` 1/1, `implied_speed` 2/2 theo xác nhận AI hỗ trợ tại `audit_log.csv` dòng 20–23), nhắc `sequence_02` 0 cờ và giữ ngưỡng `f1457aa`, tổng hợp bảng px xe đỗ/xe chạy từ P1/P4 và trích dẫn giải trình `BUDGET-RES-01`. |

Bàn giao đề xuất: Đã nhận reason/finding và số đo từ P1 (`seq01`), P2 (`seq02` 4 lượt AI theo ngoại lệ Khoa), P4 (`seq04` & bảng px toàn cục); gửi kết quả đúng/sai cho P2 cập nhật `flags_01/03/04.csv` và bàn giao bảng tổng hợp quỹ/precision tại `ket-qua/check_report.md` cho P4/P5.

## 3. Nội dung trực tiếp thực hiện

- Cách tính lượt và nhận biết ảnh đã mở theo sequence/frame/camera: Dùng bộ ba `(seq, frame nguồn 0–19, cam)` để nhận biết ảnh đã mở; áp dụng công thức quy đổi từ CVAT Task 66 (`frame nguồn = frame task − 20 × (số sequence − 1)`) và dùng `scripts/p3_audit_helper.py --check` để tự động cảnh báo nếu ghi nhầm `frame >= 20` hoặc trùng `(seq, frame, cam)`. Ghi cột `reviewer` theo bí danh người thực sự duyệt (`P1`–`P5`) dù đăng nhập chung tài khoản `nguyenkhoa`.
- Tổng lượt cả nhóm, theo từng sequence và track có số lượt lớn nhất: Tổng **22/30 lượt** (còn dư **8 lượt** toàn nhóm, riêng `sequence_05` còn **6 lượt** theo trần 10). Theo sequence: `sequence_01 = 8/10`, `sequence_02 = 4/10`, `sequence_03 = 4/10`, `sequence_04 = 2/10` (2 dòng `track 5` và `track 90` cùng trên 1 ảnh `frame 4 cam01`), `sequence_05 = 4/10` (`track 3 = 2/3`, `track 8 = 2/3` tại `f14/f15` trên `cam01/cam05`, AI/Codex quan sát theo ngoại lệ Khoa). Track có số lượt lớn nhất: **`sequence_01 / track 9` với `5/3` lượt** (vượt 2 lượt).
- Số cờ đã xem/đúng/sai của từng luật; precision dạng phân số: Trên `sequence_01..04`: `calib_step` 1/1, `moving_only` 1/1, `size_plausible` 1/1, `size_drift` 1/1, `yaw_flip` (thuộc luật `size_drift`) 1/1, `implied_speed` 2/2, `no_support` 1/1; tổng `seq01–04` là **8/8** (`0` cờ sai; `sequence_02` có `0` cờ). Tách riêng trên hold-out `sequence_05` (xác nhận AI hỗ trợ theo ngoại lệ Khoa): `calib_step` 1/1, `implied_speed` 2/2; tổng hold-out là **3/3** (đã bàn giao P2 cập nhật `checked/correct` trong `flags_holdout.csv`).
- Trường hợp thiếu/trùng/vượt nhật ký đã phát hiện và cách đối chiếu: (1) Phát hiện `sequence_01 / track 9` dùng **5/3 lượt** khi P1 dò biên bước nhảy `f5→f8` trên `cam03` (`f5, f6, f9` chỉ có `track 9`; `5` ảnh còn lại gán tối đa `3/3` cho `track 5` nên `track 9` vẫn nhận `5` lượt); xử lý trung thực theo phương án `BUDGET-RES-01` (`ket-qua/giai_trinh_vi_pham_quy.md`): giữ nguyên đủ 8 dòng thật trong `audit_log.csv`, không xóa lượt hay gán sai track, công bố vi phạm và tự đánh giá bảo thủ `0/4` riêng phần tuân thủ quỹ trong `ket-qua/check_report.md`. (2) Đối chiếu 2 dòng `seq04` tại `(frame 4, cam01)` của P4 cho thấy kiểm 2 track trên cùng 1 ảnh mở, ghi rõ trong `check_report.md` để phân biệt số dòng CSV (`2`) với số ảnh mở thực tế (`1`). (3) Đối chiếu 4 lượt `seq05` (`AI-S05-01..04`) xác nhận 0 trùng lặp, giữ rõ nguồn AI/Codex theo ngoại lệ Khoa trong `finding`.
- Người phối hợp và ranh giới phần việc của tôi: Phối hợp P1 (Hùng) chốt kế hoạch 8 cờ và nhận 8 lượt duyệt `seq01`; phối hợp P2 (Khoa) nhận `flags_01..04.csv`, `flags_holdout.csv`, 4 lượt mẫu `seq02`, 4 lượt kiểm định AI `seq05` và bàn giao `checked/correct` cho P2 cập nhật; phối hợp P4 (Toàn) nhận 2 lượt `seq04` và bảng số đo xe đỗ/xe chạy toàn cục; bàn giao số tổng cuối cho P5 (Thắng). Tôi không sửa `thresholds.yaml` (của P1), không sửa `flags_*.csv` hay chạy `sequence_05` (của P2), không sửa `qc6.csv`/`decision.md` (của P4).
- Phần chưa hoàn thành, lý do và việc cần làm tiếp: Lỗi lịch sử `sequence_01 / track 9 = 5/3` khiến `labkit --checkpoint flags/holdout/submit` báo mã thoát `1` (đã giải trình công khai theo `BUDGET-RES-01`, không sửa checker); sau bàn giao 4 lượt `seq05` này, chờ P2 cập nhật 3 dòng `checked/correct` trong `flags_holdout.csv`, P4 chốt `qc6.csv`/`decision.md` và P5 cập nhật bản cuối; phần cá nhân của tôi đã hoàn thiện báo cáo và 3 câu Exit ticket, chỉ còn tham gia trình bày và tự nộp URL fork công khai lên LMS.

## 4. Minh chứng đóng góp

Ghi đúng tệp và dòng/khóa/track hoặc mã commit để kiểm lại; không đính kèm ảnh dữ liệu hay ảnh chụp CVAT. Không nhận phần việc của người khác thành đóng góp cá nhân.

| Công việc đã làm | Tệp / vị trí dòng hoặc khóa | Số đo hoặc thay đổi cụ thể | Commit / người đối chiếu |
| --- | --- | --- | --- |
| Đồng bộ kế hoạch P3 theo nhánh A và CVAT dùng chung (Job 87, quy đổi frame nguồn) | `KE_HOACH_NHOM.md` (Mục 6, 9, 11, 12); `report/team/2A202603137_LeDucLuong.md` (Mục 1) | Xác nhận vai trò P3, Job 87 (`sequence_03`, frame task 40–59 → 0–19), chốt giao thức gửi dữ kiện 8 trường với nhóm (`P3-01`) | `e389f94`; `d67f9f8` / Khoa (P2), Hùng (P1) |
| Khởi tạo nhật ký mẫu, viết công cụ kiểm quỹ/ưu tiên duyệt và gộp 4 lượt `seq02` | `ket-qua/audit_log.csv` (dòng 1–5); `scripts/p3_audit_helper.py` | Đủ 7 cột chuẩn `labkit`; kế hoạch duyệt đủ 8/8 cờ từ `flags_01..04.csv`; kiểm thử `--plan --check` đạt mã 0 (`P3-02`, `P3-03`) | `7d81b2e` / Hùng (P1), Khoa (P2) |
| Trực tiếp xác nhận 4/4 cờ `sequence_03` trên CVAT Job 87 và tổng hợp toàn bộ 18/30 lượt | `ket-qua/audit_log.csv` (dòng 6–8, 17 của P3; dòng 9–16 của P1; dòng 18–19 của P4) | 18/30 lượt (`seq01=8`, `seq02=4`, `seq03=4`, `seq04=2`, dư 12); xác nhận đúng 4/4 cờ `seq03` (`moving_only`, `yaw_flip`, 2 `implied_speed`) | `cf38b4b`; `ad0ee78`; `9c5129a` / Khoa (P2 cập nhật `flags_01/03/04.csv` tại `f436610`) |
| Tổng hợp bảng precision, tiếp nhận 4 lượt hold-out `seq05` và đối chiếu `BUDGET-RES-01` | `ket-qua/audit_log.csv` (dòng 20–23); `ket-qua/check_report.md` (Mục 1–4); `KE_HOACH_NHOM.md` (`P3-04`..`P3-08`) | Bổ sung 4 lượt `seq05` (`18→22/30`, `seq05=4/10`, `t3/t8=2/3`); tách `seq01–04` `8/8` và `seq05` `3/3` (AI hỗ trợ); trích dẫn `ket-qua/giai_trinh_vi_pham_quy.md` | `9c5129a` và commit bàn giao sau `6375112` / Khoa (P2), Toàn (P4), Thắng (P5) |

## 5. Ghi nhận học tập bắt buộc

### 5.1. Một ngưỡng tôi đề xuất hoặc tham gia thảo luận

- Tên tham số, giá trị, đơn vị: `moving_px = 3.0 px` (cùng ngưỡng `calib_min_frames = 3` frame và `moving_speed_ms = 1.0 m/s`).
- Phân bố/số lượng track làm căn cứ và tệp đối chiếu: Đối chiếu `ket-qua/track_health_01..04.csv` (`41` track), `ket-qua/thresholds.yaml` (`f1457aa`), `ket-qua/flags_01..04.csv` và phân tích từng frame tại `ket-qua/p4_seq04_review.md` mục 4.2 (mức nền chênh lệch xe chạy − xe đỗ ở các sequence sạch chỉ `0.1–0.85 px`, riêng `seq02/cam03` có 2 frame liên tiếp `f1–2` đạt `4.48` và `3.66 px`, trong khi `seq03/cam05` lỗi thật đạt `6.28–13.79 px`).
- Ý kiến trực tiếp của tôi và kết quả nhóm thống nhất trước khóa: Tôi đối chiếu tác động thực tế của ngưỡng trên `flags_01..04.csv` (ghi trong `ket-qua/check_report.md` mục 2): `sequence_02` đạt `0` cờ và `sequence_03/cam05` bắt đúng cờ `moving_only` (`8.0 px`, precision `1/1`). Nhóm (P1 chốt, P2/P3 đối chiếu) thống nhất **giữ nguyên `thresholds.yaml` tại `f1457aa`** trước khóa `lock-d27`, không tinh chỉnh lại sau khi chạy `sequence_05`.

### 5.2. Một cờ tôi đã xem trên CVAT

- Sequence / camera / track_id / frame hoặc khoảng frame: `sequence_03` / `cam03` / `track_id = 4` và `track_id = 6` / frame nguồn `11` và `12` (tương ứng **CVAT Task 66, Job 87, task frame `51` và `52`**). *(Ngoài ra tôi cũng xem trực tiếp `moving_only` trên `cam05` frame nguồn `5`/task `45` và `yaw_flip` `track_id = 2` frame nguồn `7`/task `47`.)*
- Luật gắn cờ, giá trị đo và ngưỡng đối chiếu: Luật `implied_speed`, báo `84 m/s` cho cả `track_id = 4` và `track_id = 6` ở bước chuyển `frame 11 → 12`, vượt ngưỡng `v_max_car_ms = 30 m/s` trong `ket-qua/thresholds.yaml`.
- Lý do chọn mở ảnh; dòng `audit_log.csv` tương ứng: Chọn mở cặp frame liền kề `11` và `12` (`task frame 51` và `52`) trên `cam03` vì cả hai track cùng nhảy `84 m/s` tại cùng thời điểm — dấu hiệu nghi ngờ hoán đổi ID; tương ứng **`ket-qua/audit_log.csv` dòng 7 và dòng 8**.
- Quan sát, xác nhận đúng/sai và lý do: Khi nhảy từ task frame `51` sang `52` trên CVAT Job 87 (`cam03`), nhãn `track_id = 4` và `track_id = 6` đổi vị trí cho nhau giữa hai chiếc xe đỗ; xác nhận **đúng (`correct = yes`)** cho cả hai cờ, lỗi do nhầm ID (`LBL`).

### 5.3. Một lần tôi đổi ý khi thấy số liệu mới

- Giả thuyết ban đầu: Khi lần đầu đọc `flags_01..04.csv` thấy `sequence_02` có `0` cờ và khi nhìn nhanh `track_id = 2` của `sequence_03` ở một frame đơn lẻ (task frame `47`), tôi từng nghi ngờ liệu `sequence_02` có bị bỏ sót lỗi do ngưỡng lỏng và cờ `yaw_flip` của `track 2` có phải báo nhầm hay không.
- Số liệu mới và vị trí minh chứng: (1) Với `sequence_02`, đối chiếu `ket-qua/track_health_02.csv` và `ket-qua/p2_seq02_review.md` cho thấy cả `200/200` cuboid có `≥ 336` điểm LiDAR, `size_cv = 0`, `yaw_jump = 0°`, residual trung vị 3 camera chỉ `1.88–2.24 px`. (2) Với `sequence_03 / track 2`, khi đối chiếu trực tiếp hướng đầu hộp (`Cuboid orientation` / chấm xanh ô Top) giữa **task frame `45`** và **task frame `47`** trên Job 87 (`ket-qua/audit_log.csv` dòng 17), thấy rõ đầu hộp lật ngược `180°`.
- Kết luận sau đó và lý do thay đổi: Xác nhận `sequence_02` có `0` cờ là phù hợp với bằng chứng dữ liệu (không phải ngưỡng quá lỏng), và chốt cờ `yaw_flip` trên `sequence_03 / track 2` là **đúng (`correct = yes`)** vì đối chiếu giữa 2 frame cho thấy hướng đầu hộp thực sự bị đảo ngược `180°`.

### 5.4. Dấu hiệu tôi tin nhất để phân biệt calibration và đồng bộ

- Số đo xe đỗ/xe chạy, camera, track và khoảng frame:
  - Calibration (`sequence_01 / cam03`, frame `8–19`): xe đỗ trung vị **`18.71 px`** (`n=48`; `track 5` lệch trái `~29 px`), xe chạy trung vị **`20.53 px`** (`n=37`; `track 9` lệch trái `19–28 px`), nhảy bậc thang từ mức `1.37 / 2.89 px` ở `f0–7`, chênh giữa 2 nhóm chỉ `+1.82 px` (`1.10° > 0.5°`).
  - Đồng bộ thời gian (`sequence_03 / cam05`, frame `0–11`, rõ nhất `f0–9`): xe đỗ khớp với trung vị **`1.93 px`** (`n=50`; `track 3` khớp tại f5), trong khi chỉ xe chạy lệch mạnh **`12.48 px`** (`n=35`; `track 8` lệch tại f5, cờ báo `moving-static = 8.0 px`, `track 10` chạy `12.88 m/s` lệch `79.8 px`).
- Lập luận của tôi dựa trên số đo: Lệch góc lắp camera (calibration) làm xoay hệ quy chiếu hình chiếu nên **cả xe đứng yên lẫn xe chạy đều lệch cùng mức** kể từ frame xảy ra bước nhảy. Ngược lại, lệch đồng bộ thời gian giữa đồng hồ LiDAR và camera chỉ làm sai vị trí của vật đang di chuyển trong khoảng lệch thời gian `Δt`, nên **xe đỗ vẫn khớp ảnh còn xe chạy lệch càng mạnh khi chạy càng nhanh/gần camera**.

## 6. Tự đánh giá và phối hợp

- Công việc hoàn thành tốt nhất, căn cứ: Giữ đúng vai trò đầu mối duy nhất ghi `ket-qua/audit_log.csv`, hoàn thành xác nhận đủ 4/4 cờ trên Job 87 (`sequence_03`), xây dựng công cụ `scripts/p3_audit_helper.py` để tự động kiểm quỹ/quy đổi frame nguồn, tiếp nhận đầy đủ 4 lượt hold-out `seq05` (`22/30`) và tổng hợp kịp thời `ket-qua/check_report.md` (tách `8/8` `seq01–04` với `3/3` `seq05` AI hỗ trợ, trích dẫn `BUDGET-RES-01`) phục vụ P2/P4/P5 hoàn thiện hồ sơ cuối.
- Khó khăn, cách xử lý và hạn chế còn lại: Khó khăn lớn nhất là đồng bộ nhiều nhánh chỉnh sửa song song trên `KE_HOACH_NHOM.md` và xử lý tình huống `sequence_01 / track 9` bị dùng `5/3` lượt do P1 dò biên `f5→f8`. Cách xử lý: merge giữ nguyên lịch sử của mọi thành viên; tuân thủ phương án minh bạch `BUDGET-RES-01` không xóa lượt mở ảnh thật hay gán sai track để lách `labkit`, tự đánh giá bảo thủ `0/4` phần tuân thủ quỹ, trích dẫn giải trình trong `check_report.md` và siết chặt quỹ ở `seq03` (`4/10`), `seq04` (`2/10`), `seq05` (`4/10`, không track nào vượt `2/3`). Hạn chế còn lại: lỗi lịch sử `track 9 = 5/3` làm `labkit --checkpoint` trả mã thoát `1` và 4 lượt `seq05` là kiểm định AI hỗ trợ theo ngoại lệ Khoa (không phải thành viên tự mở giao diện CVAT).
- Mức hoàn thành / tỷ lệ đóng góp do nhóm xác nhận (nếu dùng): Hoàn thành phần việc Trưởng nhật ký `P3-01` đến `P3-08` và báo cáo cá nhân (chờ chốt tỷ lệ chung của nhóm nếu P5/P2 thống nhất).
- Công cụ AI đã dùng và cách tự kiểm lại trong phạm vi coach cho phép (hoặc “Không sử dụng”): Sử dụng **Antigravity** (trong phạm vi coach cho phép hỗ trợ viết công cụ/soạn thảo do deadline rút ngắn, theo Mục 12 `KE_HOACH_NHOM.md`) để đọc đề, đồng bộ kế hoạch, khởi tạo tệp mẫu, viết `scripts/p3_audit_helper.py`, định dạng `ket-qua/audit_log.csv` từ quan sát dạng chữ, soạn `ket-qua/check_report.md`/nháp Mục 2–6 báo cáo cá nhân, và giải thích/gợi ý kiến thức cho 3 câu Exit ticket ở Mục 7 (tôi đã đọc, rà soát và xác nhận câu trả lời của mình trước khi ghi vào báo cáo). Một lần tôi lỡ gửi 1 ảnh chụp giao diện CVAT Job 87 để hỏi cách thao tác UI; AI đã nhắc quy định và **không** dùng ảnh đó để đọc hay xác nhận cờ. Cách tự kiểm lại: tôi trực tiếp mở CVAT Job 87 (frame `45, 47, 51, 52`) quan sát bằng mắt, kiểm tra lại số liệu quỹ bằng `scripts/p3_audit_helper.py` và `labkit`, rà soát `git diff` và nội dung 3 câu Exit ticket trước khi commit/push.

## 7. Exit ticket — Tự trả lời đủ 3 câu

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời và giải thích: Nhiều khả năng là lỗi lệch đồng bộ thời gian (time-sync) giữa Camera và LiDAR (không phải lỗi calibration, vì nếu lệch góc calibration thì cả xe đỗ lẫn xe chạy đều phải lệch cùng nhau). Trong khoảng lệch thời gian Δt, xe đỗ đứng yên nên vẫn khớp ảnh, còn xe đang chạy đã di chuyển một đoạn v × Δt nên hộp chiếu bị lệch khỏi thân xe (tương tự lỗi `sequence_03 / cam05`). Mã nguyên nhân gốc: **`SNS`** (đồng bộ cảm biến) hoặc **`PRC`** (quy trình ghép cặp timestamp).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để bảo đảm `sequence_05` là tập kiểm tra độc lập (hold-out), đánh giá khách quan xem bộ ngưỡng chọn từ `sequence_01..04` có tổng quát hóa tốt trên dữ liệu chưa từng thấy hay không. Nếu xem kết quả `sequence_05` rồi mới quay lại chỉnh ngưỡng sẽ gây lộ đề / overfitting vào tập kiểm tra, làm kết quả đánh giá bị ảo và không phản ánh đúng chất lượng thực tế.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Nguyên nhân thứ nhất: Nhầm / hoán đổi ID (`ID switch`) — nhãn của xe này bị nhảy sang một chiếc xe khác ở frame kế tiếp (giống `track 4` và `track 6` ở `sequence_03` frame `11 → 12`), khiến tâm hộp dịch chuyển tức thời hàng chục mét.
   - Nguyên nhân thứ hai: Lỗi đặt vị trí hộp 3D sai (hộp bị giật lệch ra chỗ trống không có xe) — hoặc lỗi timestamp `Δt` bị nhỏ bất thường làm phép chia quãng đường / `Δt` ra tốc độ ảo dù xe chỉ nhích nhẹ.
   - Lượt mở ảnh đề xuất và dấu hiệu để phân biệt: Mở ảnh camera tại frame xảy ra bước nhảy (frame sau của cặp `frame_from → frame_to`) và quan sát đúng hộp `track_id` bị báo: nếu hộp đang ôm gọn một chiếc xe thật khác thì là nhầm ID (`ID switch`); nếu hộp nằm ở vị trí trống không có xe thì là lỗi đặt hộp sai (còn nếu hộp vẫn khớp trên đúng chiếc xe cũ không dịch chuyển xa bất thường thì do lỗi timestamp `Δt`).

## 8. Xác nhận trước khi nộp

- [x] Đã thay mọi dấu `...`, ghi trung thực việc thực hiện và việc chưa kiểm.
- [x] Minh chứng đối chiếu được với kết quả nhóm, đủ thông tin sequence/frame/track/camera khi liên quan.
- [x] Đã tự trả lời/xác nhận đủ 3 câu Exit ticket.
- [ ] Đã gửi phần đóng góp cho P5 và tự nộp URL fork chung trên LMS theo hướng dẫn.

Tham chiếu: [TEAM.md](../../TEAM.md), [báo cáo nhóm](group_report.md), [đề lab](../../ngay-27/lab-27.md), [rubric](../../RUBRIC.md), [quy định nộp](../../SUBMISSION.md).
