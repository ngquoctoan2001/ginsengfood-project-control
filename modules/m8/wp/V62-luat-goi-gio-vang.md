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

## Bước kế tiếp

Tách cách chọn khung cuộc đầu và lượt gọi lại trong lượt được giao, rồi mô phỏng các ca V62 trước khi duyệt cấu hình.
