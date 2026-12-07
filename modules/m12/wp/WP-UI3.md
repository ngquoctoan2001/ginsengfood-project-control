# WP-UI3 — Sửa một chỗ dùng chung, nhiều màn hưởng

Trạng thái: **XONG phần mã** (`478b02db2`, `4d7504fde`) · Mức: Thường · Quyết định: D-m12-190 (m12.291) · Nguồn: [bản rà 07/12](../ra-soat/2026-12-07-ra-soat-ui-toan-dien.md), `ra-soat/2026-12-07-ui/admin-web.md`

## Phạm vi
- 1.1 + 1.4 + 1.3: nút chốt của hộp thoại nguy hiểm.
  - `FormDialog` và `FormDrawer` có `tone="danger"`, gắn ở khoảng 40 chỗ chốt động từ nguy hiểm.
  - Gom 6 bản `StatusDialog`/`StatusChangeForm` về một component.
  - Hàng nút đổi trạng thái lô: một nút chính.
- 1.2 ở `supplier-portal`. Phần `qc-release` thuộc UI1.
- 2.2: canh cột ngày quyết tại `columnAlign`, xoá các chỗ ghi đè.
- 3.1 + 3.2 + 3.3: thống nhất "Huỷ", "Khoá", "Ngừng dùng", "Tải lại".
- 3.5: dùng `mutationMessage` ở màn bảo dưỡng.
- 4.2: `NumberInput` thành ô chữ kiểu vi-VN, dùng lại `parseViDecimalInput`. A13 ở app xưởng chờ khoá.
- 7.1/A5: token `--text-tertiary` đạt ≥ 4,5:1.
- C15: luật `@media print` trúng đúng thanh bên và thanh trên.

Bỏ khỏi gói: 10.1, vì phiên CI đã tách TradeItems ở `ade2a7210`.

## Đạt khi
- Vitest lọc các tệp và màn đổi xanh, kiểm tĩnh UI không thêm đỏ, typecheck 0 lỗi.
- Phiên chính đã đọc diff.
- Tệp bị khoá bởi phiên hoặc gói khác thì để lại và liệt kê, làm sau.

## Nhật ký
- 07/12 13:3x mở gói, giao coder.
- 07/12 14:2x commit `478b02db2` (264 tệp, Sheet M12-150 Đang làm 85%). Gồm tone danger, StatusChangeDialog (7 bản), cột ngày canh trái, NumberInput vi-VN (~45 ô), token chữ phụ ≈5,5:1, luật in, mutationMessage ở màn bảo dưỡng, thống nhất chữ ở 106 tệp. Kiểm: 179 tệp 1723/1723, static-guards 965/965, typecheck đạt. Đang vét phần để lại ở vùng UI1/UI2 đã mở khoá.
- 07/12 14:36 đợt 2 commit `4d7504fde` (58 tệp): chữ Huỷ/Khoá ở vùng UI1/UI2, nhãn MRP "Khoá", StockAlert dùng StatusChangeDialog, nút từ chối phiếu huỷ đỏ, 19 ô số sang NumberInput. Test 210/210 + 754/754, static-guards 965/965, typecheck đạt. Sheet M12-150 Hoàn thành. Còn nhỏ: 2 chữ vùng CI, "Làm mới" WorkItems, 7 ô số đặc thù, mục "Ngừng dùng" trong bảng thuật ngữ. **XONG phần mã.**
