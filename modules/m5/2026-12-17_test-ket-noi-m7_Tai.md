# Test cho xong kết nối M7 → M5 · 17/12/2026

Task của Tài · từ Toàn. Phần M5 của bước 5 phiếu YC-M7-004: M7 gửi bài video vào M5 trên .98, M5 đăng lên trang thử rồi báo kết quả về M7.

## Tới giờ đã có

- Code M5 đã vào `main` (`bab0bd45`, nằm trong `6a94b909`). Verifier độc lập chấm đạt; pipeline #179 chạy `ci-local-m5` trên main thành công.
- Bản thử YC-M5-002 của em đã gộp vào main qua MR 24. Pipeline #191 đã deploy .98 lúc 10:43: `m5-gateway-app-1` chạy `module5-gateway:6a94b909`, healthy.
- Trên .98, container M5 đã có `M5_M7_INBOUND_TOKEN`, `M5_M7_RESULT_TOKEN`, `M5_M7_CALLBACK_MODE=real`, `M7_BASE_URL=https://192.168.1.63:6700`. Tệp CA `/etc/m5/ca/ca-m5-cua.pem` đã có thêm gốc CA dev của M7.
- `M5_PAGE_PUBLISH_MODE` chưa đặt (mặc định mock), cờ quảng cáo và `M5_M7_DISPATCH_MODE` giữ nguyên.
- `GET /api/v1/m5/m7/channels`: không có chìa thì 401, có chìa M7 thì trả 17 kênh.
- Trong file sáng nay, việc 1, 2 và 4 anh đã làm. Còn việc 3 (dòng `M5_M7_INBOUND_TOKEN=` trong `.env.example`).
- Tới 10:50, `content_hub_record` trên .98 chưa có bài nào nguồn M7: chưa có lượt thử nào.

## Task của Tài

1. **Chọn trang thử và đặt vai `TEST_PAGE`.** Trên .98 hiện không trang nào mang vai `TEST_PAGE`. Seed (`src/admin/business-pages-seed.ts:35`) định "Ginsengfood - Quà Tặng Sức Khỏe" làm trang thử, nhưng trong `page_registry` của .98 trang này đang là `COMMERCE_HUB`. Khi `PRODUCTION_ENABLED` tắt, đăng thật chỉ được lên `TEST_PAGE` (`page-publishing.service.ts:319`, `content-hub.service.ts:712`), nên giờ trang nào cũng bị `PRODUCTION_OFF`. Em chọn một trang Facebook làm trang thử, báo anh tên trang rồi đặt vai trên màn danh mục trang. Nếu "Quà Tặng Sức Khỏe" giờ là trang bán chính thì chọn trang khác.
2. **Chạy lượt thử đăng giả (mock) phía M5**, khi bên M7 gửi bài đầu tiên:
   - Bài M7 phải qua bộ kiểm nội dung của M5 trước (câu Ssavigroup cuối bài, câu miễn trừ TPCN…), không đạt thì M7 nhận 422. Gặp 422 thì em đọc mã lỗi, báo anh để chuyển bên M7 sửa.
   - Bài đạt vào "Lịch đăng" ở trạng thái chờ duyệt: https://mkt.ginsengfood.vn/admin/lich-dang. Em duyệt bằng tài khoản ADMIN hoặc SUPER_ADMIN.
   - Duyệt xong bài đăng giả ngay (chỉ ghi lại phần chữ, không gọi Facebook, không tải video từ M7) rồi thành `PUBLISHED`.
   - Kiểm `m7Callback` của bài thành `SENT` (audit `M7_RESULT_SENT`): M5 đã gửi `PUBLISHED` về M7 qua EP-341, `external_ref` là mã bài M5. Ra `FAILED` thì báo anh kèm `lastCode`. Chú ý: M7 trả 404 khi cổng nhận kết quả của M7 còn tắt, và M5 không gửi lại với 404, chỉ gửi lại với 408, 429, 5xx.
3. **Xác nhận cổng deploy .98 không in bí mật.** Job `deploy-m56-staging-98` giờ in nguyên dòng cổng `/usr/local/libexec/m56/deploy98_gate.py` trả ra (START, MAIN…, BLOCKED <lý do> <bước>). Em là chủ script này: em xác nhận những dòng đó chỉ có SHA và tên bước, không có chìa hay đường dẫn tệp bí mật.
4. **Thêm dòng `M5_M7_INBOUND_TOKEN=`** vào `.env.example`, ngay dưới `M5_M7_RESULT_TOKEN=`.
5. **Chuẩn bị lượt đăng thật lên trang thử, chưa chạy:** chỉ làm khi anh cho phép riêng. Bật `M5_PAGE_PUBLISH_MODE=real` thì video M7 được M5 tải qua EP-352 (`src/content-hub/adapters/m7-media.ts`) rồi gửi multipart `source` lên `graph-video.facebook.com/{page}/videos` (`graph-page-publisher.ts`). Đường này chưa kiểm với Page thật. YouTube, Instagram và quảng cáo chưa lấy tệp từ M7.

## Em cần biết

- M7 gọi M5 ở `http://192.168.1.98:3000` (chỉ trong LAN). Bên M7 hiện vẫn tắt (`M7_M5__ADAPTER=mock`, `M7_M5RESULT__ENABLED=false`) vì đang sửa lỗi route video và mã SKU. M7 bật xong thì lượt thử mới bắt đầu.
- Trong `video_url`, host, cổng và đường dẫn phải trùng với `M7_BASE_URL` của M5, không thì M5 trả 400 `VIDEO_URL_NOT_M7`.
- Nợ nhẹ verifier ghi lại, không chặn: nếu `M7_BASE_URL` là http thì đường đăng video lên Page thật bị chặn, vì `optionalUrl` chỉ nhận https. M7 đang chạy https nên hiện không vướng.
