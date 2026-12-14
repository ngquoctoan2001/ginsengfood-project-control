# Việc đã làm cho tám phiếu hỗ trợ ngày 14/12/2026

Nguyễn Quốc Toàn · Giờ Việt Nam · Quy tắc làm việc v2.1, mục A8. [Sổ quyết định](../QUYET_DINH.md).

## Đã trình phần của Toàn

- [001 · Quyền GitLab](2026-12-14-yc-toan-001.md). Lúc 16:51, gói quyền trên .66 còn chờ nhận. (Máy chú nhận trước 11:11:58 ngày 15/12, sau đó kiểm quyền, hai lớp chặn đẩy thẳng và một yêu cầu gộp đủ điều kiện.)
- 003 · Giữ lịch tự động 18:00 và 03:00 theo D-lead-107. (Máy Toàn chạy dự phòng. Đã gửi lý do giữ và cách đối chiếu phiên bản để hai đường không ghi đè nhau.)
- 004 · Lịch gf-ci-cache.timer trên .66 đã bật lúc 05:30. (Giữ mục còn dùng, mới dùng trong 7 ngày, không xác định rõ hoặc không thuộc phạm vi. Tối đa 5 mục cũ của runner mỗi lượt.)
- [005 · Thử trước khi gộp](2026-12-14-yc-toan-005.md). Đã cấp đường thử cho bốn kho. (AI máy chú viết bước chạy trong từng kho, kiểm quyền, sao lưu, đối chiếu bản chạy và ghi kết quả. Chưa nghiệm thu lượt triển khai từ nhánh thử.)

## Kết quả trên máy Toàn và máy .66

| Giờ | M1–M2 | M8 | M7 |
|---|---|---|---|
| 12/12 18:00 | d13a82e, đã đẩy, GitLab lỗi tạo lượt kiểm | ab03ef7, dừng khi quét an toàn | df318e5, đã đẩy tài liệu, bỏ qua triển khai |
| 13/12 03:00 | d13a82e, không đẩy, GitLab vẫn lỗi | ab03ef7, dừng khi quét an toàn | df318e5, không đẩy, chỉ đổi tài liệu |

- Hai lượt sau chưa có đủ kết quả. (13/12 có ghi khởi động lúc 18:15, 14/12 lúc 03:00 chưa thấy biên nhận. Không chạy bù.)
- Máy .66 lúc 16:41 ngày 14/12 còn trống 80 GiB trên 275 GiB ở /data. (Chế độ báo cáo kiểm 31 mục, 19 đủ điều kiện, không xóa. Chưa có lượt tự động đầu tiên.)
- Codex trên máy Toàn đã bật kiểm lúc 06:10 mỗi ngày. (Đọc trạng thái lịch và nhật ký dịch vụ. Báo riêng cho Toàn khi lỗi, máy bận, thiếu kết quả hoặc không đọc được. Máy Toàn cần hoạt động và kết nối mạng.)

## Giữ nháp vì còn việc cần người phụ trách

- 002 · Đã xác nhận quyền sửa thư mục chung cho Toàn và đổi tên người dùng Word thành Nguyễn Quốc Toàn. (Thử lưu cho thấy đúng tên ở người tạo và người sửa cuối. Chưa xác nhận được tài khoản ổ chung, quyền ghi và tên Word trên máy của Phúc và Tài.)
- 006 · Toàn xác nhận xưởng thử, giữ dữ liệu và phạm vi Internet. (Vẫn bảo vệ tài khoản và thông tin thực tế. Chờ anh Tuấn xác nhận. Bản sao cơ sở dữ liệu ngày 13/12 22:00 đã khôi phục thử trên máy tách mạng, 230 bảng và 187 lần cập nhật cấu trúc.)
- 006 · 16:45 đã lưu kho bằng chứng đang dùng trên máy Toàn, trong thư mục riêng chỉ chủ máy và hệ thống truy cập. (1.082 tệp, 234.523.922 byte, cả 1.082 có dấu nhận dạng tệp mã hóa. Mã SHA-256 của gói khớp nguồn trước và sau. Chưa thử giải mã. Không đọc hoặc chép khóa. Toàn tự cất khóa riêng và ghi nhận nơi giữ.)
- 007 · Lúc 16:46 hệ điều hành .98 thấy 4,4 GiB RAM, cần trên 8 GB. (Nhờ anh Tuấn xác nhận ngày giờ và nơi giữ bản chụp toàn máy .99, chỗ lưu cho Phúc, khả năng nâng bộ nhớ và mốc dựng máy sạch. D-lead-099 gác kho ngoài máy tới trước vận hành. Chưa cần nới .66 khi chưa đo đủ tải.)
- 008 · Đã tạo tài khoản dịch vụ chỉ dành cho M7 trong dự án Google Cloud của công ty. (Địa chỉ có trong phiếu nháp. Tài khoản bật, không cấp vai trò dự án, không tạo khóa. Chú chia sẻ bốn thư mục cho người xem theo YC-CHU-004. Còn xác thực, kết nối và kiểm nhập thực tế.)
- 008 · Còn SIM thử, số hiện và cước, cổng 80, người giữ tên miền cũ và nhạc. (Không gọi khách hoặc mua eSIM. Đã có nhắc chứng chỉ vào 11/01 và 26/04/2027. Chú chọn nguồn nhạc, anh Tuấn phối hợp cổng vào.)

## Bàn giao

- Hệ thống nhận nội dung cập nhật của 001 và 005 tại `68fbef1`, nhận 003 và 004 tại `c65bf84` ở kho quản lý. (Đây là lần trình đầu của 003 và 004. Tất cả giữ nguyên phần quyết định của chú.)
- D-lead-124 yêu cầu giải thích trong ngoặc từng dòng Toàn ghi. (Giữ nội dung đã giao, bản gốc và một tệp trình theo ngày. Máy quản lý sinh lại Word từ văn bản có thể bỏ màu và dấu sửa. Khi đó AI máy chú cần bảo toàn phần đánh dấu khi xuất Word.)
- Bốn nháp và tin nhắn chưa gửi ở thư mục Chờ xử lý trong Documents của Toàn. (Đợi phần người phụ trách làm xong mới trình. Không chuyển nội dung nhạy cảm hoặc bản sao dữ liệu vào kho công khai.)
