# Trả lời 6 câu về giữ hàng và đặt trước (M3)

Từ Toàn, 10/12/2026. Gửi Phúc. Theo luật chú đã chốt trong hồ sơ quản lý hệ thống và bản Word chú sửa ngày 04/12.

## 1. Giữ hàng (gấp)
- **Kho đang để:** "Giữ hàng mỗi lượt" **24 giờ**, "Tổng thời gian giữ một đơn" **48 giờ** tính từ lần giữ đầu. Đây là số mặc định, chưa ai sửa trên màn Cấu hình vận hành, và đúng luật chú QT-CHUNG-016.
- **Từ 09:1x sáng nay** bản kho trên .99 đã từ chối lượt xin giữ quá 24 giờ (lỗi 422 ở `expires_at`).
- Log 48 giờ chưa thấy từ chối là vì từ 07/12 20:19 web chưa xin giữ lượt nào. 6 lượt cuối đều trước bản kho mới.
- **Anh duyệt:** em đổi trên .99 như file giữ hàng 24/48 giờ anh gửi hôm 09/12:
  - `OPS_CORE_ALLOCATION_EXTEND_HOLD` và `OPS_CORE_ALLOCATION_MAX_HOLD` về `PT23H50M`, chừa 10 phút lệch đồng hồ giữa hai máy;
  - `OPS_CORE_ALLOCATION_RECONCILE_PENDING_AGE` để `PT25H`;
  - rồi khởi động lại BE.
- Xong nhắn anh, anh xem bên kho có lượt giữ mới đúng 23 giờ 50.

## 2. Đăng ký báo lại: em nói đúng
- Chú đồng ý câu **"Chỉ cho đăng ký báo lại khi có lệnh"** (bản Word 04/12, mục QĐ-6), và hồ sơ chú QT-CHUNG-028 cũng ghi vậy.
- Phiếu anh gửi ghi "kể cả khi chưa có lệnh" là anh chép nhầm. Tệp luật bên kho anh đã sửa lại theo đúng câu chú.
- Em làm theo đường đọc mốc:
  - `has_approved_order = false` (chưa có lệnh):
    - không hiện nút "Báo khi có hàng", không nhận đăng ký;
    - trang báo hết hàng, chưa có lịch, kèm link sản phẩm khác để khách chọn (chú dặn vậy ở bản Word 03/12).
  - `has_approved_order = true`: hiện nút đăng ký kèm tiến độ (bậc 2).
  - Có mốc `ON_TRACK`: thêm ngày và đặt trước (bậc 3).
- Ai đã đăng ký rồi mà sau đó lệnh bị huỷ: giữ đăng ký tới hết hạn, chỉ không nhận thêm.
- Phần chat của Tài anh đã nhắn sửa cho khớp.

## 3 và 4. Hàng về thì ai mua trước, đặt trước thành đơn thật
Luật chú:
- giữ hàng mỗi lượt 24 giờ (QT-CHUNG-016);
- bản Word 04/12 chú ghi thêm: "trong tất cả tình huống thời gian tạm giữ đơn hàng không quá 24 giờ".

Nên làm vầy, không cần web giữ riêng 24–48 giờ:
- **Giữ bằng giữ hàng của kho, ai đặt trước giữ trước.**
  - Khi mốc chuyển `RECEIVED` và kiểm tồn ra `SELLABLE`, M3 xin giữ hàng ở kho cho từng đơn đặt trước, theo thứ tự đặt.
  - Dùng đúng đường giữ hàng em đang dùng cho đơn thường, một lượt 23 giờ 50, **không gia hạn**.
  - Giữ được tới đâu thì tới đó, người sau chờ hoặc vào hàng đợi.
  - Hàng đã giữ thì khách khác bấm "Mua ngay" không lấy được.
- **Khách tự xác nhận trong 24 giờ:**
  - Khách chọn địa chỉ, chọn COD hoặc VNPAY (VNPAY giảm 2% theo QT-CHUNG-034). Bấm xác nhận thì đơn đặt trước thành đơn thường, đi tiếp giữ hàng → giao như cũ.
  - Quá 24 giờ thì nhả giữ, huỷ đơn đặt trước đó, xin giữ cho người kế tiếp.
- **Xin giữ trước rồi mới báo khách,** để khách bấm là chắc có hàng.
- **Ai báo khách:**
  - Tài gửi tin nhắc. Sự kiện "có hàng" đã nằm trong phiếu của Tài; em đưa Tài sự kiện kèm link xác nhận.
  - Phần em:
    - trang tài khoản/đơn của khách hiện đơn đặt trước đang chờ xác nhận, có nút xác nhận và giờ hết hạn;
    - màn khách chờ hàng hiện ai sắp hết 24 giờ, để nhân viên gọi nhắc.

## 5. Số hộp mỗi khách
- Đồng ý đặt trần riêng cho đặt trước: **mặc định 6 hộp mỗi mã mỗi khách**.
- Chỉnh trên màn quản trị, có phân quyền và nhật ký đổi, không cứng trong code. Số chính sách đổi trên giao diện theo QT-CHUNG-006; khi chạy thật thì chú duyệt số.

## 6. Mấy ca lẻ
- **Mốc giảm số hộp xuống dưới số đã đặt:** đồng ý.
  - Ai đặt trước được trước, phần dư chờ mốc sau, ngưng nhận thêm.
  - Người bị dời phải được báo: màn khách chờ cảnh báo, Tài nhắc khách.
- **Lệnh tạm dừng:** đồng ý không nhận đặt trước mới, đơn đã đặt giữ nguyên.
  - Lưu ý: đường đọc vẫn trả mốc `ON_TRACK` khi lệnh `ON_HOLD`, vì trạng thái mốc chỉ xét ngày.
  - Nên em xét thêm `order_status = ON_HOLD` thì đóng nhận mới.
- **Một mã hai lệnh:** đồng ý, mỗi đặt trước gắn một lệnh. Nhận vào lệnh có mốc `ON_TRACK` sớm nhất còn chỗ.
- **"Số hộp" của mốc là cả lệnh** (cả số hộp dự kiến nhập kho của lệnh đó). Kho không chia theo kênh bán.
  - Để còn hàng cho Giờ Vàng và nhà phân phối, tổng đặt trước của một mốc **tối đa 50% số hộp của mốc**.
  - Số % chỉnh trên màn quản trị như số ở câu 5.

## Thứ tự làm
Chú chốt sáng nay (QT-CHUNG-037): bán 4 sản phẩm thực phẩm chức năng trước; cháo sâm chờ pilot, sản xuất, nhập kho xong mới mở bán. Đặt trước chưa cần cho đợt mở bán đầu, nên em làm theo thứ tự:
1. Hôm nay: hạ giữ hàng về 23 giờ 50, khởi động lại BE.
2. Cổng đọc mốc cho Tài (nâng ghim hợp đồng trước).
3. Nút báo lại theo luật mới và hiện tiến độ trên trang sản phẩm.
4. Đặt trước: xin giữ, xác nhận 24 giờ, trần, màn khách chờ hàng.
