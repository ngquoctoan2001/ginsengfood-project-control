# Tin trả Phúc — đơn vị tồn M12 → M3 (28/11/2026, CHƯA GỬI)

Trả lời tin Phúc 28/11 (trang «Kết nối kho (M12)» của M3: ba chỗ lệch đơn vị + đề nghị M12 chỉ cho đọc). Toàn gửi.

## (a) Tin Zalo

```text
Phúc ơi, anh trả lời mấy chỗ đơn vị nha.
Bên M12 mã nào cũng bán được hai đơn vị: hộp (4 gói một hộp) và thùng (6 hộp một thùng), không có mã nào chỉ tính theo thùng. Tồn trả đúng theo đơn vị em hỏi, có ghi kèm đơn vị, không tự quy đổi hộp ra thùng hay ngược lại. Bên em bán theo hộp thì cứ hỏi theo hộp, bên anh cũng nhập kho thành phẩm theo hộp cho khớp.
Số gói trong hộp đúng là số gói trong một hộp, lấy M12 làm chuẩn. Mã nào bên em đang để số khác thì gửi anh danh sách, anh coi lại rồi chốt một chỗ.
Danh sách đơn vị bán được đã chốt trong hợp đồng từ 25/11, máy đang trả rồi; em nâng bản hợp đồng bên M3 là đọc chính thức được.
Còn M12 chỉ cho đọc, M3 không ghi ngược thì anh đồng ý. Riêng giữ/nhả hàng là lệnh M3 gửi qua, phần đó để sau 30/11. Chi tiết anh để trong file nghen.
```

## (b) Tệp kèm — gửi Phúc

Gửi Phúc · 28/11/2026 · từ Toàn (M1–M2)
Việc: chốt cách M3 đọc đơn vị, quy cách và tồn từ M12.
Vì sao: trang «Kết nối kho (M12)» của M3 thấy lệch đơn vị (hộp/thùng), số gói trong hộp, và chưa có nguồn chính thức cho danh sách đơn vị bán được.

**1. Đơn vị khi M12 trả tồn**
- Hợp đồng M12 (bản `a57a11f`, đã lên `main` của repo hợp đồng ngày 25/11) chỉ có 2 đơn vị bán thành phẩm cho M3: `hộp` và `thùng` (viết thường, có dấu, NFC, so khớp tuyệt đối).
- `POST /v1/availability/check`: gửi `uom_code` (`hộp` hoặc `thùng`) thì kết quả có khối số lượng tính đúng theo đơn vị đó; không gửi thì chỉ trả có/không. Không quy đổi, không cộng lẫn hai đơn vị. Gửi cả `requested_quantity.unit` thì phải trùng `uom_code`, lệch trả 422.
- `GET /v1/inventory/stock-balances`: mỗi số lượng là cặp `{value, unit}`, `unit` là `hộp` hoặc `thùng`. Mỗi dòng tồn mang đúng đơn vị lúc nhập kho; M12 không gộp dòng `thùng` vào `hộp`.
- Số lượng là chuỗi thập phân tối đa 3 chữ số lẻ, chưa bảo đảm là số nguyên dù là hộp/thùng (ghi chú hợp đồng §8, quy tắc KHO-Q1 chưa áp). M3 coi số lẻ là chưa rõ và chặn như hiện nay là đúng.
- Bên M12 nhập kho thành phẩm theo `hộp` để khớp đơn vị M3 bán. Nếu kho có nhập theo `thùng`, tồn đó nằm ở dòng `thùng` riêng và M3 hỏi theo `hộp` sẽ không thấy (đúng thiết kế: không quy đổi).

**2. `units_per_box`**
- Đúng nghĩa: số gói (bao bì trong) trong một hộp, lấy từ thương phẩm cấp HỘP (BOX) đang ACTIVE của SKU. Chỉ có trong mục đơn vị `hộp`.
- Mục đơn vị `thùng` mang `boxes_per_carton` = số hộp trong một thùng, lấy từ thương phẩm cấp THÙNG (CARTON).
- Dữ liệu trên `.99` (đọc 28/11): cả 19 SKU có thương phẩm HỘP ACTIVE `units_per_box` = 4 và thương phẩm THÙNG ACTIVE `boxes_per_carton` = 6. Nguồn gốc: bảng GTIN hộp/thùng chủ hệ thống cung cấp (21/05 và 01/06).
- M12 là nguồn chuẩn. Mã nào M3 đang để số gói/hộp khác 4: gửi danh sách (mã SKU, số bên M3, nguồn của số đó) để Toàn đối chiếu với xưởng; nếu M12 sai thì sửa ở M12 (màn thương phẩm), M3 đọc lại.

**3. Danh sách đơn vị bán được (`sellable_uoms`)**
- Đã có trong hợp đồng: `GET /v1/skus` và `GET /v1/skus/{id}` trả `sellable_uoms` cho từng SKU (schema `schemas/product/sku-sellable-uom.schema.json`), tối đa một mục `hộp` (kèm `units_per_box`) và một mục `thùng` (kèm `boxes_per_carton`), mục `hộp` đứng trước; mảng rỗng = SKU chưa có đơn vị bán nào. Có `updated_at` + `revision` để M3 biết khi quy cách đổi.
- Mục này chỉ nói đơn vị đã cấu hình và đang dùng, không nói còn hàng: có bán được số lượng nào vẫn hỏi `POST /v1/availability/check`.
- Đang chạy trên `.99`. M3 hiện ghim hợp đồng bản cũ (`a3b4bbf84`, việc M3-131): nâng ghim lên `a57a11f` là đọc trường này đúng hợp đồng.

**4. Hướng dữ liệu**
- Đồng ý: M12 là nguồn duy nhất cho danh mục SKU, đơn vị, quy cách đóng gói và tồn; M3 chỉ đọc, không ghi ngược, không tự suy quy cách.
- Ngoại lệ duy nhất là lệnh giữ/nhả hàng (`/v1/inventory/allocations`) — lệnh nghiệp vụ của M3, không sửa danh mục; phần này để sau 30/11 cùng NK-b (D-m12-145). Webhook M12 → M3 cũng sau 30/11.

Cần làm (M3): 1. Hỏi tồn theo `hộp` (gửi `uom_code` = `hộp`). 2. Lấy `units_per_box` / `boxes_per_carton` từ `sellable_uoms` của M12 thay cho số tự giữ. 3. Gửi danh sách mã đang lệch số gói/hộp (nếu còn). 4. Nâng ghim hợp đồng (M3-131) khi tiện.
Xong khi: trang «Kết nối kho (M12)» không còn lệch đơn vị/quy cách, hoặc mọi lệch còn lại đã có tên trong danh sách gửi Toàn.
Báo lại bằng: tin Zalo hoặc Sheet M3.
