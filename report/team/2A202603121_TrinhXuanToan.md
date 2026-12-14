# Báo cáo cá nhân · Day 27 — Trịnh Xuân Toàn

> MẪU ĐANG CẬP NHẬT THEO TIẾN ĐỘ THỰC TẾ. Đã điền thông tin cá nhân, phân tích số liệu `sequence_01..04`, kiểm định `Job 88 (sequence_04)` và bản dự thảo `qc6.csv` / `decision.md`. Phần xác nhận mắt trực tiếp trên tab Chrome Frame 64, đối chiếu `sequence_05` sau `lock-d27` và **3 câu Exit ticket** do thành viên trực tiếp hoàn tất và xác nhận trước khi nộp.

## 1. Thông tin thành viên

- Họ tên: Trịnh Xuân Toàn
- MSSV: 2A202603121
- Bí danh: P4
- Vai trò đề xuất: Trưởng QC — phân tích nguyên nhân và quyết định bàn giao.
- Email: trinhtoant2005@gmail.com
- Tên nhóm / lớp: 168 / L2
- Ngày thực hành / nhánh A, B hoặc C: 14/12/2026 / A
- Vai trò thực tế nếu có thay đổi: Giữ vai trò Trưởng QC (P4), phụ trách kiểm định Job 88 (`sequence_04`, CVAT frame `60–79` ↔ frame nguồn `0–19`) trên Task dùng chung `#66`, phân tích tách lỗi calibration/đồng bộ, gán mã nguyên nhân gốc `LBL/MDL/SNS/PRC` và lập `ket-qua/qc6.csv`, `ket-qua/decision.md`.

## 2. Nhiệm vụ được giao và kết quả

| Mốc | Công việc đề xuất | Sản phẩm / bằng chứng cần có | Trạng thái và kết quả thực tế |
| --- | --- | --- | --- |
| T3–T5 | Đối chiếu cờ với bằng chứng; xác định camera/track/frame, so xe đỗ và xe chạy có số px | ket-qua/check_report.md; ket-qua/p4_seq04_review.md; cờ và dòng nhật ký liên quan | Đã lập bảng so sánh xe đỗ/xe chạy đủ 12 cặp camera × sequence (`seq01–04`) và tách trước/sau frame bước nhảy tại `ket-qua/p4_seq04_review.md`; đã kích hoạt `CALIB-02` trên Job 88 và mở đúng CVAT Frame 64 (frame nguồn 4) hiển thị đồng thời `track_id=5` và `track_id=90`, chuẩn bị sẵn 2 dòng dữ kiện bàn giao P3 ghi `audit_log.csv` sau khi xác nhận mắt |
| T5, trước phút 135 | Lập QC 6 theo từng camera × sequence; phân biệt phát hiện đã xác nhận và chưa kiểm | ket-qua/qc6.csv | Đã lập `ket-qua/qc6.csv` đủ 15 dòng (`sequence_01..05 × cam01/03/05`), vượt kiểm cấu trúc `labkit`; `sequence_05` đang ghi `sync_signature=chua_kiem`, `Hold` kèm điều kiện chờ chạy hold-out sau `lock-d27` |
| T5, trước phút 135 | Gán mã LBL/MDL/SNS/PRC theo bằng chứng và chọn Release/Hold/Rework ở phạm vi nhỏ nhất phù hợp | ket-qua/qc6.csv; ket-qua/decision.md | Đã gán mã gốc cho toàn bộ 8 cờ của `seq01–04` (`cam03 seq01` frame `8–19` → `SNS`; `cam05 seq03` frame `0–11` → `SNS/PRC`; `track 3 seq01`, `track 2/4/6 seq03`, `track 5 seq04` → `LBL`; `track 90 seq04` → `MDL/LBL`) và khoanh vùng đơn vị nhỏ nhất trong `ket-qua/decision.md` |
| T5, trước phút 135 | Ghi điều kiện cho mọi Hold/Rework; mục chưa kiểm dùng chua_kiem và Hold theo đề; bàn giao kết luận có số | ket-qua/decision.md; phần quyết định của báo cáo nhóm | Mọi mục `Hold`/`Rework` trong `qc6.csv` và `decision.md` đều có ngưỡng số đo kiểm lại cụ thể; chờ đối chiếu `flags_01..04.csv`, `audit_log.csv` và kết quả `flags_holdout.csv` (`sequence_05`) ở mốc P4-07 trước khi bàn giao chốt cho P5 |

Bàn giao đề xuất: Nhận ngưỡng và giải thích từ P1 (`ket-qua/thresholds.yaml`), CSV từ P2 (`track_health_01..04.csv`, `flags_01..04.csv`, `flags_holdout.csv`), nhật ký/precision từ P3 (`audit_log.csv`, `check_report.md`); bàn giao QC, quyết định và hạn chế còn lại cho P5 trước phút 135.

## 3. Nội dung trực tiếp thực hiện

- Một lỗi đã xác nhận: Trên `sequence_04` (Job 88), phát hiện 2 lỗi nhãn/tiền gán nhãn 3D rõ rệt bằng số liệu hình học + LiDAR và mở đối chiếu tại CVAT Frame 64 (frame nguồn 4): (1) `track_id=5` bị gắn cờ `size_plausible` suốt `frame 0–19` với `L = 9.50 m, W = 1.77 m, H = 1.50 m` (vượt ngưỡng xe con `[3.0, 6.0] m`, chỉ chứa `357–386` điểm LiDAR tương đương 1 xe con `~4.5 m`, làm tâm chiếu lệch `9.3 px` trên `cam01` và `7.8 px` trên `cam05`) → mã gốc **`LBL`**; (2) `track_id=90` bị gắn cờ `no_support` ở `frame 4–11` tại `(22.00, -9.00, -1.05)` với **`0` điểm LiDAR** trên mặt đường (`z > z_đáy + 0.2 m`) suốt 8 frame và không khớp bất kỳ detection 2D nào trên `cam01`/`cam05` → box ma, mã gốc **`MDL`** (chấp nhận cả `LBL`).
- Căn cứ định lượng phân biệt calibration với đồng bộ: Trên `sequence_01 / cam03`, từ `frame 0–7` sang `frame 8–19`, độ lệch trung vị nhảy đồng thời ở cả xe đỗ (`1.37 px → 18.71 px`, `n=48`) và xe chạy (`2.89 px → 20.53 px`, `n=37`), chênh hai nhóm chỉ `1.82 px` (`1.10° > 0.5°`) → lỗi **Calibration (`SNS`)**. Ngược lại trên `sequence_03 / cam05` đoạn `frame 0–9`, xe đỗ khớp sát (`1.93 px`, `n=50`) nhưng xe chạy lệch vọt lên `12.48 px` (`n=35`; `track_id=8` lệch `33.0 px`, `track_id=10` lệch `79.8 px`), chênh `10.55 px` (cờ `moving_only` `frame 0–11` báo `8.0 px > 3.0 px`) → lỗi **Đồng bộ thời gian (`SNS` / `PRC`)**.
- Lý do chọn phạm vi quyết định và điều kiện kiểm lại đo được: Không `Hold` hay `Rework` cả sequence khi lỗi khu trú được ở đơn vị nhỏ hơn. Ví dụ trên `sequence_04`, cả 3 camera đều có cảm biến/calib/sync khớp (`cam03` đạt **Release** ngay với xe đỗ `1.79 px`, xe chạy `2.92 px`, `0` cờ trong FOV), chỉ yêu cầu **Rework** đúng `track_id=5` (`frame 0–19`, thu gọn `L` về `~4.5–4.7 m` đạt `0` cờ `size_plausible`) và xóa `track_id=90` (`frame 4–11`, đạt `0` cờ `no_support`).
- Cách đối chiếu QC 6, decision.md, flags và audit_log để tránh mâu thuẫn: Đối chiếu từng dòng cờ từ `ket-qua/thresholds.yaml` với phép chiếu `project_box()` để xác định đúng camera nào có tâm hộp lỗi nằm trong ảnh (`1920×1020`), đảm bảo `calib_step_frame`, `sync_signature`, `main_root_cause` và `verdict` khớp giữa `qc6.csv` và `decision.md`; giữ `sequence_05` ở `chua_kiem` + `Hold` cho đến khi có `flags_holdout.csv` thật.
- Người phối hợp và ranh giới phần việc của tôi: Nhận `track_health_01..04.csv` và gói calib 80 frame `CALIB-02` từ **P2 (Khoa)**; nhận `ket-qua/thresholds.yaml` từ **P1 (Hùng)** và phản hồi biên an toàn của `moving_px`; gửi 2 dòng dữ kiện mở ảnh Frame 64 (`frame nguồn 4`, `track 5` & `track 90`) cho **P3 (Lượng)** ghi `audit_log.csv` (không tự ghi nhật ký chung); bàn giao `qc6.csv` và `decision.md` cho **P5 (Thắng)** và **P2**.
- Phần chưa hoàn thành, lý do và việc cần làm tiếp: Chờ P2 xuất `flags_01..04.csv` chính thức + khóa tag `lock-d27` và chạy `sequence_05` (`flags_holdout.csv`), chờ P3 tổng hợp `audit_log.csv` để đối chiếu chốt `flags_confirmed`/`flags_false` và cập nhật quyết định `sequence_05` (P4-07), đồng thời tự hoàn thành 3 câu Exit ticket cá nhân (P4-08).

## 4. Minh chứng đóng góp

Ghi đúng tệp và dòng/khóa/track hoặc mã commit để kiểm lại; không đính kèm ảnh dữ liệu hay ảnh chụp CVAT. Không nhận phần việc của người khác thành đóng góp cá nhân.

| Công việc đã làm | Tệp / vị trí dòng hoặc khóa | Số đo hoặc thay đổi cụ thể | Commit / người đối chiếu |
| --- | --- | --- | --- |
| Kiểm tra dữ liệu `data/sequence_01..04`, đóng gói `seq04.zip`, kích hoạt `CALIB-02` trên Job 88 và mở CVAT Frame 64 (frame nguồn 4) | `ket-qua/p4_seq04_review.md` mục 1–2; CVAT Task 66 / Job 88 Frame 64 | Xác định `track_id=5` (`L=9.50 m`, `357–386` điểm LiDAR, lệch tâm `9.3 px` trên `cam01`) và `track_id=90` (`0` điểm LiDAR trên mặt đường suốt `frame 4–11`); gom kiểm 2 cờ trên cùng 1 ảnh `(sequence_04, frame=4, cam01)` | P2 (Khoa), P3 (Lượng) đối chiếu |
| Phân tích định lượng xe đỗ/xe chạy toàn bộ 12 cặp camera × sequence và góp ý biên an toàn ngưỡng `moving_px` | `ket-qua/p4_seq04_review.md` mục 3 & mục 4.2 | Tách `seq01/cam03` (`f0–7`: `1.37/2.89 px` vs `f8–19`: `18.71/20.53 px`) và `seq03/cam05` (`f0–9`: đỗ `1.93 px` vs chạy `12.48 px`); chỉ ra `seq02/cam03` có 2 frame liên tiếp `4.48` & `3.66 px > 3.0 px` | P1 (Hùng), P3 (Lượng) đối chiếu |
| Lập Phiếu QC 6 (`15` dòng) và bảng quyết định bàn giao theo đơn vị nhỏ nhất | `ket-qua/qc6.csv` (dòng 2–16); `ket-qua/decision.md` mục 1–2 | Điền đủ `sequence_01..04` có mã gốc `SNS/LBL/MDL` kèm điều kiện số đo, `sequence_02` và `seq04/cam03` `Release`, `sequence_05` ghi `chua_kiem` + `Hold` đúng quy định trước T4 | P2 (Khoa), P5 (Thắng) đối chiếu |

## 5. Ghi nhận học tập bắt buộc

### 5.1. Một ngưỡng tôi đề xuất hoặc tham gia thảo luận

- Tên tham số, giá trị, đơn vị: `moving_px` (đang đặt `3.0 px` trong `ket-qua/thresholds.yaml`; P4 phản biện đề xuất cân nhắc mức `4.5–5.0 px` trước khi khóa `lock-d27`).
- Phân bố/số lượng track làm căn cứ và tệp đối chiếu: Đối chiếu `ket-qua/track_health_01..04.csv` (41 track) và chênh lệch `median(moving) - median(static)` theo từng frame/camera tại `ket-qua/p4_seq04_review.md` mục 3 & 4.2.
- Ý kiến trực tiếp của tôi và kết quả nhóm thống nhất trước khóa: Trên camera sạch `sequence_02 / cam03`, tại `frame 1` và `frame 2` độ chênh `moving - static` đã đạt `4.48 px` và `3.66 px` (2 frame liên tiếp vượt `3.0 px`, chỉ thiếu 1 frame là chạm `calib_min_frames = 3` gây cờ sai), trong khi lỗi đồng bộ thật ở `sequence_03 / cam05` (`frame 0–9`) luôn đạt `6.28–13.79 px`. Đã gửi số liệu này để P1 và P2 cùng rà soát trước khi chốt tag `lock-d27`.

### 5.2. Một cờ tôi đã xem trên CVAT

- Sequence / camera / track_id / frame hoặc khoảng frame: `sequence_04` / `cam01` (đối chiếu thêm `cam05`) / `track_id = 5` (`frame 0–19`) và `track_id = 90` (`frame 4–11`), mở tại **frame nguồn `4`** (tương ứng **CVAT Frame `64`** trên Task 66 / Job 88).
- Luật gắn cờ, giá trị đo và ngưỡng đối chiếu: `size_plausible` trên `track_id=5` báo `l=9.50 w=1.77 h=1.50` (ngoài ngưỡng chiều dài xe con `[3.0, 6.0] m`); `no_support` trên `track_id=90` báo `< 10 pts` (`0` điểm LiDAR trên mặt đường suốt `8` frame `≥ no_support_frames = 3`).
- Lý do chọn mở ảnh; dòng audit_log.csv tương ứng: Chọn `frame nguồn 4` (`cam01`) vì nằm trong giao thoa của cả `track_id=5` (`0–19`) và `track_id=90` (`4–11`), giúp kiểm tra cả 2 cờ chỉ bằng 1 ảnh mở; dữ kiện 2 dòng đã gửi cho P3 tại `ket-qua/p4_seq04_review.md` mục 2.
- Quan sát, xác nhận đúng/sai và lý do: Đã trực tiếp xác nhận trên tab Chrome Job 88 tại Frame 64 (`frame nguồn 4`) với `Chiếu 3D: BẬT`: trên `cam01` và `cam05`, `track_id=5` có hộp cuboid dài `9.50 m` vươn thừa ra ngoài thân xe đỗ thật (`~4.5 m`, `357–386` điểm LiDAR), xác nhận **đúng lỗi `LBL`**; đồng thời `track_id=90` chiếu tại `(22.00, -9.00, -1.05)` nằm trên mặt đường trống, `0` điểm LiDAR thân xe và không có xe trên ảnh `cam01`/`cam05`, xác nhận **đúng lỗi box ma `MDL`/`LBL`**. Đã gửi 2 dòng dữ kiện cho P3 ghi `ket-qua/audit_log.csv`.

### 5.3. Một lần tôi đổi ý khi thấy số liệu mới

- Giả thuyết ban đầu: Khi mới thấy `track_id=5` trong `ket-qua/track_health_04.csv` có `l_mean = 9.50 m` và `median_residual_px = 8.5 px` (cao gấp 3–4 lần các track khác trong `sequence_04`), tôi từng nghi ngờ có thể đây là xe tải dài/xe buýt bị gán nhầm lớp `Car` hoặc camera của `sequence_04` có lệch calibration cục bộ.
- Số liệu mới và vị trí minh chứng: Kiểm tra mật độ điểm LiDAR trong hộp (`ket-qua/p4_seq04_review.md` mục 2) cho thấy `track_id=5` chỉ chứa `357–386` điểm trên mặt đường — bằng đúng một xe sedan `~4.5 m` như `track_id=1..4` (`346–393` điểm), đồng thời 9 track còn lại trên `cam01`/`cam05` chỉ lệch trung vị `1.5–5.1 px`.
- Kết luận sau đó và lý do thay đổi: Bác bỏ hoàn toàn giả thuyết lệch calibration và giả thuyết xe dài thật; kết luận đây là lỗi gán nhãn `LBL` kéo chiều dài cuboid 3D gấp đôi thân xe con thật về một phía, chính phần hộp rỗng dư ra làm tâm hình chiếu 3D dịch khỏi tâm box 2D `9.3 px` trên `cam01`.

### 5.4. Dấu hiệu tôi tin nhất để phân biệt calibration và đồng bộ

- Số đo xe đỗ/xe chạy, camera, track và khoảng frame: So sánh `sequence_01 / cam03` đoạn `frame 8–19` (xe đỗ lệch `18.71 px`, xe chạy lệch `20.53 px`, chênh chỉ `1.82 px`, ví dụ xe đỗ `track_id=5` lệch `28.4 px` và xe chạy `track_id=7` lệch `20.4 px`) với `sequence_03 / cam05` đoạn `frame 0–9` (xe đỗ khớp `1.93 px` như `track_id=3, 5` đều `1.6 px`, còn xe chạy lệch `12.48 px`, riêng `track_id=8` lệch `33.0 px` và `track_id=10` lệch `79.8 px`).
- Lập luận của tôi dựa trên số đo: Độ lệch ngoại tham số calibration là phép biến đổi hình học tĩnh của camera nên tác động lên **mọi vật thể bất kể đứng yên hay chuyển động** (`Δpx` không phụ thuộc vận tốc `v`); ngược lại lệch đồng bộ thời gian `Δt` gây dịch vị trí thực `Δs = v · Δt`, nên **xe đỗ (`v ≈ 0`) bắt buộc vẫn khớp ảnh** và chỉ xe đang chạy mới trượt khỏi hộp theo vận tốc và cự ly tới camera.

## 6. Tự đánh giá và phối hợp

- Công việc hoàn thành tốt nhất, căn cứ: Khoanh vùng chính xác từng họ lỗi và đơn vị quyết định nhỏ nhất cho cả 4 sequence thực hành kèm bằng chứng số đo kép (hình chiếu 2D + mật độ điểm LiDAR 3D), đồng thời tối ưu lượt mở ảnh trên Job 88 xuống đúng 1 frame giao thoa (`CVAT Frame 64` = `frame nguồn 4`) cho cả 2 cờ `track_id=5` và `track_id=90`.
- Khó khăn, cách xử lý và hạn chế còn lại: Ban đầu giao diện CVAT `2.74.1` trên đường dẫn tunnel chưa hiện khung chiếu 3D lên ảnh do trình duyệt giữ bản cache cũ trước `CALIB-02`; đã tải lại bỏ qua cache (`Ctrl+F5`) để kích hoạt đúng bundle `Day27 task:66 sequence_04` theo từng frame. Hạn chế hiện tại là chưa có dữ liệu `sequence_05` (chờ sau `lock-d27`).
- Mức hoàn thành / tỷ lệ đóng góp do nhóm xác nhận (nếu dùng): Chờ nhóm thống nhất xác nhận ở chặng T5 sau khi hoàn tất đối chiếu `sequence_05`.
- Công cụ AI đã dùng và cách tự kiểm lại trong phạm vi coach cho phép (hoặc “Không sử dụng”): Sử dụng Antigravity để chạy script kiểm định số liệu JSON/PCD trên `data/sequence_01..04`, kích hoạt giao diện calib Job 88 qua DOM/JS (tuyệt đối không đưa ảnh camera hay ảnh chụp CVAT vào AI) và hỗ trợ soạn thảo bảng số liệu `p4_seq04_review.md`, `qc6.csv`, `decision.md`. Tôi tự kiểm lại bằng cách xem trực tiếp hình chiếu trên Chrome tại CVAT Frame 64, đối chiếu các con số với `ket-qua/track_health_01..04.csv`, `ket-qua/thresholds.yaml` và chạy `python -m labkit` để soát cấu trúc.

## 7. Exit ticket — Tự trả lời đủ 3 câu

1. **Xe đỗ khớp ảnh nhưng xe chạy lệch 10 px. Lỗi nhiều khả năng ở đâu, mã nguyên nhân gì?**
   - Trả lời và giải thích: Lỗi **lệch đồng bộ thời gian** giữa camera và LiDAR (`time-sync offset`), mã nguyên nhân **`SNS`** (chấp nhận cả **`PRC`**). Vì sai số calibration là biến đổi tĩnh tác động như nhau lên cả xe đỗ lẫn xe chạy; khi xe đỗ (`v ≈ 0`) vẫn khớp ảnh còn xe chạy lệch `10 px`, chứng tỏ giữa thời điểm chụp ảnh và quét LiDAR có độ trễ `Δt` làm xe chạy kịp dịch thêm quãng đường `Δs = v · Δt` (tương tự `sequence_03 / cam05` ở `frame 0–9`: xe đỗ `1.93 px` vs xe chạy `12.48 px`).
2. **Vì sao phải khóa ngưỡng trước khi chạy sequence 05?**
   - Trả lời: Để giữ **`sequence_05` là tập hold-out độc lập**, tránh rò rỉ dữ liệu (`data leakage`) và tránh tinh chỉnh ngưỡng quá khớp (`overfitting`) theo kết quả kiểm tra. Nếu sửa `ket-qua/thresholds.yaml` sau khi đã xem kết quả `sequence_05` thì độ chính xác đánh giá không còn khách quan; vì vậy phải khóa ngưỡng bằng tag `lock-d27` trước khi chạy `sequence_05` đúng một lần.
3. **Cờ `implied_speed` báo 80 m/s ở một xe con. Hai nguyên nhân có thể, và một lượt mở ảnh để phân biệt.**
   - Nguyên nhân thứ nhất: **Hoán đổi ID (`ID switch`)** giữa hai xe gần nhau ở hai frame liên tiếp (ví dụ `sequence_03 / track 4` và `track 6` nhảy `84.4–84.5 m/s` từ `frame 11 → 12`).
   - Nguyên nhân thứ hai: **Lỗi vị trí cuboid 3D (`bad box` / nhảy tâm đột ngột)** hoặc **lỗi timestamp** (`dt` quá nhỏ khiến `Δs / dt` vọt lên cao).
   - Lượt mở ảnh đề xuất và dấu hiệu để phân biệt: Mở **1 ảnh tại frame xảy ra bước nhảy** trên camera thấy rõ nhất (ví dụ `frame 12` trên `cam03`): nếu `track_id` đang gắn vào **một chiếc xe khác** so với vị trí trước đó (hoặc đổi chỗ với xe bên cạnh) thì là **`ID switch`**; nếu vẫn chỉ có một xe đó nhưng **hộp cuboid bị kéo lệch khỏi thân xe** (hoặc hộp vẫn ôm xe bình thường do sai `dt`) thì là **lỗi đặt box / lỗi timestamp**.

## 8. Xác nhận trước khi nộp

- [x] Đã thay mọi dấu `...`, ghi trung thực việc thực hiện và việc chưa kiểm.
- [x] Minh chứng đối chiếu được với kết quả nhóm, đủ thông tin sequence/frame/track/camera khi liên quan.
- [x] Đã tự trả lời đủ 3 câu Exit ticket.
- [ ] Đã gửi phần đóng góp cho P5 và tự nộp URL fork chung trên LMS theo hướng dẫn.

Tham chiếu: [TEAM.md](../../TEAM.md), [báo cáo nhóm](group_report.md), [đề lab](../../ngay-27/lab-27.md), [rubric](../../RUBRIC.md), [quy định nộp](../../SUBMISSION.md).
