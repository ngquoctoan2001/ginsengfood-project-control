# Phiếu giao việc: hết hàng vẫn đăng ký, báo tiến độ, đặt trước theo mốc hàng (M3)

Từ Toàn, 10/12/2026. Gửi Phúc. Phần M4 (chat tư vấn, nhắc khách) Tài làm, phiếu riêng. Hai em nối nhau ở cổng đọc mốc (mục 3.1).

## 1. Luật chú đã duyệt (QĐ-6, bản Word 04/12)
1. **Chỉ cho đăng ký báo lại khi đã có lệnh sản xuất.** Sửa 10/12: bản gửi đầu ghi nhầm "kể cả khi chưa có lệnh"; chú đồng ý câu "Chỉ cho đăng ký báo lại khi có lệnh" (Word 04/12, QT-CHUNG-028).
2. Có **lệnh sản xuất đã duyệt**: báo tiến độ cho khách.
3. Có **mốc hàng đã duyệt**: mới hẹn giao hoặc mở link đặt trước.
4. Tồn bán được quay lại: mới báo **"mua ngay"**.

Không tự lập nhu cầu sản xuất từ số khách đăng ký. Không dùng ngày do AI tự nghĩ ra.

Phần chi tiết bên kho anh đã chốt 09/12:
- Người có quyền duyệt lệnh sản xuất (Quản lý vận hành, Quản lý sản xuất) đặt mốc, một bước, có ghi lý do và lịch sử.
- Mốc là ngày hàng đã qua KCS, nhập kho thành phẩm và bán được, không phải ngày nấu xong.
- Quá ngày mốc mà chưa nhập kho thì chỉ báo "Trễ", ngưng hẹn thêm, chờ mốc mới. Phần mềm không tự lùi ngày.
- Lệnh huỷ, hoặc lệnh đóng mà không nhập kho: bên bán thấy "Đã huỷ" thêm 14 ngày. Số ngày sửa trên màn cấu hình của kho.

## 2. Bên kho đã xong, đang chạy trên .99
- **Màn đặt mốc:** trên chi tiết lệnh sản xuất có khối "Mốc hàng cho bán hàng". Người có quyền nhập ngày có hàng, số hộp và lý do; mỗi lần đổi đều ghi lại, không xoá.
- **Đường đọc:** `GET /v1/skus/{skuId}/production-availability`.
  - `skuId` là mã SKU bên kho, giống hệt `GET /v1/skus/{skuId}` em đang gọi. Bảng đăng ký báo lại lưu `sku_code`, nên đổi qua mã kho bằng liên kết SKU đang có (`OpsCoreSkuLink`).
  - Cùng audience `ginsengfood-ops-core-external-bulk-read-v1` và quyền `SKU_CATALOG_VIEW` như `/v1/skus/{skuId}`. Tài khoản dịch vụ M3 trên .99 (`SVC-M3-SELLABLE`) đã có quyền này, không cần xin quyền hay token mới.
  - Không có sự kiện đẩy sang. Bên bán tự hỏi lại.
- **Hợp đồng:** nhánh chính `ginsengfood-contracts` trên .66, bản `52a95e1`.
  - Tệp: `openapi/ops-core/sku.v1.yaml`, `schemas/ops/x03b/external-sku-production-availability.schema.json`, mẫu `examples/api/x03b/sku-production-availability.response.json`.
  - Repo bán hàng đang ghim submodule ở `1216e06`, trễ 4 commit. **Nâng ghim lên `52a95e1`** trước khi code: bản này có cả hợp đồng giữ hàng 24/48 giờ anh gửi em trước đó.
- **Dữ liệu thử trên .99:** có 28 lệnh đang chạy, chưa lệnh nào có mốc. Khi cổng của em lên, em nhắn anh SKU thử, anh đặt mốc trên màn kho để em thử đủ bốn bậc.

Đọc câu trả lời:

| Trường | Ý nghĩa | Bên bán dùng để |
|---|---|---|
| `has_approved_order` | Có lệnh đã duyệt chưa nhập kho xong | `false`: báo hết hàng, "chưa có lịch", không nhận đăng ký (sửa 10/12). `true`: nhận đăng ký báo lại, báo tiến độ (bậc 2) |
| `orders[].stage` | `NOT_STARTED`, `PREPROCESSING`, `COOKING`, `FREEZING`, `FREEZE_DRYING`, `PACKAGING`, `QC_RELEASE`, `FG_RECEIPT`, `RECEIVED`, `CANCELLED` | Hiện tiến độ bằng lời thường (đang nấu, đang đóng gói, chờ kiểm…) |
| `orders[].milestone` | Mốc đã duyệt; `null` là chưa có | `null`: không hẹn ngày, không mở đặt trước |
| `milestone.available_on`, `quantity`, `uom_code` | Ngày có hàng bán được (lịch Việt Nam), số hộp | Hẹn giao, mở đặt trước (bậc 3), không bán quá số hộp |
| `milestone.state` | `ON_TRACK` · `LATE` (quá ngày chưa nhập kho) · `RECEIVED` · `CANCELLED` | Chỉ mở đặt trước mới khi `ON_TRACK`. `LATE`: ngưng nhận thêm. `CANCELLED`: đóng link, báo khách đã đặt |
| `milestone.revision_no` | Lần sửa thứ mấy | Tăng so với lần đọc trước nghĩa là ngày hoặc số hộp đã đổi: báo khách đã đặt |
| `orders[].updated_at`, `resolved_at` | Giờ đổi gần nhất, giờ kho trả lời | Biết dữ liệu mới tới đâu |

- Lệnh đã huỷ hoặc đã nhập kho còn hiện thêm 14 ngày để báo lại khách.
- **"Mua ngay" (bậc 4) không lấy từ đường này.** Vẫn kiểm tồn như cũ (`POST /v1/availability/check`), chỉ báo mua ngay khi kho trả `SELLABLE`.
- Lệnh nháp, lệnh chưa duyệt, ngày dự kiến trong kế hoạch không bao giờ ra đường này.

## 3. Việc của em

Anh đã rà nhánh `dev`, `PhucApu`, `toandeptrai`: chưa có phần nào của phiếu này. Các mục dưới làm mới hết.

### 3.1 Cổng đọc mốc trong M3 (Tài dùng chung)
- **Đã có:** `OpsCoreHttpClient` và `OpsCoreSkuLifecycleHttpAdapter` trong `back-end/.../inventory/adapter/out/client/opscore/` gọi `/v1/skus/{skuId}`.
- **Còn thiếu:**
  - Một adapter đọc `production-availability` đặt cạnh đó, dùng chung client, giới hạn tốc độ và token.
  - Một cổng (port) trong `inventory/port/in/` để phần M4 gọi qua. Tài không gọi kho thẳng.
- Giữ bản đọc gần nhất theo SKU và hỏi lại theo nhịp cho SKU đang có khách chờ (ví dụ 15 phút). Kho lỗi thì giữ bản cũ kèm giờ, không đoán.
- Gọi thử một lần trên .99 trước. Bị 403 `EXTERNAL_SOURCE_DENIED` hoặc 401 thì nhắn anh, anh mở bên kho.
- Xong phần này thì báo Tài để Tài nối thật.

### 3.2 Đăng ký báo lại trên trang sản phẩm (bậc 1)
- **Đã có:** khách đăng nhập đăng ký và huỷ qua chat tư vấn: bảng `gf_ai_restock_interests` (V474), `AiRestockInterestService`. Bảng hiện chỉ nhận kênh `WEBSITE_CHAT`.
- **Còn thiếu:** trang sản phẩm khi SKU hết hoặc bị khoá chưa có nút "Báo khi có hàng".
  - Thêm nút cho khách đăng nhập, ghi vào **cùng bảng** với một kênh mới (migration mới mở thêm giá trị kênh).
  - Báo Tài trước khi sửa bảng, vì phần chat đang dùng bảng này.

### 3.3 Báo tiến độ trên trang sản phẩm (bậc 2)
- SKU hết mà `has_approved_order = true`: hiện "đang sản xuất" và bước hiện tại.
- Có mốc `ON_TRACK` thì hiện thêm "dự kiến có hàng ngày …". Không có mốc thì không hiện ngày nào.

### 3.4 Đặt trước theo mốc (bậc 3)
- **Hiện M3 chưa có đặt trước.** Đây là việc lớn nhất của phiếu.
- Ghi luật vào tệp `docs/quy-tac/dat-truoc-theo-moc-hang.md` trên `dev` theo mẫu luật (bối cảnh, luật, ví dụ), ghi "Toàn chốt 09/12/2026". Không cần gửi chú.
- Mặc định anh đã chọn, em code theo luôn:
  - **Không thu tiền trước.** Đặt trước chỉ là giữ chỗ theo mốc. Có hàng thì đơn đặt trước thành đơn thường, khách trả COD hoặc VNPAY như đơn thường. Không cầm tiền nên không có hoàn tiền.
  - **Mốc trễ:** giữ đơn đặt trước, báo khách ngày mới khi kho có mốc mới. Khách tự huỷ được lúc nào cũng được.
  - **Lệnh huỷ:** đơn đặt trước của mốc đó huỷ theo, báo khách.
  - **Số hộp mỗi khách:** theo trần số lượng của đơn thường đang có, không thêm trần mới.
- Code được ngay:
  - Chỉ mở đặt trước khi mốc `ON_TRACK`.
  - Đơn đặt trước gắn `production_order_id` và `revision_no` của mốc lúc đặt.
  - Tổng hộp đặt trước của một mốc không vượt `quantity`.
  - Mốc chuyển `LATE` hoặc `CANCELLED` thì đóng nhận đơn mới.
  - Hàng nhập kho (`RECEIVED`) và kiểm tồn ra `SELLABLE` thì đơn đặt trước đi tiếp như đơn thường: giữ hàng, giao.

### 3.5 Màn quản trị: khách chờ hàng theo SKU
- Danh sách SKU đang có khách đăng ký hoặc đặt trước: số khách, ai, kênh, ngày đăng ký, mốc hiện tại, lần sửa.
- Mốc đổi (`revision_no` tăng), chuyển `LATE` hoặc `CANCELLED` thì hiện cảnh báo cho nhân viên biết để báo khách đã đặt.

## 4. Bắt đầu khi
- Ngay. Phía kho đã chạy trên .99, em gọi thật được luôn.
- Thứ tự: nâng ghim hợp đồng → cổng đọc 3.1 (để Tài nối) → 3.2, 3.3 → 3.4, 3.5. Tệp luật đặt trước viết cùng lúc với code.

## 5. Xong khi
- Code trên `dev` (.66), em lên .99.
- Với một SKU thử trên .99, trang sản phẩm hiện đúng bốn trạng thái:
  - chưa có lệnh: hết hàng, chưa có lịch, không có nút đăng ký (sửa 10/12);
  - có lệnh chưa mốc: tiến độ, không ngày;
  - có mốc: ngày và đặt trước;
  - đã nhập kho và `SELLABLE`: mua ngay.
- Đặt trước quá số hộp của mốc bị chặn. Anh đổi mốc trên màn kho thì màn khách chờ hàng thấy lần sửa mới.
- Tệp luật đặt trước nằm trên `dev`, ghi "Toàn chốt 09/12/2026".
