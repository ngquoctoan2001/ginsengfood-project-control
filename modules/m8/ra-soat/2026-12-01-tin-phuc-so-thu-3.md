# Tin nhắn Toàn gửi Phúc — thêm một số thử vào dòng OTP_TEST_PHONES trên .99 (01/12)

Tin (dán Zalo):

> Phúc ơi, anh thêm một số thử nữa để test gọi thật M8. Em thay dòng số thử trên .99 bằng dòng mới anh gửi riêng ngay sau tin này, rồi tạo lại backend và báo anh một tiếng nha. Chi tiết anh để trong file.

Gửi riêng ngay sau tin (không dán nhóm): nội dung dòng `OTP_TEST_PHONES=...` trong tệp
`modules/m8/ra-soat/kich-ban-99-0112/OTP_TEST_PHONES-moi.txt` (tệp không vào git; 3 cặp: 2 cặp cũ giữ nguyên + 1 cặp mới, cùng Gmail của Toàn).

## Chi tiết (gửi kèm)

- Máy: .99, `/data/ginsengfood-business-platform`, tệp `.env` của backend.
- **Thay** dòng `OTP_TEST_PHONES=...` hiện có bằng dòng mới (không thêm dòng thứ hai). Định dạng không đổi: `<sha256 số E.164>:<email>` cách nhau dấu phẩy.
- Giữ nguyên: `OTP_REQUEST_LIMIT_PER_TARGET_DAILY=50` và tệp phụ `compose.otp-gioi-han-thu.yml`, `APP_IVR_INTEGRATION_ENABLED=true`,
  `IVR_RULES_MODE_24_7=M8_RULES`, `IVR_RULES_MODE_GOLDEN_HOUR=M8_RULES`, `OTP_SMS_EXPOSE_MOCK_CODE=false`.
- Tạo lại `be`, chờ healthy. Kiểm: lần xin mã đầu với số mới, log `be` có `OTP_TEST_PHONES_ACTIVE pairs=3`.
- Lùi: dán lại dòng cũ (2 cặp), tạo lại `be`. Khi xong đợt thử: gỡ cả dòng số thử và giới hạn OTP tạm như đã hẹn.
