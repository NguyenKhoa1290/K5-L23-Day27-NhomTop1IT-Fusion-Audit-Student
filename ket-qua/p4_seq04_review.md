# Kiểm định QC P4 · sequence_04 (Job 88) & Phân tích nguyên nhân gốc seq01–04

## 1. Phạm vi và trạng thái thực hiện

- **Người phụ trách:** Trịnh Xuân Toàn — `2A202603121` (**P4 — Trưởng QC**).
- **Công cụ hỗ trợ:** Antigravity hỗ trợ kiểm tra số liệu hình học/LiDAR trên `data/sequence_01..04`, đối chiếu ngưỡng nhóm `ket-qua/thresholds.yaml` và điều hướng giao diện CVAT qua DOM/JS trên **Task 66 / Job 88** (`https://nm98rh94-8080.asse.devtunnels.ms/tasks/66/jobs/88`).
- **Tuân thủ quy định:**
  - **Không đưa ảnh camera hay ảnh chụp CVAT vào mô hình AI** (`0` screenshot trên phiên kích hoạt calib và nhảy frame); không sửa/xóa/lưu annotation trên CVAT; không tự ghi `ket-qua/audit_log.csv` (bàn giao dữ kiện cho **P3 — Lê Đức Lượng**).
  - Đã tải lại trang Job 88 bỏ qua cache (`Ctrl+F5` / `ignoreCache=true`) để nhận gói `CALIB-02` (`Day27 task:66 sequence_04`), bật **`Chiếu 3D: BẬT`** trên cả 3 khung `cam01`, `cam03`, `cam05` và nhảy trực tiếp từ Frame `60` sang **CVAT Frame `64`** (= frame nguồn **`4`** của `sequence_04`, không quét qua frame `61–63`).
  - Trình duyệt Chrome của P4 đang mở sẵn tại **CVAT Frame `64`** (`000064/000064.pcd | Hộp: 11 | Calib: Day27 task:66 sequence_04 frame:4 (CVAT:64)`) để P4 trực tiếp xác nhận bằng mắt cả 2 cờ của `sequence_04` trên cùng một frame.

---

## 2. Kiểm định chi tiết Job 88 (`sequence_04`, CVAT frame `60–79` ↔ frame nguồn `0–19`)

Chạy `scripts/fusion_checks_l2.py` với ngưỡng nhóm `ket-qua/thresholds.yaml` trên `data/sequence_04` sinh đúng **2 cờ**:

| STT | Luật (`rule`) | `kind` | `track_id` | Frame nguồn | Frame CVAT | Giá trị đo (`value`) | Camera có tâm hộp chiếu trong ảnh (`1920×1020`) | Số điểm LiDAR trên mặt đường (`z > z_đáy + 0.2 m`) | Mã gốc đề xuất |
| --: | --- | --- | --: | --- | --- | --- | --- | --- | --- |
| 1 | `size_plausible` | `label` | `5` | `0–19` | `60–79` | `l=9.50 w=1.77 h=1.50` | `cam01` (`[1147.9, 516.7, 1303.3, 585.3]`), `cam05` (`[608.6, 516.8, 764.7, 585.4]`) | `357–386` điểm (tương đương đúng 1 xe con ~`4.5 m`) | **`LBL`** |
| 2 | `no_support` | `support` | `90` | `4–11` | `64–71` | `< 10 pts` (`0 pts`) | `cam01` (`[1296.8, 518.3, 1466.4, 597.0]`), `cam05` (`[758.6, 517.8, 905.1, 591.0]`) | **`0` điểm** suốt `8` frame (`raw=32–40` chỉ là điểm mặt đường) | **`MDL`** *(chấp nhận cả `LBL`)* |

### Phân tích kỹ thuật trên `sequence_04`
1. **`track_id = 5` (`size_plausible` — lỗi kích thước cuboid):**
   - Tọa độ tại frame nguồn `4` (CVAT `64`): tâm `(27.80, -6.93, -1.06)`, góc `rz = π`, kích thước `L = 9.50 m, W = 1.77 m, H = 1.50 m`, vận tốc trung vị `0.46 m/s` (xe đỗ).
   - Chiều dài `9.50 m` vượt ngưỡng trên của xe con (`[3.0, 6.0] m`) gấp hơn 2 lần, nhưng số điểm LiDAR trên mặt đường chỉ đạt `357–386` điểm (bằng đúng các xe đỗ chuẩn `4.52–4.79 m` như `track_id=1..4` có `346–393` điểm). Việc hộp bị kéo dài về một phía làm tâm hình chiếu 3D lệch khỏi tâm detection 2D của thân xe thật (`9.3 px` trên `cam01`, `7.8 px` trên `cam05`, trong khi các xe đỗ khác chỉ lệch `1.7–3.4 px`).
2. **`track_id = 90` (`no_support` — box ma / ghost box):**
   - Xuất hiện tĩnh tuyệt đối tại `(22.00, -9.00, -1.05)`, `L = 4.50 m, W = 1.80 m, H = 1.50 m`, `speed_ms = 0.00` chỉ trong `8` frame nguồn `4–11` (CVAT `64–71`).
   - Số điểm LiDAR trên mặt đường bằng **`0`** ở cả `8` frame (`0..0 pts`), không khớp bất kỳ detection 2D nào trên cả 3 camera (`median_residual_px` trống trong `track_health_04.csv`), dù hộp chiếu nằm trọn trong khung nhìn của `cam01` và `cam05`. Đây là chữ ký điển hình của **box ma tiền gán nhãn (`MDL`)** chưa được lọc bỏ.
3. **Ghi nhận phụ từ dữ liệu tổng hợp (không sinh cờ trong 6 luật nhánh A):**
   - Cặp xe chạy cùng làn `track_id=8` (`10.31 m/s`, `y ≈ 1.80 m`) và `track_id=10` (`8.37 m/s`, `y ≈ 1.70 m`) đi xuyên qua nhau ở khoảng frame nguồn `6–10` (khoảng cách tâm nhỏ nhất `0.07 m` tại frame `8`, làm số điểm LiDAR trong mỗi hộp tăng lên `501–735` điểm). Do mỗi xe vẫn có cụm điểm thật và vận tốc từng bước ổn định (`≤ 11.5 m/s`), đây là đặc điểm quỹ đạo mô phỏng, không phải lỗi `implied_speed` hay `no_support`.

### Dữ kiện bàn giao P3 (`Lê Đức Lượng`) để ghi `ket-qua/audit_log.csv` (sau khi P4 xác nhận mắt trên tab Chrome Frame 64)

Mở duy nhất ảnh `(sequence_04, frame=4, cam01)` (CVAT Frame `64`) kiểm tra được **đồng thời cả 2 cờ** của `sequence_04` (chỉ tốn **2 dòng** trong `audit_log.csv` trên cùng 1 ảnh đã mở):

```csv
sequence_04,4,5,cam01,P4,"Xác nhận cờ size_plausible track 5 (L=9.50m > 6.0m, frame 0-19) tại CVAT frame 64","Đúng lỗi LBL: hộp Car dài 9.50m gấp đôi thân xe đỗ thật (~4.5m, 357-386 điểm LiDAR), phần hộp thừa vươn ra khoảng trống làm tâm chiếu lệch 9.3px"
sequence_04,4,90,cam01,P4,"Xác nhận cờ no_support track 90 (<10 pts, frame 4-11) trên cùng ảnh frame 4 cam01","Đúng lỗi MDL/LBL (box ma): hộp chiếu tại (22.0,-9.0,-1.05) nằm trên mặt đường trống, 0 điểm LiDAR trên mặt đường và không có xe trên ảnh cam01"
```

*(Lưu ý: P4 tự nhìn xác nhận trên cửa sổ Chrome đang mở ở Frame 64 trước khi nhắn P3 ghi 2 dòng trên vào `ket-qua/audit_log.csv` và nhắn P2 điền `checked=yes, correct=yes` cho cả 2 dòng của `ket-qua/flags_04.csv`.)*

---

## 3. Bảng so sánh độ lệch Xe đỗ vs Xe chạy theo Camera & Khoảng Frame (`P4-03`, bàn giao P3 đưa vào `check_report.md`)

Phân nhóm theo ngưỡng nhóm `moving_speed_ms = 1.0 m/s` (`speed_ms ≤ 1.0`: xe đỗ; `speed_ms > 1.0`: xe chạy; tiêu cự `fx = fy = 1000 px`, `0.5° ≈ 8.73 px`):

| Sequence | Camera | Khoảng frame nguồn | Xe đỗ trung vị (px) | Mẫu xe đỗ (`n`) | Xe chạy trung vị (px) | Mẫu xe chạy (`n`) | Chênh `Chạy − Đỗ` (px) | Trung vị gộp (px / độ) | Chẩn đoán cảm biến |
| --- | --- | --- | --: | --: | --: | --: | --: | --- | --- |
| `sequence_01` | `cam01` | `0–19` | `2.41` | 120 | `2.01` | 69 | `-0.40` | `2.25 px` (`0.13°`) | Khớp bình thường |
| `sequence_01` | `cam03` | **`0–7` (trước bước nhảy)** | **`1.37`** | 32 | **`2.89`** | 32 | `+1.52` | `2.18 px` (`0.12°`) | Khớp bình thường |
| `sequence_01` | **`cam03`** | **`8–19` (sau bước nhảy)** | **`18.71`** | 48 | **`20.53`** | 37 | **`+1.82`** | **`19.00 px` (`1.09°`, cờ `1.10°`)** | **Lỗi Calibration (`calib_step`, `SNS`) từ frame 8** |
| `sequence_01` | `cam05` | `0–19` | `2.44` | 100 | `2.15` | 60 | `-0.29` | `2.34 px` (`0.13°`) | Khớp bình thường |
| `sequence_02` | `cam01` | `0–19` | `1.70` | 100 | `2.31` | 70 | `+0.61` | `1.88 px` (`0.11°`) | Khớp bình thường (sequence sạch) |
| `sequence_02` | `cam03` | `0–19` | `1.60` | 60 | `3.06` | 71 | `+1.46` | `2.16 px` (`0.12°`) | Khớp bình thường (sequence sạch) |
| `sequence_02` | `cam05` | `0–19` | `2.07` | 80 | `2.50` | 60 | `+0.43` | `2.24 px` (`0.13°`) | Khớp bình thường (sequence sạch) |
| `sequence_03` | `cam01` | `0–19` | `2.19` | 120 | `1.71` | 69 | `-0.48` | `1.97 px` (`0.11°`) | Khớp bình thường |
| `sequence_03` | `cam03` | `0–19` | `2.05` | 80 | `2.23` | 69 | `+0.18` | `2.13 px` (`0.12°`) | Khớp bình thường |
| `sequence_03` | **`cam05`** | **`0–9` (rõ nhất; cờ `0–11`)** | **`1.93`** | 50 | **`12.48`** | 35 | **`+10.55`** *(cờ `8.0 px`)* | `4.09 px` (`0.23°`) | **Lỗi Đồng bộ thời gian (`moving_only`, `SNS`/`PRC`)** |
| `sequence_03` | `cam05` | `10–19` (xe chạy ra xa) | `2.13` | 50 | `4.98` | 26 | `+2.85` | `3.06 px` (`0.18°`) | Độ lệch px giảm dần khi xe chạy ra xa camera |
| `sequence_04` | `cam01` | `0–19` | `2.58` | 120 | `2.09` | 76 | `-0.49` | `2.35 px` (`0.13°`) | Cảm biến khớp (`track 5` dài `9.5m` tự lệch `9.3 px`) |
| `sequence_04` | `cam03` | `0–19` | `1.79` | 60 | `2.92` | 76 | `+1.13` | `2.37 px` (`0.14°`) | Cảm biến khớp bình thường |
| `sequence_04` | `cam05` | `0–19` | `3.08` | 80 | `2.31` | 63 | `-0.77` | `2.65 px` (`0.15°`) | Cảm biến khớp (`track 5` dài `9.5m` tự lệch `7.8 px`) |

**Kết luận tách Calibration vs Đồng bộ (`P4-03`):**
- **`sequence_01 / cam03` (frame `8–19`):** Cả xe đỗ (`18.71 px`, ví dụ `track_id=2` `15.4 px`, `track_id=5` `28.4 px`) lẫn xe chạy (`20.53 px`, ví dụ `track_id=7` `20.4 px`, `track_id=9` `18.6 px`) đều nhảy bậc thang từ mức `~1.4–2.9 px` (frame `0–7`) lên `~19–21 px` (`1.10° > 0.5°`), độ lệch không phụ thuộc vận tốc (`chênh = 1.82 px`) → **Lệch ngoại tham số Calibration (`SNS`) từ frame `8`**.
- **`sequence_03 / cam05` (frame `0–11`, mạnh nhất `0–9`):** Xe đỗ vẫn khớp ảnh (`1.93 px`, `track_id=3` `1.6 px`, `track_id=5` `1.6 px`), chỉ xe đang chạy mới lệch mạnh (`12.48 px`; xe càng gần/nhanh càng lệch lớn: `track_id=8` `10.60 m/s` lệch `33.0 px`, `track_id=10` `12.88 m/s` lệch `79.8 px`) → **Lệch đồng bộ thời gian Camera–LiDAR (`SNS` hoặc `PRC`)**.

---

## 4. Bảng tổng hợp Họ lỗi, Mã nguyên nhân gốc & Góp ý rà ngưỡng trước `lock-d27` (`P4-04`)

### 4.1. Tổng hợp 8 cờ chính thức trên `ket-qua/flags_01..04.csv` (bàn giao `p2_flags_handoff.md`)

Đối chiếu toàn bộ `41` track (`808` cuboid) trên `data/sequence_01..04` và `8` cờ chính thức từ `ket-qua/flags_01..04.csv` (SHA-256 `thresholds.yaml`: `3d033cc9...`):

| Sequence | Luật | Phạm vi nhỏ nhất | Camera thấy rõ trong ảnh (`1920×1020`, gợi ý mở) | Số đo bằng chứng | Họ lỗi | Mã gốc |
| --- | --- | --- | --- | --- | --- | --- |
| `sequence_01` | `calib_step` | `cam03`, frame `8–19` | `cam03` (mở 1 xe đỗ vd `track 2/4/5/6` + 1 xe chạy `track 7/9`) | Script: trung vị `1.10°` (`19.00 px`: đỗ `18.71 px`, chạy `20.53 px`) > `0.5°`; **mắt P1 (Job 85)**: xe đỗ `track 5` lệch trái `~29 px`, xe chạy `track 9` lệch trái `19–28 px`, mép xe đứng yên ở `1817 px` (`f7, 8, 15`) nhưng hộp nhảy `~23 px` giữa `f7–f8`, `f0–7 ≤ 7 px`, `cam01 f10 ≤ 6 px` | Xoay/trôi calibration camera | **`SNS`** |
| `sequence_01` | `size_drift` | `track_id=3`, frame `10–19` | `cam01` (`[1194.9, 517.0, 1374.8, 612.7]`), `cam05` (`cam03` ra mép `1899.7..2264.6`) | Script: `L` tăng `4.35 → 5.44 m` (`+25%`, `size_cv=0.1111 > 0.05`); **mắt P1 (Job 85)**: `L` nhảy `4.35 → 5.44 m` đúng từ `frame 10`, rộng/cao không đổi, đám điểm LiDAR ở `f9, 10, 15` đều dài `4.35 m` | Trôi kích thước cuboid 3D | **`LBL`** |
| `sequence_03` | `moving_only` | `cam05`, frame `0–11` (`0–9` rõ nhất) | `cam05` (so xe đỗ `track 3/5` với xe chạy `track 8/10`) | Xe chạy lệch `12.48 px` vs xe đỗ `1.93 px` (`f0–9`), cờ `moving-static = 8.0 px > 3.0 px` | Lệch đồng bộ thời gian `cam05` | **`SNS`** *(hoặc `PRC`)* |
| `sequence_03` | `yaw_flip` | `track_id=2`, frame `6–9` | `cam01` (`[257.4, 525.1, 580.3, 668.7]`), `cam03` (`[870.9, 523.5, 1122.1, 650.3]`) | Góc `yaw` lật `180.0°` (`-180° → 0°` ở `f6–9`, rồi `0° → -180°` ở `f10`) > `90°` | Lật ngược hướng đầu xe (`yaw`) | **`LBL`** |
| `sequence_03` | `implied_speed` | `track_id=4`, frame `11→12` (`12–19`) | `cam01`, `cam03`, `cam05` (rõ nhất `cam03` `[1192.7, 520.9, 1327.4, 596.2]`) | Tâm nhảy `(23.03, 5.38) → (31.48, 5.32)` = `84.5 m/s > 30 m/s`; `L` đổi `4.42 → 4.48 m` | Hoán đổi ID (`ID switch`) với `track 6` | **`LBL`** |
| `sequence_03` | `implied_speed` | `track_id=6`, frame `11→12` (`12–19`) | `cam01`, `cam03`, `cam05` (rõ nhất `cam03` `[1282.2, 517.6, 1374.8, 573.4]`) | Tâm nhảy `(31.54, 5.33) → (23.09, 5.30)` = `84.4 m/s > 30 m/s`; `L` đổi `4.48 → 4.42 m` | Hoán đổi ID (`ID switch`) với `track 4` | **`LBL`** |
| `sequence_04` | `size_plausible` | `track_id=5`, frame `0–19` | `cam01` (`[1147.9, 516.7, 1303.3, 585.3]`), `cam05` (`cam03` ra mép `1818.3..2108.2`) | `L = 9.50 m` (`W=1.77, H=1.50`) ngoài `[3.0, 6.0] m`; chỉ có `357–386` điểm LiDAR | Kéo sai chiều dài cuboid gấp đôi | **`LBL`** |
| `sequence_04` | `no_support` | `track_id=90`, frame `4–11` | `cam01` (`[1296.8, 518.3, 1466.4, 597.0]`), `cam05` (`[758.6, 517.8, 905.1, 591.0]`) | `0` điểm LiDAR trên mặt đường suốt `8` frame (`< 10 pts`), không có xe trên `cam01`/`cam05` | Box ma (ghost cuboid) | **`MDL`** *(hoặc `LBL`)* |

### 4.2. Góp ý từ P4 gửi P1 (`Hùng`) và P2 (`Khoa`) trước khi khóa `lock-d27`

> **Ghi chú sau khóa:** Nội dung hai đề xuất bên dưới là lịch sử trước khóa. P1 đã chốt giữ `moving_px=3.0` tại `f1457aa`; tag `lock-d27` giữ đúng ngưỡng này, không áp dụng đề xuất tăng lên4.5/5.0 sau hold-out. Quỹ thực tế hiện là **18/30** (còn12 toàn nhóm, seq05 tối đa10 lượt và3/track); seq01/track9 đã vượt **5/3** và giữ nguyên trong audit. Các con số12/30 và18 lượt dư bên dưới chỉ là dự tính ban đầu, không dùng làm số liệu Slide 5 hiện tại.

- **Về ngân sách mở ảnh (`≤ 30` lượt):** Với `8` cờ trên `seq01–04` (mỗi luật có `1` hoặc `2` cờ, đều `< 3` nên theo đề cần xem **toàn bộ `8` cờ**), nhóm chỉ mất tối đa **`8` dòng `audit_log.csv`** để đạt `100%` độ phủ cờ trên `seq01–04` (cộng `4` dòng kiểm mẫu `seq02` của P2 vẫn mới dùng `12/30` lượt, còn dư `18` lượt rất an toàn cho `sequence_05`).
- **Về ngưỡng `moving_px: 3.0` trong `ket-qua/thresholds.yaml`:** Kiểm tra từng frame trên các camera sạch cho thấy `seq02/cam03` đã có **2 frame liên tiếp** (`frame 1–2`) đạt `moving - static = 4.48 px` và `3.66 px` (`> 3.0 px`, chỉ cách ngưỡng `calib_min_frames: 3` đúng 1 frame là thành cờ giả!), và `seq04/cam01` tại `frame 16` đạt `4.03 px`. Trong khi đó lỗi đồng bộ thật trên `seq03/cam05` (`frame 0–9`) luôn cao `6.28–13.79 px` (trung vị `9.7 px`). **Đề xuất P1 cân nhắc nâng `moving_px` từ `3.0` lên `4.5` hoặc `5.0 px`** trước khi gắn tag `lock-d27` để giữ biên an toàn chống cờ sai trên `sequence_05` mà vẫn bắt trọn `seq03/cam05` (`frame 0–9`).

---

## 5. Tài liệu chuẩn bị trình bày & trả lời chất vấn của P4 (Slide 3 & Slide 5)

- **Slide 3 — Tách lỗi Calibration vs Đồng bộ thời gian:**
  - `sequence_01 / cam03 (frame 8–19)` là **Calibration (`SNS`)**: cả xe đỗ (`18.71 px`, `n=48`) lẫn xe chạy (`20.53 px`, `n=37`) đều nhảy bậc thang từ mức `1.37 / 2.89 px` (`frame 0–7`), chênh giữa 2 nhóm chỉ `1.82 px` (`1.10° > 0.5°`).
  - `sequence_03 / cam05 (frame 0–9)` là **Đồng bộ thời gian (`SNS` / `PRC`)**: xe đỗ khớp (`1.93 px`, `n=50`), chỉ xe chạy lệch (`12.48 px`, `n=35`; `track 8` `33.0 px`, `track 10` `79.8 px`).
- **Slide 5 — Quyết định bàn giao theo đơn vị nhỏ nhất & Điều kiện:**
  - Không `Hold`/`Rework` cả sequence khi lỗi khu trú ở camera/đoạn frame/track cụ thể: `sequence_02` và `sequence_04/cam03` đạt **Release**; `sequence_01/cam03` **Rework** từ `frame 8` (`condition: trung vị ≤ 0.5°`); `sequence_03/cam05` **Rework** đồng bộ (`condition: moving - static ≤ ngưỡng`); các lỗi nhãn `track 3 (seq01)`, `track 2/4/6 (seq03)`, `track 5/90 (seq04)` **Rework** đúng track & khoảng frame kèm điều kiện `0` cờ.
  - `sequence_05`: đã chạy đúng 1 lần sau tag **`lock-d27` → `f71bfcb`**, kết quả push tại **`57dc872`**. Có **3 cờ tự động chưa xác nhận**: `calib_step cam01 f12–19 = 0.75°`, `implied_speed track3 f14–15 = 95 m/s`, `implied_speed track8 f14–15 = 91 m/s`. Giữ **`Hold`, `sync_signature=chua_kiem`, `flags_confirmed=0`** cho 3 camera cho tới khi P3/P4 xác nhận và ghi minh chứng. Cam03/cam05 không có cờ cảm biến chưa đủ để kết luận Release. Không chạy lại seq05 hoặc chỉnh ngưỡng sau khi đã thấy kết quả.
- **Câu hỏi chất vấn thường gặp cho P4:**
  - *Tại sao `track_id=5` (`seq04`, `L=9.50 m`) lệch `9.3 px` trên `cam01` nhưng không kết luận lỗi calibration?* → Vì `9` track còn lại trên `cam01` chỉ lệch `1.5–5.1 px` (xe đỗ `2.58 px`), còn `track_id=5` chỉ có `357–386` điểm LiDAR (bằng 1 xe con `~4.5 m`) nên phần hộp rỗng kéo dài làm dịch tâm chiếu.
  - *Tại sao `track_id=8` và `track_id=10` (`seq04`) lại có `501–735` điểm LiDAR nhưng không bị gắn cờ?* → Vì hai xe chạy cùng làn vượt/cắt qua nhau ở `frame 6–10` (`khoảng cách tâm 0.07 m` tại `frame 8`), đều có cụm điểm thật và tốc độ từng bước ổn định (`10.31` và `8.37 m/s`), không vi phạm 6 luật kiểm tra nhánh A.

## 6. Bàn giao bổ sung cho P5 sau khi nhận hold-out

- Slide 3 tiếp tục dùng số đo đã xác nhận của seq01/cam03 và seq03/cam05 ở mục5; không trình bày cờ calib_step seq05 như lỗi đã được xác nhận.
- Slide 5: seq01–04 có 8/8 cờ đúng; seq05 có 3 cờ tự động chưa duyệt, giữ Hold kèm điều kiện kiểm cam01 f12–19 (so xe đỗ/chạy) và track3/8 f14–15 (kiểm cặp frame/timestamp và ID). Phần xác nhận mới đi qua P3, dùng quỹ seq05≤10 và≤3/track.
- Checkpoint holdout còn mã1 vì vi phạm seq01/track9=5/3, không ghi “checkpoint đạt”. Không mở thêm ảnh trong lượt sửa tài liệu này; ngân sách vẫn18/30.
- Khoa giao Codex rà soát/đồng bộ tài liệu từ bản Toàn `a001364`; Toàn vẫn phụ trách QC. AI không nhận là đã xem ảnh seq05 hoặc xác nhận cờ thay Toàn.
