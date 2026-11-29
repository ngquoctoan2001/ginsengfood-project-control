# Đề xuất: đặt đơn thử bằng 2 số thử, M8 gọi thật vào máy mình (28/11, D-m8-171)

Trạng thái: **ĐỀ XUẤT, chờ Toàn duyệt** (m8.161–163). Soạn 28/11 16:0x, phiên m8, có ý kiến phiên m34.
Hai số thử (một MobiFone, một Viettel) **chỉ đặt trong cấu hình trên .99**, không ghi vào repo hay sổ (Project Control là repo công khai).

## Mục tiêu

Toàn đặt đơn trên ginsengfood.vn bằng một số thử. M3 có bằng chứng số, gửi việc sang M8, M8 gọi thật vào máy, Toàn bấm 1 hoặc 0, đơn đổi trạng thái.
Chỉ tạm, tới khi có brandname SMS OTP. Luồng của mọi số khác giữ như hiện nay.

## Hiện trạng từng lớp

| Lớp | Hiện trạng (đọc mã và sổ 28/11) | Cần |
|---|---|---|
| M3 cấp bằng chứng số | Khách mới xác minh bằng OTP qua email, nên chỉ có bằng chứng email. Bộ tra liên hệ IVR bỏ qua bằng chứng đó, M3 không gửi việc sang M8 | Cách cấp bằng chứng số cho **riêng 2 số thử** |
| M8 nhận việc, luật gọi | Đã chạy: MOCK, 2 luật ACTIVE, trần đã đặt, lịch gọi bật | Không cần thêm |
| M8 gọi thật | Đang MOCK. Có 3 chốt:<br>- gọi thật và callback về M3 loại trừ nhau (`ginsengfood-ivr/src/Ivr.Infrastructure/Callbacks/CallbackDeliveryOptions.cs:104-117`, W-0006);<br>- chế độ sandbox M3 buộc MOCK (`Configuration/IvrOptionsValidator.cs:56-64`);<br>- không định tuyến theo số | WP **01D**: chế độ "gọi thật chỉ cho danh sách số thử" |
| Tổng đài .64 | Asterisk 22.11, **chưa cài trunk MobiFone**: 0 endpoint, chưa luật RTP (sổ 20/11, `TRANG_THAI.md`, `wp/M8-WP02I.md`). Chỉ có bản soạn `deploy/telephony-vm/l35/carrier.pjsip.prepared.txt` | Trunk đã gọi thành công 23/10 qua cửa sổ L35 tự đóng (tự gỡ sau cuộc gọi). Cần trunk thường trực: phiếu [M8-TRUNK64](M8-TRUNK64.md); Toàn gõ sudo .64, Anh Tuấn kiểm NAT router |

## Phần M3: m34 viết, Phúc lên .99 (D-lead-060)

**A. Số thử ghép email (đề xuất).**
- **Bật/tắt:** biến môi trường mới (tên đề xuất `OTP_TEST_PHONES`), giá trị là các cặp số:email, chỉ nằm trong `.env` của .99. Rỗng thì tắt (mặc định).
- **Với số trong danh sách:**
  - OTP gửi tới email ghép sẵn, không gửi tới email người nhập.
  - Bước xác nhận tạo bằng chứng kiểu PHONE, với provider riêng: không dùng `PHONE_VIA_EMAIL`, vì `IdentityCheckpointServiceImpl.java:588-592` coi provider đó là chỉ email.
  - Từ đó các bước có sẵn tự chạy: frontend gửi `verifiedPhoneProofRef` (`CheckoutPage.tsx:667-668`), registrar tạo liên hệ PHONE_CALL, cầu IVR cho qua, việc sang M8.
- **Số khác:** y như hiện nay. `OTP_SMS_EXPOSE_MOCK_CODE` vẫn false, `SeedFlagsGuard` không bị đụng.
- **Tệp:**
  - `back-end/.../customer/service/impl/CustomerIdentityOtpServiceImpl.java` (:199-205, :436-443, :676);
  - `customer/config/IdentityOtpProperties.java`, `application.yml`;
  - `deploy/m34/compose.yml` + `env.mau`;
  - test `CustomerIdentityOtpPhoneEmailFallbackTest`.
- **Tiêu chí đạt** (m34 soát với mã 28/11; thiếu bất kỳ điều kiện nào thì preview vẫn 409):
  - Bằng chứng của số thử có `channel_type=PHONE`, `verification_method` thuộc nhóm phone (`PHONE_OTP`/`SMS_OTP`). Đổi riêng `provider` không đủ, vì `boundPhoneProof` ở `CustomerIvrContactQueryServiceImpl.java` (≈:108-136) lọc theo cả hai cột. Ngoài ra bằng chứng phải có `verified_at`, còn hạn, có `policy_version_id` và `evidence_payload_hash`.
  - `proof_ref` không bắt đầu bằng `email:` (`OrderIvrTaskAssembler.java:289`).
  - Registrar tạo được dòng `customer_contact_channels` PHONE_CALL (`is_verified=true`, `ELIGIBLE`), qua `CustomerIvrCheckoutContactJdbcRepository` ≈:40-95. Điều kiện: chính sách CUSTOMER_IDENTITY_POLICY GLOBAL đang PUBLISHED, không có dấu chặn (suppression). Thiếu dòng này thì bị ném `CALLER_RESTRICTION_UNKNOWN` (`OrderIvrTaskAssembler.java:100-102`).
  - Biến lưu **băm sha256 của số** ghép với email (`<băm số>:<email>`), không lưu số thô.
  - Test: số thử qua được preview và tạo việc M8; số khác vẫn đi đường email như cũ (hoặc nhánh B).
- **Mức:** Nguy hiểm (xác minh danh tính), có verifier ở cổng. Công nửa ngày kèm test. Làm cùng sóng với B (khách chỉ có email đi tuyến nhân viên), khác tệp. Số thử có bằng chứng phone nên không rơi vào nhánh B.
- **Gỡ:** xoá biến khỏi `.env` khi có brandname.

**B. Mã OTP hiện trên màn hình, chỉ cho 2 số.**
- Cùng tệp với A, nhưng dùng SMS giả và trả mã trong API cho số trong danh sách.
- Nhanh hơn A một chút. Đổi lại, ai biết 2 số cũng thấy mã và đặt được đơn gọi vào máy mình.

**C. Gói khách dev hoặc chèn dữ liệu tay (m34 nêu đầu tiên).**
- Gói `dev-customer` hiện **không qua được**. Gói ghi băm dạng `sha256:<hex>` (`DevCustomerPackServiceImpl.java:148`), còn bộ tra so với hex thuần (`CustomerIvrContactQueryServiceImpl.java:54,126`), nên bằng chứng bị loại.
- Gói chỉ tạo 1 khách, và muốn nạp phải bật seed mẫu (đụng D-m34-129). Vậy vẫn phải sửa mã và build lại ảnh.
- Chèn SQL tay thì nhiều bảng: khách, tài khoản, địa chỉ, bằng chứng, liên hệ. Chỉ Phúc chạy được trên .99, dễ sót cột.

## Phần M8 và tổng đài: WP 01D (đã có trong `SAN_SANG.md`, ước 8–10 giờ)

**Mã M8** (Nguy hiểm, có verifier):
1. Chế độ "thử nội bộ" trên .99:
   - Vẫn chạy sandbox M3 và vẫn gửi callback về M3.
   - Chỉ quay thật qua .64 khi số nằm trong danh sách thử. Danh sách lưu dấu HMAC, không lưu số rõ, dựng bằng `tools/ops/production-pilot-list.mjs` có sẵn.
   - Số ngoài danh sách không quay: `dial_evidence = NO_DIAL_FINAL`, đơn vào thẳng hàng chờ nhân viên.
   - `REAL_CUSTOMER_CALL_ALLOWED` vẫn NO.
2. Nới đúng các chốt đang cấm cách kết hợp này:
   - `IvrOptionsValidator.cs:56-64`;
   - `CallbackDeliveryOptions.cs:104-117`;
   - `FeatureFlagGuardrails.cs:57-64` (dev/staging buộc bật kill-switch);
   - `TaskIntakeService.cs:1466` (số chỉ lưu ở PRODUCTION_REAL);
   - hàng kênh `ivr_sim_channels` cho chế độ này.
3. Giữ nguyên đường ngắt khẩn: kill-switch, `lan-thu.sh tat-lich`.

**Tổng đài:**
- Cài trunk MobiFone thường trực và luật RTP (phiếu [M8-TRUNK64](M8-TRUNK64.md)). Tham số đã có trong repo từ cuộc 23/10. Toàn gõ sudo trên .64 (D-m8-122), Anh Tuấn kiểm NAT router.
- Chỉ có một trunk MobiFone. Số Viettel sẽ đi liên mạng qua trunk này. Nếu MobiFone chưa mở liên mạng vì thiếu brandname thì cuộc Viettel thất bại. Đó là kết quả cần biết, M8 ghi lại mã lỗi.

**Thử nhà mạng trước, ngoài M8** (tuỳ chọn, rẻ):
- Chạy `deploy/telephony-vm/l35/carrier_window.py` trên .64, mỗi số một cuộc.
- Biết ngay trunk gọi ra được không và Viettel có qua không, trước khi ráp với M8.

Gọi thật tới nhà mạng tốn cước, nên **mỗi lượt gọi thật cần Toàn nói rõ cho đúng lượt đó** (`CLAUDE.md` §4).

## Thứ tự đề xuất

1. **28/11 tối – 29/11:**
   - m34 viết A cùng B, có verifier; Phúc lên .99 và đặt biến số thử.
   - m8 viết phần mã 01D. Phần này không cần trunk mới viết và kiểm được: kiểm bằng MOCK và lab.
2. **Khi TRUNK64 xong mã:** Toàn gõ sudo áp trunk lên .64 (khung H64 hoặc khung riêng), Anh Tuấn kiểm NAT trước.
3. **Toàn đặt đơn bằng số thử:**
   - Trước khi trunk xong vẫn MOCK: không nghe máy thì đơn vào hàng chờ nhân viên.
   - Trunk xong và 01D lên .99 thì M8 gọi thật vào máy, Toàn bấm 1/0.

Hạn 30/11 vẫn là bản MOCK (D-m8-167). Gọi thật vào số thử thuộc 01D; kịp hay không tùy trunk MobiFone.
