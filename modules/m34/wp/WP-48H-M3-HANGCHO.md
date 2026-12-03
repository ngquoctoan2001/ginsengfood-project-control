# WP-48H-M3-HANGCHO — Màn hàng chờ nhân viên: "Chờ lâu", đỏ 6 ngày, tiêu đề đúng nghĩa (Sheet M3-241)

Trạng thái: XONG mã `a56bbecdb` 02/12 09:2x, chờ lên .99 · Mức: Thường (hiển thị) · Nền: `toandeptrai` `ce501dde2`
Căn cứ: D-m12-169 (48 giờ nhắc, 6 ngày đỏ "kho nhả sau 24 giờ"), D-m34-163 (V67 tiêu đề).

## Brief (tóm tắt)
Máy chủ: `OrderIvrRecallHoldResponse.waitingLevel` (NORMAL/LONG/CRITICAL, null cho dòng không chờ nhân viên) tính ở `OrderIvrRecallHoldQueryService` từ `waitingSince` + `OrderIvrRulesProperties`; test `OrderIvrRecallHoldWaitingLevelTest`. Giao diện: `ivrRecallHolds.ts`, `IvrRecallHoldSection.tsx` nhãn "Chờ lâu" / đỏ "Kho nhả sau 24 giờ — cần chốt", tiêu đề + mô tả mục mới; `ivr-recall-holds.test.tsx`.
Lệnh kiểm: BE `OrderIvrRecallHold*Test,AdminOrderIvrRecallHoldController*Test`; FE vitest 3 tệp ivr-recall + tsc + eslint.

## Diễn biến
- 02/12 09:0x · khoá m34/WP-48H-M3-HANGCHO; giao coder.
- 02/12 09:2x · coder xong: waitingLevel + nhãn + tiêu đề; phiên chính sửa thêm khoảng trắng mô tả + tên mục ở GoldenHourHoldSettingsPage:282; commit `a56bbecdb`; test BE 100/100, vitest 67/67 + hold-settings 36, tsc/eslint 0. Sheet M3-241 Hoàn thành. Chưa xem bằng mắt trên trình duyệt (cần bản lên .99).
