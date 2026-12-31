# Trạng thái — m34

**31/12/2026, 14:2x** · Rà chỗ dùng SMS và Zalo ZNS cho Toàn đăng ký brandname: [bảng](ra-soat/2026-12-31-sms-va-zns.md). Mã xác minh trên .99 đi thật qua ZNS (nhận 8, trượt 2 vì không có Zalo); chưa chỗ nào gửi SMS; tin chăm sóc khách tắt và thiếu bộ nối Zalo. `dev` vẫn `c081cb6e8`, .99 = `100370a27` (30/12, nằm trong `may-thu` `2cf279a3f`). `M4-PLAN` lấy bản mới lỗi. [Nhật ký](nhat-ky/2026-12-31.md).

**29/12/2026, 07:51** · Đã chụp hai bộ giao diện thành Word cho Toàn xem: khách chưa đăng nhập (74 màn, còn ba biểu mẫu đăng ký chưa chụp) và nhà khởi nghiệp (37 màn). Từ 26/12 chỉ có quyền xem ở .66 (D-m34-209): không đẩy, không gộp, không deploy. `toandeptrai` ở máy trước remote 19 commit. [Nhật ký 29/12](nhat-ky/2026-12-29.md) · [28/12](nhat-ky/2026-12-28.md).

**26/12/2026, 14:02** · .99 = `ce798e2e9` (máy chú, 13:57, V540.2), trên nền `dev` `c081cb6e8`. `dev` thiếu 16 commit của .99 nên không đưa `dev` lên .99. `toandeptrai` có thêm phần M8, V539_2 phải đổi số. Phần tiền chờ chú thử. Các mục dưới còn theo ngày 23/12, mới hơn xem [nhật ký 26/12](nhat-ky/2026-12-26.md) và [25/12](nhat-ky/2026-12-25.md). Nội dung cũ của tệp này (14/12) xem lịch sử git. [Nhật ký](nhat-ky/2026-12-23.md) · [Việc còn lại](VIEC_CON_LAI.md) (bản 16/12, chưa làm mới).
Sẵn sàng theo thang nội bộ: **46%**, chấm 01/12, chưa chấm lại. Điểm máy chú 22/12: M3 46,8, ngưỡng 85. **Chưa đủ điều kiện mở bán.**

## Mốc dữ liệu
- **Đồng bộ dev 23/12 (D-m34-201):** `dev` tua thẳng lên `may-thu` lúc 14:47, 144 commit. Rồi gộp xuống `toandeptrai`, xung đột một tệp. Kiểm: [nhật ký](nhat-ky/2026-12-23.md). Bộ đủ CHƯA CHẠY.
- .99 chạy `8b817ba62` từ 08:29 23/12 (lượt 332, V534). `toandeptrai` có thêm V535_1, V535_2.

## Đang chạy hoặc dở
- **Phiên «M34: giữ kho cả đơn QĐ-113 C phía bán hàng»** đang giữ gói F7: mục 1, 2, 5 đã đẩy thành !120. Còn mục 8, 6, 7 (API M8 đã có ở `3135dacb`), mục 4 chờ F3 của phiên m8, mục 3 hết vướng nền, còn chờ chú ghi một dòng thay QĐ-133 A.
- Máy chú đang viết gọi xác minh chủ số điện thoại (QĐ-183 A, giữ V535), chưa đẩy. Thứ tự lên .99: V535 → V535_1 → V535_2.
- Checkout bán hàng còn 6 tệp dở không phải của phiên này: 5 ảnh bằng chứng tháng 11 và nhật ký tuần của Tài. Để nguyên.
- Khoá: không còn khoá nào ở kho bán hàng.

## Yêu cầu gộp chưa vào `dev`
- Toàn: !120 (F7, phần bấm 0 của đơn đã trả tiền là loại 1, chờ chú duyệt). !62, !80 là bản cũ, phần tiếp nối nằm ở !98, !85.
- Tài: !115 (chat, khách đau sau khi ăn), !117 (màn quản trị tri thức AI), !118 (hoàn tiền VNPAY), !119 (nút vận đơn SPX).
- Chú: !58 (đơn nhà phân phối), !83 (đơn quá hạn không nhận VNPAY), !84 (sự kiện, V537), !85, !98 (giữ kho cả đơn, V535_2), !93 (nhà khởi nghiệp, V536), !97 (xử lý VNPAY).
- !109–!112 của Tài nay đã nằm trong `dev`. Toàn đã thử !110 Đạt sáng 23/12; !109, !111, !112 chưa thấy ghi thử Đạt.

## Việc chặn
- **Chú Dũng:** duyệt loại 1 cho !120; QĐ-186 (cách bắt đầu và giờ gọi xác minh số); câu hỏi cho nhân viên huỷ đơn đã trả tiền quá 30 phút.
- **Cần báo chú:** `dev` đã có phần loại 1 mà sổ máy chú còn ghi chờ thử Đạt (QĐ-182 A chỉ cho máy thử).
- **Phúc:** thử đợt 1 trên .99 và ghi phiếu M3, M9 ([task 23/12](../lead/ra-soat/2026-12-23_task_Phuc.md)). **Tài:** [task 23/12](../lead/ra-soat/2026-12-23_task_Tai.md).
- Hoàn tiền qua VNPAY chưa bật: người khác bấm duyệt thì hồ sơ ghi «Hoàn thành công» dù chưa có tiền chuyển. GHN, SPX trên .99 gọi hãng (sandbox), không bấm tạo vận đơn khi chưa có lời Toàn.

## Sheet (đọc 23/12)
- M3: 361 dòng, 118 Hoàn thành, 121 Chờ review, 76 Đang làm, 31 Chưa bắt đầu, 6 Bị chặn, 9 Hủy. M4: 74 dòng, 39 Hoàn thành, 19 Chờ review.
- Nhiều dòng trễ từ tháng 11, gồm cả dòng của Toàn về máy .60 đã thôi dùng. Cần dọn.

## Câu chờ Toàn
- m34.191: ĐÃ LÀM theo D-m34-201.
- **m34.193** · SMS brandname (cần lời chú, vì QT-CHUNG-064 ghi không ký, QT-CHUNG-120 lại muốn có SMS): A ký loại chăm sóc khách hàng, chỉ dùng khi số không có Zalo (đề xuất) · B chỉ Zalo, số không có Zalo thì gọi hotline.
- m34.194: ĐÃ CHỐT, tên hiện trên tin là SSAVIGROUP (D-m34-210). Lời 11 tin SMS ở `ra-soat/2026-12-31-loi-tin-sms/`, chờ chú xem chỗ rút ngắn.
- **m34.192** · Hai phiên m34 cùng mở: A phiên cũ làm tiếp F7, phiên này rà và theo dõi (đề xuất) · B dồn hết về phiên này.
- Còn từ 14/12, chưa rõ còn cần: m34.183 (nghiệm thu bản tối thiểu), m34.180 (gỡ khối by-code cổng 80).

## Việc kế tiếp đề xuất
1. Rà !117, !118, !119 của Tài (chỉ đọc). !118 chạm hoàn tiền nên rà trước.
2. Làm mới `VIEC_CON_LAI.md` và `SAN_SANG.md`: cả hai dừng ở đầu tháng 12.
3. Dọn Sheet các dòng M3 của Toàn từ tháng 11.
