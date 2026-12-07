# WP-UI6 — App xưởng tinh chỉnh

Trạng thái: **XONG phần mã** · Mức: Thường · Quyết định: D-m12-191 · Nguồn: mục A trong `ra-soat/2026-12-07-ui/app-xuong-truy-xuat.md`

## Phạm vi
- **A2:** màn chi tiết việc không tải lại toàn bộ khi kiểm phiên.
- **A3:** dòng lựa chọn cao ≥ 44px.
- **A4:** chữ ô nhập 16px.
- **A6:** nút đèn và rung khi quét; hướng dẫn bật lại quyền camera.
- **A7:** nhãn việc làm được không trông như nút.
- **A9:** tự làm mới "Việc của tôi" khi quay lại app hoặc có mạng lại.
- **A10:** thẻ việc hiện tên hàng, số lượng, công đoạn.
- **A11:** tệp tĩnh có mã băm dùng bản đã lưu trước.
- **A12:** báo "có bản mới".
- **A13:** 4 ô số còn lại.
- **A14:** bỏ chữ online/offline.
- **A16:** bỏ tự đặt con trỏ ở ô Mã.

## Nhật ký
- 07/12 15:2x mở gói, giao coder.
- 16:xx `22ae4bffa`: 12/13 mục. A10 bỏ: API danh sách việc chưa có tên hàng/số lượng/công đoạn (cần gói backend thêm trường `subtitle`).
- Rủi ro chưa thử máy thật: đèn/rung Android; SW mới chờ người bấm "Tải lại" (dải "Có bản mới").
