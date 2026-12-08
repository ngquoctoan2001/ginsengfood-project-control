# WP-UI5 — Trang truy xuất cho khách

Trạng thái: **XONG phần mã** · Mức: Thường · Quyết định: D-m12-195 · Nguồn: mục B trong `ra-soat/2026-12-07-ui/app-xuong-truy-xuat.md` và phần xem thật trong [bản rà](../ra-soat/2026-12-07-ra-soat-ui-toan-dien.md)

## Phạm vi
- **B2:** lô quá hạn đổi sang chip đỏ.
- **B3:** khối liên hệ đọc từ cấu hình sửa được trên admin. Chưa điền thì ẩn; phiên không tự điền số.
- **B4–B11:**
  - đưa thẻ lô lên trước trên điện thoại;
  - ngày không tràn ô;
  - ảnh lỗi có ảnh thay thế;
  - video không tải trước;
  - máy quét không báo trùng câu;
  - thêm thẻ og;
  - chữ tối thiểu 12px;
  - ẩn dòng gợi ý cài app.
- **Phần xem thật:**
  - ngày NSX lệch với ngày công đoạn và mã lô: tìm nguồn, nếu là lỗi logic thì sửa;
  - đổi tên mục "Định vị sản phẩm";
  - nhãn video trùng và lộ mã;
  - "Ảnh minh hoạ" chỉ ghi một lần mỗi khối.
- **B1 lô thu hồi:** Toàn duyệt triển khai theo D-m12-200, chuyển sang [WP-CANH-BAO-THU-HOI](WP-CANH-BAO-THU-HOI.md). Ngày sản xuất theo [WP-NSX-TEM-QR](WP-NSX-TEM-QR.md).
- **Không làm:** B12 (manifest, phiên khác đang làm icon).

## Nhật ký
- 07/12 15:2x mở gói, giao coder.
- 16:xx `b8f46733c`: B2, B4–B11, nhãn "Đặc điểm sản phẩm", nhãn video trùng bỏ/đánh số, "Ảnh minh hoạ" một lần mỗi khối; luật B1 ghi "chờ chú Dũng duyệt".
- 16:xx `11b3d9626` (UI5b): 3 khoá `public_trace.contact.*` ở Cấu hình vận hành (không mặc định), API ẩn danh `GET /api/v1/public/trace-contact`, chân trang chủ/kết quả/không tìm thấy/lỗi tra cứu hiện kênh đã nhập.
- NSX lệch: NSX = ngày tạo mẻ (giống tem hộp), ngày công đoạn = ngày hoàn thành thật, số trong mã lô = ngày dự kiến của lệnh. Chọn ngày nào là luật nghiệp vụ → hỏi chú Dũng.
- Còn hở: tiêu đề ảnh/video do người nhập có mã nội bộ ("A1") vẫn hiện; sửa trên admin kho ảnh. Ảnh xem trước og chờ logo.
