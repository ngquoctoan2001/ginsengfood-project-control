# M12 giữ hàng cho Giờ Vàng — trả lời 5 ý của Phúc (01/12/2026)

Số liệu đọc từ mã ops-core đang chạy trên .99 (Production, bản `dc670ab5f`).

## 1. Trần giữ hàng
- Trần tỷ lệ = max(tồn vật lý × `M12_ALLOCATION_MAX_SHARE_PERCENT` / 100, `M12_ALLOCATION_SHARE_FLOOR_QUANTITY`), mặc định 80% và sàn 50.
- Tính theo tài khoản dịch vụ × SKU × kho × đơn vị, không tách theo kênh. M3 dùng một tài khoản dịch vụ, nên 24/7 và Giờ Vàng **dùng chung** trần.
- Mỗi kho M12 có trần riêng. Hiện M3 chỉ ghép kho `WH_FG_MAIN`, nên đơn Giờ Vàng cũng tính vào kho này.
- **Trên .99 anh đang nâng trần tỷ lệ lên 100%** (chỉ đổi cấu hình). Không làm mức bảo đảm riêng cho Giờ Vàng.
- Mã lỗi:
  - Vượt trần tỷ lệ: 409 `ALLOCATION_CONFLICT`, reason `HOLD_SHARE_LIMIT_REACHED`.
  - Vượt trần số lần giữ (4800): reason `HOLD_LIMIT_REACHED`.
- SEC-14c đã lên .99:
  - Trần **số lần giữ** chỉ đếm hold RESERVED còn hạn.
  - Trần **tỷ lệ** cộng cả CONFIRMED và RESERVED còn hạn.

## 2. Thời gian giữ
- Không gửi `expires_at` thì M12 giữ 30 phút.
- Gửi `expires_at` tối đa bằng lúc M12 nhận + 26 giờ. Vượt thì nhận 422 `VALIDATION_FAILED`, reason `EXPIRES_AT_LIMIT_EXCEEDED`.
- Gia hạn: gọi lại cùng nguồn, kho, SKU, số lượng bằng **khoá idempotency mới** với `expires_at` muộn hơn.
  - M12 trả 200 `ALREADY_RESERVED`.
  - Hạn mới tối đa là lần giữ đầu + 48 giờ. Hạn không bị rút ngắn.
  - Hold đã hết hạn không gia hạn lại được (409).
- Con số "60 phút" là tài liệu cũ, anh đang sửa.

## 3. Vòi tốc độ
- Áp cho `POST /v1/inventory/allocations` và `/release`, tính chung cho cả M3:
  - 5 lượt/giây đều, dồn tối đa 10 lượt;
  - không xếp hàng: vượt thì nhận 429 kèm `Retry-After`.
- Một lần giữ là một dòng đơn (một SKU, kho, đơn vị), nên đơn 3 dòng tốn 3 lượt.
- Em gửi anh số đo: số lượt giữ cộng trả **mỗi giây lúc đỉnh** và đỉnh kéo dài bao lâu. Hoặc gửi số đơn/phút lúc đỉnh × số dòng trung bình mỗi đơn. Anh mở mức bằng đỉnh × 1,5.
- Trong lúc chờ, gặp 429 thì em đợi theo `Retry-After` rồi gửi lại, đừng bắn dồn.

## 4. Khoá bán / thu hồi khi đang giữ
- M12 **không tự huỷ** phần đang giữ. Hold RESERVED giữ tới hết hạn hoặc tới khi M3 trả. Hold CONFIRMED giữ nguyên.
- Giữ mới trên lô bị khoá: 409 `INSUFFICIENT_STOCK`. Gọi lại hold cũ vẫn trả 200 `ALREADY_RESERVED`.
- Kho bị chặn xuất bán hàng đang khoá. Các mã chặn: `SALE_LOCK_ACTIVE`, `RECALL_IMPACT_ACTIVE`, `HOLD_ACTIVE`, `QUALITY_HOLD`, `BATCH_NOT_RELEASED`. Vì vậy hàng bị khoá không ra khỏi kho được.
- **Bên M3 cần làm**: khi thấy SKU bị khoá thì
  1. ngừng bán SKU đó;
  2. tự trả các hold RESERVED của SKU;
  3. báo khách các đơn đã xác nhận.
- Cách biết SKU bị khoá: webhook `SALE_LOCK_APPLIED`, `STOP_SALE_REQUIRED`, `RECALL_CASE_OPENED`. Webhook M12 → M3 chưa bật, nên tạm thời xem `block_reasons` trong `/v1/availability/check`.
- Trả hold đã CONFIRMED: 409 `ALLOCATION_CONFLICT` (kho xử lý). Nhận `SALE_LOCK_RELEASED` thì mở bán lại.

## 5. Bộ kiểm trên .99
- **Anh đang bật cho M3 tự trả hàng trên .99** (trước giờ tắt nên M3 gọi `/release` chưa được).
- Anh thêm 5 ca Giờ Vàng vào bộ kiểm nối M3:
  - (a) giữ hạn 26 giờ rồi gia hạn bằng khoá mới, không vượt 48 giờ;
  - (b) trả khi hết hạn thanh toán;
  - (c) trả khi lệch tiền;
  - (d) giữ quá 26 giờ thì nhận 422;
  - (e) giữ sau khi SKU bị khoá bán thì nhận 409.
- Chạy trên .99 xong anh gửi em kết quả.
