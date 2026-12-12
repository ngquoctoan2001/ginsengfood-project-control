# Hướng dẫn: tạo một lệnh sản xuất mới và đặt mốc hàng để M3 đọc được

Từ phiên m12, 12/12/2026. Người làm: Toàn (hồ sơ Chrome Quản trị hệ thống, ops.ginsengfood.vn). Người kiểm phía bán hàng: m34 (Phúc).
Nguồn: đọc mã ops-core và đọc dữ liệu .99 chỉ đọc sáng 12/12. **Chưa chạy thử chuỗi này trên .99**: các bước dưới là đọc từ mã, bước nào chưa chắc có ghi rõ.

## 1. Vì sao phải tạo lệnh mới

- Phía M3 đã đọc được: bản đọc "hàng sắp có" của cả 23 mã SKU đều `ANSWERED` (07:55 sáng 12/12), nhưng `has_approved_order = false` ở cả 23 mã.
- 28 lệnh sản xuất đang có trên .99 đều là chạy thử đã ra mẻ và **đã nhập kho thành phẩm**. Luật mốc hàng (QĐ-6, `docs/quy-tac/moc-lenh-moc-hang.md`) coi lệnh đã nhập kho là "đã có hàng", không còn "đang".
- 18 lượt MRP cũ đã dùng hết số mẻ nên không lập thêm lệnh từ chúng được. Chưa có mốc hàng nào (bảng mốc trống, bảng đã có trên .99).
- Muốn m34 thấy `has_approved_order = true` và một mốc `ON_TRACK`, phải có **một lệnh mới ở trạng thái Đã duyệt, chưa nhập kho, và đặt mốc cho nó**.

## 2. Chọn SKU và vai

- SKU: một mã **sản xuất tại nhà máy** (18 mã A1…C9). TPCN nhập ngoài không tạo nhu cầu được. Cả 18 mã đã liên kết với M3.
- Đề xuất tạm: `A1/CS/DM/HS` (có lệnh chạy thử sớm nhất). Chưa kiểm tồn nguyên liệu của mã này: dò trước (mục 4, bước E) rồi mới bấm.
- Tài khoản: Toàn (R-ADMIN) làm được cả chuỗi. Luật hai người duyệt của phiếu và lệnh đã tắt (Toàn chốt 14/08/2026, seed `self_review_allowed = true`); phiếu sinh từ trước có thể còn chính sách cũ (chưa chắc). Chú Dũng (R-OPS-MGR) ký phiếu và đặt mốc được nhưng **không** tạo lệnh được.

## 3. Chuỗi bước

| # | Màn | Làm gì | Kết quả đúng |
|---|---|---|---|
| A | `/admin/demand-mrp-stock-alert`, tab **Nhu cầu** | Bấm **Tạo nhu cầu**. SKU: mã đã chọn. Cách lập: **Kế hoạch theo mẻ**. Loại mẻ: **Chạy thử**. Số mẻ: **1**. Kg gạo mỗi mẻ: lấy theo đề nghị chạy thử của công thức (lượng này thành lượng gạo neo). Máy: để trống. Nguồn: Kế hoạch chủ quản (mặc định). Bấm **Lập kế hoạch theo mẻ** | Có nhu cầu mới; hệ thống tự sinh PHIẾU 01 nháp (nếu không thấy, lập tay: chưa tra nút) |
| B | `/admin/forms`, PHIẾU 01 | Điền Lý do nhu cầu, Bộ phận phụ trách, Kết luận **ADD_TO_DEMAND_BOARD** (cần ảnh chụp tồn đủ). Lưu nháp, Gửi xác nhận, **Xác nhận phiếu** | PHIẾU 01 CONFIRMED; tự sinh PHIẾU 02 |
| C | PHIẾU 02 (bảng nhu cầu) | Chọn **Đẩy lên MRP**, rà soát APPROVED, lịch đủ đúng số dòng (mỗi dòng có ngày và ca), mọi guard phải PASS (SKU phải đang hoạt động, không khoá bán, không thu hồi). Ký | Tự sinh PHIẾU 03 |
| D | PHIẾU 03 (chốt công thức) | Kết luận **Đã chốt công thức**. **Ghi lại mã phiên bản công thức** trên phiếu (mẻ thử có thể không phải "G1"). Ký | MRP tự chạy và hoàn tất; tự sinh PHIẾU 04 nháp. Nút "Chạy MRP" luôn khoá, đúng thiết kế |
| E | PHIẾU 04, 05, các phiếu mua (06/07/08), nhập nguyên liệu, nhập bao bì | Đi tiếp chuỗi tới khi có **một phiếu nhận nguyên liệu** ở trạng thái Accepted/PartiallyAccepted/Closed gắn yêu cầu mua hoặc thu hoạch của lượt MRP, và **một phiếu nhập bao bì** QC_CHECKED hoặc READY_FOR_PACKAGING | Đây là đoạn dễ kẹt nhất. MRP không có yêu cầu mua/thu hoạch nào thì luôn "chưa sẵn sàng" |
| F | `/admin/production/orders` | **Tạo lệnh sản xuất**. Chọn "MRP đã hoàn tất" (lượt vừa chạy). Phiên bản công thức: **trùng bản ở PHIẾU 03**; loại "Tỷ lệ % theo nguyên liệu neo". Chọn mẻ 1/1. Ngày kế hoạch: tuỳ ý | Lệnh trạng thái Nháp |
| G | Chi tiết lệnh | **Gửi duyệt** (Nháp sang Mở). Rồi mở phiếu **Lệnh sản xuất** từ đầu trang, chọn **Mở lệnh sản xuất** (MO_LENH), gửi và ký. Cần đủ 7/7 điều kiện: tồn từng nguyên liệu cấp được (lô QC_PASS, không giữ, có vị trí kho) ≥ định mức, bao bì nhận đủ, không khoá bán, đã có chữ ký | Lệnh **Đã duyệt** |
| H | Chi tiết lệnh, khối **Mốc hàng cho bán hàng** | Bấm **Đặt mốc**: ngày có hàng (từ hôm nay, giờ VN), số hộp (1 đến 1.000.000), lý do. Lệnh phải đang Đã duyệt / Đang sản xuất / Tạm dừng / Đã xong và chưa nhập kho | Khối hiện mốc, lần sửa 1 |
| I | (m34) | Báo m34 mã SKU và mã lệnh. m34 kiểm bản đọc của SKU đó ở M3 | `has_approved_order = true`; lệnh hiện `stage` (chưa bắt đầu…); `milestone.state = ON_TRACK`, đúng ngày và số hộp |

## 4. Những chỗ có thể kẹt

- Mẻ thử đòi công thức đang vận hành, loại tỷ lệ %, giai đoạn chạy thử. Mẻ "Sản xuất" thì đòi chốt chạy thử đã duyệt và máy có chuẩn duyệt: **không dùng loại này**.
- Bước E đòi nguyên liệu và bao bì thật đã nhập kho đạt kiểm. **Đã kiểm 12/12 trên .99 (chỉ đọc): cả 18 mã đều thiếu tồn nguyên liệu lõi** (gạo, sâm Savigin, kỷ tử, bí đỏ, đậu xanh, nấm kim châm, táo tàu, củ cải, mướp, rong biển, nấm hương, hành tây, hương sâm…): khoảng 13–16 thành phần mỗi mã phải nhập mới, mỗi thành phần một lô đạt kiểm. Bao bì thì còn đủ (54 lô đạt kiểm). Nên không có mã nào qua bước G nếu không nhập nguyên liệu trước; đổi mã không tránh được.
- Tạo lệnh ở F sinh luôn phiếu Lệnh sản xuất; nếu phiếu nhận nguyên liệu hoặc bao bì chưa đủ thì báo lỗi, quay lại E.
- **Đã chạy thật 12/12 (lệnh `PO-14122026-000003`), ba chỗ kẹt cần biết:**
  1. Mẻ chạy thử không sinh dòng bao bì ở PHIẾU 05, nên nút lập phiếu 08 (mua bao bì) bị ẩn. Đường qua: tạo đề nghị bao bì ở PHIẾU 04 ("Đề nghị bao bì của đợt"), rồi sinh phiếu 08 bằng chức năng có sẵn của hệ thống (POST `…/operational-forms/templates/PACKAGING_PURCHASE_REQUEST/resolve`, header `X-Idempotency-Key` và `X-CSRF-Token` lấy từ cookie của chính phiên đăng nhập). Ký phiếu 08 (kết luận "Yêu cầu mua bao bì") thì đề nghị thành "Đã duyệt"; sau đó lập phiếu nhập bao bì gắn đề nghị, quyết định dòng, "Nhận hàng vào kho", "Chốt phiếu" (ra "Sẵn sàng đóng gói"). Nên có nút sinh phiếu 08 trên giao diện cho mẻ thử: đề xuất việc nhỏ cho phiên code.
  2. Nhập đúng nguyên liệu theo công thức, không theo tên gần giống: "Rong biển" (ING_RONG_BIEN) khác "Rong biển kombu / wakame" (ING_RONG_BIEN_KOMBU_WAKAME); nhập nhầm thì cổng 5 báo thiếu.
  3. Bản chụp điều kiện trên phiếu Lệnh sản xuất tính lúc sinh phiếu và vẫn hiện 5/7 sau khi đã đủ lô; hệ thống tính lại lúc xác nhận phiếu nên cứ gửi duyệt và xác nhận bình thường.
- Lệnh đã duyệt rồi mà muốn đổi mốc: đặt mốc mới, bắt buộc ghi lý do, mốc cũ giữ trong lịch sử.
- Chưa kiểm: seed quyền trên .99 có thể đã sửa qua màn Vai/Quyền; các nút "lập tay" PHIẾU 01 khi không tự sinh.

## 5. Sau khi xong, m34 kiểm gì

- Bản đọc theo SKU: `read_status = ANSWERED`, `has_approved_order = true`, một lệnh có `order_status`, `stage`, `milestone` (ngày, số hộp, đơn vị hộp, lần sửa 1, trạng thái `ON_TRACK`), `observed_at` mới.
- Đổi mốc một lần ở H (ghi lý do) thì m34 thấy `revision_no = 2`.
- Không bấm tạo đơn đặt trước thật hay nhắn khách khi thử.
