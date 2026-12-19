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

## Kiểm lại ngày 18/12

- [Bảng so sánh bản 2 và 3](../ra-soat/2026-12-18-kiem-m8-080-v62-v73.md). Hai bản đều hợp lệ. Xác nhận bản 3 lưu bảy dòng, hiệu lực vẫn thuộc bản 2.
- Mã 785fefb8 đọc cấu hình thật và mô phỏng tại máy bằng dữ liệu giả. Đạt 5.184 tổ hợp, 18 ca biên và kiểm khoảng cách. Đơn 20:30 gọi lại một lần trong buổi tối. Đơn trưa hết hạn lúc 01:00.
- Sửa ví dụ tài liệu theo W-0654. Nếu từng nghe máy rồi lần cuối đổ chuông hết giờ, chuyển đối soát. Không thêm mã lý do mới.
- Còn kiểm màn quản trị bằng Browser 1, thử chéo và kiểm đúng cặp áp chính sách mới. Chưa gửi duyệt, chưa kích hoạt hoặc gọi thật.

- 17:17 · [CI 270](http://192.168.1.66/ssavigroup/ginsengfood-ivr/-/pipelines/270) trên `785fefb8` đạt 8/8 bước bắt buộc, .NET 5.773/5.773. Ảnh phụ được phép lỗi vẫn đỏ. Sáu commit tại máy đến `043b1b77` chưa có CI. [Kết quả và cặp bản .99 mới nhất](../ra-soat/2026-12-18-kiem-m8-080-v62-v73.md).
