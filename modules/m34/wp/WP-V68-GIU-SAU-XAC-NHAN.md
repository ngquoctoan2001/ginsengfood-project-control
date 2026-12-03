# WP-V68 — Giữ hàng cho đơn đã xác nhận tới khi kho chốt/xuất (Sheet M3-242)

Trạng thái: XONG mã `9649794ad` 02/12, CHỜ verifier ở cổng + đẩy dev + lên .99 · Mức: Nguy hiểm (giữ hàng), verifier ở cổng CONG-NH-2 trước khi bật giữ hàng · Nền: `toandeptrai` = `dev` = `d8081422b`
Căn cứ: D-m34-170 (Toàn "Làm luôn"), trả lời m12 02/12 (hợp đồng `bbf480e` không có lệnh chốt cho M3; CONFIRMED do kho bấm khi soạn hàng; đã CONFIRMED thì không tự hết hạn), WP-48H.

## Brief (tóm tắt)
Việc định kỳ (quét xoay vòng, giới hạn số đơn mỗi lượt) cho đơn M3 đã xác nhận còn hàng đang giữ ở M12 (chưa CONFIRMED/ISSUED/RELEASED): đọc trạng thái; còn ALIVE và đã qua nửa thời gian kho cho thì gia hạn tới dài nhất kho cho; kho cắt hạn (CAPPED, trần 7 ngày) thì ghi log cảnh báo một lần, không hỏi lại; kho CONFIRMED/ISSUED hoặc đơn huỷ/kết thúc thì thôi. Chỉ chạy khi giữ hàng ở M12 bật. Không đụng hold chờ nhân viên của luồng gọi xác nhận (đã có `OrderIvrRecallService.keepStock`).
Phạm vi ghi: `OrderConfirmedStockKeeper.java` (mới) + adapter/port giữ hàng + port đọc sổ giữ hàng + `OpsCoreReservationServiceImpl` (nếu cần truy vấn) + test unit/Postgres + `docker-tests.txt` + `application.yml` (độ trễ việc định kỳ).

## Diễn biến
- 02/12 11:3x · khoá m34/WP-V68; giao coder.
- 02/12 ~12:4x · coder xong (thêm khoá 5 tệp: repository + JDBC + fakes + extend test + ledger Postgres test): `OrderConfirmedStockKeeper` (60 giây, 50 đơn/lượt, đơn CONFIRMED/PACKED/SHIPPING, bỏ qua đơn còn xác nhận + hold IVR mở); sửa `sendExtension` đọc nhầm kho CONFIRMED thành CAPPED. Tầng 1 206/206 (đỏ trước đúng chỗ), rộng 2266/0. Commit `9649794ad`; Sheet M3-242 Chờ review (Nguy hiểm). Chưa đẩy.

## Còn lại (cho verifier ở cổng)
- Chỉ mục riêng `(order_id) WHERE status='RESERVED'` cho sổ giữ hàng khi nhiều dòng cũ (cần migration; `shortcut:` trong mã).
- Hạn gia hạn lưu trong RAM: khởi động lại thì mỗi đơn gia hạn thêm một lần (vô hại).
- Rủi ro có sẵn: đơn huỷ đúng lúc đang gia hạn ⇒ M12 có thể tạo hold mới cho dòng vừa nhả, tự hết sau ≤ 26 giờ.

## Cổng CONG-NH-2 (02/12 13:3x)

Verifier độc lập ĐẠT (`9649794ad`, đột biến keeper + `sendExtension` chết). Nợ N5 (đơn nhiều dòng có một dòng hết thì thôi gia hạn cả đơn) ghi `shortcut:` trong `OrderConfirmedStockKeeper`; N6 thêm ca "một đơn lỗi không chặn cả lô" — `f92f88c1f`.
