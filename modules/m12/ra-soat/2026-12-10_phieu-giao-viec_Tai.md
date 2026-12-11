# Phiếu giao việc: chat tư vấn trả lời và nhắc khách theo mốc hàng (M4)

Từ Toàn, 10/12/2026. Gửi Tài. Phần M3 (trang sản phẩm, đặt trước, cổng đọc mốc) Phúc làm, phiếu riêng. Em đọc mốc qua cổng của Phúc, không gọi kho thẳng.

## 1. Luật chú đã duyệt (QĐ-6, bản Word 04/12)
1. **Chỉ cho đăng ký báo lại khi đã có lệnh sản xuất.** Sửa 10/12: bản gửi đầu ghi nhầm "kể cả khi chưa có lệnh"; chú đồng ý câu "Chỉ cho đăng ký báo lại khi có lệnh" (Word 04/12, QT-CHUNG-028).
2. Có **lệnh sản xuất đã duyệt**: báo tiến độ cho khách.
3. Có **mốc hàng đã duyệt**: mới hẹn giao hoặc gửi link đặt trước.
4. Tồn bán được quay lại: mới báo **"mua ngay"**; nhắc đúng người, một lần.

Không tự lập nhu cầu sản xuất từ số khách đăng ký. **Không dùng ngày do AI tự nghĩ ra.**

Phần chi tiết bên kho anh đã chốt 09/12:
- Người có quyền duyệt lệnh sản xuất đặt mốc, một bước, có ghi lý do và lịch sử.
- Mốc là ngày hàng đã qua KCS, nhập kho thành phẩm và bán được.
- Quá ngày mốc mà chưa nhập kho thì chỉ báo "Trễ", ngưng hẹn thêm. Phần mềm không tự lùi ngày.
- Lệnh huỷ, hoặc lệnh đóng mà không nhập kho: bên bán thấy "Đã huỷ" thêm 14 ngày.

## 2. Dữ liệu em nhận
- Phía kho đã chạy trên .99: `GET /v1/skus/{skuId}/production-availability`.
- Hợp đồng nằm trên nhánh chính `ginsengfood-contracts` (.66, bản `52a95e1`):
  - schema `schemas/ops/x03b/external-sku-production-availability.schema.json`;
  - mẫu `examples/api/x03b/sku-production-availability.response.json`.
- Phúc bọc lại thành cổng trong M3, em nhận đúng các trường này.

| Trường | Chat dùng để |
|---|---|
| `has_approved_order = false` | "Hiện hết hàng, chưa có lịch sản xuất", mời khách chọn sản phẩm khác; **không nhận đăng ký** (sửa 10/12) |
| `orders[].stage` | Báo tiến độ bằng lời thường: đang sơ chế, đang nấu, đang sấy, đang đóng gói, chờ kiểm chất lượng, chờ nhập kho (bậc 2) |
| `orders[].milestone = null` | Có lệnh nhưng chưa có mốc: chỉ báo tiến độ, **không nói ngày** |
| `milestone.state = ON_TRACK`, `available_on` | "Dự kiến có hàng ngày …" và gửi link đặt trước của M3 (bậc 3) |
| `milestone.state = LATE` | Không hẹn thêm. Nói "lịch đang chậm, có lịch mới em báo" |
| `milestone.state = CANCELLED` | Báo khách đã được hẹn: lịch cũ huỷ, chưa có lịch mới |
| `milestone.revision_no` tăng | Ngày hoặc số hộp đã đổi: báo lại khách đã được hẹn |

- **"Mua ngay" (bậc 4)** chỉ khi kiểm tồn của kho ra `SELLABLE` như chat đang làm, không theo mốc.

## 3. Việc của em

Anh đã rà nhánh `dev`, `dev015`: chưa có phần nào của phiếu này. Đăng ký "báo khi có hàng" trong chat thì đã có từ trước.

### 3.1 Câu trả lời chat theo bốn bậc
- **Đã có:** đăng ký và huỷ "báo khi có hàng" trong chat web cho khách đăng nhập: `AiRestockInterestService`, `AiRestockInterestIntent`, bảng `gf_ai_restock_interests` (V474).
- **Còn thiếu:** khi khách hỏi một SKU hết hàng, chat chưa đọc lệnh và mốc. Thêm bước đọc qua cổng của Phúc rồi trả lời đúng bảng ở mục 2.
- **Sửa 10/12:** đăng ký báo lại trong chat hiện nhận cả khi chưa có lệnh. Thêm điều kiện: chỉ nhận khi `has_approved_order = true`.
- **Thêm 10/12:** hàng về thì nhắc khách đã đặt trước vào xác nhận đơn trong 24 giờ. Phúc đưa sự kiện kèm link xác nhận và giờ hết hạn.
- Ngày trong câu trả lời **chỉ lấy từ `available_on`**.
  - Thêm chốt kiểm: câu trả lời có ngày mà ngày đó không có trong dữ liệu kho thì chặn, trả câu mẫu.
  - Có test cho chốt này.
- Kho không trả lời được thì nói "em chưa xem được lịch, anh/chị đăng ký để em báo", không đoán.

### 3.2 Nhắc khách đã đăng ký
- Sự kiện cần nhắc:
  - có mốc mới (`ON_TRACK` lần đầu);
  - mốc đổi (`revision_no` tăng);
  - mốc huỷ;
  - có hàng (`SELLABLE`).
- Mỗi khách nhắc **một lần cho mỗi sự kiện** của mỗi SKU. Ghi lại đã nhắc lần nào để không nhắc trùng khi hỏi lại kho.
- Trước khi gửi, kiểm khách **đồng ý nhận tin** trong sổ đồng ý đang có (V39). Chưa đồng ý thì không gửi, chỉ hiện khi khách mở chat lần sau.
- Khi có Messenger, Zalo: tin chủ động chỉ gửi từ 08:00 tới trước 22:00 (QT-CHUNG-023).

### 3.3 Luật M4
Ghi vào tệp `docs/quy-tac/` trên `dev` theo mẫu luật, ghi "Toàn chốt 09/12/2026". Không cần gửi chú. Mặc định anh đã chọn, em code theo luôn:
- **Hạn đăng ký báo lại: 90 ngày**, sửa trên màn cấu hình. Hết hạn thì thôi nhắc, khách đăng ký lại được.
- **Kênh nhắc:** chỉ chat web. Tin chờ sẵn, hiện khi khách mở chat lần kế. Messenger và Zalo thêm khi bộ gửi tin chủ động xong.
- **Câu mẫu:** em soạn cho từng bậc, ghi trong tệp luật.

## 4. Bắt đầu khi
- 3.1, 3.2, 3.3: ngay, dùng dữ liệu giả theo mẫu trả lời của hợp đồng.
- Nối thật: khi cổng đọc mốc của Phúc lên `dev`.
- Thử với dữ liệu thật: khi Phúc lên .99 phần M3. Phía kho đã sẵn; cần SKU thử có mốc thì nhắn anh đặt.

## 5. Xong khi
- Code trên `dev` (.66), Phúc lên .99.
- Với một SKU thử trên .99, chat trả lời đúng bốn trạng thái:
  - chưa có lệnh;
  - có lệnh chưa mốc;
  - có mốc: có ngày và link đặt trước;
  - có hàng.
- Không câu trả lời nào có ngày ngoài dữ liệu kho (test của chốt kiểm xanh).
- Khi anh đổi mốc trên màn kho: khách thử đã đăng ký nhận đúng một lần nhắc. Khách thử chưa đồng ý nhận tin thì không nhận tin chủ động, nhưng tự mở chat vẫn thấy cập nhật (sửa 10/12 cho khớp mục 3.2: đó là trả lời khách, không phải tin tiếp thị, theo QT-CHUNG-023).
- Tệp luật M4 nằm trên `dev`, ghi "Toàn chốt 09/12/2026".
