# Task của Phúc · 14/12/2026 · từ Toàn

Em cập nhật cả web và backend M3 trên .99 để anh thử màn **Luật gọi** với M8. Phần này nối tiếp mục 1 anh gửi ngày 12/12.

## Bản anh đã kiểm

| Nơi kiểm | Kết quả |
|---|---|
| .99 | Cả web và backend đều chạy `7a4125c1e`. |
| GitLab công ty, nhánh `dev` | `39927f931`, thêm 14 commit so với bản đang chạy. Đã có điều kiện chỉ báo quà cho đơn thanh toán trực tuyến thành công. |
| Nhánh `toandeptrai` | Anh đã đẩy `fd986a104`. Bản này thêm nút **Tạo từ mẫu**, thông báo lỗi tiếng Việt và cập nhật hợp đồng M8 draft.53. Commit này chưa có trên `dev`. |

## Em làm giúp anh

- [ ] Lấy lại `dev` và `toandeptrai` từ GitLab công ty. Gộp phần của anh qua yêu cầu gộp vào `dev`, giữ các thay đổi mới của Tài. Khi anh kiểm, hai nhánh ghép được và không thêm migration so với bản .99. Mã nguồn bản .99 đã có V498 và V510.
- [ ] Khi bản ghép qua kiểm tra, cập nhật web và backend M3 cùng một bản trên .99. Giữ `APP_IVR_GIFT_NOTICE_ENABLED` tắt. Không thử với số khách.
- [ ] Kiểm cả hai dịch vụ chạy ổn, mở **Luật gọi** và kiểm nút **Tạo từ mẫu**. Gửi anh mã bản đang chạy của web và backend để anh đối chiếu với M8.

Phần tải mẫu và lưu bản nháp anh sẽ thử khi M8 đã lên đúng bản. Nếu thấy nút mà chưa lấy được mẫu, em báo anh kiểm phía M8. Chưa duyệt hay áp dụng luật mới.
