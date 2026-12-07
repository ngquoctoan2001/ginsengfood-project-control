# WP-UI1 — Nối luồng xưởng trên admin-web

Trạng thái: **XONG phần mã** (`0ec5f3093`) · Mức: Thường (D-lead-064) · Quyết định: D-m12-190 (m12.291) · Nguồn: [bản rà 07/12](../ra-soat/2026-12-07-ra-soat-ui-toan-dien.md), mục C trong `ra-soat/2026-12-07-ui/app-xuong-truy-xuat.md`

## Mục tiêu
Người xưởng đi đúng chuỗi WP-ME2 mà không phải tự tìm màn kế. Chuỗi: PHIẾU 01 → bảng nhu cầu → MRP → lệnh sản xuất → xuất NL → KCS → FRM-21 → phát hành mẻ → FRM-22.
Mỗi bước xong có nút sang bước sau, lọc sẵn đúng mẻ hoặc phiếu. Nút bị khoá phải nói lý do. Không lộ mã hệ thống.

## Phạm vi
C1–C7, C10–C13, cùng 1.2 (nút "Từ chối" ở `QcReleaseScreens.tsx`). C8 (gửi duyệt hàng loạt) và C9 (đổi tên menu) để sau.
C7: khoá nút "In lệnh SX" và ghi lý do bằng tiếng Việt; không làm phần in ở backend.

## Đạt khi
- Mỗi lối mới có test: nút hiện đúng lúc, liên kết đúng route và tham số.
- Vitest lọc các tệp đổi xanh, typecheck admin 0 lỗi, kiểm tĩnh UI không thêm đỏ.
- Phiên chính đã đọc diff.

## Nhật ký
- 07/12 13:3x mở gói, giao coder.
- 07/12 14:1x xong, commit `0ec5f3093` (Sheet M12-149). C1–C7, C10–C13, 1.2. Vitest vùng gói 229/229, typecheck đạt. C6 giữ luật khoá MRP (PUI-0311-C02), chỉ hiện lý do. C12 Sổ QR/Hàng đợi in chưa lọc theo mẻ vì màn đích chưa có bộ lọc. Nút sang phiếu con dùng mẫu `<Link><Button>` có sẵn trong repo. Chưa bấm thử trên trình duyệt. **XONG phần mã.**
