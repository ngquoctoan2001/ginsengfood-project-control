# Trả Phúc: giữ hàng Giờ Vàng ở M12 · 01/12/2026 (CHƯA GỬI — Toàn duyệt m12.280–283 A = D-m12-162…165)

Căn cứ: đọc mã ops-core ở bản đang chạy trên .99 (`dc670ab5f`, Production từ 30/11); D-m12-070/076/077, D-m34-067/087/111/136.
Câu cần Toàn quyết: m12.280–283 (cuối tệp). Gửi Phúc **phần 1** qua Zalo, kèm **phần 2** dạng tệp.

---

## Phần 1 — tin nhắn (Toàn gửi Phúc)

Phúc ơi, anh trả 5 ý luôn nha:

1. Trần giữ hàng anh đang nâng lên trọn tồn trên .99 cho em thử Giờ Vàng thoải mái, không làm mức riêng cho Giờ Vàng. Phần hàng đã xác nhận không tính vô trần số lần giữ thì lên .99 rồi.
2. Giữ 26 tiếng có sẵn rồi em, em gửi hạn giữ tới 26 tiếng là được, gia hạn thêm được nhưng tổng không quá 48 tiếng. Cái 60 phút là tài liệu cũ, anh sửa lại.
3. Vòi tốc độ em đo xong gửi anh số đỉnh, anh mở theo số đó cộng dư thêm. Trong lúc chờ, gặp báo quá tải thì em chờ một chút rồi gửi lại.
4. Khoá bán hay thu hồi thì phần giữ không tự huỷ, nhưng kho không xuất được hàng đó. Bên em nhận tin khoá bán thì tự trả phần đang giữ và báo khách.
5. Anh đang bật cho M3 tự trả hàng trên .99, rồi thêm ca Giờ Vàng vô bộ kiểm chạy trên .99, xong anh báo em kết quả.

Chi tiết anh để trong file nha.

---

## Phần 2 — chi tiết kỹ thuật (tệp gửi kèm Phúc)

### 1. Trần giữ hàng
- Trần tỷ lệ = max(tồn vật lý × `M12_ALLOCATION_MAX_SHARE_PERCENT` / 100, `M12_ALLOCATION_SHARE_FLOOR_QUANTITY`), mặc định 80% / sàn 50.
  Tính theo principal × SKU × kho × đơn vị; không có chiều kênh. M3 là một principal nên 24/7 và Giờ Vàng **dùng chung** trần.
  Mỗi kho M12 có trần riêng; hiện M3 chỉ ghép kho `WH_FG_MAIN` (D-m34-101) nên Giờ Vàng cũng rơi vào kho này.
- Vượt trần tỷ lệ → 409 `ALLOCATION_CONFLICT`, reason `HOLD_SHARE_LIMIT_REACHED`. Trần số hold 4800/principal → reason `HOLD_LIMIT_REACHED`.
- SEC-14c (đã lên .99): trần **số hold** chỉ đếm RESERVED còn hạn; trần **tỷ lệ** cộng cả CONFIRMED và RESERVED còn hạn.
- Mức bảo đảm riêng cho Giờ Vàng: không làm (cần M3 gửi thêm chiều kênh và M12 sửa luật). Thay bằng nâng trần tỷ lệ trên .99 (chỉ đổi cấu hình, không sửa mã).

### 2. Thời gian giữ
- Không gửi `expires_at` → giữ 30 phút. Gửi `expires_at` ≤ lúc M12 nhận + 26 giờ (`M12_ALLOCATION_MAX_HOLD_WINDOW_MINUTES` = 1560, trần cứng 48 giờ).
  Vượt → 422 `VALIDATION_FAILED`, reason `EXPIRES_AT_LIMIT_EXCEEDED`.
- Gia hạn: gọi lại cùng nguồn/kho/SKU/số lượng bằng **khoá idempotency mới** với `expires_at` muộn hơn → 200 `ALREADY_RESERVED`, hạn lùi tới
  min(`expires_at`, lần giữ đầu + 48 giờ) (QT-CHUNG-016, D-m34-111). Không rút ngắn; hold đã hết hạn không hồi sinh (409).
- "60 phút" là tài liệu cũ `docs/integration/module-3/12-11-14-40-bao-mat-tich-hop-m3-m12.md` (200 hold, 60 phút, 24 giờ) — M12 sửa.

### 3. Vòi tốc độ
- `POST /v1/inventory/allocations` và `/release`: token bucket **5 lượt/giây bền vững, burst 10**, theo principal (cả M3 một vòi), trần đội 25, không xếp hàng.
  Vượt → 429 kèm `Retry-After`. Đổi mức phải sửa mã M12 (bộ kiểm cấu hình đang khoá đúng 5/10/25).
- Một hold = một dòng đơn (một SKU/kho/đơn vị), nên đơn 3 dòng = 3 lượt gọi.
- Gửi M12: số lượt giữ + trả **mỗi giây ở đỉnh** và kéo dài bao lâu (hoặc số đơn/phút đỉnh × số dòng trung bình). M12 đặt mức = đỉnh × 1,5.
- M3 nên đọc `Retry-After` khi gặp 429 và gửi lại, không bắn dồn.

### 4. Khoá bán / thu hồi khi đang giữ
- M12 **không tự nhả** hold. RESERVED giữ tới hết hạn hoặc M3 trả; CONFIRMED giữ nguyên.
- Lệnh giữ mới trên lô bị chặn → 409 `INSUFFICIENT_STOCK`. Gọi lại hold cũ vẫn 200 `ALREADY_RESERVED` (vẫn gia hạn được).
- Xuất bán của kho bị chặn 409 `SALE_LOCK_ACTIVE` / `RECALL_IMPACT_ACTIVE` / `HOLD_ACTIVE` / `QUALITY_HOLD` / `BATCH_NOT_RELEASED` ⇒ hàng bị khoá không ra khỏi kho.
- M3 cần làm: khi nhận webhook `SALE_LOCK_APPLIED` / `STOP_SALE_REQUIRED` / `RECALL_CASE_OPENED` (webhook M12→M3 đang dời sau 30/11,
  D-m12-145) hoặc thấy `block_reasons` trong `/v1/availability/check`: ngừng bán SKU, tự trả các hold RESERVED của SKU đó, báo khách đơn đã xác nhận.
  Trả hold đã CONFIRMED → 409 `ALLOCATION_CONFLICT` (kho xử lý). `SALE_LOCK_RELEASED` → mở bán lại.

### 5. Bộ kiểm trên .99
- Bộ `tools/integration/m3-acceptance/` (25 ca: §6 ca 1–14, C37-1..4, S08–S14 giữ/phát lại/tranh hàng/trả/hết hạn/xác nhận/xuất/bù trừ).
  Trên .99 cờ `M12_ALLOCATION_SELF_RELEASE_ENABLED` mặc định tắt ⇒ M3 chưa tự trả được và S08–S14 bị bỏ qua; hồ sơ `profiles/99.json` còn ghi bản cũ.
- M12 làm: bật cờ tự trả trên .99, làm mới hồ sơ .99, thêm ca Giờ Vàng: (a) giữ với hạn 26 giờ + gia hạn bằng khoá mới, chạm trần 48 giờ;
  (b) trả khi hết hạn thanh toán (M3 gọi `/release`); (c) trả khi lệch tiền (`/release`); (d) giữ quá 26 giờ → 422; (e) giữ sau khi SKU bị khoá bán → 409.
  Chạy trên .99 rồi gửi Phúc kết quả.

---

## Câu cần Toàn quyết (đánh số m12.280–283; 275–279 để phiên Phien M12 dùng cho sóng 3–4)
- **m12.280** Trần tỷ lệ trên .99: **A (khuyên)** nâng `M12_ALLOCATION_MAX_SHARE_PERCENT` 80 → 100 ngay (đổi cấu hình + khởi động lại API, phiên fork làm; đúng D-m34-136 "mở hết để test"); B giữ 80 tới khi Giờ Vàng bán thật.
- **m12.281** Cờ M3 tự trả hàng trên .99: **A (khuyên)** bật `M12_ALLOCATION_SELF_RELEASE_ENABLED=true` (Giờ Vàng cần trả khi hết hạn thanh toán / lệch tiền); B để tắt.
- **m12.282** Khoá bán khi đang giữ: **A (khuyên)** giữ hành vi hiện tại (M12 không tự nhả, kho chặn xuất; M3 tự trả khi nhận tin), không sửa mã;
  B M12 chặn gia hạn hold trên SKU đang khoá; C M12 tự nhả RESERVED khi khoá bán.
- **m12.283** Bộ kiểm .99: **A (khuyên)** phiên m12 thêm 5 ca Giờ Vàng + làm mới `profiles/99.json` + sửa tài liệu 60 phút, chạy trên .99 sau khi m12.281 bật; vòi tốc độ chờ số đo của Phúc.
