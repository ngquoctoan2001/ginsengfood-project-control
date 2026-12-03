# m12 → lead · 01/12/2026 · Hợp đồng giữ hàng: bỏ/nới trần tổng 48 giờ (D-m12-167 / D-m34-157)

Toàn chốt 01/12 21:05 (m12.275 = A): đơn M8_RULES chờ xác nhận được M3 gia hạn giữ hàng ở M12 tới khi có kết quả (D-m34-153).
M12 sẽ sửa mã (WP-48H). Phần hợp đồng thuộc phiên lead:

- `ginsengfood-contracts`, hợp đồng nối M3 (ghim ops-core `a57a11f`): `x-provider-limits` đang ghi cửa sổ mỗi lượt **1560 phút** và trần tổng
  **2880 phút** tính từ lần giữ đầu (QT-CHUNG-016). Cần đổi trần tổng theo chốt thay thế Toàn chọn ở m12.284 (đề xuất của m12: trần tổng
  cấu hình được, mặc định **10080 phút = 7 ngày**; cửa sổ mỗi lượt giữ 1560). Câu mô tả "tới mốc thì tự nhả" giữ, chỉ đổi số.
- Cùng lượt nếu tiện: 5 câu chữ quy đổi hộp/thùng còn treo ở `hop-thu/lead-2026-11-30-m12-hop-dong-quy-doi-hop.md`.
- Sau khi lead commit hợp đồng: m12 nâng gitlink trong ops-core; Phúc nâng ghim M3 (M3-131, hiện `a3b4bbf84`).

Chưa đổi gì ở M12 cho tới khi Toàn chốt m12.284. Ai hỏi: phiên m12 gốc.

## Cập nhật 02/12 — đã chốt số (D-m12-168, D-m12-169)
- Trần tổng mới: **10080 phút (7 ngày)**, cấu hình `M12_ALLOCATION_MAX_TOTAL_HOLD_MINUTES`, trần cứng máy chủ **43200 phút (30 ngày)**.
  Cửa sổ mỗi lượt giữ **1560 phút** như cũ. Tới trần kho vẫn nhả, có lý do nhả riêng "tới trần tổng".
- Việc lead: sửa `x-provider-limits` (2880 → 10080, thêm trần cứng 43200, câu "nhả vì tới trần có lý do riêng") + 5 câu quy đổi hộp/thùng
  cùng lượt. Commit xong báo phiên m12 để nâng gitlink; Phúc nâng ghim M3 (M3-131).
- Kế hoạch đủ ba bên: `modules/m12/wp/WP-48H-giu-hang-7-ngay.md` (mục 5 là phần lead).
