# WP-UI2 — Không mất dữ liệu đang nhập

Trạng thái: **XONG phần mã** (`92455f924`, `fd3d46542`) · Mức: Thường · Quyết định: D-m12-190 (m12.291) · Nguồn: [bản rà 07/12](../ra-soat/2026-12-07-ra-soat-ui-toan-dien.md), các mục A1, A8, A15, 4.1, 5.1

## Mục tiêu
Không ai mất số đã cân, đếm hay gõ vì hết phiên, bấm nhầm, rời trang hoặc Android đóng thẻ khi mở camera. Ô chọn danh mục không được báo "không tìm thấy" khi thật ra là lỗi tải.

## Phạm vi
- **Admin:**
  - 4.1: hook chặn rời trang dùng chung, tách từ `useFormNavigationGuard`, gắn vào form nhập kho mới, vụ thu hồi mới và QC dòng hàng.
  - 5.1: `Combobox` có trạng thái lỗi tải và nút Thử lại; `entity-select` truyền lỗi xuống, kể cả ô lô nhập ngoài.
- **App xưởng:** chờ khoá `apps/shopfloor-pwa/src` của phiên CI được giải.
  - A1: lưu nháp form việc vào IndexedDB theo việc và người, hỏi trước khi rời việc đang dở.
  - A8: câu lỗi mạng chỉ nói "lệnh vẫn lưu trên máy" ở màn thật sự có lưu.
  - A15: hỏi lại trước khi gỡ ảnh.

## Đạt khi
- Test mới cho nháp (lưu, khôi phục, xoá sau khi gửi được), chặn rời trang và lỗi tải ở ô chọn.
- Vitest lọc xanh, typecheck 0 lỗi, phiên chính đã đọc diff.

## Nhật ký
- 07/12 13:3x mở gói. Phần app xưởng đang chờ khoá của phiên CI.
- 07/12 13:5x phần admin xong, commit `92455f924` (Sheet M12-147, Đang làm 60%). Hook chặn rời trang `useUnsavedChangesGuard` gắn 4 form; `Combobox` có `loadError`/`onRetry` cho 9 ô entity-select và 2 ô lô nhập ngoài. Vitest lọc 246/250; 4 ca đỏ do UI3 đang đổi chữ "Hủy". Còn A1/A8/A15 chờ khoá PWA của phiên CI.
- 07/12 14:35 phần app xưởng xong, commit `fd3d46542`: A1 lưu nháp form việc vào IndexedDB (khôi phục, xoá khi gửi xong và khi đăng xuất, hỏi khi rời việc dở), A8, A15. PWA 358/358, typecheck 0 lỗi. Sheet M12-147 Hoàn thành. Còn nhỏ: nút back cứng Android không hỏi, nháp vẫn giữ. **XONG phần mã.**
