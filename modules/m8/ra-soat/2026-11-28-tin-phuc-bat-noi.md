# Tin gửi Phúc — bật nối M3 → M8 cùng luật gọi mới trên .99 (28/11, D-m34-135)

Toàn tự gửi. Soạn 28/11/2026 (phiên m8), theo phiếu `modules/m34/wp/LUOT-99.md` mục 10. Phần (b) gửi kèm cho Phúc.

## (a) Tin Zalo

```text
Phúc ơi, chiều nay trong lượt lên máy .99 em bật nối đơn bán hàng sang tổng đài IVR với luật gọi mới giúp anh nha, làm việc này sau cùng của lượt.
Bên tổng đài anh làm xong hết rồi: luật gọi 24/7 với Giờ Vàng đã áp dụng, trần gọi đã đặt, tổng đài vẫn chạy giả lập, không gọi khách thật đâu.
Em chỉ đổi cờ bên bán hàng rồi chạy lại backend, xong nhắn anh liền để anh bật lịch gọi, rồi mình đặt 2 đơn thử chung nghen.
Chi tiết anh để trong file kèm theo, em coi rồi làm luôn nha.
```

## (b) Tệp kèm

```markdown
Gửi Phúc · 28/11/2026 · từ Toàn
Việc: bật nối M3 → M8 cùng luật gọi mới (M8_RULES) trên .99, làm SAU CÙNG trong lượt chiều 28/11 (mục 10 phiếu LUOT-99).

Vì sao làm được rồi:
- Phía M8 xong hết (28/11): nhận đơn theo luật + muối số điện thoại; giả lập mặc định "không nghe máy" (đơn sẽ hết lượt gọi rồi vào hàng chờ nhân viên, không tự xác nhận); ngân sách ngày bật, trần 1000 cuộc / 60000 giây mỗi ngày; 2 bảng luật ĐANG ÁP DỤNG: Giờ Vàng bản 1 (2 cuộc, phút 0 và 2,5) và 24/7 bản 2 (3 cuộc, phút 0, 7,5, 14,5). Lịch gọi M8 vẫn TẮT, gọi khách thật = NO.
- M8 đã lên bản 386cd917 (có dial_evidence, hợp đồng draft.52); chìa tầng nguy hiểm M3 ↔ M8 đã khớp. Em KHÔNG phải đổi gì phía M8 hay chìa.
- Cổng Nguy hiểm luật gọi phía M3 ĐẠT (T2 đã sửa, nằm trong bản dev em lên chiều nay).
- Quyền IVR cho tài khoản anh (toan.it) đã gán xong bằng tài khoản System Administrator: em KHÔNG cần làm mục 12 phần quyền của anh.

Cần làm (trong /data/ginsengfood-business-platform):
1. Sao lưu: cp .env .env.truoc-noi-m8-2811
2. Thêm MỘT lớp cuối vào COMPOSE_FILE (giống lớp compose.ivr-thu.yml hôm 27/11), đặt cho be:
   APP_IVR_INTEGRATION_ENABLED=true
   IVR_RULES_MODE_24_7=M8_RULES
   IVR_RULES_MODE_GOLDEN_HOUR=M8_RULES
   GIỮ: APP_IVR_DISPATCH_POLICY_ENABLED=false, APP_IVR_QUOTA_EVIDENCE_ENABLED=false, APP_IVR_QUOTA_MODE=MOCK,
        OTP_SMS_EXPOSE_MOCK_CODE=false; HOLD_CEILING=PT48H, WATCHDOG_GRACE=PT5M, WAITING_WARN_AFTER=PT24H (mặc định).
   Đặt hai cờ IVR_RULES_MODE_* cùng lần với cờ nối (một lần up). KHÔNG dùng nguyên compose.m8-that.yml (nó bật OTP_SMS_EXPOSE_MOCK_CODE=true).
3. docker compose up -d --no-build --wait (chỉ be đổi); chờ healthy.
4. Kiểm: /api/health/ready 200; log be khởi động không lỗi cấu hình ivr-rules / ivr-integration.
5. Nhắn Toàn "đã bật nối" + giờ. Phiên m8 bật lịch gọi M8 NGAY sau đó (không bật lịch khi M3 còn LEGACY_V4).

Kiểm chung sau khi m8 bật lịch (Toàn đặt đơn, em và m8 theo dõi):
- Đơn COD thử 1 → M8 nhận việc → giả lập không nghe → hết lượt gọi (24/7: khoảng 15 phút; Giờ Vàng: khoảng 3 phút) → đơn hiện trong hàng chờ nhân viên ở Quản trị đơn hàng → nhân viên bấm Xác nhận.
- Đơn COD thử 2 → tương tự → nhân viên bấm Không xác nhận (huỷ).
- Không đơn nào tự sang "Đã xác nhận".

Đường lùi: gỡ lớp vừa thêm khỏi COMPOSE_FILE (hoặc chép lại .env.truoc-noi-m8-2811) rồi docker compose up -d --no-build --wait; báo Toàn để m8 tắt lịch gọi.

Xong khi: be healthy với 3 cờ trên, Toàn nhận tin "đã bật nối".
Hạn: chiều 28/11, sau các việc khác của lượt · báo lại bằng: tin Zalo cho Toàn (giờ bật).
```
