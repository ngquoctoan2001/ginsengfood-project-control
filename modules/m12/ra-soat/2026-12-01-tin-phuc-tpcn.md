# Tin cho Phúc: nối M3 bán 4 thực phẩm chức năng và thử giữ/nhả hàng (01/12/2026, CHƯA GỬI)

Toàn nhắn Phúc. Tin này đi theo D-m12-152 và D-m12-153, sau khi M12 trên `.99` đã có 4 mã TPCN và tồn thử.

Phiên m12 đã đọc chỉ-đọc `.99` lúc 01/12 08:3x:
- 4 SKU đang ACTIVE, nguồn tồn EXTERNAL.
- 8 lô, mỗi mã 80 hộp, tất cả ở trạng thái "Bán được".
- 8 phiếu tăng ở trạng thái APPLIED, sổ kho 8 dòng, tổng 320 hộp.

Quy trình phía M3 lấy theo `deploy/m34/ops-core/SKU_MOI.md` và `NOI_M12.md` trên `origin/dev` `14534bf14`.

## (a) Tin Zalo

```text
Phúc, bên anh nhập kho thử xong 4 sản phẩm thực phẩm chức năng rồi: BojoSAM, NeuroSAM, PowerSAM, BeautySAM. Mỗi mã 80 hộp, bán theo hộp, 1 lọ là 1 hộp, không bán thùng. Mã với số liệu anh để hết trong file kèm.
Em làm bên M3 cho anh mấy việc: thêm 4 mã theo quy trình SKU mới, nạp liên kết, để nguồn tồn lấy từ M12 (đừng đánh dấu nhập tay), giá để y giá web cũ. Xong em bật chặn bán với giữ hàng trên .99 để mình mua thử luôn: đặt đơn, huỷ đơn, để hết hạn giữ, đặt quá số tồn, rồi kho xác nhận và xuất. Hai bên cùng kiểm theo bảng trong file, bên em coi đơn với log, bên anh coi giữ hàng với tồn bên kho.
Bây giờ chưa có khách thật nên em cứ thử thoải mái. Trang sản phẩm nhớ có câu "không phải là thuốc" với số công bố, AI tư vấn công dụng vẫn khoá.
Có chỗ nào chưa rõ thì em đọc repo trước nha. Làm xong tới đâu thì nhắn anh giờ, để anh canh bên kho.
```

## (b) Tệp kèm, gửi Phúc

**Gửi Phúc** · 01/12/2026 · từ Toàn (M1–M2)

**Việc:** cho M3 bán thử 4 thực phẩm chức năng, đọc tồn và giữ/nhả hàng ở M12, giống hệt 19 SKU cháo.

**Vì sao:** công ty bán trước 4 sản phẩm này trên ginsengfood.vn trong lúc nhà máy chưa sản xuất. Tồn nằm ở kho M12, loại hàng "thành phẩm nhập ngoài" (D-m12-152).

### 1. Bốn mã ở M12 (bước 1 và 2 của SKU_MOI)

| Mã SKU (M3 dùng y chữ này) | `ops_core_sku_id` | Tên ở M12 | Tồn thử trên `.99` |
|---|---|---|---|
| `TPCN/BOJOSAM` | `6aab2922-3939-42c8-bdef-244eec652570` | BojoSAM | 80 hộp (lô HSD 01/06/2028: 50, lô HSD 01/09/2028: 30) |
| `TPCN/NEUROSAM` | `5ad09c60-1af1-4ba2-9067-f9dd2f24f8a9` | NeuroSAM | 80 hộp (50 + 30) |
| `TPCN/POWERSAM` | `e08e08e7-896c-4026-8b0b-28a90da32c07` | PowerSAM | 80 hộp (50 + 30) |
| `TPCN/BEAUTYSAM` | `a2ce2d09-12cc-4bb6-995b-69c5f0ee1e51` | BeautySAM | 80 hộp (50 + 30) |

- **Kho thành phẩm:** `ops_core_warehouse_id` = `2973af51-6c35-41f3-a66e-1d30e85f6c07` (`WH-20112026-000002`), cùng kho với 19 SKU.
- **Trạng thái ở M12:** ACTIVE, kích hoạt ngày 01/12/2026. Mã đúng luật `^[A-Z0-9Đ]+(/[A-Z0-9Đ]+)*$`.
- **Nhóm:** "Thực phẩm chức năng", mã nhóm ở M12 là `FUNCTIONAL_FOOD`; loại "Không áp dụng".
- **`GET /v1/skus/{id}` của 4 mã này:**
  - **không có** trường `dietary_type` (hợp đồng chỉ có VEGAN/SAVORY; M3 không đọc trường này, thiếu không sao);
  - `sellable_uoms` = `[{ "uom_code": "hộp", "units_per_box": 1 }]`, không có mục `thùng`;
  - formula, BOM, activation đều rỗng, vì hàng nhập ngoài không có công thức.
- **Tồn và hỏi tồn:** `POST /v1/availability/check` với `uom_code = "hộp"` và `warehouse_id` như 19 SKU. Kết quả mong đợi là 80 với mỗi mã. Lô hết hạn, lô bị giữ hoặc SKU bị khoá bán thì M12 tự trừ ra.
- **`GET /v1/inventory/stock-balances`:** dòng của 4 mã này có `batch_id` rỗng, `lot_code` là số lô nhà sản xuất, `expiry_date` là HSD của lô.
- **CSV nạp link** (`nap-link.sh` cần đúng 3 cột; tệp thật không đưa vào git, nạp xong thì xoá):

```csv
sku_code,ops_core_sku_id,uom_code
TPCN/BOJOSAM,6aab2922-3939-42c8-bdef-244eec652570,hộp
TPCN/NEUROSAM,5ad09c60-1af1-4ba2-9067-f9dd2f24f8a9,hộp
TPCN/POWERSAM,e08e08e7-896c-4026-8b0b-28a90da32c07,hộp
TPCN/BEAUTYSAM,a2ce2d09-12cc-4bb6-995b-69c5f0ee1e51,hộp
```

- **Tệp xác nhận cho bước 3:** Toàn xác nhận 4 mã trên, bằng chứng là bảng này cùng D-m12-152 trong sổ M12. Phúc dùng nội dung bảng làm `source_doc_path` / `source_doc_hash` theo khuôn của SKU_MOI bước 3.

### 2. Việc phía M3 (bước 3–7 của SKU_MOI, Phúc làm)

1. **Migration thêm 4 mã vào `sku_master_codes`** theo khuôn bước 3: `ON CONFLICT DO NOTHING` và khối kiểm nghĩa, không `DO UPDATE`. Hai cột `group_code` và `classification` hiện là của cháo (A/B/C, Mặn/Chay); Phúc đọc ràng buộc cột trong repo rồi chọn giá trị đúng cho thực phẩm chức năng, nếu cần thì thêm giá trị mới.
2. **Tạo sản phẩm Ngưng** (bước 4) và điền thông tin sản phẩm:
   - danh mục "Thực phẩm chức năng";
   - đơn vị "Hộp", `sale_unit_code` = BOX, số trong hộp 1, nhãn trong hộp "Lọ 60 viên";
   - ảnh, mô tả.
3. **Giá** (bước 5): bằng giá web cũ.

   | Sản phẩm | Giá |
   |---|---|
   | BeautySAM | 800.000 |
   | BojoSAM | 640.000 |
   | NeuroSAM | 600.000 |
   | PowerSAM | 800.000 |

   Luật hiện tại tính giá niêm yết bằng giá vốn × 4,4. Phúc xử lý sao cho giá bán ra đúng các số trên.
4. **Nạp link** (bước 6) bằng `nap-link.sh` trên `.99`, dùng CSV ở mục 1. **Nguồn tồn để M2**: KHÔNG ghi dòng MANUAL vào `inventory_sku_stock_sources`. Chờ một vòng đối soát vòng đời.
5. **Bật 4 SKU** (bước 7).
6. **Trang sản phẩm**, phải có trước khi bán thật, không chặn bán thử:
   - câu "Thực phẩm này không phải là thuốc, không có tác dụng thay thế thuốc chữa bệnh";
   - số công bố từng mã: BeautySAM 6375/2019/ĐKSP, BojoSAM 5658/2019/ĐKSP, NeuroSAM 5660/2019/ĐKSP, PowerSAM 6442/2019/ĐKSP;
   - nhà sản xuất: Công ty CP Công nghệ cao Abipha;
   - HSD 36 tháng.
7. **M4:** giữ nguyên chặn tư vấn công dụng thực phẩm chức năng ở production.
8. **Quy tắc cũ:** QT-CHUNG-007 và M3-QT-022 ("TPCN nhập tay ở M3") không còn áp cho 4 mã này (D-m12-152). Phúc sửa tài liệu M3 cho khớp.

### 3. Bật để thử trên `.99` (theo NOI_M12 mục 2; chỉ Phúc chỉnh `.99`)

- **Hiện tại:** mức 1, quan sát (`OPS_CORE_ENABLED=true`, `OPS_CORE_GATE_ENFORCE=false`, giữ hàng tắt).
- **Để thử:** Toàn đồng ý lên **mức 2 rồi mức 3** trên `.99` trong giai đoạn thử. Hiện không có khách thật (D-lead-066), nên bỏ qua điều kiện "quan sát 48–72 giờ" của NOI_M12.
  - Mức 2: `OPS_CORE_GATE_ENFORCE=true`, lên bằng `M34_CONFIRM_ENFORCE=1 ./trien-khai.sh <sha40>`.
  - Mức 3: thêm `OPS_CORE_ALLOCATION_ENABLED=true`.
- **Ảnh hưởng của mức 2:** 19 SKU cháo đang 0 tồn sẽ hiện không bán được. Đúng như vậy, không phải lỗi.
- **Báo giờ:** gửi Toàn giờ bật và giờ tắt từng mức, để bên kho canh log M12 cùng lúc.
- **Lùi:** sửa cờ trong `.env` rồi chạy `docker compose up -d --no-build --wait`. Cách làm ở NOI_M12 mục 2.

### 4. Kịch bản thử hai phía

M3 dùng tài khoản khách thử trên ginsengfood.vn. M12 đọc màn Giữ hàng, Tồn theo SKU (khu "Hàng thành phẩm nhập ngoài"), log API và CSDL chỉ-đọc.

| # | Việc | Phía M3 kiểm | Phía M12 kiểm | Mong đợi |
|---|---|---|---|---|
| T1 | Mở trang 4 sản phẩm | còn hàng, đúng giá | log có `availability/check` cho 4 `sku_id`, trả 200 | bán được 80 |
| T2 | Đặt đơn 2 hộp BojoSAM | đơn tạo, có `allocation_id` | Giữ hàng có 1 giữ chỗ ACTIVE nguồn EXTERNAL_ORDER, lô `BOJOSAM-THU-01` (HSD gần nhất trước) | khả dụng 78, "Đang giữ cho đơn" 2 |
| T3 | Huỷ đơn T2 | đơn huỷ, đã nhả | giữ chỗ RELEASED | khả dụng về 80 |
| T4 | Đặt đơn rồi để quá hạn giữ, không thanh toán | đơn hết hạn | worker tự nhả, giữ chỗ EXPIRED hoặc RELEASED | khả dụng về đủ |
| T5 | Đặt 81 hộp PowerSAM (vượt tồn) | báo hết hàng hoặc không đủ hàng, không tạo đơn treo | 409 `INSUFFICIENT_STOCK`, không có giữ chỗ | tồn không đổi |
| T6 | Đặt 1 đơn 3 hộp NeuroSAM, kho xác nhận | đơn chờ giao | thủ kho xác nhận (CONFIRMED); M3 nhả thì bị từ chối | giữ nguyên 3 hộp |
| T7 | Kho xuất đơn T6 | đơn chuyển giao hàng | "Xuất bán theo phân bổ" chọn lô ngoài, áp dụng, ISSUED, sổ kho ghi giảm | NeuroSAM còn 77 |
| T8 | Kế toán ghi giảm 5 hộp BeautySAM "Xuất bán kênh khác – Nơi bán: Shopee" | lượt hỏi kế (≤ 4 phút) thấy 75 | phiếu giảm duyệt + áp dụng | bán được 75 |
| T9 | Khoá bán thử 1 mã: hồ sơ thu hồi chỉ có hàng nhập ngoài, áp khoá bán | mã đó dừng bán, nhận `STOP_SALE_REQUIRED` | hỏi tồn ra 0, lý do chỉ `SALE_LOCK`; gỡ khoá thì về bình thường | đúng như 19 SKU |
| T10 | Thử lại đơn 2 dòng (BojoSAM + PowerSAM) | đủ 2 dòng | 2 giữ chỗ | mỗi dòng một lệnh giữ |

Xong lượt thử thì ghi kết quả vào bảng này (đạt/không đạt kèm mã đối soát `X-Correlation-Id`) rồi gửi lại Toàn. Số tồn hiện tại là số THỬ: trước khi mở bán thật, M12 nạp lại số thật và báo Phúc.

### 5. Chỗ đọc thêm (Phúc tự đọc trước khi hỏi)
- **M3:** `deploy/m34/ops-core/SKU_MOI.md`, `NAP_LINK.md`, `NOI_M12.md` (mục 2, 3.2), `DONG_BO_TON.md`.
- **Hợp đồng:** repo hợp đồng, nhánh `main`, gồm `schemas/product/sku-sellable-uom.schema.json` và schema allocation.
- **M12:** repo ops-core `main`, gồm `docs/runbooks/release/25-11-sop-kho-giu-hang-m3.md` (mục 3.8 hàng nhập ngoài) và `12-11-14-30-noi-m3-phia-m12-van-hanh-runbook.md`.

## (c) Phần M12 tự canh khi Phúc thử (không gửi)
- **Log API:**
  - `docker logs m12-ops-core-api-1 | grep -E "availability/check|allocations"`, đếm theo `StatusCode`. Ở chế độ Production không có dòng "Request finished", nên đếm `Handled … with Succeeded|Failed` của `ResolveSellableQuantitiesQuery` và `ReserveExternalInventoryAllocation`.
  - Chặn 409 hay 429 bất thường thì báo Phúc.
- **CSDL chỉ-đọc:** `op_inventory_allocation` (item_type `FINISHED_GOODS_EXTERNAL_LOT`, trạng thái), `op_inventory_lot_balance` (khả dụng, đã giữ), `op_inventory_ledger` (dòng ISSUED và phiếu giảm).
- **Kiểm link:** chạy `tools/ops/kiem-link-m3.sh --external-codes <tệp 4 mã>` (D-m12-152 đợt 2). PASS phải đủ 19 + 4 mã và 4 mã đều đơn vị `hộp`.
- **T7, T8, T9 cần người bên kho:** Lan (thủ kho, kế toán) xác nhận/xuất, lập phiếu giảm; người duyệt khác người lập. T9 cần người có quyền thu hồi (chú Dũng, R-RECALL-MGR) hoặc Toàn.
