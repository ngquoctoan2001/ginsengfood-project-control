# WP-TPCN — 4 thực phẩm chức năng nhập kho M12 làm "thành phẩm nhập ngoài" để M3 bán

**Trạng thái:** ĐÃ LÊN `.99` bản `dc670ab5f` (30/11 19:33, Production; gồm đợt 1 `623a7f51b`, đợt 2 `aae753fd9`, nghiệm thu `6be7813b1`, khoá bán B `dc670ab5f`). Nghiệm thu M3 cục bộ 25/25 + 25/25. Chưa nạp số thử (Toàn chạy script). Sheet M12-127.
**Căn cứ:** D-m12-152 (Toàn trả m12.258–265) · phân tích `ra-soat/2026-11-30-tpcn-phan-tich.md`.
**Mức kiểm:** Thường khi code. Verifier độc lập chấm một lần trước khi mở bán thật, vì gói này đụng cổng bán và có migration.
**Gốc:** ops-core `main` @ `d804d4449` (đã có D-m12-151: hỏi hộp thì cộng thêm thùng × số hộp/thùng).

## Phạm vi đã chốt
- **Sản phẩm:** 4 SKU BojoSAM, NeuroSAM, PowerSAM, BeautySAM. Không làm Trà Sâm.
- **Đơn vị:** đơn vị bán `hộp`; 1 lọ = 1 hộp, thương phẩm BOX `units_per_box = 1`. Không bán thùng; không cần thương phẩm CARTON nếu kho không đóng thùng.
- **Tồn theo lô:** số lô của nhà sản xuất, NSX, HSD (36 tháng), nhà sản xuất (Abipha), số công bố, số lượng, kho.
- **Số liệu:** hiện là số THỬ để mua bán thử. Trước khi mở bán sẽ seed lại số thật, thay toàn bộ.
- **Kênh khác:** hàng bán ở Shopee, web cũ, hoặc đem tặng thì kế toán lập phiếu điều chỉnh GIẢM trên M12, ghi lý do và nơi bán.
- **Không thuộc M12:** giá (bằng giá web cũ), câu miễn trừ, số công bố trên trang sản phẩm, AI. Các việc này thuộc M3/M4, phần của Phúc.

## Việc của M12
1. **Nguồn tồn của SKU.** Thêm trường nguồn tồn: `PRODUCED` là mặc định cho 19 SKU, `EXTERNAL` cho TPCN. Đặt `is_producible = false`. Không mở truy xuất công khai.
2. **Nhóm và loại SKU.**
   - Thêm nhóm "Thực phẩm chức năng" qua danh mục nhóm (đã sửa được trên màn hình).
   - Thêm loại SKU phù hợp, ví dụ "Không áp dụng".
   - Không đổi hợp đồng: `/v1/skus` bỏ trường `dietary_type` khi loại không thuộc VEGAN/SAVORY, vì `dietary_type` không bắt buộc trong schema.
3. **Lô thành phẩm nhập ngoài.** Thêm bảng mới và một loại hàng tồn mới; dòng tồn gắn với lô này, không gắn đơn vị đóng gói hay mẻ. HSD lấy theo lô.
4. **Nhập và điều chỉnh qua phiếu điều chỉnh tồn có sẵn**, giữ luồng lập → duyệt → áp dụng và luật người lập không tự duyệt.
   - Phiếu TĂNG có lý do "Nhập hàng nhập ngoài / tồn đầu kỳ".
   - Phiếu GIẢM có lý do "Xuất bán kênh khác" (ghi nơi bán), "Xuất tặng/biếu", cùng các lý do hư hỏng hay hết hạn đang có.
   - Có ghi sổ kho.
5. **Cổng bán, tồn, giữ hàng — nhánh EXTERNAL.**
   - Bán được khi SKU ACTIVE, dòng tồn AVAILABLE, không tạm giữ, khoá bán hay thu hồi, và lô còn HSD.
   - Không đòi kích hoạt hoặc công thức, mẻ, FRM-22, truy xuất, QR.
   - `stock-balances` và `availability/check` dùng cùng một luật.
   - Giữ/nhả hàng chọn lô có HSD gần nhất trước.
6. **Giao diện quản trị.**
   - Tạo và sửa lô nhập ngoài.
   - Phiếu điều chỉnh chọn được lô nhập ngoài, có các lý do mới.
   - Màn tồn thành phẩm hiện lô nhập ngoài (SKU, số lô, HSD, số lượng).
7. **Nạp dữ liệu THỬ** bằng script gọi API, không dùng SQL trên production: nhóm, 4 SKU, thương phẩm BOX, lô thử, phiếu tăng đã áp dụng. Chạy trên `.99` sau khi Toàn duyệt.

## Bước kế tiếp
Coder làm phần 1–6, kèm test lọc và script cho phần 7 → phiên chính đọc diff, commit theo đường dẫn → báo fork m12 trước khi lên `.99` → lên `.99` → chạy script nạp số thử → soạn tin và tệp kỹ thuật cho Phúc (4 mã, UUID, đơn vị hộp, liên kết qua `nap-link.sh`, nguồn M2, không đánh dấu MANUAL).

## Đợt 2 — cho 4 mã TPCN đi với M3 giống hệt 19 SKU (Toàn 30/11 chiều: "phần này phải giống với 19 sku")
Rà chỉ đọc @ `623a7f51b`: M3 thật gọi `service-tokens`, `warehouses`, `skus`, `skus/{id}`, `availability/check` (luôn có `warehouse_id` + `uom_code`), `stock-balances`, `allocations` POST/GET, `allocations/release`. Danh mục, hỏi tồn, tồn, giữ/gia hạn/nhả/tự hết hạn/CONFIRMED đã chạy như 19 SKU. Còn khác:
1. `/v1/inventory/ledger` trả 500 cho MỌI SKU sau phiếu nhập hàng ngoài đầu tiên (mapper ném lỗi với loại hàng lạ; `sku_id` null) ⇒ sửa TRƯỚC khi nạp số thử (đã dừng script).
2. Màn "Xuất bán theo phân bổ" lọc cứng `FINISHED_GOODS_UNIT` ⇒ phân bổ TPCN không xuất ISSUED được, treo giữ, chạm trần 80%.
3. `tools/ops/kiem-link-m3.sh` ghim 19 mã ⇒ 4 link TPCN không PASS; giám sát tỷ lệ giữ bỏ dòng ngoài.
4. Không tạo được khoá bán / thu hồi cấp SKU cho EXTERNAL (ảnh chụp phạm vi chỉ suy từ mẻ).
5. Cảnh báo tồn / nhu cầu sản xuất sai cho EXTERNAL (kích hoạt tự tạo mức cảnh báo; bộ đánh giá chỉ đọc FINISHED_GOODS_UNIT ⇒ STOCKOUT giả + tự sinh nhu cầu SX); tạo nhu cầu SX tay không chặn SKU không sản xuất.
6. Outbox không phát `inventory-available-changed` cho EXTERNAL (webhook đang tắt, làm cho đủ).
7. Quản trị chưa nhận lô ngoài: giữ hàng tay, cách ly + nhả cách ly, hàng trả về, huỷ/hết hạn (lô TPCN hết hạn không huỷ được), sổ kho thành phẩm, đối soát sổ↔tồn.
8. Bộ nghiệm thu M3 chưa có ca EXTERNAL (S08–S14).
9. SOP 25-11 + runbook nối M3 còn câu "điều chỉnh tồn không bao giờ bán được qua M3".
Giao 30/11: coder A (backend + tools + tài liệu, khoá `m12/tpcn2-be`) mục 1, 3–6, 7 phần máy chủ, 8, 9; coder B (admin-web, khoá `m12/tpcn2-fe`) mục 2, 7 phần màn.
- D-m12-153 (30/11): khoá bán hồ sơ không mẻ theo phương án B; lên `.99` chung một lượt sau nghiệm thu M3 EXTERNAL đạt.
