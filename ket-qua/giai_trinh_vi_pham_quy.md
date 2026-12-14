# Giải trình và phương án xử lý vi phạm quỹ mở ảnh

- Mã việc: **BUDGET-RES-01**; ghi nhận lúc **2026-12-14T16:07:05+07:00**.
- Người điều phối: **Nguyễn Đăng Khoa — 2A202603168 (P2, nhóm trưởng)**. Người cung cấp giải trình: **Phạm Văn Hùng — 2A202603161 (P1)**. Codex hỗ trợ đối chiếu dữ liệu và soạn hồ sơ theo yêu cầu Khoa.
- Căn cứ chỉ đạo mới: Khoa truyền đạt **“Không có thầy, thầy bảo tự thống nhất”**, sau đó yêu cầu AI hỗ trợ. Đây là nguồn từ Khoa trong phiên; **không tự ghi thầy đã miễn giới hạn, phê duyệt điểm số hoặc xác nhận checkpoint đạt**. Hồ sơ này ghi phương án nhóm trưởng dùng để xử lý sự việc, không giả lập chữ ký/biểu quyết của cả 5 thành viên.

## 1. Sự việc đã đối chiếu

Khi duyệt cờ `calib_step` tại `sequence_01/cam03`, Hùng mở 8 tổ hợp frame/camera, được ghi ở **audit_log.csv dòng 9–16**. Sequence01 dùng **8/10 lượt**, nhưng **track 9 dùng5/3 lượt**, vượt 2 lượt:

| Dòng audit_log.csv (kể cả header) | Frame nguồn | Camera | Track ghi nhận |
| --- | ---: | --- | ---: |
| 9 | 5 | cam03 | 9 |
| 10 | 6 | cam03 | 9 |
| 13 | 9 | cam03 | 9 |
| 15 | 15 | cam03 | 9 |
| 16 | 10 | cam01 | 9 |

Ba dòng còn lại của seq01 là track 5 tại cam03 f7/f8/f10. Đây là các lượt có thật, không phải trùng một tổ hợp frame/camera. Mục đích của các lượt là dò frame bắt đầu lệch, đối chứng camera khác và kiểm tra lệch duy trì đến cuối đoạn. Theo giải trình Hùng, tại f5/f6/f9 chỉ đo track 9 nên không có cách gán track khác hợp lệ.

**Nguyên nhân quản lý:** Hùng chưa kiểm quỹ theo track trước khi mở thêm ảnh; nhóm chưa có bước nhắc trần theo track ngay trước mỗi lượt. Mục đích kiểm định hợp lý không làm mất vi phạm giới hạn 3 lượt/track. Hùng đã ghi sự việc trong [báo cáo P1 mục 5.2](../report/team/2A202603161_PhamVanHung.md).

## 2. Phương án nhóm trưởng áp dụng để tiếp tục hoàn thiện bài

1. **Giữ nguyên nhật ký và trách nhiệm.** Không xóa lượt, không chuyển sang track 5 hoặc người khác, không đổi thành lượt làm quen T1, không ghi giảm số lượt. P3 tiếp tục là người duy nhất ghi audit_log.
2. **Chấp nhận tiêu chí quỹ không đạt.** Theo [RUBRIC.md](../RUBRIC.md), phần tuân thủ ba giới hạn quỹ có tối đa 4 điểm trong mục “Xác nhận cờ và nhật ký” 20 điểm. Nhóm dùng mức **tự đánh giá bảo thủ 0/4 cho riêng phần tuân thủ quỹ**; đây không phải điểm chính thức của thầy, không sửa rubric và không tự quy lỗi này thành 0/20 cho toàn bộ mục. Các kết quả xác nhận/precision vẫn báo cáo theo bằng chứng thực tế.
3. **Hoàn thiện và nộp hồ sơ kèm sai lệch đã công bố.** Bản giải trình này đi cùng báo cáo, nhật ký và kết quả checkpoint. Không tiếp tục chờ một xác nhận miễn quỹ chưa có khi Khoa đã truyền đạt thầy giao nhóm tự thống nhất. Tuy vậy, **không gọi hồ sơ là đạt toàn bộ điều kiện SUBMISSION.md khi checker vẫn mã 1** và không tự nhận đã được thầy chấp nhận điểm số.
4. **Giữ nguyên điều kiện kỹ thuật và lịch sử.** Không sửa checker/ngưỡng để có mã 0, không tạo lại hoặc di chuyển `lock-d27`, không chạy lại seq05. Tag vẫn **f71bfcb**; bộ ngưỡng P1 vẫn **f1457aa**. Các gate “checkpoint đạt” trong kế hoạch vẫn để chưa đạt, kèm liên kết giải trình; chỉ nhiệm vụ xử lý giải trình được tick hoàn thành.
5. **Hoàn thiện các phần khác ngay.** Lượng tiếp nhận 4 lượt AI seq05 đã bàn giao và cập nhật báo cáo/precision; Khoa cập nhật xác nhận theo bàn giao P3; Toàn chốt QC; Thắng hoàn thiện báo cáo/Exit ticket/slide. Vi phạm quỹ đã có phương án xử lý minh bạch, không còn là lý do dừng toàn bộ nhóm.

## 3. Biện pháp tránh lặp lại

- Trước mỗi ảnh mới, người xem gửi P3 tổ hợp sequence/frame/camera, track chính và mục đích; P3 kiểm đủ ba trần **30 toàn nhóm, 10/sequence, 3/track** và tính cả các lượt đã bàn giao nhưng chưa ghiCSV.
- Đến lượt thứ 2 của một track, chỉ dùng lượt thứ 3 khi có câu hỏi kiểm định cụ thể; đủ 3 thì dừng mở ảnh mới của track đó theo quy định. Dùng lại ảnh đã mở hoặc phân tích số liệu đã có khi phù hợp; không đổi track để lách quỹ.
- Đối với4 lượt seq05 trước đây: sau khi P3 nhận đủ, tổng là **22/30**, seq05 **4/10**, track3/8 mỗi **2/3**. Quỹ còn 8 toàn nhóm và 6 riêng seq05; chưa ghi thì vẫn trình bày là số dự kiến sau bàn giao, không giả vờ audit hiện có 22 dòng.

## 4. Tình trạng kiểm tra và câu đưa vào báo cáo/slide

Lệnh `python -m labkit --checkpoint submit` đã chạy lúc **2026-12-14T16:07:05+07:00**, trả **1**. Có3 lỗi: seq01/track 9 vượt5/3 lượt; báo cáo Lượng còn placeholder; báo cáo Thắng còn placeholder. Hai lỗi báo cáo cần được tác giả hoàn thiện. Lỗi lịch sử ngân sách được giữ nguyên và giải trình, không báo là đã sửa được bằng API.

Đoạn dùng thống nhất cho báo cáo nhóm/slide:

> Nhóm ghi nhận vi phạm quỹ tại seq01/track 9:5 lượt trên trần3 (vượt 2), phát sinh khi dò biên và kiểm độ bền của lỗi calibration. Nhật ký giữ nguyên đầy đủ; không xóa hay gán lại track. Theo thông tin nhóm trưởng truyền đạt, thầy giao nhóm tự thống nhất cách xử lý. Nhóm công bố vi phạm, tự đánh giá bảo thủ 0/4 riêng phần tuân thủ quỹ và hoàn thiện hồ sơ kèm giải trình. Checkpoint vẫn trả1 do vi phạm lịch sử này; nhóm không coi đây là checkpoint đạt. Điểm chính thức do người chấm quyết định.

**Bàn giao:** P3 trích dẫn quyết định này khi cập nhật check_report (AI không sửa tệp P3 giữ); P5 đưa đoạn thống nhất vào báo cáo nhóm/slide; Khoa giữ kết quả checkpoint thực tế trong hồ sơ cuối. Không ghi các thành viên đã ký hoặc thầy đã duyệt nếu chưa có minh chứng.

Căn cứ: [audit_log.csv](audit_log.csv), [check_report.md](check_report.md), [báo cáo P1](../report/team/2A202603161_PhamVanHung.md), [kế hoạch mục2.1](../KE_HOACH_NHOM.md), [RUBRIC.md](../RUBRIC.md), chỉ đạo trực tiếp Khoa trong phiên. Minh chứng kiểm cục bộ: `local/budget_resolution_check.json`.
