# Tin nhắn Toàn gửi Phúc — nâng giới hạn mã OTP trên .99 (01/12)

Tin (dán Zalo):

> Phúc ơi, anh đang test gọi thật M8 bằng số thử, mà số đó xin mã OTP hôm nay chạm giới hạn 10 mã một ngày rồi nên đặt đơn không được. Em nâng giới hạn số mã mỗi ngày trên .99 lên giúp anh nha, xong khởi động lại backend rồi báo anh một tiếng hen. Chi tiết anh để trong file.

## Chi tiết (gửi kèm)

- Máy: .99, thư mục `/data/ginsengfood-business-platform`, tệp `.env` của backend.
- Thêm dòng: `OTP_REQUEST_LIMIT_PER_TARGET_DAILY=50` (mặc định trong `application.yml` là 10 mã/24 giờ cho mỗi địa chỉ nhận). Giữ nguyên `OTP_REQUEST_LIMIT_PER_TARGET_HOURLY` (5) và các dòng khác.
- Giữ nguyên `OTP_TEST_PHONES`, `APP_IVR_INTEGRATION_ENABLED=true`, `IVR_RULES_MODE_24_7=M8_RULES`, `IVR_RULES_MODE_GOLDEN_HOUR=M8_RULES`, `OTP_SMS_EXPOSE_MOCK_CODE=false`.
- Tạo lại `be`, chờ healthy. Lúc đặt đơn bằng số thử, M3 sẽ hết trả `429 OTP_REQUEST_RATE_LIMITED`.
- Lùi: bỏ dòng vừa thêm, tạo lại `be`. Khi xong đợt thử gọi thật, Toàn báo để gỡ dòng này cùng dòng số thử.
