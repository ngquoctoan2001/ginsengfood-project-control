# V62 — Soạn bản luật gọi và Giờ Vàng

Trạng thái: ĐÃ SOẠN NỘI BỘ · Mức: Thường (bản thảo) · Mốc: sóng 1, 07/12/2026 · Sheet: M8-074 (mã giờ cấm M8-073)
Chỗ làm: `C:/Projects/ginsengfood-ivr`, nhánh `main`, nền `9138ebf6` · Khóa: `docs/quy-tac/goi-xac-nhan-don.md`

## Brief

1. Cập nhật đúng một tệp luật để đọc nội bộ theo lệnh Toàn ngày 07/12.
2. Nêu giờ cấm chung 22:30–08:00, chính sách cuộc đầu và gọi lại Giờ Vàng, xử lý khi hết hạn và giờ bấm từ cuộc gọi bắt đầu hợp lệ.
3. Tách luật đang dùng trên .99 khỏi bản luật mới. Ghi cách xử lý giao rỗng của 09:00–09:15 với V61 và các biên chốt đơn +60 phút, đóng phiên +12 giờ, hạn M3.
4. Đối chiếu hồ sơ kinh doanh với QĐ-12/13 theo nguồn tìm được, mẫu `BuiltInRuleSets`, `docs/operations/call-rules-intake.md` và mã ở SHA nền. Nguồn nào chưa có thì ghi rõ.
5. Kiểm diff và các ví dụ biên. Phiên chính chạy bộ đầy đủ cho SHA nền riêng. Bản thảo chỉ lưu nội bộ; phạm vi áp luật, thay cờ và vận hành thật thuộc lượt riêng.
6. Trả đường dẫn bản thảo, căn cứ và điểm còn cần mô phỏng trên cấu hình tương lai. Giữ các tệp người khác đang sửa.
7. Tuân thủ `C:/Projects/Project Control/chung/LUAT_SUBAGENT.md`.
8. Phiên chính giữ tracker, nhật ký và trạng thái WP.

## Diễn biến

- 07/12 · Toàn giao soạn, sau đó dặn lưu nội bộ trong lượt này.
- 07/12 · Hoàn thiện bản thảo ở tệp luật. `git diff --check`, liên kết và 6 ca tính mốc giờ đạt. Đề xuất dành 09:00–09:15 riêng cho gọi lại; bộ xếp lịch hiện dùng chung khung nên cần tách trước khi áp dụng. Bản Word 05/12 được dẫn trong M8-073; đã đối chiếu hướng dẫn QĐ-12/13 và mã nền. Sheet M8-074 ở Chờ review theo trạng thái bản thảo nội bộ.
- 12/12 · V68 đã tách khung cuộc đầu và khung gọi lại, đưa các mốc thành tham số, có mẫu `GOLDEN_HOUR_NEXT_MORNING_V1` trong mã M8. [D-m8-194](../QUYET_DINH.md#L205).
- 14/12 · M8 `ff0b2a4f` đạt 60/60 ca lọc V62. Mô phỏng với M3 `2ad6fa7ab` làm căn cứ tính hạn cho thấy hai phiên chuẩn 13:00 và 21:00 đều hết hạn trước hoặc đúng lúc mở khung gọi lại 09:00. Phiên giả lập 21:25 có đủ ba lượt. [Ca giờ, kết quả cuối và xử lý đơn](../ra-soat/2026-12-14-quy-tac-tu-12-12.md).

## Bước kế tiếp

V72 chốt giờ gọi lại theo phiên và cách xử lý nếu thiếu lượt lúc hết hạn. V81 kiểm bản nháp trên đúng cặp máy thử, lấy giờ đóng thực của cả hai phiên. V59 và V73 kiểm trạng thái đơn, hàng giữ, tin báo và trường hợp chỉ cuộc cuối đổ chuông hết. Kiểm cả khi M3 phải đọc lại kết quả thay cho callback.
