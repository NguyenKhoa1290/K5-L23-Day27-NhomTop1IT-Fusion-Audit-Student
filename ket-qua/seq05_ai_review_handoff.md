# Kiểm định hold-out seq05 — AI hỗ trợ Hùng theo chỉ đạo Khoa

- Người giao: Nguyễn Đăng Khoa — 2A202603168 (P2, nhóm trưởng); hỗ trợ Phạm Văn Hùng — 2A202603161 (P1). Người thực sự quan sát trong lượt này: **Codex/AI**, không phải Hùng hoặc Khoa trực tiếp xem.
- Hoàn tất kiểm định: **2026-12-14T12:38:58+07:00**. Khoa trả lời rõ “Hỗ trợ kiểm định các cờ chưa xác nhận trên CVAT local”; ngoại lệ xem ảnh ghi trong kế hoạch mục12.
- CVAT local: **[task67](http://localhost:8080/tasks/67), [job89](http://localhost:8080/tasks/67/jobs/89)**; frame nguồn = frame task, 0–19. Đã nhập20 frame/60 ảnh camera/10 track/200 cuboid và cấu hình calib đúng từng frame. Không sửa nhãn trong lượt kiểm định.
- Phương thức: công cụ Windows không chụp được cửa sổ Chrome, lỗi `could not capture accessibility state for browser window 67072`, thử khôi phục1 lần vẫn lỗi. Vì vậy ảnh được đọc từ **API task67 của CVAT**, chiếu hộp từ cuboid server đã đối chiếu200/200 với nguồn. Đây không phải quan sát giao diện CVAT thành công; các khung chi tiết là phóng cùng ảnh, không phải ảnh mới.
- Chỉ thực sự xem **4 tổ hợp**: f14/cam01, f14/cam05, f15/cam01, f15/cam05. Cam03 nằm trong zip context CVAT nhưng **không mở xem**. Điều hướng Chrome đã thử URL f14 nhưng không quan sát được frame/ảnh qua công cụ; không dùng ảnh chụp lỗi đó làm bằng chứng.

## 1. Kết quả ba cờ

| Luật | Phạm vi cờ | Kết luận AI | Giá trị và căn cứ | Mã nguyên nhân |
| --- | --- | --- | --- | --- |
| calib_step | cam01, f12–19 | **Đúng; đề xuất checked=yes/correct=yes** | Ảnhf14/f15: cả xe đỗ và xe chạy lệch trái so với vật thể, đối chứng cam05 gần khớp. Từ dữ liệu số, cam01 f0–11 xe đỗ/chạy2.311/2.082px; f12–19 tăng13.399/12.407px. Góc trung vị từng frame vượt0.5° liên tục đúngf12–19 (0.7085–0.8338°); cờ làm tròn0.75° | SNS |
| implied_speed | track3, f14–15 | **Đúng; đề xuất checked=yes/correct=yes** | Cả cam01 vàcam05: f14 nhãn3 nằm trên xe vàng lục, f15 chuyển sang xe tím; nhãn8 đổi ngược lại. Tâm3 (18.911,-6.073)→(13.626,1.772)m trong0.1s:94.592m/s (cờ95). Xe thực trên ảnh giữ vị trí liên tục; phù hợp tráo ID | LBL |
| implied_speed | track8, f14–15 | **Đúng; đề xuất checked=yes/correct=yes** | Nhãn8 đổi từ xe tím sang xe vàng lục giữa f14–15, cùng cặp với track3. Tâm8 (14.280,1.791)→(18.884,-6.047)m trong0.1s:90.895m/s (cờ91); kích thước hai track cũng đổi cho nhau | LBL |

**Phạm vi xác nhận:** trực quan chỉ xemf14–15. Biên bắt đầu calibf12 và khoảng cờf12–19 được đối chiếu bằng residual số và ngưỡng đã khóa, không tự nhận đã xem ảnhf11/f12 hoặc toàn chuỗi. Màu xe là đặc điểm quan sát của bộ ảnh tổng hợp trong task, không phải nhãn chuẩn/đáp án coach. Tốc độ median dùng phân nhóm đỗ/chạy chịu ảnh hưởng ID switch; kết luận dựa thêm xe tham chiếu và camera đối chứng.

## 2. Bàn giao P3 ghi audit_log — bốn lượt thật

Các dòng dưới là **dữ kiện bàn giao**, chưa phải dòng đã được P3 ghi vào audit_log.csv. Reviewer đề nghị dùng P2 theo người giao, nhưng `finding` phải ghi rõ AI/Codex trực tiếp quan sát theo ngoại lệ Khoa. Không ghi Hùng đã xem các ảnh này.

| seq | frame | track_id | cam | reviewer | reason | finding |
| --- | --- | --- | --- | --- | --- | --- |
| sequence_05 | 14 | 3 | cam01 | P2 | AI-S05-01: Kiểm hộp chiếu trước bước nhảy ID trên cam01; đồng thời so xe đỗ/chạy cho cờ calib_step | AI/Codex theo ngoại lệ Khoa: cam01 f14 thấy hộp xe đỗ và xe chạy cùng lệch trái; trung vị đỗ13.475px/chạy11.890px. Track3 gắn xe màu vàng lục ở bên phải; track8 gắn xe màu tím ở bên trái. Đối chiếu f15 để chốt ID. |
| sequence_05 | 14 | 3 | cam05 | P2 | AI-S05-02: Đối chứng camera không có cờ calib tại f14, ghi nhận vị trí track3/8 trước bước nhảy | AI/Codex theo ngoại lệ Khoa: cam05 f14 hộp gần khớp ảnh (trung vị đỗ1.633px/chạy0.489px); track3 nằm trên xe vàng lục, track8 trên xe tím. Chưa thấy lệch đồng loạt như cam01. |
| sequence_05 | 15 | 8 | cam01 | P2 | AI-S05-03: So với f14 cùng cam01 để kiểm hai cờ implied_speed t3/t8 f14-15 và độ lệch calib | AI/Codex theo ngoại lệ Khoa: f15 track3 chuyển sang xe tím bên trái, track8 chuyển sang xe vàng lục bên phải; hai xe giữ vị trí vật lý liên tục. Hai cờ implied_speed đúng, phù hợp tráo ID; cam01 vẫn lệch chung (đỗ12.430px/chạy12.764px). |
| sequence_05 | 15 | 8 | cam05 | P2 | AI-S05-04: Đối chứng tráo ID ở camera khớp ảnh; so trực tiếp f14/f15 | AI/Codex theo ngoại lệ Khoa: cam05 f15 hộp track3 ôm xe tím, track8 ôm xe vàng lục, đảo so với f14; xác nhận tráo ID trên hai camera. Lệch trung vị đỗ4.311px/chạy1.637px, không có bước lệch đồng loạt như cam01. |

**Quỹ sau khi P3 ghi đủ:** 18 lượt hiện có +4 lượt mới = **22/30**; seq05=**4/10**, track3=**2/3**, track8=**2/3**. Còn8 lượt toàn nhóm, riêngseq05 còn6 theo trần10. Không cộng lại lần phóng/cắt cùng ảnh; không dùng việc này để xóa vi phạm cũ seq01/track9=5/3. Số22 là tổng sau bổ sung, không giả vờ audit hiện đã có22 dòng.

## 3. Đầu ra và việc tiếp theo

- Đã xác nhận **3/3 cờ đúng trong phạm vi AI hỗ trợ**; P3 nhận reason/finding để ghi nhật ký và cập nhật precision hold-out. Precision gợi ý theo luật: calib_step1/1, implied_speed2/2; tổng3/3. Không nhập chung thành11/11 trong báo cáo chính thức trước khi P3 đối chiếu.
- **Giữ nguyên flags_holdout.csv của lần chạy duy nhất** trong lượt này; bảng trên bàn giao checked/correct đề xuất để P2 cập nhật sau khi P3 nhận đủ nhật ký theo quy trình. Không chạy lại seq05, không sửa tag lock-d27 hoặc ngưỡng.
- **P4/Toàn:** sau tiếp nhận xác nhận/nhật ký, cập nhật QC/decision đúng phạm vi: hiệu chuẩn cam01 từf12–19; sửa ID track3/8 tại điểm chuyểnf14→15 và rà đoạn sau để xác định điểm kết thúc. Chưa đủ bằng chứng quy toàn đoạn sau15 đã đúng/sai; kiểm bằng dữ liệu số có thể không tốn thêm ảnh. Chưa sửa QC của P4 trong lượt này.
- **P5/Thắng:** có thể dẫn biên bản là “3 cờ hold-out được AI hỗ trợ xác nhận theo ngoại lệ Khoa; đang bàn giao P3 ghi nhật ký”, không nhận là Hùng trực tiếp xem hoặc checkpoint đạt.
- Tag **lock-d27→f71bfcb** đã tồn tại trên remote trước lượt này. Cờ được xuất một lần tại57dc872. Lỗi checkpoint do seq01/track9=5/3 vẫn tồn tại và cần nhóm/coach xử lý; kiểm định thêm không đảo ngược lịch sử vượt lượt.

Minh chứng cục bộ (không commit ảnh/dữ liệu): local/seq05_numeric_review.json; local/seq05_review/ (ảnh API và khung đối chiếu); local/seq05_server_annotations.json; local/seq05_review/server_annotations_after.json; local/seq05_overlay_setup.json. Trạng thái annotation trước/sau so bằng cấu trúc JSON là giống nhau; thứ tự khóa chuỗi JSON có thể khác. Calib task67 được thêm riêng, có backup script và giữ nguyên block task66.
