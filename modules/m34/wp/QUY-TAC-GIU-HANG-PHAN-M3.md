# Phần M3 cho luật "Giữ hàng 7 ngày" — m34 gửi phiên m12 ghép vào `docs/quy-tac/giu-hang-7-ngay.md` (ops-core)

Soạn 03/12/2026 · phiên m34 · theo D-lead-069 (phiên lead: m12 viết tệp luật, m34 gửi đoạn phía M3). Căn cứ: D-m12-168/169, D-m34-153, D-m34-168…171,
mã đã có trên `dev` (verifier ĐẠT 02–03/12). Viết lời thường cho chú Dũng; tên cờ chỉ ở mục "Ảnh hưởng". **Chú duyệt 03/12/2026** (ops-core `e205426ce`); bật trên .99 khi M12 có tồn 19 SKU.

## Luật (backend) — phía bán hàng M3

1. Đơn **giao hàng thu tiền (COD)** đi gọi xác nhận tự động: lúc khách đặt, M3 xin kho thành phẩm (M12) giữ đúng số hàng của đơn. Món nào M3 đang
   nhập tồn tay thì không xin kho giữ.
2. Trong lúc đơn **còn chờ kết quả** (đang gọi, khách không nghe, hoặc nằm hàng chờ nhân viên), M3 tự xin kho gia hạn trước khi hết hạn giữ
   (mỗi lần kho cho tối đa 26 giờ; M3 hỏi lại khi đã dùng nửa thời gian, không hỏi dày hơn 5 phút một lần).
3. Kho giữ **tối đa 7 ngày tính từ lần giữ đầu tiên** của đơn. Khi kho báo hạn ngắn hơn hạn M3 xin (tức đã chạm 7 ngày), M3 báo nhân viên một lần
   "kho sắp nhả hàng" kèm giờ nhả. Qua giờ đó kho nhả; M3 **không** xin giữ lại bằng lượt mới (để lưới 7 ngày có tác dụng).
4. **Không tự huỷ đơn theo giờ.** Đơn chờ nhân viên quá **48 giờ**: gắn nhãn "Chờ lâu" và báo nhân viên một lần. Quá **6 ngày**: tô đỏ
   "Kho nhả sau 24 giờ — cần chốt" và báo khẩn một lần; nhân viên phải bấm Xác nhận hoặc Không xác nhận.
5. **Có kết quả:**
   - Khách bấm 1 và kiểm tồn qua được → đơn "Đã xác nhận". Khách bấm 1 mà kiểm tồn chưa trả lời được → vào hàng chờ nhân viên ngay.
   - Khách bấm 0, nhân viên bấm Không xác nhận, hoặc đơn bị huỷ → **nhả hàng ngay**.
   - Nhân viên bấm Xác nhận ở hàng chờ → đơn "Đã xác nhận".
6. Đơn **đã xác nhận**: M3 tiếp tục gia hạn giữ hàng tới khi kho **chốt soạn hàng** hoặc **xuất kho** đơn đó, hoặc đơn bị huỷ/kết thúc. Trần
   7 ngày của kho vẫn là lưới an toàn (luật 3).
7. Đơn nhiều món mà **một món mất giữ** (kho hết, hoặc chạm 7 ngày): các món còn lại **vẫn được giữ**; M3 báo nhân viên "mất giữ hàng" (khẩn),
   nhân viên kiểm tồn trước khi xác nhận. Đơn không bị huỷ.
8. Kho tạm không trả lời khi gia hạn: M3 hỏi lại sau 1 phút, không coi là hết hàng.

## Luồng trên giao diện

Khách đặt đơn COD trên web → M3 xin kho giữ → M8 gọi khách → (bấm 1 → Đã xác nhận) / (bấm 0 → Đã huỷ, nhả hàng) / (không nghe hết lượt hoặc
kiểm tồn chưa được → hàng chờ) → Quản trị → Quản trị đơn hàng, mục **"Đơn chờ nhân viên hoặc chờ gọi lại"** (nhãn "Chờ lâu" sau 48 giờ, đỏ sau
6 ngày) → người trực (Toàn, Phúc, có quyền xử lý hàng chờ) gọi tay, kiểm kho → **Xác nhận** (giữ tới khi kho soạn hàng) hoặc **Không xác nhận**
(nhả hàng). Báo nhân viên: khối cảnh báo IVR ở Quản trị đơn hàng + email tới người trực (cảnh báo tự động mỗi 5 phút).

## Ví dụ

- **Bình thường:** đặt 9:00 thứ Hai, khách không nghe hết lượt gọi → hàng chờ. Thứ Tư nhân viên gọi được, kiểm kho → Xác nhận → M3 giữ tiếp tới
  khi kho bấm chốt soạn hàng thứ Năm.
- **Chờ lâu:** tới 9:00 thứ Tư (48 giờ) đơn có nhãn "Chờ lâu", email báo người trực. Tới 9:00 Chủ nhật (6 ngày) đơn đỏ, báo khẩn.
- **Chạm 7 ngày:** không ai chốt; 9:00 thứ Hai tuần sau kho nhả hàng. Đơn vẫn nằm hàng chờ (không huỷ), có báo "mất giữ hàng"; nhân viên kiểm tồn
  lại trước khi xác nhận.
- **Một món hết:** đơn 2 món, kho báo món B hết khi gia hạn → món A vẫn giữ, báo nhân viên; nhân viên gọi khách đổi món hoặc Không xác nhận.

## Ảnh hưởng (phía M3)

- Cờ bật trên .99 (Phúc đặt, D-lead-060): `OPS_CORE_ALLOCATION_ENABLED` (đơn thường), `OPS_CORE_GOLDEN_HOUR_ALLOCATION_ENABLED` (Giờ Vàng). Mốc nhắc
  cấu hình được: `IVR_RULES_WAITING_WARN_AFTER=PT48H`, `IVR_RULES_WAITING_CRITICAL_AFTER=P6D`. Chỉ bật khi M12 có tồn bán được cho 19 SKU (bật trước
  thì mọi đơn báo hết hàng) **và** có "Chú duyệt".
- Hợp đồng nối kho `ginsengfood-contracts` `bbf480e` (tổng 10080 phút, mỗi lượt 1560). Mã M3 đã có trên `dev`: giữ hàng chờ xác nhận, giữ sau xác
  nhận, nhãn hàng chờ, cảnh báo email.
- Chế độ gọi cũ (không dùng trên .99) giữ trần 48 giờ như trước. Dữ liệu cũ không đổi.
