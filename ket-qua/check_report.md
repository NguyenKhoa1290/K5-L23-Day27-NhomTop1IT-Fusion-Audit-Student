# Bảng đúng/sai của bộ kiểm tra · Day 27

- Người tổng hợp: **Lê Đức Lượng — 2A202603137 (P3 — Trưởng nhật ký)**.
- Cập nhật: **14/12/2026 16:22 GMT+7** (nhánh **A**, nhóm **168**, lớp **L2**, ngưỡng `ket-qua/thresholds.yaml` tại commit `f1457aa`, SHA-256 `3d033cc90b6add9cdf44c65fa0905a2a9472d53585fc351f919a1d7972237f41`; đã khóa tag `lock-d27` tại `f71bfcb`, chạy hold-out `sequence_05` đúng 1 lần tại `57dc872` và tiếp nhận 4 lượt kiểm định AI cho `seq05` từ `ket-qua/seq05_ai_review_handoff.md`).
- Nguồn đối chiếu: `ket-qua/flags_01..04.csv`, `ket-qua/flags_holdout.csv`, `ket-qua/audit_log.csv`, `ket-qua/p2_flags_handoff.md`, `ket-qua/p2_seq02_review.md`, `ket-qua/p2_lock_readiness.md`, `ket-qua/p2_holdout_handoff.md`, `ket-qua/seq05_ai_review_handoff.md`, `ket-qua/giai_trinh_vi_pham_quy.md`, `ket-qua/p4_seq04_review.md`.

## 1. Bảng đúng/sai và Precision theo 6 luật (seq01–04)

*(Ghi chú: luật `size_drift` trong `scripts/fusion_checks_l2.py` phát sinh cả 2 loại cờ `size_drift` và `yaw_flip`; toàn bộ 6 luật đăng ký đều có `< 3` cờ nên nhóm đã xác nhận **đủ 8/8 cờ** trên `sequence_01..04`, và P2 đã cập nhật đồng bộ đủ **8/8** dòng `checked=yes, correct=yes` trong `flags_01.csv`, `flags_03.csv`, `flags_04.csv` tại commit `f436610`.)*

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | `cam03` f8–19 (`1.10 deg`): P1 xác nhận xe đỗ t5 (~29 px) và xe chạy t9 (19–28 px) cùng lệch trái từ f8; `cam01` khớp (≤ 6 px) (`audit_log.csv` dòng 9–16). |
| moving_only | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | `cam05` f0–11 (`moving-static 8.0 px`): P3 xác nhận tại f5 (task 45) xe đỗ t3 khớp, xe chạy t8 lệch nhẹ (`audit_log.csv` dòng 6). |
| size_plausible | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | `track 5` f0–19 (`l=9.50 w=1.77 h=1.50`): P4 xác nhận mắt tại f4 (task 64, `cam01`/`cam05`) hộp dài gấp đôi thân xe đỗ thật (`LBL`, `audit_log.csv` dòng 18). |
| size_drift | sequence_01 | 1 | 1 | 1 | 0 | 1/1 | `track 3` f10–19 (`25% vs first frames`): P1 xác nhận bằng dữ liệu 3D LiDAR (không tốn lượt ảnh): dài 4.35 → 5.44 m, phần dư không có điểm LiDAR (`LBL`). |
| size_drift (`yaw_flip`) | sequence_03 | 1 | 1 | 1 | 0 | 1/1 | `track 2` f6–9 (`heading jump > 90 deg`): P3 xác nhận tại f7 (task 47, `cam01`/ô Top) đầu hộp lật ngược 180° so với f5 (task 45) (`LBL`, `audit_log.csv` dòng 17). |
| implied_speed | sequence_03 | 2 | 2 | 2 | 0 | 2/2 | `track 4` và `track 6` f11–12 (`84 m/s`): P3 xác nhận trên `cam03` tại f11–12 (task 51–52) hai track tráo ID cho nhau (`LBL`, `audit_log.csv` dòng 7–8). |
| no_support | sequence_04 | 1 | 1 | 1 | 0 | 1/1 | `track 90` f4–11 (`< 10 pts`, 0 điểm thân xe): P4 xác nhận mắt tại f4 (task 64, `cam01`/`cam05`) hộp chiếu trên mặt đường trống, không có xe thật (`MDL`/`LBL`, `audit_log.csv` dòng 19). |
| **Tổng (seq01–04)** | **4 sequence** | **8** | **8** | **8** | **0** | **8/8** | Đã xem toàn bộ 8/8 cờ tự động trên seq01–04; khớp 100% với `flags_01..04.csv` sau commit `f436610`. |

### 1.1. Kết quả hold-out `sequence_05` (`ket-qua/flags_holdout.csv`, tách riêng với `seq01–04`)

Chạy đúng 1 lần sau tag `lock-d27` (`f71bfcb`, SHA-256 `flags_holdout.csv`: `ce6487f6...`), sinh **3 cờ tự động**. P3 đã tiếp nhận **4 lượt kiểm định do AI/Codex thực hiện theo ngoại lệ Khoa** (xem ảnh API `task 67 / job 89` tại `f14/f15` trên `cam01/cam05`, ghi tại `ket-qua/audit_log.csv` dòng 20–23 và `ket-qua/seq05_ai_review_handoff.md`; **không** gán là Hùng hay Khoa tự xem mắt) và bàn giao P2 cập nhật cột `checked=yes, correct=yes` vào `ket-qua/flags_holdout.csv` (giữ nguyên 8 cột phát hiện gốc, tách riêng `3/3` của hold-out với `8/8` của `seq01–04`):

| Luật | Sequence | Cờ báo | Đã xem | Đúng | Sai | Precision (đúng/đã xem) | Ghi chú |
| --- | --- | ---: | ---: | ---: | ---: | --- | --- |
| calib_step | sequence_05 | 1 | 1 | 1 | 0 | 1/1 | `cam01` f12–19 (`0.75 deg > 0.5 deg`): AI/Codex (theo ngoại lệ Khoa) xác nhận tại f14/f15 cả xe đỗ/xe chạy cùng lệch trái (`13.48/11.89 px` ở f14, `12.43/12.76 px` ở f15), đối chứng `cam05` gần khớp (`audit_log.csv` dòng 20–23; `SNS`). |
| implied_speed | sequence_05 | 2 | 2 | 2 | 0 | 2/2 | `track 3` (`95 m/s`) và `track 8` (`91 m/s`) tại f14–15: AI/Codex (theo ngoại lệ Khoa) xác nhận trên cả `cam01` và `cam05` hai nhãn tráo chỗ cho nhau giữa f14 và f15 trong khi xe thật giữ vị trí liên tục (`audit_log.csv` dòng 20–23; `LBL`). |
| **Tổng (seq05)** | **sequence_05** | **3** | **3** | **3** | **0** | **3/3** | Xác nhận trong phạm vi AI hỗ trợ theo ngoại lệ Khoa (trực quan tại f14–15, biên f12–19 đối chiếu bằng residual số); bàn giao P2 cập nhật `checked/correct` vào `flags_holdout.csv` và P4 chốt `qc6.csv`/`decision.md`. |

## 2. Sequence không có cờ và rà soát ngưỡng trước khóa `lock-d27`

- **Sequence không có cờ:** `sequence_02` (`ket-qua/flags_02.csv` có **0 cờ** trên cả 6 luật).
- **Kiểm tra khả năng ngưỡng quá lỏng:**
  - Số liệu `track_health_02.csv` và kiểm mẫu 4 tổ hợp ảnh `P2-AI-01..04` (`ket-qua/p2_seq02_review.md`, `audit_log.csv` dòng 2–5) cho thấy trung vị residual của cả 3 camera đều thấp (`cam01` `1.88 px`, `cam03` `2.16 px`, `cam05` `2.24 px`), chênh lệch xe chạy − xe đỗ chỉ `0.43–1.46 px`, mọi cuboid (200/200) đều có ≥ 336 điểm LiDAR, `size_cv = 0`, `yaw_jump = 0°`. Do đó `sequence_02` có 0 cờ phù hợp với dữ liệu sạch ở phạm vi đã kiểm (không có dấu hiệu bỏ sót lỗi vì ngưỡng lỏng).
  - **Ghi nhận thảo luận chỉnh ngưỡng trước khóa:** P4 (`p4_seq04_review.md` mục 4.2) góp ý kiểm tra biên an toàn của `moving_px = 3.0` vì `seq02/cam03` có 2 frame (`f1–2`) đạt `4.48` và `3.66 px` (chưa thành cờ vì `calib_min_frames = 3`). Sau khi rà soát, P1 (Hùng) xác nhận **giữ nguyên `ket-qua/thresholds.yaml` tại commit `f1457aa`** (`calib_deg: 0.5`, `moving_px: 3.0`) và không chỉnh ngưỡng sau khi chạy `sequence_05` (đối chiếu `ket-qua/p2_lock_readiness.md`).

## 3. Phân biệt đồng bộ thời gian và calibration (số liệu xe đỗ vs xe chạy)

Mốc tham chiếu: tiêu cự `fx = 1000 px` (cả 3 camera), nên `0,5° ≈ 8,73 px` (`≈ 9 px`). Tổng hợp từ đo trực quan P1 (`P1-06`, Job 85) và bảng residual toàn cục của P4 (`P4-03`, `ket-qua/p4_seq04_review.md` mục 3):

- **Lỗi Calibration (`calib_step`, mã `SNS`):**
  - Vị trí: **`sequence_01`, `cam03`, frame nguồn `8–19`**.
  - Bằng chứng số đo: trước bước nhảy (`f0–7`), xe đỗ trung vị **`1.37 px`** (`n=32`), xe chạy trung vị **`2.89 px`** (`n=32`). Từ **`frame 8–19`**, **cả xe đỗ lẫn xe chạy đều nhảy bậc thang cùng mức**: xe đỗ trung vị **`18.71 px`** (`n=48`; P1 đo trực quan `track 5` lệch trái `~29 px`), xe chạy trung vị **`20.53 px`** (`n=37`; P1 đo trực quan `track 9` lệch trái `19–28 px`), trung vị gộp **`19.00 px` (`1.10° > 0.5°`)**, trong khi `cam01` cùng frame 10 khớp `≤ 6 px` (`2.41 / 2.01 px`). Lệch không phụ thuộc vận tốc (`chênh = +1.82 px`) và giữ ổn định từ frame 8 đến 19 → **lệch góc lắp đặt calibration `cam03`**.
- **Lỗi Đồng bộ thời gian (`moving_only`, mã `SNS` hoặc `PRC`):**
  - Vị trí: **`sequence_03`, `cam05`, frame nguồn `0–11`** (rõ nhất `f0–9`).
  - Bằng chứng số đo: xe đỗ **khớp ảnh** với trung vị **`1.93 px`** (`n=50`; `track 3` `1.6 px`, `track 5` `1.6 px`; P3 xác nhận trực quan `track 3` khớp tại f5), trong khi **chỉ xe chạy lệch mạnh** với trung vị **`12.48 px`** (`n=35`, chênh `Chạy − Đỗ = +10.55 px`, cờ `f0–11` báo `moving-static = 8.0 px`; P3 xác nhận trực quan `track 8` lệch tại f5; số liệu `track 8` tốc độ `10.60 m/s` lệch `33.0 px`, `track 10` tốc độ `12.88 m/s` lệch `79.8 px`). Các camera khác của `sequence_03` (`cam01`, `cam03`) đều khớp (`1.71–2.23 px`) → **lệch đồng bộ thời gian trên `cam05`**.

## 4. Tổng kết ngân sách mở ảnh (`audit_log.csv`) và lưu ý trung thực

- **Tổng số dòng đã ghi (sau cả T3 và T4):** **`22 / 30` lượt** (còn dư **`8` lượt** toàn nhóm, riêng `sequence_05` còn **`6` lượt** theo trần `10`).
  - `sequence_01`: **`8 / 10`** (P1 Hùng: `track 5` = `3/3`, `track 9` = **`5/3`**).
  - `sequence_02`: **`4 / 10`** (P2 Khoa / AI theo ngoại lệ Khoa: `track 7` = `2/3`, `track 8` = `1/3`, `track 10` = `1/3` — kiểm mẫu không cờ, không tính vào mẫu số precision).
  - `sequence_03`: **`4 / 10`** (P3 Lượng: `track 8`, `track 4`, `track 6`, `track 2` mỗi track `1/3`).
  - `sequence_04`: **`2 / 10`** (P4 Toàn: `track 5` = `1/3`, `track 90` = `1/3`; 2 dòng ghi cho 2 cờ kiểm đồng thời trên cùng 1 ảnh mở `frame 4 cam01`, nên số ảnh mở mới thực tế trên `seq04` là 1 ảnh).
  - `sequence_05`: **`4 / 10`** (AI/Codex theo ngoại lệ Khoa, `reviewer=P2`: `track 3` = `2/3`, `track 8` = `2/3` tại 4 tổ hợp `f14/cam01`, `f14/cam05`, `f15/cam01`, `f15/cam05`; không trùng lặp).
- **Giải trình trung thực sự cố vượt trần track (`sequence_01 / track 9 = 5/3 lượt`) và phương án xử lý `BUDGET-RES-01` ([ket-qua/giai_trinh_vi_pham_quy.md](giai_trinh_vi_pham_quy.md)):**
  - Trong quá trình dò biên bước nhảy calibration `f5→f8` trên `seq01/cam03`, P1 mở 8 ảnh mới (`audit_log.csv` dòng 9–16: `f5, f6, f9` chỉ có `track 9`, 5 ảnh còn lại xem cả `track 5` và `track 9`; sau khi gán tối đa `3/3` cho `track 5`, `track 9` đứng tên `5/3` lượt — vượt 2 lượt so với trần `3 lượt/track`).
  - Trích dẫn thống nhất từ biên bản `BUDGET-RES-01` ([ket-qua/giai_trinh_vi_pham_quy.md](giai_trinh_vi_pham_quy.md)): *"Nhóm ghi nhận vi phạm quỹ tại seq01/track 9: 5 lượt trên trần 3 (vượt 2), phát sinh khi dò biên và kiểm độ bền của lỗi calibration. Nhật ký giữ nguyên đầy đủ; không xóa hay gán lại track. Theo thông tin nhóm trưởng truyền đạt, thầy giao nhóm tự thống nhất cách xử lý. Nhóm công bố vi phạm, tự đánh giá bảo thủ 0/4 riêng phần tuân thủ quỹ và hoàn thiện hồ sơ kèm giải trình. Checkpoint vẫn trả 1 do vi phạm lịch sử này; nhóm không coi đây là checkpoint đạt. Điểm chính thức do người chấm quyết định."*
  - Sau sự việc này, P3 siết chặt kiểm tra đủ 3 trần (`30 / 10 / 3`) trước mỗi lượt mới; các sequence còn lại đều đạt trần (`seq03`: 4/10, `seq04`: 2/10, `seq05`: 4/10, không track nào vượt `2/3`).

Nhánh C: Không áp dụng (nhóm thực hiện nhánh A theo `TEAM.md`).
