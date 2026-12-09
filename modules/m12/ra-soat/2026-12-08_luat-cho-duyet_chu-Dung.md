# Luật M1–M2 chờ chú duyệt (08/12/2026)

Từ Toàn gửi chú Dũng.

Chiều 08/12 con đối chiếu lại toàn bộ quy tắc chú đã chốt cho M1–M2 với phần mềm hiện tại, gồm sổ hồ sơ và các bản Word chú sửa ngày 03, 04, 05, 08/12. Chỗ nào còn lệch hoặc thiếu, con đã ghi thành luật trong thư mục `docs/quy-tac/` của kho mã ops-core (nhánh `main`); máy chú kéo về là đọc được. Mỗi tệp có phần Luật, Luồng trên giao diện, Ví dụ, Ảnh hưởng, và mục Căn cứ ghi lại lời chú.

Phần mềm đang làm theo các luật này nhưng **chưa dùng trên máy chạy thật** cho tới khi chú duyệt. Chú duyệt tệp nào thì máy chú ghi một dòng vào sổ HO-SO, hoặc chú nhắn Zalo cho con, con ghi "Chú duyệt" vào tệp.

## 1. Tệp luật chờ chú duyệt

| Tệp trong `docs/quy-tac/` | Nội dung chính |
|---|---|
| `ngay-san-xuat.md` | Ngày sản xuất trên tem lấy theo lúc hoàn tất đóng gói cấp 1 (cháo gói), giờ Việt Nam. |
| `truy-xuat-cong-khai.md` | Quét QR của lô đang thu hồi hiện cảnh báo đúng lô. Luật 5 mới: QR tự bật khi lô đủ điều kiện (công tắc mặc định bật). |
| `san-xuat-theo-me.md` | Lần sửa 08/12: dung sai ±2% theo sản phẩm × máy × phiên bản Pilot; số viên/gói ghi trên phiếu kết quả chạy thử. Phiếu kết quả chạy thử hai vai ký, ba kết luận. |
| `giu-hang-48-gio.md` | Kho giữ hàng 24 giờ mỗi lượt, tổng 48 giờ (đúng sổ QT-CHUNG-016), sửa được trên màn cấu hình. Thay luật 7 ngày. |
| `ky-kcs-hai-nguoi.md` | Lần sửa 08/12: ký KCS trên app xưởng và KCS nguyên liệu cũng phải hai người khác nhau. |
| `thu-hoi-cach-ly-khoa-sku.md` | Hàng thu hồi trả về vào khu cách ly; khoá toàn sản phẩm chỉ chú và ban giám đốc, phải có số quyết định và lý do; báo người phụ trách. |
| `dong-phieu-nhap.md` | Quản trị được đóng phiếu nhập nguyên liệu bị kẹt (có lý do); phiếu nhập bao bì do kế toán chốt khi đủ giá. |
| `tra-du-kiem-lai.md` | Hàng trả dư: nhập đúng lô, chờ QC hoặc cách ly; bao đã mở, hàng lạnh, ra khỏi kho lâu thì phải chờ QC. |
| `don-ngoai-ke-hoach.md` | Thêm loại "phát sinh đã xác nhận" và ô mục đích bắt buộc. |
| `nha-cung-cap-tao-nhanh.md` | Tạo nhanh nhà cung cấp trên app không cần tạo tài khoản cổng ngay. |
| `nhiet-do-cap-dong.md` | Có giới hạn đã duyệt thì điền sẵn nhiệt độ cấp đông; chưa có thì công nhân nhập và đánh dấu chờ R&D/QC. Ô thiết bị chọn từ danh mục. |
| `gia-von-ai-xem.md` | Ai được xem giá vốn tạm tính. |
| `qr-thung-tui-combo.md` | QR khách trên hộp, thùng, túi combo; combo lấy gói từ mẻ đã phát hành, ghi lô từng gói. QR nội bộ chỉ xem trên màn quản trị. |
| `phieu-thiet-bi.md` | Lần sửa 08/12: phiếu thiết bị có trên app xưởng; tách kiểm tra và bàn giao, có người nhận. |
| `so-van-hanh-phien-ban.md` | Số vận hành (ngưỡng, dung sai…) đổi theo phiên bản, người duyệt khác người sửa, có giờ hiệu lực. |
| `dot-mrp-dong.md` | Đợt MRP bỏ dở tự hết sau 30 ngày, có nút đóng đợt. |
| `du-bao-theo-ky.md` | Bật dự báo khi đủ 28 ngày bán thật, kế hoạch đề nghị, chú hoặc ban giám đốc duyệt. |
| `cao-chiet-xuat.md` | Cao chiết xuất làm để bán trước. |

## 2. Mấy chỗ con cần chú chốt thêm

1. **Giữ hàng.** Kho giữ 24 giờ mỗi lượt, tổng 48 giờ. Câu chiều 04/12 "tạm giữ đơn hàng không quá 24 giờ" con hiểu là đồng hồ chờ xác nhận của đơn bên bán hàng, đúng ý chú không? Bên bán hàng nhắc "chờ lâu" ở giờ thứ 24 và tô đỏ ở giờ thứ 40 (trước lúc kho nhả 8 tiếng), được không?
2. **Hàng thu hồi trong khu cách ly:** con đề xuất người phát hành lô (vai của chú) duyệt cho ra khỏi cách ly.
3. **Hàng trả dư ra khỏi kho quá 8 giờ** thì phải chờ QC. Số 8 giờ được không?
4. **QR tự bật:** khi gỡ khoá hoặc hết thu hồi, con đề xuất phải bật tay lại, không tự bật.
5. **Giờ hiệu lực của số vận hành:** con đề xuất người sửa chọn giờ, mặc định 00:00 hôm sau, giống số chính sách bán hàng và tài chính. Người duyệt phải khác người sửa; duyệt trễ quá giờ đã chọn thì có hiệu lực ngay lúc duyệt.
6. **Cao chiết xuất** làm để bán trước, phần làm nguyên liệu tính sau. Đúng ý chú không? (câu P2 từ 14/11)
7. **Giá vốn:** ngày 16/11 chú cho kế toán trưởng, kế toán kinh doanh, quản lý kinh doanh, kiểm toán, ban giám đốc xem. Kế hoạch vẫn xem như luật 15/11, được không?
8. **Tiền điện:** M1 không gửi gì, kế toán nhập tay hoá đơn điện trên MISA vào tài khoản 1542. Con hiểu vậy đúng không?
9. **Tạo nhanh nhà cung cấp trên app** không bắt buộc tài khoản cổng (câu QĐ-1 ngày 17/11, chú chưa trả lời).
10. **Gỡ khoá toàn sản phẩm:** con đề xuất làm giống lúc khoá, tức chỉ chú và ban giám đốc được gỡ, phải ghi số quyết định và lý do. Quyền này con chỉ để cho vai ban giám đốc, tài khoản của chú con gán riêng. Được không chú?
11. **Kiểm nhận bao bì khi nhập kho** có cần hai người khác nhau (một người kiểm, một người ký) như phiếu KCS không, hay một người là đủ?
12. **Giá mua trên phiếu nhập:** quản lý kinh doanh được xem giá vốn tạm tính nên mở phiếu nhập kho cũng thấy luôn giá mua nguyên liệu, bao bì. Con để vậy được hông chú, hay chỉ cho thấy giá vốn, còn giá mua chỉ kế toán, kế hoạch, ban giám đốc?

## 3. Sổ của chú nhờ máy chú cập nhật

- Góp ý GY-M12-001 tới 008: phần mã đã nằm trên nhánh chính. Chú chốt Xong, hoặc ghi phần còn lại.
- HO-SO còn thiếu dòng cho 5 luật chú duyệt ngày 03–05/12: KCS hai người, phiếu thiết bị, sản xuất theo mẻ ±2%, giữ hàng, quy cách đóng gói.
- M12-QT-017 còn ghi ±5% (phần mềm dùng ±2%); QT-CHUNG-014 và 016 giữ 48 giờ như chú đã ghi.
