# Tin trả Phúc lần 2 — đơn vị tồn M12 → M3 (soạn 28/11/2026, Toàn ĐÃ GỬI 30/11 sáng)

Trả lời tin Phúc 28/11 chiều (4 câu: mã hợp đồng + nội dung schema, tồn theo thùng, số gói trong hộp, lọ/hũ). Toàn gửi.
**Toàn đã chốt (D-m12-147, 28/11):** M12 không bán lọ/hũ; kho nhập thành phẩm theo CẢ hộp và thùng. Dữ liệu `.99` đọc chỉ-đọc 28/11 14:28: 0 dòng phiếu nhập kho thành phẩm, 0 dòng tồn, 0 thương phẩm lọ/hũ. Tin này đính chính câu "bên anh cũng nhập kho thành phẩm theo hộp" của tin lần 1.

## (a) Tin Zalo

```text
Phúc ơi, anh trả lời tiếp 4 chỗ nha.
1. Mã hợp đồng em thấy là đúng: commit đó làm ngày 16/11, tới 25/11 anh mới đưa nhánh chính lên tới nó, nên hai ngày đều đúng. Mã hiện tại với nguyên nội dung file anh để trong file kèm. Lưu ý là trong đó không có trường cấp đóng gói, em suy theo đơn vị: hộp là cấp hộp, thùng là cấp thùng.
2. Anh sửa lại câu hôm trước nha: kho bên anh nhập thành phẩm theo cả hộp lẫn thùng, vì đóng gói xong mới nhập kho. Thùng là chuyện trong kho bên anh thôi, M3 chỉ bán hộp nên em cứ hỏi theo hộp, không cần biết thùng. Hiện em hỏi hộp thì chưa thấy phần đang nằm trong thùng; cách cho phần đó ra thành hộp bán được anh đang tính, có rồi anh báo em. Trước mắt M3 vẫn chỉ quan sát, chưa giữ hàng thật, nên chưa ảnh hưởng đơn.
3. Số gói trong hộp em cứ lấy danh sách mã khác 4 rồi gửi anh, chuyện đổi chỗ khách thấy em coi kỹ rồi báo anh sau, không gấp.
4. M12 không bán lọ hay hũ, em thu hẹp lại còn hộp với thùng được nghen.
```

## (b) Tệp kèm — gửi Phúc

Gửi Phúc · 28/11/2026 · từ Toàn (M1–M2)
Việc: đối chiếu tên trường đơn vị bán trước khi M3 nâng ghim hợp đồng; chốt đơn vị nhập kho và lọ/hũ.

**1. Mã hợp đồng main hiện tại**
- main của repo hợp đồng = `a57a11f938bb6e74a06d25370e71d0ae3d4e6a11` (`git ls-remote origin refs/heads/main`, đọc 28/11, đọc lại 30/11 08:22 vẫn vậy).
- Commit này tạo ngày 16/11/2026 21:51 (+07), nội dung hạn giữ hàng (trần 48 giờ). Ngày 25/11 nhánh main được đẩy thẳng (fast-forward, 45 commit) từ bản cũ lên commit này — vì vậy nhật ký ghi commit 16/11 còn sổ M12 ghi "lên main 25/11"; hai chỗ không mâu thuẫn.
- Trường `sellable_uoms` vào hợp đồng ở commit `aa980c1` (13/11, việc SKU-M12-03), đã nằm trong `a57a11f`. ops-core đang ghim đúng `a57a11f`.

**2. Tên trường — đối chiếu với cách M3 đang đọc**
- Mỗi phần tử của `sellable_uoms` chỉ có 3 trường: `uom_code` (bắt buộc), `units_per_box` (chỉ có khi `uom_code` = `hộp`), `boxes_per_carton` (chỉ có khi `uom_code` = `thùng`). Schema đặt `additionalProperties: false`.
- **Không có `packaging_level`.** M3 đang đọc trường này thì sẽ luôn rỗng: suy cấp từ `uom_code` (`hộp` = cấp hộp/BOX, `thùng` = cấp thùng/CARTON).
- API ops-core trả đúng 3 tên này (DTO `SkuSellableUomV1Response`: `uom_code`, `units_per_box`, `boxes_per_carton`; hai trường số bỏ hẳn khi rỗng, không trả `null`).
- `sellable_uoms` trong `sku.schema.json`: mảng tối đa 2 phần tử, không trùng, mục `hộp` đứng trước; rỗng = SKU chưa có thương phẩm HỘP/THÙNG đang dùng; không bao giờ thiếu hay `null`; đơn vị không có trong mảng thì không bán được dù có tồn.
- `uom_code` so khớp tuyệt đối ở dạng NFC: `hộp` = U+0068 U+1ED9 U+0070, `thùng` = U+0074 U+0068 U+00F9 U+006E U+0067.

Nội dung nguyên văn `schemas/product/sku-sellable-uom.schema.json` tại `a57a11f` (SHA-256 nội dung `dbd8c3518318124e16fa0065eb254d5782f83ede650f771c05baf076dfa30f2b`):

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "schemas/product/v1/sku-sellable-uom.schema.json",
  "title": "SKU sellable unit of measure",
  "description": "One unit a SKU can be sold in, taken from the SKU's ACTIVE trade item of that packaging level. A BOX trade item gives { uom_code: \"hộp\", units_per_box } (units_per_box inner packs in one box); a CARTON trade item gives { uom_code: \"thùng\", boxes_per_carton } (boxes_per_carton boxes in one carton). Exactly two uom_code values exist in this contract; the inner pack (gói), jar (lọ) and pot (hũ) are never sellable units here. The entry says the unit is configured and active in ops-core, nothing about stock: whether a quantity may be committed is still decided by POST /v1/availability/check.",
  "$comment": "Source: ops-core plan row SKU-M12-03 agreed with the business-platform (M3-4, 13/11/2026). uom_code values are the ref_uom codes of ops-core, compared byte for byte in Unicode NFC: \"hộp\" is U+0068 U+1ED9 U+0070 (3 code points) and \"thùng\" is U+0074 U+0068 U+00F9 U+006E U+0067 (5 code points); a decomposed (NFD) spelling is a different string and is not accepted.",
  "type": "object",
  "additionalProperties": false,
  "properties": {
    "uom_code": {
      "type": "string",
      "enum": ["hộp", "thùng"],
      "description": "Unit code, NFC, case-sensitive: \"hộp\" (box) or \"thùng\" (carton). The same codes are the unit of POST /v1/availability/check and of the stock quantities."
    },
    "units_per_box": {
      "type": "integer",
      "minimum": 1,
      "description": "Present only when uom_code is \"hộp\": number of inner packs (gói) in one box, from the BOX trade item."
    },
    "boxes_per_carton": {
      "type": "integer",
      "minimum": 1,
      "description": "Present only when uom_code is \"thùng\": number of boxes in one carton, from the CARTON trade item."
    }
  },
  "required": ["uom_code"],
  "oneOf": [
    {
      "properties": {
        "uom_code": { "const": "hộp" },
        "units_per_box": { "type": "integer", "minimum": 1 }
      },
      "required": ["uom_code", "units_per_box"],
      "additionalProperties": false
    },
    {
      "properties": {
        "uom_code": { "const": "thùng" },
        "boxes_per_carton": { "type": "integer", "minimum": 1 }
      },
      "required": ["uom_code", "boxes_per_carton"],
      "additionalProperties": false
    }
  ]
}
```

**3. Đơn vị nhập kho thành phẩm**
- Hệ thống M12 cho phép phiếu nhập kho thành phẩm ghi `hộp` hoặc `thùng` (cả `lọ`, `hũ` trong tập đơn vị tồn thành phẩm); mỗi dòng tồn giữ đúng đơn vị lúc nhập, không quy đổi.
- Chốt vận hành (D-m12-147): kho nhập thành phẩm theo CẢ `hộp` và `thùng`. Tồn `thùng` là dòng riêng; `POST /v1/availability/check` với `uom_code` = `hộp` không tính phần `thùng` (không quy đổi, không cộng lẫn).
- M3 chỉ bán `hộp` (Toàn chốt 28/11): M3 chỉ hỏi và cam kết theo `uom_code` = `hộp`, không cần đọc hay bán `thùng`. Mục `thùng` trong `sellable_uoms` là thông tin quy cách của kho M12, M3 bỏ qua được.
- Hiện M12 trả tồn `hộp` đúng theo sổ kho, chưa tính phần hộp còn nằm trong thùng. M12 đã có phần quy đổi chỉ để xem trong màn kho M12 (tắt mặc định, không đổi tồn trả M3); cách để hộp trong thùng thành tồn `hộp` bán được cho M3 sẽ báo Phúc khi chốt. M3 đang ở chế độ quan sát, chưa giữ hàng thật, nên chưa chặn đơn vì chuyện này.
- .99 hiện chưa có phiếu nhập kho thành phẩm nào và chưa có dòng tồn nào (đọc 28/11 14:28).

**4. Lọ, hũ**
- M12 không bán `lọ`/`hũ` (Toàn chốt D-m12-147): `sellable_uoms` chỉ có `hộp`/`thùng`; trên .99 không có thương phẩm lọ/hũ nào.
- Danh sách mã đơn vị của `POST /v1/availability/check` còn liệt kê `lọ`, `hũ` (giữ từ bản cũ), nhưng không có tồn nào ở hai đơn vị đó. M3 thu hẹp còn `hộp`/`thùng` là khớp. Nếu sau này M12 bán thêm đơn vị khác sẽ báo trước bằng thay đổi hợp đồng.

**5. Số gói trong hộp**
- Số của M12 gắn với thương phẩm HỘP của từng SKU (không theo bảng giá); trên .99 cả 19 SKU đang là 4.
- Phúc gửi danh sách mã M3 đang để khác 4 khi có; đổi chỗ khách thấy do M3 quyết, không gấp.

Cần làm (M3): 1. Bỏ đọc `packaging_level`, suy cấp từ `uom_code`. 2. Chỉ hỏi tồn theo `hộp`, bỏ qua `thùng`. 3. Nâng ghim hợp đồng lên `a57a11f` (M3-131). 4. Thu hẹp đơn vị còn `hộp`/`thùng` sau khi kiểm dữ liệu M3. 5. Gửi danh sách mã lệch số gói/hộp khi có.