# Tin trả lời Tài · 01/12/2026 · làm Tech Provider để AI trả lời Messenger (ĐÃ GỬI — Toàn báo 01/12 12:51)

Nguồn: tin Tài 01/12 sáng (thử bằng tài khoản không vai trò: nhận bình luận + tin nhắn được, trả lời riêng bình luận được, Page trả lời tin Messenger lỗi #10,
xin xét duyệt `pages_messaging` thì Meta đòi Tech Provider). Toàn chốt 01/12 12:36 → **D-m5-071** (thay D-m5-069): bỏ hướng A vì không có CSKH trả lời tay,
làm Tech Provider chuẩn chỉnh từ hôm nay. Tài liệu Meta ghi Page của chính mình không cần xét duyệt app, nên lỗi #10 được kiểm trong ngày trước bước bấm đăng ký.

## Tin Zalo

```text
Tài ơi, anh chốt làm Tech Provider luôn nha, mình không có CSKH để trả lời tay nên hướng A bỏ. Em làm chuẩn chỉnh từ hôm nay cho AI trả lời được Messenger với khách.
Thứ tự vầy: sáng nay em gửi anh nguyên văn cái lỗi #10 trước. Tài liệu Meta ghi là Page của chính mình thì khỏi xét duyệt, nên coi thử có phải do khung 24 giờ hay cấu hình không, phải thì sửa là xong, khỏi đăng ký.
Còn đúng là Meta bắt buộc thì em bấm đăng ký liền trong ngày, rồi làm tiếp xác minh doanh nghiệp, nộp xét duyệt quyền gửi tin, xác minh với Meta. Ô nào khai thì khai đúng sự thật nha, app mình chỉ dùng cho Page công ty; gặp ô nào bắt khai sai thì dừng báo anh.
Trong lúc chờ Meta duyệt thì AI chỉ chat với người có vai trò trên app, khách thật vẫn chờ anh duyệt. Mấy bước Meta em cứ tự làm như anh giao hôm trước, không cần hỏi từng bước. Chi tiết anh để trong file nghen.
```

## Tệp kèm — `2026-12-01_lead_m5-tech-provider.md`

```markdown
Gửi Tài · 01/12/2026 · từ Toàn
Việc: làm đủ đường Meta để AI M4 trả lời tin Messenger của khách: Tech Provider + Advanced Access pages_messaging. Quyết định D-m5-071 (thay D-m5-069).
Vì sao: thử 01/12 bằng tài khoản không vai trò: nhận bình luận + tin nhắn được, trả lời riêng bình luận được, Page trả lời tin Messenger lỗi #10;
không có CSKH để trả lời tay nên hướng A (chỉ người trả lời trong Messenger) không dùng được.

Cần làm, theo thứ tự, bắt đầu hôm nay:
1. (Vài giờ, trước bước không huỷ được) Gửi Toàn nguyên văn lỗi #10: message, code, error_subcode, fbtrace_id, thời điểm gửi, lúc khách nhắn tin.
   Kiểm 4 chỗ: khách đã nhắn trước và còn trong 24 giờ chưa (subcode 2018278 là lỗi khung giờ); gửi có messaging_type RESPONSE không;
   token Page có pages_messaging không; private reply gửi được mà tin thường bị chặn thì khác nhau ở endpoint/tham số nào.
   Tài liệu Meta (Messenger Platform overview, mục Before you begin) ghi App Review "Not required if you only send and receive messages for your own Facebook Page".
   Nếu lỗi là do khung giờ/cấu hình → sửa, gửi thử lại cho tài khoản không vai trò, đạt thì KHÔNG đăng ký Tech Provider, báo Toàn.
2. Nếu xác nhận Meta bắt buộc Advanced Access qua Tech Provider → đăng ký Tech Provider ngay trong ngày trên tài khoản doanh nghiệp Ssavigroup
   (đọc và chụp điều khoản trước khi bấm; bật xác thực 2 lớp cho người quản trị).
3. Xác minh doanh nghiệp (Business Verification) nếu chưa có: giấy đăng ký kinh doanh, tên miền ginsengfood.vn, số điện thoại/mail công ty.
4. Nộp App Review xin Advanced Access pages_messaging (và quyền còn thiếu cho luồng bình luận → tin riêng → tư vấn): mô tả đúng luồng, video quay màn hình,
   URL chính sách mkt.ginsengfood.vn/policy/, tài khoản thử cho Meta. Bị từ chối thì tự sửa và nộp lại.
5. Xác minh truy cập (Access Verification) của Meta sau khi app được duyệt.
6. Mọi ô khai đúng sự thật: app chỉ dùng cho Page của công ty. Ô nào buộc khai "phục vụ doanh nghiệp khác" hay khai sai → dừng, gửi ảnh cho Toàn.
7. Trong lúc chờ: AI Messenger chỉ với người có vai trò trên app; trả lời khách thật vẫn chờ Toàn duyệt (D-lead-066). Ghi DL thay DL của D-m5-069.
Xong khi: tài khoản không vai trò nhắn Page → M4 trả lời được qua M5 (ảnh/log đã che); Meta duyệt Advanced Access pages_messaging (biên nhận).
Hạn: bước 1 trong sáng 01/12; nộp App Review trong 01–02/12 · báo lại bằng: tin + dòng Sheet M5-102.
```
