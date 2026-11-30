# Gửi Phúc: hợp đồng đơn vị bán và tồn trong thùng

**Ngày:** 30/11/2026 · **Từ:** Toàn (M1–M2)
**Việc:** đối chiếu tên trường đơn vị bán trước khi M3 nâng ghim hợp đồng, và cách M12 xử lý tồn nằm trong thùng.

## 1. Mã hợp đồng main hiện tại

- `main` của repo hợp đồng là `a57a11f938bb6e74a06d25370e71d0ae3d4e6a11` (đọc lại 30/11 08:22).
- Commit này tạo ngày 16/11/2026 lúc 21:51 (+07), nội dung là hạn giữ hàng, trần 48 giờ. Ngày 25/11 nhánh `main` mới được đẩy thẳng (fast-forward) lên commit này, nên hai mốc ngày đều đúng.
- Trường `sellable_uoms` có từ commit `aa980c1` (13/11) và đã nằm trong `a57a11f`. ops-core đang ghim đúng `a57a11f`.

## 2. Tên trường

- Mỗi phần tử của `sellable_uoms` chỉ có 3 trường:
  - `uom_code`: bắt buộc, giá trị `hộp` hoặc `thùng`;
  - `units_per_box`: chỉ có khi `uom_code` = `hộp`;
  - `boxes_per_carton`: chỉ có khi `uom_code` = `thùng`.
- **Không có trường `packaging_level`.** Suy cấp đóng gói từ `uom_code`: `hộp` là cấp hộp, `thùng` là cấp thùng.
- Hai trường số bị bỏ hẳn khi rỗng, API không trả `null`.
- `uom_code` được so khớp tuyệt đối ở dạng NFC: `hộp` = U+0068 U+1ED9 U+0070, `thùng` = U+0074 U+0068 U+00F9 U+006E U+0067.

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

## 3. Tồn nằm trong thùng (Toàn chốt 30/11)

- **M12 tự quy đổi khi M3 hỏi `hộp`.** `POST /v1/availability/check` với `uom_code` = `hộp` trả: phần bán được của các dòng tồn `hộp`, cộng phần bán được của các dòng tồn `thùng` nhân `boxes_per_carton`.
  - Ví dụ: 10 thùng, mỗi thùng 12 hộp, cộng 5 hộp lẻ, ra 125 hộp.
  - Dòng `thùng` qua đúng các điều kiện bán được như dòng `hộp`.
  - Không ai phải thao tác gì trong kho.
- **Số hộp mỗi thùng** lấy từ thương phẩm cấp THÙNG đang dùng của SKU, đúng số trả ở `sellable_uoms[].boxes_per_carton`. SKU chưa có quy cách thùng thì chỉ tính hộp lẻ.
- **Phần không đổi:**
  - hỏi `thùng` vẫn chỉ đếm thùng;
  - `GET /v1/inventory/stock-balances` vẫn trả từng dòng đúng đơn vị lúc nhập;
  - tên trường, cách gọi, đơn vị trả về (`hộp`).
- **Hợp đồng:** chỉ sửa câu mô tả "không tự quy đổi" của availability cho trường hợp hỏi `hộp`. Toàn báo khi bản hợp đồng có câu mới. M3 không phải sửa code.
- **Số nguyên:** thùng nguyên nhân số hộp mỗi thùng (số nguyên) nên số hộp luôn nguyên. Số lượng trong hợp đồng vẫn là chuỗi thập phân, M3 tiếp tục chặn số lẻ là đúng.
- **Cấu hình:** số gói trong hộp (`units_per_box`) và số hộp trong thùng (`boxes_per_carton`) chỉnh trên màn Thương phẩm của M12. Màn này khoá sửa khi thương phẩm đã có dữ liệu vận hành, để số tồn cũ không bị đổi nghĩa.
- **Thời điểm:**
  - Tự quy đổi dự kiến lên máy trong ngày 30/11 hoặc 01/12.
  - Cổng thật và giữ/nhả hàng thật chỉ bật sau khi kho có mẻ thật và hai bên chạy thử chung, dự kiến trước 07/12. Khi đó giữ hàng theo hộp sẽ trừ vào hộp lẻ trước, thiếu thì hệ thống tự mở thùng trong sổ kho, không có bước tay.
  - Trong lúc chờ, M3 để chế độ chỉ quan sát.

## 4. Việc còn lại phía M3 (không gấp, sau 30/11)

1. Nâng ghim hợp đồng lên `a57a11f`.
2. Kiểm trên máy thật số gói/hộp của mọi mã. Trên `.99`, cả 19 SKU của M12 đều là 4; mã nào khác 4 thì gửi Toàn.
3. Thu hẹp đơn vị còn `hộp`/`thùng`. M12 không bán `lọ`/`hũ`.
