# Kiểm tra hỗ trợ P2 · sequence_02 · job 86

## Phạm vi và tình trạng

- Người yêu cầu: Nguyễn Đăng Khoa — 2A202603168 (P2).
- Người thực hiện hỗ trợ: Codex; Khoa cho phép AI xem ảnh job 86 trong phiên này, ngoại lệ được ghi trong kế hoạch. Đây không phải xác nhận Khoa đã tự quan sát.
- CVAT: task 66, job 86, task frame 20–39 tương ứng frame nguồn 0–19.
- Thời điểm kiểm: 14/12/2026, khoảng 11:00–11:06 GMT+7. Đọc ảnh ngữ cảnh/annotation từ API CVAT; công cụ giao diện không khôi phục được cửa sổ Chrome đang thu nhỏ. Các hình đối chiếu chỉ là biểu đồ phân tích cục bộ, không phải ảnh chụp giao diện CVAT.
- Chưa sửa cuboid, chưa đổi trạng thái hoàn tất job, chưa ghi audit_log chung (P3 là đầu mối).
- Đã xuất track_health_01–04.csv; P1 đang phụ trách phân tích/chọn thresholds.yaml. Chưa có ngưỡng nhóm trong ket-qua/ tại lúc bắt đầu.
- Phân tích sơ bộ bằng ngưỡng mặc định của script cho sequence_02 không phát sinh cờ. Kết quả này là chẩn đoán nháp để chọn điểm xem, chưa phải flags_02.csv chính thức hoặc kết luận Release.

## Dự trù lượt xem trong phiên

Tối đa 4 tổ hợp frame/camera mới cho phiên kiểm này: track 7 có 2 lượt, track 8 và 10 mỗi track 1 lượt, không vượt 3 lượt/track hoặc 10 lượt/sequence. P3 cần gộp với các lượt ngoài phiên/đã mở trước đó; chưa có audit_log.csv trong repo lúc dự trù, không tự khẳng định tổng quỹ toàn nhóm bằng 0.

| Mã lượt | Seq | Frame nguồn | Frame task | Camera | Track chính | Lý do chọn | Tình trạng / phát hiện |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P2-AI-01 | 02 | 1 | 21 | cam05 | 7 | Trung vị theo frame/camera cao nhất trong seq02 theo dữ liệu nguồn: 4.134 px; track 7 lệch 6.001 px | AI đã xem. Hộp 7 có phần bị đối tượng 9 che khuất; 580 điểm hỗ trợ, residual 6.001 px. Chưa đủ căn cứ xác nhận lỗi calibration/sync |
| P2-AI-02 | 02 | 1 | 21 | cam03 | 7 | So camera cùng frame; track 7 lệch 8.097 px trên dữ liệu nguồn | AI đã xem. Vùng hộp 7/9 chồng che và gần mép ảnh; 580 điểm hỗ trợ, residual 8.097 px. Ghi hạn chế che khuất, chưa xác nhận lỗi từ mẫu này |
| P2-AI-03 | 02 | 9 | 29 | cam03 | 8 | Track có độ lệch 9.084 px ở frame này, kiểm dấu hiệu đơn lẻ | AI đã xem. Hình chiếu theo biên khối màu tím ở tiền cảnh; phần dưới ra ngoài ảnh. 376 điểm hỗ trợ, residual 9.084 px; chưa thấy dấu hiệu hộp ma hoặc lệch lớn rõ ràng |
| P2-AI-04 | 02 | 19 | 39 | cam03 | 10 | Kiểm cuối sequence; track 10 lệch 7.820 px | AI đã xem. Hình chiếu theo khối màu hồng ở tiền cảnh; 375 điểm hỗ trợ, residual 7.820 px. Xe đỗ/chạy trung vị 3.420/3.286 px, chưa có dấu hiệu chỉ xe chạy lệch rõ từ mẫu này |

Đã thực sự xem **4 tổ hợp ảnh**: track 7 có 2 lượt, track 8 có 1 lượt, track 10 có 1 lượt. Các biểu đồ đối chiếu dùng lại đúng 4 ảnh này, không phải lượt frame/camera mới. Không mở ảnh cam01 trong phiên. Không chèn ảnh/ảnh chụp vào hồ sơ Git.

## Số đo từ annotation hiện tại trên CVAT

API trả 10 track, 200 cuboid đang hiện diện trong job; đã đối chiếu với dữ liệu nguồn theo frame/track. LiDAR dùng từ gói nguồn cùng sequence/frame. Số đo dưới đây dựa trên hình học của annotation CVAT hiện tại, vì một số hộp đã khác bản gốc.

| Frame nguồn / task | Camera | Track | Residual (px) | Trung vị xe đỗ (px) | Trung vị xe chạy (px) | Điểm LiDAR hỗ trợ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 / 21 | cam05 | 7 | 6.001 | 1.334 | 4.680 | 580 |
| 1 / 21 | cam03 | 7 | 8.097 | 1.132 | 5.067 | 580 |
| 9 / 29 | cam03 | 8 | 9.084 | 2.971 | 3.774 | 376 |
| 19 / 39 | cam03 | 10 | 7.820 | 3.420 | 3.286 | 375 |

- Residual là khoảng cách giữa tâm hộp chiếu và detection 2D gần nhất theo script, không phải sai lệch biên được đo bằng mắt; detection 2D trong gói là mô phỏng theo đề.
- Trung vị residual trên các hàng quan sát theo camera cho toàn sequence: cam01 **1.881 px**, cam03 **2.162 px**, cam05 **2.244 px**. Đây là trung vị gộp theo các cặp frame/track được script ghép, không phải giá trị lớn nhất.
- Mọi cuboid trong 200 cuboid hiện tại đều có ít nhất **336 điểm LiDAR hỗ trợ** theo bộ đếm của script. Điều này hỗ trợ nhận định chưa thấy dấu hiệu no-support theo mức mặc định 10 điểm; không thay thế toàn bộ kiểm định nhãn.
- Với frame 9/cam03/track 8, hộp chiếu có y_max khoảng **1154.562 px**, vượt chiều cao ảnh 1020 px: phần bị cắt bởi khung ảnh không tự chứng minh kích thước 3D sai.

## Phát hiện riêng — 5 cuboid trên CVAT khác dữ liệu nguồn

Tại **frame nguồn 1 / frame task 21**, các track dưới đây khác labels.json gốc. Chưa xác định ai chỉnh hoặc lý do; không tự khôi phục, không tự gọi là lỗi được gieo trong đề. Các bảng sức khỏe đã xuất vẫn phản ánh dữ liệu nguồn, không tự thay bằng các chỉnh sửa CVAT.

| Track | Chênh lệch CVAT − nguồn, đơn vị m |
| --- | --- |
| 1 | x −0.097997; h +0.039199 |
| 2 | y +0.039548; z −0.019774; w +0.079096; h +0.039548 |
| 6 | x +0.032140; l +0.064280 |
| 8 | y +0.019302; z +0.019302; w +0.038604; h +0.115813 |
| 10 | y −0.020448; z −0.020448; w +0.040895; h +0.040895 |

Có 4 biểu diễn yaw chênh đúng một vòng 2π so với nguồn, nhưng góc sau chuẩn hóa tương đương; không tính các khác biệt biểu diễn này thành yaw flip.

## Dữ kiện bàn giao P3

P3 đối chiếu lượt trùng rồi ghi 4 dòng theo bảng P2-AI-01..04 vào audit_log.csv. Reviewer phụ trách là P2; trong finding giữ tiền tố **“AI hỗ trợ theo ngoại lệ Khoa”** và kết luận có giới hạn ở trên. Đây là dữ kiện duyệt mẫu không có cờ ở ngưỡng mặc định; chưa có dòng cờ chính thức để đánh checked/correct, không tự tính precision từ 4 lượt này.

Ảnh, nhãn API và biểu đồ phân tích nằm trong local/seq02_review/ (Git bỏ qua). Minh chứng số: numeric_verification.json; các tệp này không được commit. Hồ sơ nộp chỉ dùng số tổng hợp trong báo cáo này.

## Bàn giao và việc còn chờ

- Cập nhật **14/12/2026 11:14:55 GMT+7**: P1 đã bàn giao YAML; P2 chạy checkpoint thresholds đạt và xuất flags_02.csv chính thức theo ngưỡng này, vẫn **0 cờ**. Xem [bàn giao cờ toàn nhóm](p2_flags_handoff.md). Phần chẩn đoán mặc định phía trên giữ lại như lịch sử lựa chọn mẫu; không thay bằng kết luận Release.

- Hùng/P1: nhận 4 bảng sức khỏe để chọn ngưỡng. Khoa chưa chốt thay ngưỡng của P1.
- Lượng/P3: đã chuẩn bị đủ dữ kiện 4 lượt trong báo cáo này; giữ reviewer P2 và ghi rõ AI hỗ trợ theo ngoại lệ của Khoa; đối chiếu lượt trùng và quỹ toàn nhóm trước khi ghi audit_log.
- Toàn/P4: chỉ dùng kết luận có bằng chứng, không mặc định sequence không có cờ là sạch.
- Khoa: rà soát 5 cuboid khác nguồn tại frame task 21, xác nhận các chỉnh sửa có chủ đích hay cần xử lý. Phiên này chỉ đọc API, không sửa annotation hoặc đổi trạng thái job đang “in progress”.
- Hoàn thành kiểm mẫu 4 tổ hợp ảnh trong phạm vi được giao; chưa xác nhận cờ đúng/sai theo ngưỡng nhóm, chưa tính precision, chưa kết luận Release toàn sequence hoặc hoàn tất job.
