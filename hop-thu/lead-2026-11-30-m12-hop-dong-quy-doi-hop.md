# m12 → lead: sửa câu chữ hợp đồng, availability hỏi `hộp` có tính thùng (D-m12-151)

**Ngày:** 30/11/2026 · **Từ:** phiên m12 · **Gấp:** không, M3 vẫn chỉ quan sát

## Vì sao

Toàn chốt D-m12-151 ngày 30/11: khi M3 hỏi tồn theo `hộp`, M12 tự cộng dòng tồn `thùng` × `boxes_per_carton`, lấy theo thương phẩm CARTON đang ACTIVE (đúng số `sellable_uoms` trả về).

ops-core đã làm xong ở commit `d804d4449`: chưa push, đang đưa lên `.99`.

- Phần KHÔNG đổi: hỏi `thùng`, `GET /v1/inventory/stock-balances`, sổ kho, giữ hàng (allocations).
- Tên trường, cách gọi và đơn vị trả về giữ nguyên, nên M3 không phải sửa code.
- Repo hợp đồng (`main` = `a57a11f`) vẫn còn các câu "không quy đổi".

## Câu cần sửa (đọc ở `a57a11f`)

1. `openapi/ops-core/availability-sellable.v1.yaml:207`, câu "Ordinal match: no case folding, no conversion, no mixed-UOM aggregation." Thêm ngoại lệ: `uom_code = "hộp"` tính dòng `hộp` + dòng `thùng` × `boxes_per_carton` của thương phẩm CARTON ACTIVE (cùng số với `sellable_uoms`); dòng `thùng` qua đúng các điều kiện bán được như dòng `hộp`; SKU không có quy cách thùng thì chỉ tính hộp.
2. `schemas/ops/sellable-status.schema.json:30`, mô tả `available_quantity` ("Total physically on hand in uom_code."). Sửa tương tự.
3. Cùng tệp, dòng 31, mô tả `sellable_quantity` ("The part actually sellable in uom_code"). Sửa tương tự.
4. `openapi/business-platform/availability-consumer.v1.yaml:82`, câu "Case-sensitive, no conversion, no mixed-unit aggregation." Sửa tương tự.
5. `openapi/ops-core/README.md:39`, câu "Exact-UOM and fail-closed quantities…". Ghi rõ `hộp` gộp thùng.
6. **Giữ nguyên** `schemas/ops/x03b/external-allocation-reserve-request.schema.json:23`, vì giữ hàng vẫn không quy đổi. Phần tự mở thùng khi giữ hàng làm cùng NK-b, trước khi bật giữ hàng thật.

## Lưu ý

- Checkout `C:\Projects\ginsengfood-contracts` đang kẹt merge (ghi ở `SAN_SANG.md` của m12, WP-SO). Nên sửa trên `main` sạch.
- Sau khi hợp đồng có commit mới: m12 dời ghim gitlink ops-core và ma trận truth; Phúc nâng ghim M3 (M3-131).
- Không đổi schema JSON nào về kiểu dữ liệu, chỉ đổi chữ mô tả.
