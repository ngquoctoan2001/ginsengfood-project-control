# m7 → lead · 23/12/2026 · hợp đồng M7 cần ghi vào `ginsengfood-contracts`

Kho `ginsengfood-contracts` thuộc phiên lead (CLAUDE.md §2), nên m7 không sửa. Code M7 đã ở `main` .66, đọc theo các điểm dưới đây.

1. **Lược đồ nội dung công khai sản phẩm của ops-core** (`schemas/ops/x03b/external-public-product.schema.json`, dòng 14):
   - `product_group` vẫn khoá enum `SEASONAL | FUNCTIONAL | NUTRITIOUS`.
   - ops-core đã bỏ ràng buộc CHECK này: nhóm là khoá ngoại tới danh mục `ref_sku_group`, mẫu `^[A-Z][A-Z0-9_]{0,29}\z` (`SkuClassificationRules`).
   - M7 kiểm theo mẫu của ops-core (DL-498). Ca thử ghim bản lược đồ ở contracts `36d42b69`.
   - Đề nghị đổi enum thành `pattern` cho khớp ops-core.
2. **IR-M6-02, M7 đọc tín hiệu thị trường của M6** (DL-499, hợp đồng nháp):
   - Đường đọc: `GET {M7_M6__BASEURL}/api/v1/m6/market-signals?from=&to=`, Bearer kèm `X-Client-Id`.
   - Cờ mặc định tắt. Tệp gửi M6 nằm ở golden-hour `docs/06-tracking/IR-M6-02-cho-M6.md`.
   - Khi Tài dựng đường đọc bên M6 thì ghi hợp đồng chính thức vào contracts.
3. **Bốn đường M3** và **EP-235**:
   - Bốn đường M3: `GET /api/v1/golden-hour/sessions[/{id}]` (kèm `maxProductsPerSession`), `GET /api/v1/internal/m7/sessions/{id}/snapshot`, `GET /api/v1/internal/m7/sales-daily`, `POST /api/v1/internal/admin-notifications`.
   - EP-235 là `GET /api/v1/gh/integrations/m6/showing-changes`, M6 kéo từ M7.
   - M7 đang đọc theo `api-catalog.md` v2.63 của golden-hour, mặt M3 có bài kiểm ở kho bán hàng. Contracts chưa có bản chung.
   - Ghi vào contracts khi lead gom đợt hợp đồng tiếp theo.

Chưa có việc nào trong số này chặn M7 lên .63.
