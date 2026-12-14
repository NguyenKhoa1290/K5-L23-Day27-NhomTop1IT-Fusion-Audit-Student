# Kế hoạch thực hiện nhóm · Day 27 — Kiểm định Camera–LiDAR

> Đây là checklist dùng chung cho thành viên và AI hỗ trợ. Mọi AI phải đọc [AGENTS.md](AGENTS.md), tệp này và phần việc liên quan trước khi thao tác. Chỉ tick công việc có minh chứng, không tick kết quả lab từ việc tạo mẫu báo cáo.

## 1. Thông tin và căn cứ

- Nhóm trưởng: **Nguyễn Đăng Khoa — 2A202603168 (P2)**.
- Tên nhóm / lớp / nhánh A, B hoặc C / ngày lab: điền và thống nhất tại [TEAM.md](TEAM.md).
- Thông tin Khoa đã điền tại TEAM.md: nhóm **168**, lớp **L2**, nhánh **A**, ngày lab **14/12/2026**. Email P5 và ghi nhận T1 còn để trống; chưa suy ra các thành viên đã xác nhận toàn bộ phân công.
- Cập nhật triển khai theo chỉ đạo Khoa: dùng chung tài khoản trên CVAT `http://localhost:8080`, một task 66 cho sequence 01–04, chia 4 job. Server báo 2.74.1 nhưng có overlay tùy chỉnh; CALIB-02 đã nạp calib đúng 80 frame qua script dùng chung, mọi người Ctrl+F5 trên trang job để nhận. Giữ kết quả bộ kiểm version gốc, không suy ra quan sát T1/cờ từ việc kiểm kỹ thuật.
- Mốc thời gian dưới đây tính từ lúc bắt đầu buổi lab; ngày giờ nhật ký dùng GMT+7.
- Tình trạng lúc lập kế hoạch: đã có bộ mẫu báo cáo; `ket-qua/` mới có `.gitkeep`, chưa có kết quả kỹ thuật để xác nhận hoàn thành chặng lab.
- Căn cứ: [sổ lab](ngay-27/lab-27.md), [checkpoint](CHECKPOINTS.md), [rubric](RUBRIC.md), [quy định làm bài](RULES.md), [quy định nộp](SUBMISSION.md).
- Nếu coach/người dùng thay đổi yêu cầu, ghi thay đổi vào mục 12 và cập nhật các tệp liên quan. Không tự diễn giải kế hoạch thành thay đổi đề.

| Bí danh | Thành viên | MSSV | Trách nhiệm chính | Đầu ra chính |
| --- | --- | --- | --- | --- |
| P1 | Phạm Văn Hùng | 2A202603161 | Ngưỡng và căn cứ dữ liệu | thresholds.yaml; phân tích phân bố |
| P2 | Nguyễn Đăng Khoa | 2A202603168 | Nhóm trưởng, kỹ thuật, Git và checkpoint | track_health, flags, hold-out; rà soát cuối |
| P3 | Lê Đức Lượng | 2A202603137 | Nhật ký, lượt mở ảnh và precision | audit_log.csv; check_report.md |
| P4 | Trịnh Xuân Toàn | 2A202603121 | Nguyên nhân, QC và quyết định | qc6.csv; decision.md |
| P5 | Bùi Văn Thắng | 2A202603150 | Thư ký, theo dõi tiến độ và tổng hợp | group_report.md; present.pdf |

## 2. Quy tắc nhận việc và tick hoàn thành

1. `[ ]` nghĩa là chưa được xác nhận hoàn thành; trạng thái “Đang làm”, “Bị chặn”, “Chờ bàn giao”, “Không áp dụng” ghi trong bảng nhận việc. `[x]` nghĩa là đã đạt điều kiện của nhiệm vụ và có minh chứng tại mục 10.
2. Mỗi việc có mã ổn định như `G-T2-01`, `P1-03`. Không đổi mã/xóa nhiệm vụ đã có lịch sử. Khi bổ sung, dùng mã mới và ghi lý do ở mục 12.
3. Trước khi làm, ghi người nhận, AI/công cụ nếu có, mã việc, tệp sẽ sửa và trạng thái tại mục 9. Đọc lại bảng này trước khi sửa tệp chung; nếu đã có người nhận thì phối hợp bàn giao trước, không ghi đè.
4. Người thực hiện hoặc AI hỗ trợ chỉ tick phần mình đã làm/kiểm được. Trước khi tick, lưu sản phẩm, kiểm điều kiện, thêm minh chứng và cập nhật trạng thái nhận việc. Nếu AI không quan sát/kiểm được thao tác con người, để ô trống cho người thực hiện xác nhận.
5. Mẫu báo cáo có sẵn, lệnh mới được đề xuất, mã chưa chạy hoặc CSV chỉ có tiêu đề chưa đủ để tick kết quả thực hành. Lệnh kiểm thành công phải có mã thoát/kết quả thật; kiểm cấu trúc không thay thế đánh giá nội dung.
6. Nhiệm vụ tổng và nhiệm vụ cá nhân có liên quan nhưng không tự tick theo nhau. P2 đối chiếu với người phụ trách trước khi tick mốc tổng; ai tick cũng phải ghi minh chứng. Một sản phẩm có thể được dẫn lại cho nhiều mã việc nếu đáp ứng từng điều kiện.
7. Khi sửa sản phẩm làm mất hiệu lực kết quả cũ, bỏ tick nhiệm vụ bị ảnh hưởng và ghi lý do kiểm lại. Không xóa minh chứng cũ hoặc sửa ô của người khác chỉ để làm đẹp tiến độ.
8. Nhánh B/C và phần cộng điểm chỉ thực hiện theo nhánh nhóm đã chọn. Mục không áp dụng để `[ ]`, ghi “Không áp dụng” và căn cứ lựa chọn; không xem đó là thiếu sót bắt buộc.
9. Nhóm chưa thống nhất nhánh, thiếu dữ liệu hoặc thiếu kết quả thì ghi đúng việc đang chờ. Tiếp tục các phần độc lập trong phạm vi được giao; không tự tạo dữ liệu thay thế kết quả thật.
10. Kế hoạch này không yêu cầu AI tự chạy toàn bộ lab. Chỉ thực hiện nhiệm vụ đã được thành viên giao và đủ điều kiện đầu vào. Không tự commit/push/nộp LMS chỉ vì có ô checklist tương ứng.

## 3. Kế hoạch tổng của nhóm

### 3.0. Thiết lập công cụ theo dõi (không phải kết quả lab)

- [x] **DOC-01 — AI hỗ trợ Khoa:** tạo kế hoạch tổng/cá nhân có mã việc và ô tick, AGENTS.md hướng dẫn AI, liên kết từ TEAM.md và hướng dẫn báo cáo; kiểm liên kết, mã việc và định dạng. Đây chỉ là hoàn thành bước tạo tài liệu theo yêu cầu, không xác nhận thành viên đã thực hành.

### 3.1. Chuẩn bị hồ sơ và thống nhất cách làm

- [ ] **G-PRE-01 — Cả nhóm, P2 chủ trì:** thống nhất vai trò, tên nhóm, lớp, nhánh và bố trí máy; điền đủ thông tin thực tế trong TEAM.md. Đạt khi các thành viên xác nhận phân công, không chỉ có tên trong mẫu.
- [ ] **G-PRE-02 — P2/P5:** đối chiếu tên fork và chế độ public với SUBMISSION.md; bảo đảm cả 5 thành viên có quyền cộng tác và clone đúng fork. Ghi URL thực tế, không đổi tên repo bằng suy đoán.
- [ ] **G-PRE-03 — P2, từng thành viên phối hợp:** kiểm phụ thuộc, CVAT local và dữ liệu do coach phát; ghi phiên bản/kết quả check_setup.py. Không commit dữ liệu hoặc mật khẩu.
- [ ] **G-PRE-04 — Cả nhóm:** ghi công cụ AI sẽ dùng, phạm vi coach cho phép và cách kiểm lại tại mục 11; không mặc định việc có dùng AI đồng nghĩa coach đã xác nhận mọi phạm vi.

### 3.2. T1 — Ba nhân chứng, phút 0–15

- [x] **P2-CVAT-02 — AI được Khoa giao hỗ trợ kiểm định job 86:** đã đọc 200 cuboid qua API và kiểm mẫu 4 tổ hợp ảnh theo ngoại lệ của Khoa; ghi số đo, giới hạn và 5 cuboid khác nguồn tại frame task 21 trong ket-qua/p2_seq02_review.md. Chuẩn bị dữ kiện để P3 ghi audit_log; không sửa nhãn/đổi trạng thái job. Chỉ hoàn thành kiểm mẫu, không kết luận toàn job đã đạt.

- [x] **CALIB-02 — AI được Khoa giao nạp calib:** đã triển khai calib đúng 80 frame/240 camera calibration cho task 66, tự nạp qua script dùng chung; sao lưu trước thay đổi và kiểm 19.392 điểm chiếu, sai số tối đa khoảng 1.82e-12 px. Không sửa nhãn/ngưỡng hoặc xác nhận cờ bằng mắt. Minh chứng tại ket-qua/cvat_setup.md mục 6 và mục 10.

- [x] **CALIB-01 — AI hỗ trợ Khoa:** đã xác nhận UI đang tải vf-cuboid-overlay.js có Chiếu 3D/Cam 3D/Nạp calib JSON-TXT; kiểm parser với calib Day 27 và sửa nhận định dựa phiên bản. Minh chứng tại ket-qua/cvat_setup.md mục 5; hoàn thành kiểm mã/cấu hình, chưa cấu hình calib task 66 hoặc quan sát phép chiếu bằng mắt.

- [x] **CVAT-01 — AI hỗ trợ Khoa theo yêu cầu tạo task mới:** nhập sequence 01–04 vào task 66, chia job 85–88, gán tài khoản dùng chung, kiểm 80 frame/240 ảnh/41 track/808 cuboid qua API. Minh chứng tại ket-qua/cvat_setup.md và mục 10; chỉ hoàn thành nhập dữ liệu, chưa xác nhận chức năng chiếu cuboid yêu cầu bản ≥ 2.84.

- [x] **G-T1-01 — P2 và người giữ máy:** đã dựng task 66/4 job cho sequence 01–04, nạp cuboid/ảnh/calib theo 80 frame, zip ngoài repo và có ánh xạ nguồn → task. CVAT-01 xác nhận dữ liệu/annotation qua API; CALIB-02 xác nhận calib và phép chiếu bằng số trên bản đang phục vụ. Đây là hoàn thành chuẩn bị kỹ thuật; quan sát bằng mắt vẫn thuộc G-T1-02, checkpoint team thuộc G-T1-03.
- [ ] **G-T1-02 — Cả nhóm:** quan sát seq01/frame 0, chọn track xe đỗ/xe chạy, ghi LiDAR/cuboid/ảnh đang đồng ý hay bất đồng tại TEAM.md. Lượt làm quen T1 này không tính quỹ theo sổ lab; không mở rộng ngoại lệ cho các lượt xác nhận sau.
- [ ] **G-T1-03 — P2:** chạy checkpoint `team`, ghi kết quả thật; nếu lỗi thì xử lý và ghi lần kiểm lại trước khi tick.

### 3.3. T2 — Phân bố và ngưỡng, phút 15–40

- [x] **G-T2-01 — P2 → P1:** đã xuất đủ track_health_01–04.csv với 10/10/10/11 track, kiểm đúng schema và sequence, sẵn trong workspace để bàn giao P1. Chưa có xác nhận P1 đã nhận/đọc; P2-03 vẫn chờ phối hợp kiểm ngưỡng sau khi P1 chọn.
- [ ] **G-T2-02 — P1:** hoàn thiện `ket-qua/thresholds.yaml`: 6 ngưỡng bắt buộc (`calib_min_frames`, `moving_px`, `size_cv`, `yaw_jump_deg`, `v_max_car_ms`, `no_support_frames`) có `# lý do:` kèm số liệu; giữ `calib_deg: 0.5`, giải thích tham số phụ nếu đổi.
- [x] **G-T2-03 — P2/P1:** nhận ngưỡng P1 theo bàn giao Khoa gửi; checkpoint thresholds trả 0, giữ calib_deg 0.5 và cùng hash tệp ngưỡng trong 4 lần xuất cờ. Minh chứng tại ket-qua/p2_flags_handoff.md; chưa khóa ngưỡng bằng tag.

### 3.4. T3 — Cờ, xác nhận và khóa ngưỡng, phút 40–80

- [x] **G-T3-01 — P2:** đã chạy 6 luật trên sequence 01–04 với ngưỡng P1, xuất flags_01–04.csv có 2/0/4/2 cờ (tổng 8); bảng bàn giao phân biệt tự động với xác nhận tại ket-qua/p2_flags_handoff.md. checked/correct để trống, chưa kết luận cờ đúng/sai.
- [ ] **G-T3-02 — Cả nhóm, P3 quản quỹ:** duyệt ít nhất 3 cờ/luật hoặc tất cả nếu ít hơn, theo ưu tiên từ số liệu; không dùng số cờ làm số lượt ảnh một cách máy móc. Mỗi lượt ảnh mới sau T1 ghi đúng theo đề.
- [x] **G-T3-03 — P3 → P2:** `audit_log.csv` đủ seq/frame/track_id/cam/reviewer/reason/finding; P2 cập nhật `checked=yes`, `correct=yes` hoặc `no` vào cờ tương ứng từ kết quả duyệt thật.
- [ ] **G-T3-04 — P3/P1/P4:** `check_report.md` có số cờ/đã xem/đúng/sai, precision dạng đúng/đã xem; nhắc sequence không có cờ và điều chỉnh trước khóa nếu có. Chưa xem thì ghi chưa đánh giá, không tính 0/0.
- [ ] **G-T3-05 — P1/P4, P3 tổng hợp:** so xe đỗ/xe chạy trên từng camera liên quan, ghi track/frame và lệch trung vị px để tách calibration/đồng bộ; kết luận chưa đủ bằng chứng ghi rõ hạn chế.
- [ ] **G-T3-06 — P3/P2:** rà ngân sách ≤ 30 toàn nhóm, ≤ 10/sequence, ≤ 3/track; cân nhắc phần còn lại cho seq05. Ghi số đếm thực tế từ nhật ký.
- [ ] **G-T3-07 — P2, mốc phút 80:** checkpoint `flags` đạt; commit đủ T1–T3, tạo và push `lock-d27` cùng nhánh. Ghi commit/tag và thời điểm; chưa tick nếu mới có tag local hoặc chưa đối chiếu ngưỡng.

### 3.5. T4 — Hold-out, phút 80–95

**Điều kiện trước khi chạy:** G-T3-07 có minh chứng; chỉ đạo mới của Khoa tại mục12 cho phép tiếp tục khóa/chạy dù checkpoint ngân sách còn lỗi, phải ghi rõ sai lệch và không tick checkpoint đạt; coach đã phát seq05; P2 đã nhận độc quyền nhiệm vụ `P2-07` tại mục 9 và xác nhận chưa có lần chạy nào. AI hỗ trợ người khác không tự chạy seq05.

- [x] **G-T4-01 — P2:** ghi trước thời điểm, commit ngưỡng và tình trạng chưa chạy; chạy sequence 05 đúng một lần, không chỉnh ngưỡng; giữ `ket-qua/flags_holdout.csv` và ghi lệnh/kết quả sau chạy. Nếu lỗi, để chưa hoàn thành và báo tình trạng, không tự chạy lại/ghi đè nhằm tick ô.
- [ ] **G-T4-02 — P2/P3:** chạy checkpoint `holdout`; chỉ xác nhận cờ bằng quỹ còn lại, cập nhật nhật ký qua P3; phân biệt cờ chưa kiểm và cờ đã xác nhận. Đạt khi ghi rõ kết quả lệnh và phạm vi đã/chưa kiểm.

### 3.6. T5 — QC, quyết định và hồ sơ, phút 95–135

- [ ] **G-T5-01 — P4:** hoàn thiện `qc6.csv` cho 5 sequence × 3 camera; giá trị và mã nguyên nhân đối chiếu được cờ/nhật ký; chưa kiểm ghi `sync_signature=chua_kiem`, Hold và điều kiện, không suy ra sạch.
- [ ] **G-T5-02 — P4:** `decision.md` nêu phạm vi camera/track/frame nhỏ nhất phù hợp, số đo và điều kiện cho mọi Hold/Rework; nhất quán với QC 6.
- [ ] **G-T5-03 — P1–P5:** hoàn thiện đủ 5 báo cáo cá nhân có tên/MSSV, việc thực tế, minh chứng, ghi sử dụng AI và 3 câu Exit ticket do từng người tự trả lời.
- [ ] **G-T5-04 — P5 → P2/cả nhóm:** hoàn thiện `group_report.md` từ sản phẩm thật; xác nhận đóng góp với từng người, không tự gán tỷ lệ; rà số liệu khớp YAML/CSV và ghi hạn chế.
- [ ] **G-T5-05 — P5:** xuất `ket-qua/present.pdf` gồm 5 slide theo đề; số liệu trỏ được về tệp; không dán ảnh dữ liệu/ảnh chụp CVAT. Mở PDF kiểm nội dung, không tick từ bản nháp chưa xuất.
- [ ] **G-T5-06 — P2/P5, trước phút 135:** checkpoint `submit` trả 0; kiểm nội dung với nhóm, tệp nộp không còn placeholder và không chứa dữ liệu cấm; ghi commit cuối và push khi đã được giao thao tác nộp. Checkpoint chỉ soát cấu trúc, không tự bảo đảm đạt nội dung.

### 3.7. T6 — Trình bày và nộp, phút 135–180

- [ ] **G-T6-01 — Cả nhóm, P2 chủ trì/P5 hỗ trợ:** thống nhất người trình bày từng phần, tập thời lượng 6 phút + 3 phút chất vấn; từng người giải thích được đóng góp và số liệu của mình.
- [ ] **G-T6-02 — P2/P5:** kiểm URL fork public mở được, phiên bản nộp đầy đủ và deadline GMT+7 theo ca/coach; ghi mốc cụ thể cho cả nhóm.
- [ ] **G-T6-03 — Từng thành viên:** đủ 5 người tự nộp URL fork chung trên LMS; từng người xác nhận trong mục 10, không tick thay chỉ vì nhóm trưởng đã nộp.

## 4. Kế hoạch P1 — Phạm Văn Hùng — 2A202603161

Báo cáo: [2A202603161_PhamVanHung.md](report/team/2A202603161_PhamVanHung.md). Nhận đầu vào từ P2, bàn giao ngưỡng cho P2 và căn cứ phân tích cho P3/P4.

- [x] **P1-01:** xác nhận vai trò, thông tin cá nhân và máy giữ seq01; tham gia T1, cung cấp track/quan sát cho TEAM.md.
- [x] **P1-02:** đọc đủ 4 bảng sức khỏe, ghi phân bố tốc độ, size_cv, yaw jump, residual; đếm track và ghi vị trí số liệu.
- [x] **P1-03:** chọn 6 ngưỡng bắt buộc, lý do có số; giữ calib_deg 0.5 và ghi tham số phụ. Bàn giao thresholds.yaml trước phút 40.
- [x] **P1-04:** cùng nhóm chọn cờ cần xem từ số liệu; gửi reason/finding cho P3, không tự sửa nhật ký chung.
- [ ] **P1-05:** xem tác động của ngưỡng trên seq01–04, nhất là sequence không có cờ/cờ sai; ghi điều chỉnh trước tag vào check_report qua P3.
- [x] **P1-06:** phối hợp P4 đo xe đỗ/xe chạy và cung cấp track/camera/frame/số px để giải thích giả thuyết.
- [ ] **P1-07:** đối chiếu ngưỡng trước khóa với P2, bàn giao căn cứ cho slide 1; không dùng seq05 để tinh chỉnh lại.
- [x] **P1-08:** hoàn thiện báo cáo cá nhân, minh chứng, AI đã dùng/cách kiểm và 3 Exit ticket; gửi P5.
- [ ] **P1-09:** rà phần ngưỡng trong báo cáo/slide, tham gia trình bày và tự nộp LMS đúng hạn; ghi xác nhận.

## 5. Kế hoạch P2 — Nguyễn Đăng Khoa — 2A202603168 — Nhóm trưởng

Báo cáo: [2A202603168_NguyenDangKhoa.md](report/team/2A202603168_NguyenDangKhoa.md). P2 điều hành phân công và kỹ thuật; P5 hỗ trợ theo dõi tiến độ/tài liệu, không dồn hết việc tổng hợp cho P2.

- [ ] **P2-01:** thống nhất thông tin nhóm, nhánh, quyền cộng tác, máy giữ sequence và đầu mối tệp; giao nhiệm vụ rõ cho từng người/AI.
- [ ] **P2-02:** kiểm Python/phụ thuộc/CVAT/dữ liệu coach; hỗ trợ task 3D; chạy checkpoint team và ghi kết quả.
- [x] **P2-03:** đã xuất đủ track_health_01–04.csv, P1 đã nhận và bàn giao thresholds.yaml; P2 chạy checkpoint thresholds thành công lúc 11:14:55 GMT+7 ngày 14/12/2026. Minh chứng tại ket-qua/p2_flags_handoff.md và nhật ký mục 10.
- [x] **P2-04:** chạy kiểm tra trên seq01–04 với ngưỡng nhóm, lưu flags_01–04.csv; cập nhật checked/correct từ xác nhận P3 tập hợp.
- [ ] **P2-05:** nhận bảng precision/quỹ lượt từ P3 và ý kiến P1/P4, rà ngưỡng/cờ/nhật ký; xử lý lỗi checkpoint flags.
- [x] **P2-06:** tại mốc khóa, commit đủ sản phẩm T1–T3, tạo/push tag lock-d27 và nhánh; ghi mã commit, thời điểm và đối chiếu tag.
- [ ] **P2-07:** nhận độc quyền chạy seq05, kiểm điều kiện G-T4; ghi trước/sau lần chạy, chỉ chạy một lần, giữ ngưỡng khóa và flags_holdout.csv; chạy checkpoint holdout. Không tick nếu chưa đủ minh chứng hoặc lệnh lỗi.
- [ ] **P2-08:** xử lý vướng mắc từ P5/các thành viên, cùng P4 rà QC/quyết định; không biến nghi ngờ thành lỗi đã xác nhận.
- [ ] **P2-09:** cùng nhóm rà bản tổng hợp P5, đóng góp/Exit ticket, PDF và dữ liệu cấm; chạy checkpoint submit, ghi kết quả thật và mã commit cuối.
- [ ] **P2-10:** hoàn thiện báo cáo cá nhân và thông tin sử dụng AI; tự trả lời 3 Exit ticket, giao P5 tổng hợp.
- [ ] **P2-11:** chốt người trình bày, kiểm fork/deadline; thực hiện commit/push cuối trong phạm vi được giao, tự nộp LMS và theo dõi xác nhận của đủ 5 người.

## 6. Kế hoạch P3 — Lê Đức Lượng — 2A202603137

Báo cáo: [2A202603137_LeDucLuong.md](report/team/2A202603137_LeDucLuong.md). P3 là đầu mối duy nhất ghi audit_log.csv; các AI khác gửi dữ kiện, không ghi song song. Cập nhật theo commit `37cfc3e` (nhóm 168, L2, nhánh A, 14/12/2026 và [ket-qua/cvat_setup.md](ket-qua/cvat_setup.md)): P3 phối hợp **job 87** (`sequence_03`, frame task `40–59` → frame nguồn `0–19`) trên task dùng chung **66** thay cho dựng máy riêng; khi ghi `audit_log.csv` bắt buộc quy đổi `frame nguồn = frame task − 20 × (số sequence − 1)` (0–19) và ghi `reviewer` theo người thực sự duyệt (`P1`–`P5`). Nhánh A không yêu cầu bảng phụ nhánh B hay recall nhánh C trong `check_report.md`.

- [x] **P3-01:** xác nhận vai trò P3 và phân công phối hợp job 87 (`sequence_03`, task 66) theo [ket-qua/cvat_setup.md](ket-qua/cvat_setup.md); thống nhất với cả nhóm mẫu gửi dữ kiện lượt xem, quy đổi `frame task → frame nguồn (0–19)` và cách nhận biết `seq/frame nguồn/cam` đã mở.
- [x] **P3-02:** khởi tạo audit_log.csv đúng cột từ mẫu khi chưa có; không sao chép đè nhật ký đã ghi.
- [x] **P3-03:** cùng nhóm lập danh sách ưu tiên duyệt từ flags, đảm bảo mỗi luật ≥ 3 cờ hoặc toàn bộ nếu ít hơn và dự trù lượt hold-out.
- [x] **P3-04:** ghi từng lượt xác nhận thật, đủ `seq/frame nguồn (0–19)/track_id/cam/reviewer (P1–P5)/reason/finding`; gửi kết quả đúng/sai và dòng đối chiếu cho P2 cập nhật flags.
- [x] **P3-05:** đối chiếu lượt toàn nhóm, từng sequence, từng track; loại cách đếm trùng theo đề, báo sớm khi sắp hết quỹ; không xóa lượt thật để giảm tổng.
- [x] **P3-06:** tổng hợp check_report.md theo nhánh A: cờ/đã xem/đúng/sai, precision đúng/đã xem; ghi sequence không có cờ, nhận thay đổi ngưỡng và bảng px xe đỗ/xe chạy từ P1/P4.
- [ ] **P3-07:** bàn giao nhật ký/bảng precision trước khóa; bổ sung lượt xác nhận seq05 nếu có bằng quỹ còn lại và cập nhật tổng cuối.
- [ ] **P3-08:** rà sự nhất quán giữa audit_log, flags và số liệu báo cáo/slide; bàn giao số tổng cho P4/P5.
- [ ] **P3-09:** hoàn thiện báo cáo cá nhân, AI/cách kiểm và 3 Exit ticket; tham gia trình bày, tự nộp LMS và xác nhận.

## 7. Kế hoạch P4 — Trịnh Xuân Toàn — 2A202603121

Báo cáo: [2A202603121_TrinhXuanToan.md](report/team/2A202603121_TrinhXuanToan.md). Nhận CSV từ P2, ngưỡng từ P1, kết quả duyệt/precision từ P3; bàn giao kết luận cho P5 và P2.

- [x] **P4-01:** xác nhận vai trò/máy seq04; đọc mẫu qc6.csv, decision.md và quy tắc gán mã nguyên nhân.
- [x] **P4-02:** tham gia chọn và xác nhận cờ, gửi quan sát thực tế/số đo cho P3, phân biệt giả thuyết với kết luận.
- [x] **P4-03:** lập căn cứ xe đỗ/xe chạy theo camera, track và khoảng frame; xác định calibration/đồng bộ hoặc ghi chưa đủ bằng chứng.
- [x] **P4-04:** rà các họ lỗi cuboid/ID/ghost, xác định phạm vi và số đo; gán LBL/MDL/SNS/PRC đúng căn cứ trong rubric.
- [x] **P4-05:** hoàn thiện qc6.csv đủ 15 camera × sequence, gồm seq05; mục chưa kiểm ghi chua_kiem/Hold/condition theo đề, không bịa kết quả.
- [x] **P4-06:** hoàn thiện decision.md với đơn vị nhỏ nhất phù hợp, số đo và điều kiện mở lại cho mọi Hold/Rework.
- [x] **P4-07:** đối chiếu QC với flags/nhật ký/precision, bàn giao số liệu và kết luận cho P5/P2 trước phút 135; rà phần quyết định trong báo cáo/slide.
- [ ] **P4-08:** hoàn thiện báo cáo cá nhân, AI/cách kiểm và 3 Exit ticket; chuẩn bị trả lời chất vấn, tự nộp LMS và xác nhận.

## 8. Kế hoạch P5 — Bùi Văn Thắng — 2A202603150

Báo cáo: [2A202603150_BuiVanThang.md](report/team/2A202603150_BuiVanThang.md). P5 hỗ trợ nhóm trưởng, nhận kết quả P1–P4 và tổng hợp; từng thành viên chịu trách nhiệm xác nhận đóng góp của mình.

- [ ] **P5-01:** ghi phân công P2 cùng nhóm thống nhất, điền thông tin còn thiếu và nhắc mọi người/AI dùng checklist này.
- [ ] **P5-02:** theo dõi mốc 15/40/80/95/135 phút, cập nhật việc bị chặn và báo P2; kiểm các đầu mối bàn giao đã nhận sản phẩm.
- [ ] **P5-03:** thu ngưỡng/lý do từ P1, cờ/tag/hold-out từ P2, precision/quỹ lượt từ P3 và QC/quyết định từ P4; đối chiếu trước khi đưa vào báo cáo.
- [ ] **P5-04:** thu đủ 5 báo cáo cá nhân; nhắc từng người tự trả lời 3 Exit ticket, bổ sung minh chứng và xác nhận đóng góp, không tự viết thay trải nghiệm.
- [ ] **P5-05:** hoàn thiện group_report.md, số liệu tổng khớp tệp kỹ thuật; ghi phạm vi chưa kiểm, hạn chế và phần AI đã dùng/cách kiểm lại.
- [ ] **P5-06:** dựng 5 slide theo đề, mỗi kết luận có số và nguồn; xuất present.pdf, mở kiểm số trang/nội dung và gửi P2/các thành viên rà.
- [ ] **P5-07:** cùng P2 rà checklist nộp, ghi kết quả checkpoint thật, mốc giờ nộp, phiên bản cuối; hỗ trợ phân công và tập trình bày.
- [ ] **P5-08:** hoàn thiện báo cáo cá nhân, AI/cách kiểm và 3 Exit ticket; gửi P2 rà soát phần tổng hợp.
- [ ] **P5-09:** nhắc từng người tự nộp link LMS, thu xác nhận; tự nộp phần của mình và ghi minh chứng, không tick thay người chưa xác nhận.

## 9. Bảng nhận việc và bàn giao giữa thành viên/AI

Thêm dòng khi nhận việc. Trạng thái: Đang làm / Bị chặn / Chờ bàn giao / Hoàn thành / Không áp dụng. Ghi thời gian GMT+7 cụ thể; ai làm tiếp đọc các dòng hiện hành trước. Không cần tạo tệp “lock” riêng.

| Mã việc | Thành viên chịu trách nhiệm | Người/AI thực hiện | Tệp sẽ sửa | Trạng thái | Bắt đầu / cập nhật GMT+7 | Bàn giao / vướng mắc |
| --- | --- | --- | --- | --- | --- | --- |
| Rà soát bàn giao P4-05/P4-06/P4-07 | P4 — Toàn giữ vai trò QC; Khoa giao Codex hỗ trợ sửa | Codex theo yêu cầu Khoa “sửa hộ bạn ấy” | qc6.csv; decision.md; p4_seq04_review.md; kế hoạch | Hoàn thành rà soát: giữ bản seq05 của P4, sửa ghi chú cũ và đồng bộ Slide3/5 | 2026-12-14T12:26:52+07:00 | Không mở ảnh, không sửa flags/audit hoặc chạy lại seq05; giữ trạng thái Hold cho3 cờ chưa xác nhận |
| P2-06; P2-07 — khóa và chạy hold-out theo yêu cầu mới | P2 — Nguyễn Đăng Khoa | Codex được Khoa giao độc quyền trong phiên này | Kế hoạch; TEAM.md; bàn giao P2; flags_holdout.csv sau tag | Đã xong tag và lần chạy duy nhất; chờ kiểm định cờ và xử lý checkpoint | 2026-12-14T12:19:01+07:00 | Đã kiểm không có tag/output/nhật ký chạy trước; có day27_holdout_seq05.zip tại gốc repo (được ignore). Đã push tagf71bfcb và chạy1 lần ra3 cờ. Không chạy lại P2-07; flags/holdout checkpoint vẫn mã1 do seq01/t9=5/3 |
| P2-04; P2-05; P2-06 — nhận9c5129a | P2 — Nguyễn Đăng Khoa | Codex theo bàn giao cuối P3 và yêu cầu Khoa | flags_03.csv; các bàn giao P2; slide1; báo cáo P2; kế hoạch | P2-04 hoàn thành; P2-05/P2-06 bị chặn bởi checkpoint mã1 | 14/12/2026 12:09:45 GMT+7 | Đủ8/8 yes/yes; audit18/30, seq01/t9=5/3. YAML giữ nguyênf1457aa; chưa tag/chạy seq05, không sửa audit/check_report của P3 |
| P2-04; bàn giao P2 → P5 | P2 — Nguyễn Đăng Khoa | Codex theo yêu cầu cập nhật đầu vào báo cáo/slide | flags_04.csv; ket-qua/p2_status_handoff.md; p2_lock_readiness.md; p2_flags_handoff.md; báo cáo cá nhân P2; kế hoạch | Hoàn thành cập nhật seq04 và đầu vào P5; P2-04/khóa/hold-out còn chờ | 2026-12-14 11:58 GMT+7, bổ sung Exit ticket theo phản hồi Khoa | 2 cờ seq04 yes/yes theo f4916f1, tổng7 đúng/1 yaw_flip chờ. P2_status_handoff ghi đúng chưa có tag/seq05. Khoa đã nêu ý câu1/3 và giao AI viết câu2; báo cáo phân biệt phần AI hỗ trợ với quan sát trực tiếp, chưa tick toàn bộ hồ sơ cá nhân |
| P2-04; P2-05; P2-06 (chuẩn bị khóa) | P2 — Nguyễn Đăng Khoa | Codex theo bàn giao giữ ngưỡng P1 và kết quả duyệt đợt 1 P3 do Khoa gửi | flags_01.csv; flags_03.csv; ket-qua/p2_lock_readiness.md; ket-qua/slide1_thresholds_handoff.md; kế hoạch/báo cáo cá nhân P2 | Hoàn thành nhập 5 xác nhận; mốc khóa bị chặn | 2026-12-14, sau cập nhật P3 đợt 1 lúc 11:51 | 5 cờ yes/yes, 3 cờ giữ trống; YAML trùng blob f1457aa. P3 báo 15 lượt, seq01/t9 5/3 nhưng repo hiện mới có 4 lượt seq02; checkpoint cục bộ 0 không phản ánh vi phạm mới. Không sửa nhật ký/check_report của P3, chưa tạo tag hoặc chạy seq05; đã chuẩn bị slide 1 cho P5 |
| G-T2-03; P2-03; phần xuất cờ G-T3-01/P2-04 | P2 — Nguyễn Đăng Khoa | Codex theo ảnh bàn giao Khoa gửi từ P1 | ket-qua/flags_01–04.csv; local/p2_thresholds_flags_run.json; kế hoạch và báo cáo cá nhân P2 | Hoàn thành kiểm ngưỡng/xuất cờ; P2-04 chờ xác nhận | 2026-12-14 11:14:55 GMT+7 | thresholds checkpoint trả 0; flags seq01/02/03/04 = 2/0/4/2, đủ schema, checked/correct trống. Hash ngưỡng không đổi, không ghi audit_log hoặc chạy hold-out. Bàn giao P3 tại ket-qua/p2_flags_handoff.md |
| P2-03; G-T2-01 | P2 — Nguyễn Đăng Khoa | Codex theo yêu cầu hỗ trợ phần Khoa | ket-qua/track_health_01–04.csv; KE_HOACH_NHOM.md | Hoàn thành xuất bảng; chờ P1 chọn ngưỡng để hoàn tất P2-03 | 2026-12-14 11:08 GMT+7 | 4 bảng đã kiểm đủ 10/10/10/11 track và schema 9 cột; P1 nhận đầu vào trong workspace. Chưa chốt thay thresholds.yaml hoặc push Git |
| P2-CVAT-02 | P2 — Nguyễn Đăng Khoa | Codex được Khoa cho phép xem ảnh job 86 | local/ (phân tích nháp); ket-qua/p2_seq02_review.md; kế hoạch và báo cáo cá nhân P2; job 86 | Hoàn thành kiểm mẫu và chuẩn bị dữ kiện bàn giao | 2026-12-14 11:08 GMT+7 | Đã xem 4 tổ hợp ảnh: track7 hai lượt, track8/10 mỗi track một lượt. Phát hiện 5 cuboid frame21 khác nguồn, không sửa; annotation trước/sau phiên giống nhau. P3 đối chiếu quỹ và ghi audit_log, job vẫn in progress |
| DOC-01 | P2 — Nguyễn Đăng Khoa | Codex theo yêu cầu Khoa | AGENTS.md; KE_HOACH_NHOM.md; TEAM.md; report/team/README.md | Hoàn thành tạo tài liệu | 2026-12-14, cập nhật sau lượt kiểm 10:10 GMT+7 | Bàn giao Khoa sử dụng; chưa thực hiện nhiệm vụ lab |
| P2-02 | P2 — Nguyễn Đăng Khoa | Codex hỗ trợ kiểm tra sau khi Khoa cập nhật TEAM.md | KE_HOACH_NHOM.md; chỉ đọc môi trường, chưa sửa mã hay dữ liệu | Bị chặn | 2026-12-14 10:21:13 GMT+7 | Thiếu sequence trong data/; CVAT localhost:8080 từ chối kết nối. Khoa nhận dữ liệu coach, giải nén và khởi động CVAT rồi kiểm lại; chưa tick nhiệm vụ |
| G-T1-01; P2-02 (tiếp tục) | P2 — Nguyễn Đăng Khoa | Codex được Khoa giao giải nén và nhập CVAT | data/; local/; zip ngoài repo; task mới CVAT; ket-qua/cvat_setup.md; TEAM.md; KE_HOACH_NHOM.md; báo cáo cá nhân P2 | Hoàn thành chuẩn bị kỹ thuật G-T1-01; P2-02 chờ checkpoint team | 2026-12-14 10:48:07 GMT+7 | Đã nhập task 66/job 85–88 và calib theo 80 frame; bộ kiểm gốc vẫn báo điều kiện version, checkpoint team còn placeholder. P2-02 chưa tick, quan sát T1 chờ nhóm thực hiện |
| CVAT-01 | P2 — Nguyễn Đăng Khoa | Codex theo chỉ đạo Khoa | Task 66/job 85–88; ket-qua/cvat_setup.md; hồ sơ liên quan | Hoàn thành nhập và kiểm API | 2026-12-14 10:31:57 GMT+7 | Bàn giao Khoa job 86; Hùng 85, Lượng 87, Toàn 88 theo phân công nội bộ; cùng đăng nhập tài khoản Khoa yêu cầu |
| CALIB-01 | P2 — Nguyễn Đăng Khoa | Codex theo câu hỏi về calib tùy chỉnh của Khoa | local/ (bản sao mã đang chạy); KE_HOACH_NHOM.md; ket-qua/cvat_setup.md; TEAM.md; báo cáo cá nhân P2 | Hoàn thành kiểm mã và parser | 2026-12-14, sau lượt kiểm 10:40 GMT+7 | Xác nhận UI nạp overlay, parser nhận calib JSON/TXT, lưu localStorage. Calib Day 27 chưa đọc trực tiếp; chưa kiểm hoặc sửa calib trong trình duyệt |
| P3-01 | P3 — Lê Đức Lượng | Lượng thực hiện nhắn nhóm/mở CVAT; Antigravity hỗ trợ đồng bộ kế hoạch | KE_HOACH_NHOM.md; report/team/2A202603137_LeDucLuong.md | Hoàn thành | 2026-12-14 11:10 GMT+7 | Lượng xác nhận trực tiếp lúc 11:09 GMT+7 đã nhắn chốt giao thức P3 vào nhóm và đã mở CVAT; đã push đồng bộ kế hoạch (e389f94). Chưa tick mốc tổng G-PRE-01/G-T1-02 |
| CALIB-02 | P2 — Nguyễn Đăng Khoa | Codex theo yêu cầu nạp calib của Khoa | local/ (calib và mã tích hợp); vf-cuboid-overlay.js đang phục vụ; KE_HOACH_NHOM.md; biên bản CVAT | Hoàn thành cấu hình và kiểm số liệu | 2026-12-14 10:48:07 GMT+7 | Calib task 66 tự nạp sau Ctrl+F5, gồm 80 frame/3 cam; source và bản sao lưu trong WSL. Khoa nhận job 86; chưa quan sát ảnh để xác nhận cờ |
| P1-02 | P1 — Phạm Văn Hùng | Hùng; Claude Code hỗ trợ viết công cụ | scripts/p1_phan_bo_nguong.py (mới, chỉ đọc CSV); KE_HOACH_NHOM.md; sau đó ket-qua/thresholds.yaml (P1-03) | Chờ bàn giao đầu vào | 2026-12-14 10:47 GMT+7 | Đã có script in phân bố/khoảng trống/đếm vượt ngưỡng thử, chạy thử trên CSV giả ngoài repo. Chờ P2 xuất track_health_01–04.csv (G-T2-01); máy Hùng chưa có data/. Song song: P1-01/T1 trên job 85 (seq01) |
| P1-01; G-T1-02 (phần seq01) | P1 — Phạm Văn Hùng | Hùng quan sát CVAT; Claude Code chỉ chép quan sát dạng chữ vào TEAM.md | TEAM.md mục Ghi nhận T1 | Hoàn thành P1-01 (Hùng xác nhận); G-T1-02 chờ cả nhóm | 2026-12-14 11:02, cập nhật 11:11 GMT+7 | Hùng báo đã xem job 85/frame 0: xe đỗ track 2, xe chạy track 9, cam01/03/05 khớp, LiDAR trong cuboid (track 1, 2, 7, 9). AI không xem ảnh nên chưa tick; Hùng tự tick P1-01 khi xác nhận nội dung TEAM.md, Khoa chạy checkpoint team (G-T1-03) |
| P1-02; P1-03 | P1 — Phạm Văn Hùng | Hùng; Claude Code chạy scripts/p1_phan_bo_nguong.py và soạn nháp | ket-qua/thresholds.yaml | Hoàn thành P1-02/P1-03 (Hùng chốt); chờ flags cho P1-05 | 2026-12-14 11:12, cập nhật 11:16 GMT+7 | Đã nhận track_health_01–04.csv (41 track) từ Khoa. Bản nháp 6 ngưỡng có lý do kèm số; checkpoint thresholds trả 0 (chỉ soát cấu trúc). Hùng rà/chốt rồi bàn giao Khoa chạy flags; xem lại ở P1-05 sau khi có cờ |
| P3-02 | P3 — Lê Đức Lượng | Antigravity theo yêu cầu Lượng | ket-qua/audit_log.csv; ket-qua/check_report.md; scripts/p3_audit_helper.py; KE_HOACH_NHOM.md | Hoàn thành khởi tạo mẫu; đã chuyển sang P3-03/P3-04 | 2026-12-14 11:20 GMT+7 | Đã khởi tạo audit_log.csv (7 cột mẫu), check_report.md và viết p3_audit_helper.py. Đã pull nhận flags_01..04.csv (8 cờ) và p2_seq02_review.md (4 lượt AI seq02) |
| P3-03; P3-04; P3-05; P3-06; phần đầu P3-07 | P3 — Lê Đức Lượng | Lượng tự xem Job 87 và điều phối quỹ; Antigravity ghi CSV/Markdown và kiểm | ket-qua/audit_log.csv; ket-qua/check_report.md; KE_HOACH_NHOM.md | Hoàn thành P3-03..P3-06; P3-07 chờ hold-out seq05 | 2026-12-14 12:00 GMT+7 | Đã ghi đủ 18/30 lượt thật (seq01=8, seq02=4, seq03=4, seq04=2; còn 12 lượt cho seq05) cho đủ 8/8 cờ đúng và hoàn thiện check_report.md. Giữ trung thực seq01/track 9 = 5/3 (flags checkpoint trả 1 đúng 1 lỗi này). Bàn giao P2 cập nhật nốt 3 cờ đợt 2 (seq03/t2, seq04/t5, seq04/t90) trước lock-d27 |
| P4-01; P4-02; P4-03; P4-04 | P4 — Trịnh Xuân Toàn | Toàn trực tiếp xác nhận Job 88 Frame 64; Antigravity hỗ trợ số liệu/DOM | ket-qua/p4_seq04_review.md; report/team/2A202603121_TrinhXuanToan.md; KE_HOACH_NHOM.md | Hoàn thành | 2026-12-14 11:57 GMT+7 | Toàn đã xác nhận trực quan trên CVAT Job 88 Frame 64 (`frame nguồn 4`) cả `track_id=5` (`L=9.50m` vươn khỏi thân xe) và `track_id=90` (box ma trên đường trống), cập nhật mục 5.2 báo cáo cá nhân và bàn giao 2 dòng dữ kiện cho P3 ghi `audit_log.csv` |
| P4-05; P4-06; P4-07 | P4 — Trịnh Xuân Toàn | Toàn cùng Antigravity hỗ trợ số liệu/soạn thảo | ket-qua/qc6.csv; ket-qua/decision.md; KE_HOACH_NHOM.md | Hoàn thành (chờ mở ảnh seq05 nếu nhóm duyệt) | 2026-12-14 12:23 GMT+7 | Đã tiếp nhận `flags_holdout.csv` (`57dc872`, 3 cờ tự động chưa kiểm mắt: `cam01 calib_step f12–19 0.75 deg`, `track 3 implied_speed 95 m/s`, `track 8 implied_speed 91 m/s`), cập nhật 3 dòng `sequence_05` vào `qc6.csv` + `decision.md` giữ `chua_kiem`/`Hold` kèm điều kiện mở ảnh cụ thể; đối chiếu khớp 100% với `flags_01..04.csv` (8/8), `audit_log.csv` (18 lượt) và `check_report.md` rồi bàn giao P5/P2 |
| P4-08 | P4 — Trịnh Xuân Toàn | Toàn cùng Antigravity hỗ trợ rà soát | report/team/2A202603121_TrinhXuanToan.md | Đang làm (chờ nộp LMS cuối buổi) | 2026-12-14 12:23 GMT+7 | Đã hoàn thiện mục 1–7 (kể cả 3 câu Exit ticket tại `f310c69`); chỉ còn tự nộp link fork trên LMS ở T6 và tick ô cuối mục 8 |
| P1-04; P1-05; P1-07 | P1 — Phạm Văn Hùng | Hùng; Claude Code rà flags và soạn tin nhắn | report/team/2A202603161_PhamVanHung.md; KE_HOACH_NHOM.md | P1-04 hoàn thành; P1-05 chờ P3 ghi check_report; P1-07 chờ Khoa xác nhận khóa | 2026-12-14 11:46 GMT+7 | Đã gửi Lượng 8 tổ hợp frame/camera seq01 kèm finding, báo track 9 vượt 3 lượt/track (5 lượt) để P3 quyết định cách ghi. Đã gửi Khoa/Thắng xác nhận giữ nguyên thresholds.yaml (f1457aa) cho lock-d27 và nội dung slide 1 |

Khi kết thúc, cập nhật trạng thái dòng đã nhận và ghi người nhận bàn giao. Nếu hai người đã lỡ sửa cùng tệp, dừng ghi đè, so sánh thay đổi và phối hợp hợp nhất; không tự xóa phần của nhau.

## 10. Nhật ký minh chứng hoàn thành

Mỗi mục tick phải có ít nhất một dòng ở đây. Dùng mã commit nếu đã có; chưa commit có thể dùng đường dẫn + khóa/dòng + số liệu hoặc kết quả kiểm thật. Một dòng có thể dẫn nhiều mã việc cùng được đáp ứng. Không ghi “đã test” nếu không có lệnh/kết quả tương ứng.

| Mã việc | Người/AI thực hiện | Thời điểm GMT+7 | Sản phẩm / vị trí minh chứng | Kiểm tra và kết quả thực tế | Người nhận bàn giao |
| --- | --- | --- | --- | --- | --- |
| Rà soát bàn giao P4-05/P4-06/P4-07 theo yêu cầu Khoa | Codex hỗ trợ P4, giữ vai trò QC của Toàn | 2026-12-14T12:27:52+07:00 | qc6.csv; decision.md; p4_seq04_review.md mục4.2/5/6; local/p2_p4_handoff_review.json | Đã nhận a001364, sửa ghi chú chờ sync yaw_flip đã lỗi thời; giữ3 dòng seq05 Hold/chua_kiem. check_qc6 trả0 lỗi; đủ15 cặp duy nhất,3 cờ holdout vẫn chưa duyệt và hash nguyên vẹn; audit/ngưỡng không đổi;0 lượt ảnh mới. Đồng bộ slide với quỹ18/30 và ngưỡng P1 giữ nguyên, không dùng dự tính cũ | Toàn rà nội dung QC; Thắng nhận nội dung Slide3/5; Lượng tiếp tục ghi xác nhận ảnh nếu có |
| P2-06; G-T4-01; phần chạy/kiểm P2-07 (chưa tick toàn P2-07) | Codex theo chỉ đạo mới Khoa | 2026-12-14T12:20:57+07:00 | Tag lock-d27→f71bfcb99cf80ff516ef2f2d9e83e52b9b993375 đã push; flags_holdout.csv; ket-qua/p2_holdout_handoff.md; local/p2_holdout_execution.json | Tag remote đã đối chiếu trước chạy. Seq05 chạy đúng1 lần 12:19:42–12:19:43 GMT+7, mã0,3 cờ (calib_step cam01 f12–19; implied_speed t3/t8 f14–15), checked/correct trống. YAML hash trước/sau giữ nguyên. Checkpoint holdout mã1 lỗi seq01/t9 dùng5/3, không tick checkpoint đạt | P3/P4 kiểm định bằng quỹ còn lại và chốt QC/decision; P5 nhận dữ kiện slide4; nhóm/coach xử lý vi phạm cũ |
| P2-04; G-T3-03; rà P2-05/P2-06 (chưa xong khóa) | Codex hỗ trợ Khoa từ xác nhận P3 tại9c5129a | 14/12/2026 12:09:45 GMT+7 | flags_03.csv yaw_flip t2 f6–9; audit_log dòng17; check_report; local/p2_final_flags_check.json; p2_status_handoff.md | Đủ8/8 checked/correct yes/yes, số cờ2/0/4/2. Audit18 dòng, seq01–04=8/4/4/2. YAML blob trùngf1457aa. Checkpoint flags mã1 đúng lỗi seq01/t9 dùng5/3; chưa tag local/remote, chưa seq05/flags_holdout. Không tick ngân sách/khóa | P3 đối chiếu CSV; P4/P5 nhận8/8 và trạng thái bị chặn; nhóm/coach xử lý vi phạm |
| Phần xác nhận seq04 của P2-04; bàn giao P2 → P5 (chưa tick toàn P2-04/hold-out) | Codex theo báo cáo mắt của Toàn tại f4916f1 và yêu cầu Khoa | 2026-12-14 11:58:36 GMT+7 | flags_04.csv; báo cáo P4 mục5.2; ket-qua/p2_status_handoff.md; local/p2_status_handoff_check.json | Cập nhật đúng 2 cờ seq04 yes/yes; tổng7/8 cờ đúng đã xác nhận, yaw_flip seq03/t2 duy nhất còn trống. Checkpoint flags mã0 trên audit4 dòng cũ; tag local/remote, dữ liệu seq05 và flags_holdout chưa có. Không chạy seq05 | P3 ghi nhật ký/precision và xác nhận còn lại; P4 cập nhật QC; P5 nhận bảng số liệu và trạng thái chưa khóa/chưa hold-out |
| P2-10 (bổ sung báo cáo, chưa xác nhận toàn bộ hồ sơ cá nhân) | Khoa cung cấp ý; Codex rà soát/diễn đạt theo yêu cầu | 2026-12-14, sau bàn giao P5 | report/team/2A202603168_NguyenDangKhoa.md mục7; phản hồi Khoa trong phiên | Khoa nêu câu1 “lệch calib, lệch frame”, câu3 “lệch frame hoặc lệch ID”; AI giải thích dấu hiệu nghiêng về sync/SNS-PRC, bổ sung phân biệt sai timestamp/ID. Khoa giao AI viết câu2 về giữ độc lập hold-out. Không ghi AI quan sát thành Khoa tự xem hoặc tự gán tỷ lệ đóng góp | Khoa đọc/rà lại báo cáo; P5 nhận bản có nguồn hỗ trợ rõ ràng |
| Phần cập nhật đợt 1 P2-04; rà P2-05/P2-06 (chưa tick toàn bộ) | Codex theo bàn giao P1/P3 do Khoa gửi | 2026-12-14, sau 11:51 GMT+7 | flags_01.csv; flags_03.csv; ket-qua/p2_lock_readiness.md; slide1_thresholds_handoff.md; local/p2_review_batch1_result.json | Đúng 5 cờ thành yes/yes; 3 cờ còn trống, không sửa cột phát hiện hoặc YAML. Git blob ngưỡng khớp f1457aa: afc9b8fa8db214f3163ba7df8626c3510f06b4bc. thresholds/flags đều mã 0 trên snapshot nhật ký 4 dòng; P3 báo 15 dòng và track9 vượt5/3 chưa được phản ánh nên chưa xác nhận sẵn sàng khóa | P3 đồng bộ nhật ký/bảng đúng-sai; P5 nhận nội dung slide1; Khoa xử lý mốc khóa theo hồ sơ thật |
| G-T2-03; P2-03; G-T3-01 (P2-04 mới xong phần xuất) | Codex hỗ trợ Khoa theo bàn giao P1 | 2026-12-14 11:14:55 GMT+7 | ket-qua/thresholds.yaml; flags_01–04.csv; ket-qua/p2_flags_handoff.md; local/p2_thresholds_flags_run.json | checkpoint thresholds mã 0; cả 4 lệnh fusion_checks_l2.py mã 0. CSV có 2/0/4/2 cờ, đúng 10 cột/sequence, checked/correct để trống. Hash YAML 3d033cc90b6add9cdf44c65fa0905a2a9472d53585fc351f919a1d7972237f41 giữ nguyên toàn phiên. Không chạm seq05 | P3 nhận cờ để ghi nhật ký/xác nhận; P1 rà ngưỡng; P4 nhận bằng chứng sau xác nhận |
| G-T2-01; phần xuất bảng của P2-03 | Codex hỗ trợ Khoa | 2026-12-14 11:08 GMT+7 | ket-qua/track_health_01.csv; track_health_02.csv; track_health_03.csv; track_health_04.csv | Chạy labkit --health cho seq01–04 thành công; kiểm schema 9 cột, sequence đúng, số dòng 10/10/10/11. Bảng phản ánh dữ liệu nguồn; không thay ngưỡng P1 | P1 — Hùng, đầu vào sẵn trong workspace, chưa có xác nhận tiếp nhận |
| P2-CVAT-02 | Codex theo ngoại lệ Khoa cho phép xem ảnh job 86 | 2026-12-14 11:08 GMT+7 | ket-qua/p2_seq02_review.md; local/seq02_review/numeric_verification.json; read_only_verification.json | API job86 có 10 track/200 cuboid; xem 4 tổ hợp ảnh, đối chiếu phép chiếu và LiDAR. Mẫu chưa xác nhận lỗi rõ, có 5 hộp khác nguồn ở frame21. Hash annotation trước/sau phiên giống nhau; chưa ghi audit_log hoặc đổi trạng thái job. Phân tích default chưa có cờ nhưng không phải kết quả ngưỡng nhóm | P3 nhận 4 reason/finding để ghi nhật ký; P1 nhận bảng sức khỏe; Khoa rà soát 5 hộp đã khác nguồn |
| DOC-01 | Codex hỗ trợ Khoa | 2026-12-14; lượt kiểm lúc 10:10 GMT+7 | AGENTS.md; mục 3–8, 9–14 của KE_HOACH_NHOM.md; liên kết tại TEAM.md và report/team/README.md | Đã kiểm mã việc duy nhất, tham chiếu mã việc, 42 liên kết nội bộ, cấu trúc bảng, UTF-8; git diff --check không báo lỗi | Khoa (chưa có xác nhận đã đọc) |
| P2-02 (kiểm tra chưa đạt, không tick) | Codex hỗ trợ Khoa | 2026-12-14 10:21:13 GMT+7 | Lệnh python -X utf8 check_setup.py --data data --cvat-url http://localhost:8080; TEAM.md mục thông tin nhóm | Mã thoát 1: data không có sequence_0N; CVAT không kết nối được, WinError 10061. Không có lỗi phụ thuộc được liệt kê trong lần kiểm này; chưa dựng task 3D/chạy checkpoint team | Khoa |
| CVAT-01 | Codex theo yêu cầu Khoa | 2026-12-14 10:31:57 GMT+7 | ket-qua/cvat_setup.md; task http://localhost:8080/tasks/66; local/cvat_168_verification.json | API tạo trả 201, tải trả 202, xử lý finished; size 80/dimension 3d, 80 frame có 3 context ảnh; 4 job đúng sequence với 10/10/10/11 track và 200/200/200/208 cuboid; đã gán nguyenkhoa. Đã kiểm dữ liệu/zip bị Git bỏ qua, chưa xem ảnh | Khoa nhận job 86 và biên bản nhập |
| P2-02; G-T1-01 (chưa tick) | Codex hỗ trợ Khoa | 2026-12-14 10:31:57 GMT+7 | check_setup.py, checkpoint team; ket-qua/cvat_setup.md | Kiểm script/dữ liệu báo sẵn sàng; kiểm CVAT còn lỗi phiên bản 2.74.1; checkpoint team báo placeholder. Chưa quan sát T1 hay xác nhận chiếu cuboid | Khoa xử lý giới hạn phiên bản và thông tin/quan sát còn thiếu |
| CALIB-01 | Codex hỗ trợ Khoa | 2026-12-14, sau lượt kiểm 10:40 GMT+7 | ket-qua/cvat_setup.md mục 5; local/vf-cuboid-overlay.running.js; local/cvat_calib_custom_check.json | HTTP script khớp container theo SHA-256, index đang nạp overlay. Parser thực tế từ chối calib_log.json, nhận mẫu camera một frame chuyển trong bộ nhớ đủ 3 cam; đã ghi rõ lưu localStorage và chưa có chọn calib Day 27 theo frame. Sửa nhận định chỉ dựa version trong hồ sơ, không sửa checker | Khoa nhận kết quả xác minh, chưa có xác nhận kiểm phép chiếu bằng mắt |
| CALIB-02; G-T1-01 | Codex hỗ trợ Khoa | 2026-12-14 10:48:07 GMT+7 | ket-qua/cvat_setup.md mục 6; local/day27_calibration_manifest.json; local/day27_calibration_test_result.json; source overlay WSL và bản sao lưu | 80 frame/240 calibration, đối chiếu 19.392 điểm chiếu và 808 bộ góc; sai số lớn nhất 1.8189894035458565e-12 px. Kiểm syntax, scope, nạp lại và giữ calib task khác đạt. HTTP 200 phục vụ đúng SHA-256 bản đã kiểm; kiểm bản phục vụ tự cài từ storage trống. Kết hợp minh chứng CVAT-01 để hoàn thành chuẩn bị kỹ thuật, không tick quan sát/cờ | Khoa và các thành viên tải lại trang job để dùng calib mới |
| P1-01 | Hùng (quan sát CVAT); Claude Code chép văn bản | 2026-12-14 11:11 GMT+7 | TEAM.md mục Ghi nhận T1, commit ecd61aa; TEAM.md bảng thành viên dòng P1 | Hùng tự xem job 85/frame 0 (xe đỗ track 2, xe chạy track 9, cam01/03/05 khớp, LiDAR trong cuboid track 1/2/7/9) và xác nhận nội dung TEAM.md; AI không xem ảnh. Vai trò P1 và job 85/seq01 theo phân công Khoa | Khoa (G-T1-02, G-T1-03) |
| P1-02; P1-03 | Hùng chốt; Claude Code chạy script và soạn nháp | 2026-12-14 11:16 GMT+7 | ket-qua/track_health_01–04.csv (41 track); scripts/p1_phan_bo_nguong.py; ket-qua/thresholds.yaml commit f1457aa | Script đọc đủ 4 bảng: speed 25 track ≤ 0.75 / 16 track ≥ 6.77 m/s; size_cv 38/41 = 0, max 0.111 (seq01/t3); yaw 40/41 = 0°, seq03/t2 = 180°; residual trung vị 2.55 px. 6 ngưỡng có lý do kèm số, calib_deg 0.5 giữ nguyên; python -m labkit --checkpoint thresholds trả 0 (chỉ soát cấu trúc). Hùng rà và xác nhận chốt | Khoa (G-T2-03, chạy flags) |
| P3-01 | Lượng (P3); Antigravity hỗ trợ cập nhật hồ sơ | 2026-12-14 11:10 GMT+7 | Commit e389f94 (KE_HOACH_NHOM.md; report/team/2A202603137_LeDucLuong.md); xác nhận trực tiếp của Lượng lúc 11:09 GMT+7 | Lượng xác nhận đã nhắn chốt giao thức gửi dữ kiện/quy đổi frame nguồn vào nhóm và đã mở CVAT kiểm tra; AI không trực tiếp xem ảnh/chat nên ghi rõ nguồn xác nhận từ P3 | Cả nhóm nhận giao thức gửi dữ kiện cho P3 |
| P3-02 | Antigravity theo yêu cầu Lượng | 2026-12-14 11:10 GMT+7 | ket-qua/audit_log.csv; ket-qua/check_report.md; scripts/p3_audit_helper.py | labkit.__main__.check_audit(ket-qua) trả [] (0 lỗi cột); p3_audit_helper.py --check trên ket-qua trả mã thoát 0 (0/30 lượt); kiểm thử --plan --check trên CSV giả ngoài repo trả mã thoát 0 (bắt đúng frame task >= 20, trùng ảnh, precision phân số). Mới là khởi tạo mẫu, chưa ghi lượt thực hành | Lượng (P3) kiểm tra và sử dụng khi P2 bàn giao flags_01..04.csv |
| P3-03 (và bước đầu P3-04/05: 4 lượt seq02) | Lượng (P3) phối hợp Hùng (P1); Antigravity ghi nhật ký và kiểm | 2026-12-14 11:27 GMT+7 | ket-qua/flags_01..04.csv; ket-qua/p2_flags_handoff.md; ket-qua/p2_seq02_review.md; ket-qua/audit_log.csv (dòng 2–5) | p3_audit_helper.py --plan --check và labkit.check_audit trả 0 lỗi: 4/30 lượt (seq02=4/10, track 7=2/3, track 8=1/3, track 10=1/3, 0 trùng ảnh). Kế hoạch duyệt đủ 8/8 cờ (seq01=4, seq03=5, seq04=2 lượt; tổng dự kiến ~15/30, chừa ~15 lượt cho seq05) | P1 nhận seq01 (2 cờ), P3 xem seq03 (4 cờ), P4 xem seq04 (2 cờ); P2 chờ kết quả checked/correct |
| P4-01 | Toàn cùng Antigravity hỗ trợ | 2026-12-14 11:16 GMT+7 | templates/qc6.csv; templates/decision.md; RUBRIC.md; Task 66 / Job 88 (seq04, frame task 60–79) | `python check_setup.py --data data` trả 0 ("Sẵn sàng."); hard-reload Job 88 qua DOM nhận gói `Day27 task:66 sequence_04 frame:4 (CVAT:64)` với 11 cuboid và 3 canvas overlay hoạt động, không sửa nhãn | Toàn (P4), Khoa (P2) |
| P4-03 | Toàn cùng Antigravity hỗ trợ | 2026-12-14 11:16 GMT+7 | ket-qua/p4_seq04_review.md mục 3; ket-qua/decision.md | Tính residual trung vị xe đỗ/xe chạy (moving_speed_ms=1.0) toàn bộ seq01–04 × cam01/03/05: tách rõ seq01/cam03 frame 8–19 là calib_step (đỗ 18.71 px, chạy 20.53 px, 1.10° > 0.5°) và seq03/cam05 frame 0–9 là đồng bộ thời gian (đỗ 1.93 px, chạy 12.48 px, chênh 10.55 px; cờ 0–11 báo 8.0 px) | P3 — Lượng (đưa vào check_report.md), P1 — Hùng |
| P4-04 | Toàn cùng Antigravity hỗ trợ | 2026-12-14 11:28 GMT+7 | ket-qua/p4_seq04_review.md mục 4.1 & 5; ket-qua/flags_01..04.csv; ket-qua/p2_flags_handoff.md | Đối chiếu đủ 41 track/808 cuboid và 8 cờ chính thức từ flags_01..04.csv: gán đúng mã gốc RUBRIC (`SNS` cho seq01/cam03 f8–19, `SNS/PRC` cho seq03/cam05 f0–11, `LBL` cho seq01/t3, seq03/t2/4/6, seq04/t5, `MDL/LBL` cho box ma seq04/t90) kèm camera thấy rõ trong FOV 1920×1020 và điểm LiDAR | P3 — Lượng, P2 — Khoa, P5 — Thắng |
| P4-02 | Toàn trực tiếp xác nhận trên CVAT Job 88 | 2026-12-14 11:57 GMT+7 | report/team/2A202603121_TrinhXuanToan.md mục 5.2; ket-qua/p4_seq04_review.md mục 2 | Toàn xác nhận mắt trên Chrome Job 88 Frame 64 (`frame nguồn 4`, `cam01`/`cam05`): `track_id=5` (`L=9.50 m`) vươn khỏi thân xe đỗ thật (`LBL`) và `track_id=90` nằm trên mặt đường trống (`0` điểm LiDAR, `MDL/LBL`); bàn giao 2 dòng cho P3 ghi `audit_log.csv` | P3 — Lượng, P2 — Khoa, P5 — Thắng |
| P4-05; P4-06; P4-07 | Toàn cùng Antigravity hỗ trợ | 2026-12-14 12:23 GMT+7 | ket-qua/qc6.csv (15 dòng); ket-qua/decision.md; ket-qua/flags_holdout.csv (`57dc872`) | `labkit.check_qc6` trả `[]` (`0` lỗi cấu trúc); `seq01–04` khớp `8/8` cờ trong `flags_01..04.csv` & `check_report.md`; `seq05` giữ `chua_kiem`/`Hold` đúng quy định cho `3` cờ tự động chưa xác nhận mắt (`0.75 deg`, `95 m/s`, `91 m/s`) kèm điều kiện mở lại rõ ràng | P5 — Thắng (Slide 5 & `group_report.md`), P2 — Khoa |
| P1-04 | Hùng (xem CVAT job 85, đo point cloud); Claude Code soạn tin | 2026-12-14 11:46 GMT+7 | Tin nhắn gửi Lượng (ngoài repo); nội dung tại báo cáo P1 mục 4, 5.2 (commit 8e0d0c8) | Duyệt calib_step seq01 cam03 f8–19: ĐÚNG (xe đỗ t5 ~29 px, xe chạy t9 19–28 px lệch trái từ frame 8, cam01 khớp ≤ 6 px). size_drift seq01 t3 f10–19: ĐÚNG (l 4.35 → 5.44 m, LiDAR 4.35 m), không mở ảnh. seq01 dùng 8 lượt; track 9 dùng 5 lượt, vượt mức 3, đã báo P3 | Lượng (P3) ghi audit_log; Khoa cập nhật flags_01 |
| P1-06 | Hùng (đo trên CVAT job 85); Claude Code soạn tin | 2026-12-14 11:53 GMT+7 | ket-qua/qc6.csv dòng sequence_01,cam03; ket-qua/decision.md các dòng sequence_01 (commit be935df của Toàn) | Hùng gửi Toàn số đo xe đỗ/xe chạy seq01 cam03 (đỗ t5 ~29 px, chạy t9 19–28 px, từ frame 8; cam01 f10 ≤ 6 px) và kích thước track 3 (4.35 → 5.44 m tại f10); Toàn đã đưa vào qc6/decision, sửa flags_confirmed = 0 và thống nhất verdict theo camera | Toàn (P4) |
| P1-08 | Hùng; Claude Code soạn nháp mục 1–6 từ việc thực tế | 2026-12-14 11:57 GMT+7 | report/team/2A202603161_PhamVanHung.md (commit d14bc4f, e0ed65a) | Đủ mục 1–7, không còn ô `...`; 3 câu Exit ticket do Hùng tự viết, AI chỉ chép vào; ghi dùng Claude Code và cách tự kiểm ở mục 6. Đã gửi Thắng (P5) | Thắng (P5) |
| P3-04; P3-05; P3-06 (và bàn giao trước khóa P3-07) | Lượng (P3 tự quan sát Job 87); Antigravity ghi CSV/check_report và kiểm quỹ | 2026-12-14 12:00 GMT+7 | ket-qua/audit_log.csv (18 dòng, đủ 8/8 cờ seq01–04 + 4 lượt seq02); ket-qua/check_report.md | p3_audit_helper.py --check: 18/30 lượt (seq01=8/10, seq02=4/10, seq03=4/10, seq04=2/10, dư 12 lượt cho seq05); python -m labkit --checkpoint flags mã thoát 1 do duy nhất 1 lỗi trung thực `sequence_01 track 9 dùng 5 lượt (tối đa 3)`; check_report.md đủ precision phân số 8/8, nhắc seq02 0 cờ + thảo luận ngưỡng, bảng px xe đỗ/chạy từ P1/P4 và giải trình vượt lượt. Bàn giao nốt 3 cờ đợt 2 cho P2 | Khoa (P2 cập nhật flags_03/04 và khóa lock-d27), Toàn (P4), Thắng (P5) |

Nếu nhiệm vụ phải mở lại, giữ dòng cũ, thêm dòng nêu lý do và kết quả kiểm lại. Tạo bộ mẫu kế hoạch không phải minh chứng rằng nhiệm vụ lab đã xong; chỉ các việc có kết quả thực tế và minh chứng tương ứng mới được tick.

## 11. Nhật ký sử dụng AI

AI chỉ hỗ trợ mã/số liệu/soạn thảo theo RULES.md và phạm vi coach cho phép. Thành viên tự kiểm nhận định, chịu trách nhiệm báo cáo. Không đưa ảnh vào AI, không ghi API key hoặc hội thoại chứa dữ liệu nhạy cảm.

| Thành viên | Công cụ AI / mã việc | Phạm vi đầu vào và hỗ trợ | Căn cứ phạm vi coach cho phép | Con người đã kiểm lại bằng cách nào | Tệp báo cáo liên quan |
| --- | --- | --- | --- | --- | --- |
| P2/Khoa giao hỗ trợ P4/Toàn | Codex / rà soát bàn giao QC | Chỉ CSV/Markdown, mã checker và nhật ký chạy; không xem ảnh, không chạy lại seq05 | Yêu cầu trực tiếp Khoa “sửa hộ bạn ấy” sau bàn giao hold-out | Đối chiếu bản P4 a001364, check_qc6 không lỗi, kiểm15 dòng/3 Hold và hash output không đổi; giữ lỗi checkpoint5/3 | 2026-12-14T12:27:52+07:00; qc6.csv; decision.md; p4_seq04_review.md; kế hoạch |
| P2 — Nguyễn Đăng Khoa | Codex / P2-06; phần chạy P2-07 | CSV/JSON số liệu và mã nguồn; giải nén gói hold-out nhưng không xem ảnh; không chỉnh nhật ký P3 | Khoa giao tiếp tục tag và chạy đúng1 lần sau thông báo checkpoint lỗi | Đối chiếu tag remote, ghi ledger trước gọi lệnh, kiểm hash YAML và CSV, chạy checkpoint holdout thực tế mã1 | 2026-12-14T12:20:57+07:00; flags_holdout.csv; p2_holdout_handoff.md; báo cáo P2 |
| P2 — Nguyễn Đăng Khoa | Codex / P2-04; rà P2-05/P2-06 | Commit9c5129a, CSV và Markdown; không xem ảnh mới, không ghi nhật ký P3 | Theo phạm vi hỗ trợ số liệu/mã và yêu cầu Khoa cập nhật cờ/khóa | Đối chiếu audit dòng17, đếm8/8 và18 dòng; chạy labkit flags mã1, so Git blob ngưỡngf1457aa; giữ lỗi thật | 14/12/2026 12:09:45 GMT+7; flags_03.csv; các bàn giao P2; báo cáo P2 |
| P2 — Nguyễn Đăng Khoa | Codex / P2-04, đầu vào P5 và báo cáo cá nhân | Đọc báo cáo mắt P4 và CSV, cập nhật 2 trạng thái; soạn bàn giao P5. Rà soát ý Exit ticket câu1/3 Khoa cung cấp, viết câu2 theo yêu cầu trực tiếp, không xem thêm ảnh | Yêu cầu cập nhật đầu vào nhóm và phản hồi Exit ticket của Khoa; không tự nói coach đã duyệt thay đổi cách trả lời | Đối chiếu nguồn f4916f1, cấu trúc CSV và trạng thái tag/dữ liệu; Khoa đã cung cấp ý, phần diễn đạt có ghi nguồn AI để Khoa rà lại | ket-qua/p2_status_handoff.md; báo cáo cá nhân P2 |
| P2 — Nguyễn Đăng Khoa | Codex / P2-CVAT-02, G-T2-01 | Xuất bảng sức khỏe, đọc annotation qua API; xem 4 ảnh job86 và biểu đồ dùng lại đúng 4 ảnh; không mở ảnh sequence khác | Khoa trực tiếp chọn “Cho phép AI xem ảnh job 86 để hỗ trợ kiểm định”, ngoại lệ cho phiên và job này; không tự ghi là coach đã xác nhận ngoại lệ ảnh | AI đối chiếu số liệu nguồn/API, phát hiện 5 hộp khác nguồn; Khoa chưa ghi xác nhận quan sát/kiểm lại, P3 cần nhận dữ kiện và rà quỹ | ket-qua/p2_seq02_review.md; báo cáo cá nhân P2 |
| Cả nhóm, Khoa điều phối | Codex / chuẩn bị mẫu hồ sơ và kế hoạch | Tài liệu đề, mã nguồn bộ kiểm, họ tên/MSSV; tạo mẫu, chưa chạy lab | Chưa ghi nhận trong hồ sơ, nhóm bổ sung thực tế | Chưa có xác nhận rà soát của thành viên; AI đã kiểm tên/MSSV bộ mẫu, mã việc, liên kết và định dạng tài liệu | TEAM.md; report/team/; AGENTS.md; KE_HOACH_NHOM.md |
| P2 — Nguyễn Đăng Khoa | Codex / CVAT-01, phần kỹ thuật P2-02 | Mã đóng gói, metadata/frame map, labels.json qua script và API; tải gói dữ liệu vào CVAT do Khoa chỉ định, không đưa ảnh vào mô hình AI | Khoa trực tiếp giao tạo task/job dùng chung; phạm vi coach cho phép nhóm bổ sung thực tế | AI đối chiếu API với nguồn: số frame, số camera, track và cuboid; Khoa chưa ghi xác nhận kiểm bằng mắt | ket-qua/cvat_setup.md; báo cáo cá nhân P2 |
| P3 — Lê Đức Lượng | Antigravity / P3-01 (đọc đề, đối chiếu commit và đồng bộ kế hoạch) | Tài liệu đề lab, AGENTS.md, TEAM.md, KE_HOACH_NHOM.md, ket-qua/cvat_setup.md, labkit/__main__.py, lịch sử commit f1bd198/9b5d44f/37cfc3e/5f556a2; không đưa ảnh hay dữ liệu cảm biến | Chưa ghi nhận trong hồ sơ, P3/nhóm bổ sung xác nhận thực tế của coach | P3 rà soát trực tiếp nội dung kế hoạch, thông tin cá nhân và git diff trước khi commit | KE_HOACH_NHOM.md; report/team/2A202603137_LeDucLuong.md |
| P1 — Phạm Văn Hùng | Claude Code / P1-01, P1-02 | Tài liệu đề, kế hoạch, mã fusion_checks_l2.py; AI viết scripts/p1_phan_bo_nguong.py và hướng dẫn quy trình. Một lần lỡ gửi ảnh chụp trang danh sách job CVAT (không có ảnh camera); AI chỉ dùng thông tin dạng chữ và nhắc quy định | Theo Hùng truyền đạt: thầy cho phép dùng AI viết báo cáo và hỗ trợ mọi việc do deadline rút ngắn (xem mục 12) | Script chạy thử trên CSV giả; Hùng sẽ đối chiếu số in ra với CSV thật. Nhật ký chi tiết Hùng giữ ngoài repo để gửi thầy | Báo cáo cá nhân P1 |
| P3 — Lê Đức Lượng | Antigravity / P3-02 và công cụ hỗ trợ P3-03/05/06 | Mẫu templates/audit_log.csv, templates/check_report.md, labkit/__main__.py, ket-qua/cvat_setup.md; khởi tạo tệp mẫu trong ket-qua/ và viết scripts/p3_audit_helper.py (chỉ đọc CSV), không đưa ảnh camera hay ảnh CVAT vào AI | Theo quy định thầy truyền đạt qua Hùng (mục 12): cho phép dùng AI hỗ trợ, không đưa ảnh vào AI | Kiểm thực tế bằng labkit.__main__.check_audit, p3_audit_helper.py trên ket-qua và CSV giả ngoài repo; Lượng rà git diff trước khi commit/push | KE_HOACH_NHOM.md; report/team/2A202603137_LeDucLuong.md |
| P4 — Trịnh Xuân Toàn | Antigravity / P4-01..P4-06, phần số liệu P4-08 | Đọc tài liệu đề, ket-qua/thresholds.yaml, track_health_01..04.csv, JSON/PCD trong data/sequence_01..04; điều hướng DOM/JS trên CVAT Job 88 để tải CALIB-02 và nhảy tới Frame 64 (không chụp/đưa ảnh camera hay ảnh CVAT vào AI); soạn ket-qua/p4_seq04_review.md, bản 1 ket-qua/qc6.csv, ket-qua/decision.md và khung số liệu báo cáo cá nhân (để trống 5.2 quan sát mắt và 3 câu Exit ticket cho Toàn tự ghi) | Theo thông báo thầy cho phép dùng AI hỗ trợ số liệu và viết báo cáo, giữ nguyên quy định không đưa ảnh camera/CVAT vào AI (mục 12) | Toàn trực tiếp quan sát tab Chrome đang mở tại CVAT Job 88 Frame 64 để xác nhận track 5 & track 90 trước khi gửi P3 ghi audit_log.csv; tự đối chiếu số liệu CSV/YAML, chạy labkit kiểm cấu trúc và tự trả lời Exit ticket | ket-qua/p4_seq04_review.md; ket-qua/qc6.csv; ket-qua/decision.md; report/team/2A202603121_TrinhXuanToan.md |
| P3 — Lê Đức Lượng | Antigravity / P3-04, P3-05, P3-06 | Nhận quan sát dạng chữ từ P1/P2/P3/P4 để ghi ket-qua/audit_log.csv, soạn ket-qua/check_report.md và kiểm quỹ bằng p3_audit_helper.py/labkit. Một lần Lượng lỡ gửi ảnh chụp giao diện CVAT Job 87 để hỏi cách thao tác UI; AI nhắc quy định, không dùng ảnh để đọc hay xác nhận cờ | Theo quy định thầy truyền đạt qua Hùng (mục 12): cho phép dùng AI hỗ trợ, không đưa ảnh camera/CVAT vào AI | Lượng tự quan sát trực tiếp Job 87 (frame 45, 47, 51, 52) báo kết quả bằng chữ; kiểm quỹ thực tế bằng p3_audit_helper.py và labkit --checkpoint flags | ket-qua/audit_log.csv; ket-qua/check_report.md; report/team/2A202603137_LeDucLuong.md |

Khi dùng AI cho nhiệm vụ thực hành, thêm dòng riêng và cập nhật báo cáo cá nhân/nhóm. Không coi bước soạn mẫu là bằng chứng đã dùng AI để kiểm định dữ liệu cảm biến.

## 12. Thay đổi kế hoạch và việc bị chặn

Ghi thay đổi phân công/nhánh/tiêu chí do người dùng hoặc coach cung cấp; nêu nhiệm vụ bị ảnh hưởng. Phần “Bị chặn” không được tick cho đến khi có kết quả thực tế đáp ứng điều kiện.

| Thời điểm GMT+7 | Mã việc / phạm vi | Thay đổi hoặc lý do bị chặn | Nguồn chỉ đạo / người phụ trách | Bước tiếp theo |
| --- | --- | --- | --- | --- |
| 2026-12-14T12:20:57+07:00 | P2-06/G-T4-01 hoàn thành; P2-05/G-T3-07 còn chưa đạt | Đã push lock-d27→f71bfcb, chạy seq05 đúng1 lần ra3 cờ tự động chưa duyệt; không sửa ngưỡng hoặc tag sau kết quả. Holdout checkpoint vẫn mã1 do seq01/t9=5/3 | Tag remote và nhật ký thực thi; chỉ đạo tiếp tục của Khoa | Không chạy lại; P3/P4 duyệt cờ và chốt3 dòng QC/decision seq05; giữ ngân sách18/30, seq05≤10 và≤3/track; không xem là coach miễn vi phạm |
| 2026-12-14T12:19:01+07:00 | P2-06/P2-07; điều kiện chuyển T3→T4 | Sau khi đã nhận thông báo checkpoint flags mã1, Khoa tiếp tục yêu cầu gắn lock-d27 và chạy seq05. Thực hiện chỉ đạo mới: khóa phiên bản ngưỡng và chạy một lần sau tag đã push, đồng thời giữ nguyên lỗi ngân sách. Đây là chỉ đạo thực hiện của Khoa, không phải xác nhận coach miễn vi phạm hay checkpoint đạt | Tin nhắn mới của Khoa trong phiên; AGENTS.md ưu tiên chỉ đạo mới của nhóm trưởng | Ghi commit/tag thật và nhật ký trước/sau lần chạy; không tick G-T3-06/G-T3-07 hoặc P2-05 như đã đạt. Không thay ngưỡng, audit hoặc checker |
| 14/12/2026 12:09:45 GMT+7 | P2-04/G-T3-03 xong; P2-05/P2-06 và G-T3-06/07 còn chặn | Nhận8/8 cờ đúng và audit18 dòng từ9c5129a; checkpoint flags mã1 do seq01/t9=5/3. Điều kiện checkpoint đạt trước tag chưa đáp ứng | P3 qua Khoa; labkit thực chạy; CHECKPOINTS.md/G-T3-07 | Nhóm/coach chốt xử lý vi phạm đã xảy ra; giữ nguyên nhật ký/checker. Chưa tạo lock-d27 hoặc chạy seq05. P5 dùng8/8 và18/30, ghi rõ bị chặn; seq05 vẫn tối đa10 lượt dù tổng còn12 |
| 2026-12-14 11:58 GMT+7, bổ sung sau phản hồi Exit ticket | P2-04; đầu vào P5; P2-10 | Nhận Toàn xác nhận seq04 ở f4916f1, cập nhật 2 cờ đúng, tổng7/8. Đã ghi đầu vào P5 và 3 Exit ticket theo ý/yêu cầu Khoa, có phân biệt phần AI hỗ trợ. Chưa có tag, seq05 hoặc kết quả hold-out; ngân sách mới vẫn chờ P3 đồng bộ | Báo cáo P4 mục5.2, kiểm CSV/Git/dữ liệu và phản hồi trực tiếp Khoa | P3 chốt yaw_flip/nhật ký thật; P5 dùng bảng7/8 và ghi “chưa chạy” ở slide hold-out; Khoa rà báo cáo cá nhân, tiếp tục mốc khóa khi điều kiện được xử lý |
| 2026-12-14, sau 11:51 GMT+7 | P2-04; P2-05; P2-06; G-T3-06/07 | P1 giữ ngưỡng f1457aa, P3 bàn giao 5 cờ đúng/3 chờ và báo seq01/t9 vượt 2 lượt. Sau fetch/fast-forward be935df, nhật ký repo vẫn chỉ có 4 lượt seq02, check_report còn khung. Không lấy checkpoint 0 trên dữ liệu cũ làm căn cứ khóa | Thông báo P1/P3 Khoa chuyển tiếp; Git/API tệp; code labkit.check_audit | P3 đồng bộ đủ 15 lượt, giữ vi phạm thật và cập nhật check_report. Làm rõ xử lý vượt lượt với coach, chạy lại flags checkpoint theo hồ sơ mới; chưa tạo/push lock-d27, chưa chạy hold-out |
| 2026-12-14 11:14:55 GMT+7 | G-T2-03; P2-03; G-T3-01; P2-04 | Khoa gửi bàn giao từ P1 yêu cầu kiểm thresholds và chạy flags. Đã hoàn thành 2 bước, chưa có xác nhận cờ để hoàn thành P2-04 | Ảnh bàn giao Khoa gửi, YAML nhóm và kết quả lệnh thực tế | P3 lập nhật ký/ưu tiên xem; nhóm xác nhận cờ rồi P2 cập nhật checked/correct. Chưa tạo lock-d27 hoặc chạy seq05 |
| 2026-12-14, sau 11:00 GMT+7 | P2-CVAT-02; phạm vi AI | Khoa trả lời rõ “Cho phép AI xem ảnh job 86 để hỗ trợ kiểm định”, là ngoại lệ cho giới hạn không đưa ảnh CVAT vào AI trong phiên và đúng job này; không áp dụng seq khác/hold-out | Chỉ đạo trực tiếp của Khoa qua câu hỏi phạm vi | Quan sát có lý do, ghi lượt và nguồn AI, bàn giao P3; không nhận phần quan sát thành thao tác cá nhân của Khoa |
| 2026-12-14 11:08 GMT+7 | P2-CVAT-02; P2-03 | Đã xuất bảng sức khỏe và kiểm mẫu qua API do công cụ chưa khôi phục được cửa sổ Chrome thu nhỏ. Đã dùng 4 tổ hợp ảnh, chưa có audit_log chung lúc ghi; 5 cuboid frame21 khác dữ liệu nguồn. Chưa có thresholds.yaml nhóm để chạy flags chính thức | API CVAT và local/seq02_review; Codex hỗ trợ Khoa | P3 gộp 4 lượt và kiểm trùng; P1 chọn ngưỡng từ 4 bảng; Khoa xác nhận lý do 5 hộp khác nguồn. Không tự sửa annotation, chưa Release hoặc đánh dấu hoàn tất job |
| 2026-12-14 10:21:13 GMT+7 | P2-01; G-PRE-01; EXT-B-01; EXT-C-01 | Khoa đã điền nhóm 168, L2, nhánh A, ngày 14/12/2026 tại TEAM.md. EXT-B-01 và EXT-C-01 không áp dụng theo nhánh A; phần cộng điểm chưa được chọn. Không tick P2-01/G-PRE-01 vì chưa đủ xác nhận và thông tin | TEAM.md do Khoa cập nhật; P2 phụ trách | Bổ sung email P5, xác nhận phân công/quyền cộng tác; giữ các nhiệm vụ không áp dụng ở trạng thái chưa tick |
| 2026-12-14 10:21:13 GMT+7 | P2-02; G-PRE-03 | Kiểm môi trường chưa đạt vì thiếu dữ liệu và CVAT chưa kết nối được | check_setup.py trả mã thoát 1; P2 phụ trách | Nhận gói thực hành từ coach, giải nén seq01–04 vào data/, khởi động CVAT rồi chạy lại kiểm tra; chưa xử lý seq05 |
| 2026-12-14 10:27:50 GMT+7 | G-T1-01; P2-02; bố trí CVAT | Khoa yêu cầu tạo task/job mới và dùng chung tài khoản qua port public, xác nhận server localhost:8080; thay bố trí nhiều máy. API server báo 2.74.1, đăng nhập thành công, tài khoản chưa có task | Chỉ đạo trực tiếp của Khoa trong phiên; API /api/server/about và /api/tasks | Giải nén seq01–04, đóng gói một task và chia 4 job; ghi rõ giới hạn chiếu cuboid của phiên bản hiện tại, chưa tự nâng cấp server |
| 2026-12-14 10:31:57 GMT+7 | CVAT-01; G-T1-01; P2-02 | Đã tạo task 66/job 85–88, nạp đủ dữ liệu và cuboid; thêm CVAT-01 để ghi riêng phần đã hoàn thành. CVAT 2.74.1 chưa đạt yêu cầu phép chiếu; TEAM.md còn email P5 và quan sát T1. Không có seq05 trong gói và chưa chạy hold-out | API CVAT, check_setup.py, checkpoint team; P2 phụ trách | Khoa mở job 86; xử lý phiên bản CVAT, hoàn thiện T1 rồi kiểm lại trước khi tick nhiệm vụ tổng |
| 2026-12-14, sau lượt kiểm 10:40 GMT+7 | CALIB-01; G-T1-01; P2-02 | Đính chính nhận định trước: có calib/chiếu cuboid tùy chỉnh đang nạp trên UI 2.74.1; không thể kết luận bắt buộc nâng cấp chỉ theo phiên bản. Cần tương thích định dạng calib Day 27 theo sequence/frame và xác nhận thực tế | Khoa nhắc chức năng calib tùy chỉnh; mã overlay/Nginx/index và kiểm parser thực tế | Giữ checker gốc, ghi giới hạn của kiểm version; chưa tick nhiệm vụ tích hợp/quan sát và chưa thay đổi server |
| 2026-12-14 10:44 GMT+7 | P3-01..P3-07 | Đồng bộ kế hoạch P3 theo nhánh A, bố trí CVAT dùng chung (37cfc3e: task 66/job 85–88, P3 phối hợp job 87 cho seq03 thay vì dựng máy riêng) và kết quả CALIB-01 (5f556a2: overlay calib tùy chỉnh lưu localStorage theo origin, chưa đọc trực tiếp calib_log.json theo frame). Bắt buộc quy đổi frame nguồn = frame task − 20 × (số sequence − 1) khi ghi audit_log.csv và giữ reviewer theo P1–P5; nhánh A không yêu cầu bảng phụ B/C trong check_report.md. Máy cục bộ P3 chưa có data/ và các bước T3 đang chờ kiểm/nạp calib theo frame, hoàn tất T1 và flags_01..04.csv từ P2 | Commit f1bd198, 9b5d44f, 37cfc3e, 5f556a2; P3 phụ trách | Thống nhất mẫu gửi dữ kiện mở ảnh + quy đổi frame nguồn với cả nhóm; khi vào T3 khởi tạo audit_log.csv và check_report.md rồi lập danh sách ưu tiên duyệt từ flags_01..04.csv |
| 2026-12-14 10:47 GMT+7 | Mục 11; mọi nhiệm vụ có dùng AI | Hùng truyền đạt: thầy cho phép dùng AI để viết báo cáo và hỗ trợ mọi việc do deadline bị rút ngắn. Vẫn giữ quy định không đưa ảnh camera/ảnh CVAT vào AI, P3 là người duy nhất ghi audit_log, seq05 chạy một lần | Lời thầy qua Hùng (P1); P2 xác nhận lại với thầy nếu cần | Mỗi thành viên ghi việc dùng AI; nhật ký chi tiết gửi thầy giữ riêng, không nộp repo |
| 2026-12-14 11:16 GMT+7 | P4-02; P4-05..P4-08 | Đã hoàn tất phân tích seq01–04, mở CVAT Job 88 Frame 64 với CALIB-02 và lập bản 1 qc6.csv + decision.md (seq05 để chua_kiem/Hold). Chưa tick P4-02/04/05/06/07/08 vì chờ Toàn xác nhận mắt trên Frame 64 gửi P3 ghi audit_log.csv, chờ P2 xuất flags_01..04.csv + chạy hold-out seq05 sau lock-d27 và Toàn tự trả lời 3 câu Exit ticket | P4 — Trịnh Xuân Toàn; quy tắc AGENTS.md & CHECKPOINTS.md | Toàn xem tab Chrome Frame 64 gửi 2 dòng cho P3; P1/P2 xem góp ý moving_px (3.0 vs 4.5–5.0 px) trước lock-d27; cập nhật seq05 vào qc6.csv/decision.md ở T5 |
| 2026-12-14 11:28 GMT+7 | P4-04; P4-02; P4-05..P4-08 | Đã đối chiếu flags_01..04.csv chính thức (342104c), hoàn thành và tick P4-04 (phân loại họ lỗi, mã gốc, camera FOV cho cả 8 cờ) và soạn sẵn tài liệu Slide 3 & 5 cho P4. Còn P4-02, P4-05..P4-08 giữ `[ ]` vì phụ thuộc xác nhận mắt của Toàn trên Frame 64, P3 ghi audit_log.csv, P2 chạy seq05 sau lock-d27 và Toàn tự trả lời 3 Exit ticket | P4 — Trịnh Xuân Toàn | Toàn xác nhận mắt trên Frame 64, tự điền mục 5.2 & 3 Exit ticket trong báo cáo cá nhân, rồi gửi P3/P2 chốt T3 |
| 2026-12-14 11:51 GMT+7 | P4-05; P4-06 (đồng bộ góp ý P1-06) | Nhận góp ý từ Hùng (P1): bổ sung số đo mắt P1 trên Job 85 (`seq01`: `cam03` `track 5` đỗ lệch `~29 px`, `track 9` chạy lệch `19–28 px`, nhảy `~23 px` giữa `f7–8`; `track 3` `4.35→5.44 m` ở `f10`); đặt lại `flags_confirmed=0` trong `qc6.csv` cho tới khi `audit_log.csv` và `flags_01..04.csv` cập nhật `checked/correct`; thống nhất cách ghi `Rework (LBL)` cho lô nhãn qua `cam01`/`cam05` vs `Release (cảm biến)` trong `decision.md` | P1 — Phạm Văn Hùng (P1-06); P4 cập nhật đồng bộ | P3 ghi `audit_log.csv` và P2 cập nhật `flags_01..04.csv` để P4 điền `flags_confirmed` chính thức, đồng thời cập nhật `sequence_05` sau `lock-d27` |
| 2026-12-14 12:10 GMT+7 | P4-05; P4-06 (đối chiếu audit_log & flags_04) | Đã pull `audit_log.csv` (18 lượt, đủ 8/8 cờ), `check_report.md` và `flags_04.csv` (`checked=yes, correct=yes` cả 2/2 cờ); cập nhật `flags_confirmed` trong `ket-qua/qc6.csv` khớp 8/8 cờ (`seq01`: `1/1/1`, `seq03`: `3/3/3`, `seq04`: `2/0/2`), giữ `sequence_05` ở `chua_kiem`/`Hold` chờ `lock-d27` và lần chạy hold-out | P3 — Lượng (`ad0ee78`), P2 — Khoa (`79e1e70`), P4 cập nhật | P2 gắn `lock-d27` và chạy `sequence_05` xuất `flags_holdout.csv` để P4 chốt 3 dòng `seq05` và chạy `submit` |

## 13. Nhánh B/C và phần cộng điểm (có điều kiện)

P2 cùng nhóm ghi nhánh đã chọn trong TEAM.md rồi nhận việc ở mục 9. Nếu chọn A hoặc không làm cộng điểm, ghi “Không áp dụng” cho mã tương ứng; các ô sau không bắt buộc phải tick để hoàn thành nhánh A.

- [ ] **EXT-B-01 — Theo nhánh B, P2 cùng P1/P4:** bổ sung 2 luật theo rule_template(), ghi mã/kiểm tra thực tế trên seq01–04 và bảng lệch trung vị xe đỗ/xe chạy theo camera. Giao cụ thể trước khi sửa script; hoàn thiện trước khóa nếu thuộc bộ kiểm được chấm.
- [ ] **EXT-C-01 — Theo nhánh C, P2 cùng P1/P4:** thực hiện CUSUM, hồi quy độ lệch theo tốc độ và recall có mẫu số, ghi cách tính/phạm vi/giới hạn; không dùng seq05 để chọn lại ngưỡng.
- [ ] **EXT-PLUS-01 — Nếu chọn cộng điểm, P2 phân công:** ghi ≥ 3 thẻ tính năng có lỗi/chỗ đau kèm số tại `ket-qua/cvat_features.md`; chọn 1 tính năng, đặt mã trong `ket-qua/tinh-nang/`.
- [ ] **EXT-PLUS-02 — Người nhận EXT-PLUS-01:** tính năng chạy lại được bằng ≤ 5 dòng lệnh trên seq01–04, có số đo trước/sau có mẫu số và giới hạn; demo ≤ 2 phút theo hướng dẫn nâng cao. Không đổi flags_holdout.csv; ảnh mở để xác nhận vẫn tính quỹ.

## 14. Lệnh tham chiếu và lời giao việc cho AI

Các lệnh dưới là hướng dẫn, không phải lịch sử đã chạy. Chạy từ gốc repo khi đầu vào và chặng tương ứng sẵn sàng. Chỉ sao chép template khi chưa có tệp làm việc; không ghi đè kết quả của người khác.

```powershell
python check_setup.py --data data --cvat-url http://localhost:8080
python -m labkit --checkpoint team
foreach ($s in "01","02","03","04") { python -m labkit --health "sequence_$s" }
python -m labkit --checkpoint thresholds
foreach ($s in "01","02","03","04") {
    python scripts/fusion_checks_l2.py --seq "data/sequence_$s" --thresholds ket-qua/thresholds.yaml --out "ket-qua/flags_$s.csv"
}
python -m labkit --checkpoint flags
```

Khóa ngưỡng: xem lệnh commit/tag/push chính xác trong [sổ lab](ngay-27/lab-27.md); không tự tạo tag khi sản phẩm T1–T3 chưa đầy đủ. Nếu tag đã tồn tại, đối chiếu thay vì tạo lại hoặc di chuyển tag.

**Chỉ P2 hoặc AI được P2 giao P2-07 thực hiện sau khi đủ điều kiện T4 và xác nhận chưa chạy:**

```powershell
python scripts/fusion_checks_l2.py --seq data/sequence_05 --thresholds ket-qua/thresholds.yaml --out ket-qua/flags_holdout.csv
python -m labkit --checkpoint holdout
```

Sau khi hoàn thiện hồ sơ T5:

```powershell
python -m labkit --checkpoint submit
git diff --check
git status --short
```

Lời giao việc mẫu để dán vào công cụ AI không tự đọc AGENTS.md (thay bí danh/mã việc theo người dùng thực tế):

> Đọc AGENTS.md và KE_HOACH_NHOM.md trước khi làm. Bạn đang hỗ trợ P1 — Phạm Văn Hùng, nhiệm vụ P1-02. Kiểm đầu vào và bảng nhận việc, làm đúng phạm vi, không sửa tệp người khác đang giữ. Khi đạt điều kiện, ghi minh chứng, cập nhật bàn giao rồi tick đúng mã; chưa đủ thì để trống và ghi việc bị chặn. Không tự chạy các chặng khác, nhất là sequence 05. Kết thúc bằng tóm tắt việc đã làm và kiểm tra thực tế.
