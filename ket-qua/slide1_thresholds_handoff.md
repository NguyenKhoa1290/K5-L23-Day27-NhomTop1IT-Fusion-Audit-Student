# Bàn giao Thắng (P5) — Nội dung slide 1

Nguồn nội dung: Hùng (P1) xác nhận giữ ngưỡng f1457aa, do Khoa chuyển tiếp; P2 đã đối chiếu với YAML đang làm việc. Đây là nội dung để P5 đưa vào bài trình bày, chưa phải present.pdf đã xuất.

## Tiêu đề đề xuất

**Ngưỡng kiểm định — chọn từ phân bố 41 track, giữ nguyên trước hold-out**

| Tham số | Giá trị | Lý do từ track_health_01–04.csv |
| --- | --- | --- |
| moving_speed_ms | 1.0 m/s | 25 track ≤ 0.75 m/s; 16 track ≥ 6.77 m/s, có khoảng trống phân tách |
| size_cv | 0.05 | 38/41 track bằng 0; lớn nhất 0.111 ở seq01/t3; luật drift dùng mức 2 × size_cv |
| yaw_jump_deg | 90° | 40/41 track bước nhảy lớn nhất bằng 0°; seq03/t2 có bước 180° |
| v_max_car_ms | 30 m/s | Tốc độ trung vị theo track lớn nhất 13.36 m/s; ngưỡng 30 m/s để bắt bước nhảy bất thường |
| moving_px | 3.0 px | Chênh residual trung vị xe chạy − xe đỗ chỉ 0.1–0.85 px/sequence |
| calib_min_frames / no_support_frames | 3 / 3 frame | Sequence dài 20 frame; seq04/t90 chỉ hiện diện 8 frame, cần dấu hiệu kéo dài thay vì nhiễu đơn lẻ |
| calib_deg | 0.5° | Tiêu chí lô cố định theo đề |

**Dòng kết quả dưới bảng:** 8 cờ trên 3/4 sequence; seq02 có 0 cờ và 4 lượt kiểm mẫu chưa xác nhận lỗi. Cập nhật sau xác nhận trực tiếp seq04 của Toàn tại f4916f1: **8/8 cờ đã xác nhận đúng, 0 cờ sai** (đã nhận P3 tại9c5129a và cập nhật yaw_flip cuối). Checkpoint flags trả1 do seq01/t9 dùng5/3 lượt; audit18/30, còn12 nhưng seq05 tối đa10 lượt. Đã khóa tag lock-d27 tại f71bfcb và chạy hold-out1 lần ra3 cờ tự động chưa duyệt; checkpoint còn lỗi ngân sách5/3, xem p2_holdout_handoff.md.

## Ghi chú trình bày

- P1 giữ nguyên YAML tại f1457aa; không dùng seq05 để chỉnh ngưỡng sau khóa. Tag lock-d27 đã push trỏ f71bfcb; P2 giữ nguyên ngưỡng và ghi rõ checkpoint chưa đạt do seq01/t9 dùng5/3.
- Với seq02, “max residual 4.6 px” là **giá trị lớn nhất của cột median_residual_px theo track**, không phải độ lệch lớn nhất ở mọi frame. Các lượt P2 từng xem có residual riêng tới 9.084 px, không mâu thuẫn với trung vị theo track.
- 4 track bất thường P1 nêu đều có cờ tương ứng: seq01/t3 size_drift, seq03/t2 yaw_flip, seq04/t5 size_plausible, seq04/t90 no_support. Đây là đối chiếu 4 track nổi bật, không gọi là recall trên nhãn chuẩn toàn bộ dữ liệu.
- Vượt quỹ seq01/t9 và tình trạng nhật ký chưa đồng bộ cần trình bày trung thực ở phần hạn chế/quy trình. Xem [trạng thái khóa](p2_lock_readiness.md).

**Chân nguồn slide:** `ket-qua/thresholds.yaml` (f1457aa), `track_health_01..04.csv`, `flags_01..04.csv`; phần xác nhận đợt 1 theo P1/P3 do Khoa bàn giao.
