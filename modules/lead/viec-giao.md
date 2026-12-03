# Sổ việc giao (D-lead-069)

Toàn giao việc thẳng qua Zalo; mỗi việc giao là **một dòng** ở đây. Phiên lead ghi dòng khi Toàn nhắn "giao …" hoặc dán tin Zalo (`/giao`).
Bản tin sáng (`tools/ban_tin_sang.py`) đọc bảng này để báo hạn, trễ và soạn tin nhắc. Sheet chỉ để các bạn tự ghi việc mình làm, không giao việc trên Sheet.

- **Người:** Phúc · Tài · chú Dũng · Toàn (đúng chữ này, bản tin dò theo tên).
- **Hạn:** dd/mm/yyyy. Không có hạn thì bỏ trống (bản tin ghi "chưa có hạn").
- **Xong khi:** bằng chứng cụ thể (code trên nhánh chính, lên .99, ảnh, link…). Báo xong miệng không tính.
- **Trạng thái:** Đang làm · Xong · Huỷ. Đổi hạn thì sửa cột Hạn và ghi "đổi hạn lần n: lý do" vào Ghi chú (đổi lần 2 → đưa vào họp tuần với chú).

| Mã | Ngày giao | Người | Module | Việc | Xong khi | Hạn | Trạng thái | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| G-001 | 03/12/2026 | Phúc | M3 | Cài khoá webhook M12 → M3 trên .99 (khoá để sẵn ở thư mục bàn giao M12) | sự kiện thật từ M12 nhận mã 2xx | 03/12/2026 | Xong | XONG 03/12 12:58: nhập kho mẻ 1 A1 sinh 2 sự kiện, nginx M3 trả 200 ×2, be ACCEPTED ×2 (m34 đọc .99). Phúc cài xong 09:25 (gọi không chữ ký ra 401, trước 503), m12 bật 09:33; phần Phúc xong, chờ sự kiện thật đầu tiên lúc m12 nhập kho thành phẩm mẻ 1 |
| G-002 | 03/12/2026 | Phúc | M3 | (gộp vào G-003) | — | | Huỷ | 03/12: mã giữ hàng 7 ngày phía M3 do m34 code thay (D-m34-169), đã lên dev, verifier ĐẠT; phần lên .99 + nâng ghim chuyển sang G-003 |
| G-003 | 03/12/2026 | Phúc | M3 | Lên .99 bản dev mới nhất (tới migration V450), chạy đủ bộ, bật các cờ mục A, nâng ghim hợp đồng M3 lên bản 7 ngày, rồi báo m12 siết danh sách IP | m34 đọc lại cờ trên .99 khớp + ghim hợp đồng `bbf480e` | 05/12/2026 | Đang làm | dev `5a9fd721d` (10:4x 03/12, thay `962bcd349`); migration trống kế tiếp cho Phúc V451; `up -d` đủ bộ, ghim IP be 172.24.2.7; hạn theo WP-48H (lên .99 04–05/12) |
| G-004 | 17/11/2026 | Tài | M9 | MISA-00 (tài khoản AMIS, ClientID, dữ liệu thử) rồi PR MISA-01 kết nối MISA | PR MISA-01 vào `dev` | 20/11/2026 | Đang làm | nhập từ sổ m9 (MISA-00 hạn 18/11, MISA-01 hạn 20/11); 01/12 chưa có code — Toàn xác nhận còn mở |
| G-005 | 16/11/2026 | Tài | M6 | Sửa các task M6 Cần sửa + ghi DL theo D-m6-021…025 (lượt rà 4) | Sheet cập nhật, rà lượt 5 Đạt | 18/11/2026 | Đang làm | nhập từ sổ m6; 01/12 còn 10 task chờ sửa — Toàn xác nhận còn mở |
| G-006 | 03/12/2026 | Phúc | M3 | Nạp tồn thử cho 19 SKU (tối thiểu A3, CS, LUON) còn hạn dùng trên .99 | 19 SKU có tồn thử hợp lệ, đơn thử bấm 1 tự xác nhận | | Đang làm | V49; m8 chờ để gọi thử bấm 1; tin Toàn gửi 03/12 08:2x |
| G-007 | 03/12/2026 | Phúc | M3 | Khoá hoặc đổi mật khẩu các tài khoản mẫu (admin mẫu, khách mẫu) | tài khoản mẫu không đăng nhập được bằng mật khẩu cũ | | Đang làm | V13; tin 03/12 |
| G-008 | 03/12/2026 | Phúc | M3 | Gán chéo quyền hàng chờ nhân viên giữa Toàn và Phúc | hai tài khoản có đủ quyền như tin | | Đang làm | V14; tin 03/12 |
| G-009 | 03/12/2026 | Phúc | M3 | Bật email cảnh báo + lịch chạy 5 phút trên .99 | nhận được email cảnh báo thử | | Đang làm | V54; tin 03/12 |
| G-010 | 03/12/2026 | Phúc | M3 | Sao lưu CSDL M3 kéo về máy Phúc mỗi đêm, giữ ít nhất 14 bản | có bản sao lưu đêm trên máy Phúc | | Đang làm | V39; tin 03/12 |
| G-011 | 03/12/2026 | Phúc | M3 | Diễn tập công tắc tắt khẩn (buổi tối vắng người), ghi kết quả từng bước | biên bản diễn tập | | Đang làm | V55; theo hướng dẫn diễn tập trong repo; tin 03/12 |
| G-012 | 03/12/2026 | Phúc | M3 | Giao nội bộ Vĩnh Long / Cần Thơ và giá vốn Basa | cấu hình xong trên .99 | | Đang làm | V50, V51; tin 03/12 |
| G-013 | 03/12/2026 | Tài | M3 | Đăng ký đường nhận tin SPX và bắn thử | SPX bắn thử, M3 nhận được | | Đang làm | V57 (M3-168); tin Toàn gửi Tài 03/12 |
| G-014 | 03/12/2026 | Tài | M4 | Canh câu trả lời AI tư vấn sau lượt lên .99 | báo kết quả canh | | Đang làm | M4_LLM_COMPOSE; tin 03/12 |
| G-015 | 03/12/2026 | Tài | M5 | Token cổng trạng thái đơn cho M5 | M5 gọi được cổng trạng thái đơn | | Đang làm | tin 03/12 |
| G-016 | 03/12/2026 | Tài | M3 | Nối SePay khi có tài khoản thử | thanh toán thử qua SePay đạt | | Đang làm | chờ tài khoản thử; tin 03/12 |
| G-017 | 03/12/2026 | Phúc | M3 | Huỷ và hoàn đơn bằng tay, bắt nhập lý do | chạy được trên .99, có test | 06/12/2026 | Đang làm | lô 1 (Toàn chỉ giao 2 việc này cho Phúc); V28, vùng Nguy hiểm → verifier trước khi dùng thật |
| G-018 | 03/12/2026 | Phúc | M3 | Đăng nhập admin + mật khẩu tối thiểu 8 ký tự | bộ test đăng nhập xanh, áp trên .99 | 06/12/2026 | Đang làm | lô 1; V29 + V46, vùng Nguy hiểm → verifier |
