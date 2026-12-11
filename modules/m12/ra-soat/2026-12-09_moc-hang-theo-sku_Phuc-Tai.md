> Bản cũ, không gửi. Đã thay bằng [phiếu Phúc](2026-12-10_phieu-giao-viec_Phuc.md) và [phiếu Tài](2026-12-10_phieu-giao-viec_Tai.md) ngày 10/12.

# Mốc lệnh và mốc hàng theo SKU: cách M3, M4 đọc từ kho

Từ Toàn, 09/12/2026. Gửi Phúc (M3) và Tài (M4).

## Luật chú đã duyệt (QĐ-6, bản Word 04/12)
1. SKU hết hoặc bị khoá: khách vẫn đăng ký báo lại được, kể cả khi chưa có lệnh sản xuất.
2. Có lệnh đã duyệt: báo tiến độ cho khách, theo nguồn và theo quyền.
3. Có mốc hàng đã duyệt: mới hẹn giao hoặc gửi link đặt trước.
4. Tồn bán được quay lại: mới báo "mua ngay".

Không tự lập nhu cầu sản xuất từ số khách đăng ký. Không dùng ngày do AI tự nghĩ ra.
Phần chi tiết anh đã chốt 09/12: người duyệt lệnh sản xuất đặt mốc; mốc là ngày hàng qua KCS, nhập kho và bán được; quá mốc chỉ báo "Trễ", không tự lùi ngày; lệnh huỷ còn hiện 14 ngày.

## Bên kho đã có gì
Code đã xong trên nhánh chính của kho và hợp đồng. Anh đẩy lên .66 rồi cập nhật máy thử .99, xong anh báo em.

- Trên chi tiết lệnh sản xuất có khối **"Mốc hàng cho bán hàng"**. Người có quyền đặt mốc nhập ngày có hàng (ngày hàng đã qua KCS, nhập kho thành phẩm và bán được), số hộp và lý do. Mỗi lần đổi đều phải ghi lý do và được lưu lại, không xoá.
- Một đường đọc mới cho bên bán: `GET /v1/skus/{skuId}/production-availability` (operationId `getSkuProductionAvailabilityV1`).
  - Dùng tài khoản dịch vụ M3 đang có, quyền `SKU_CATALOG_VIEW`. Không cần xin quyền mới.
  - Hợp đồng: `openapi/ops-core/sku.v1.yaml` và `schemas/ops/x03b/external-sku-production-availability.schema.json` trong `ginsengfood-contracts`.
  - Không có sự kiện đẩy sang. Bên bán tự hỏi lại theo nhịp của mình, ví dụ 15 phút một lần cho SKU đang có khách chờ.

## Đọc câu trả lời thế nào

| Trường | Ý nghĩa | Bên bán dùng để |
|---|---|---|
| `has_approved_order` | Có ít nhất một lệnh đã duyệt chưa nhập kho xong | `false`: chỉ nhận đăng ký báo lại, trả lời "chưa có lịch" (bậc 1). `true`: được báo tiến độ (bậc 2) |
| `orders[].stage` | Lệnh đang ở bước nào: `NOT_STARTED`, `PREPROCESSING`, `COOKING`, `FREEZING`, `FREEZE_DRYING`, `PACKAGING`, `QC_RELEASE`, `FG_RECEIPT`, `RECEIVED`, `CANCELLED` | Báo tiến độ bằng lời thường (đang nấu, đang đóng gói, chờ kiểm…) |
| `orders[].milestone` | Mốc đã duyệt. `null` là chưa có mốc | `null`: không hẹn ngày, không gửi link đặt trước |
| `milestone.available_on`, `quantity` | Ngày có hàng bán được (lịch Việt Nam) và số hộp | Hẹn giao, mở link đặt trước (bậc 3), không đặt trước quá số hộp |
| `milestone.state` | `ON_TRACK` đúng hẹn · `LATE` đã quá ngày mà chưa nhập kho · `RECEIVED` đã nhập kho · `CANCELLED` lệnh bị huỷ | Chỉ hẹn mới khi `ON_TRACK`. `LATE` thì ngưng hẹn thêm, chờ mốc mới. `CANCELLED` thì báo khách đã hẹn là chưa có lịch mới |
| `milestone.revision_no` | Lần sửa thứ mấy | Tăng lên so với lần đọc trước: ngày hoặc số hộp đã đổi, báo lại khách đã hẹn |
| `orders[].updated_at`, `resolved_at` | Giờ thay đổi gần nhất, giờ kho trả lời | Biết số liệu mới tới đâu |

- Lệnh đã huỷ hoặc đã nhập kho còn hiện thêm 14 ngày để bên bán báo lại khách. Số ngày này đổi trên màn Cấu hình vận hành của kho.
- **"Mua ngay" (bậc 4) không lấy từ đường này.** Vẫn hỏi kiểm tồn như cũ (`POST /v1/availability/check`); chỉ báo mua ngay khi kho trả `SELLABLE`.
- Lệnh nháp, lệnh chưa duyệt, ngày dự kiến trong kế hoạch không bao giờ ra đường này.

## Việc từng người
- **Phúc (M3):** link đặt trước chỉ mở khi có mốc `ON_TRACK`, gắn với `production_order_id` và `revision_no` của mốc đó, không bán quá `quantity`. Màn xem danh sách khách đăng ký báo lại theo SKU. Mốc đổi (`revision_no` tăng) hoặc lệnh huỷ thì báo nhân viên để báo khách.
- **Tài (M4):** đọc đường này để báo tiến độ, hẹn ngày, báo "có hàng" theo đúng bốn bậc trên. Kiểm khách đồng ý nhận tin, mỗi người chỉ nhắc một lần cho mỗi lần đổi mốc, đăng ký và link có hạn. M4 đọc qua M3 (dùng chung tài khoản dịch vụ). Thêm Messenger và Zalo khi bộ gửi tin chủ động xong.

## Xong khi
- M3 và M4 đọc được mốc của một SKU thử trên máy thử, hiện đúng bốn bậc với một lệnh thử: chưa có lệnh, có lệnh chưa có mốc, có mốc, đã nhập kho.
- Đổi mốc trên màn kho thì bên bán thấy lần sửa mới và báo lại đúng khách đã hẹn.
