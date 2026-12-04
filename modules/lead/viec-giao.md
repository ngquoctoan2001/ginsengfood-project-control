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
| G-004 | 17/11/2026 | Tài | M9 | MISA-00 (tài khoản AMIS, ClientID, dữ liệu thử) rồi PR MISA-01 kết nối MISA | PR MISA-01 vào `dev` | 08/12/2026 | Đang làm | nhập từ sổ m9 (MISA-00 hạn 18/11, MISA-01 hạn 20/11); 01/12 chưa có code — Toàn xác nhận còn mở; 04/12 giao gấp lại (D-lead-070), đổi hạn lần 1: 0 dòng mã MISA sau 17 ngày; tệp `ra-soat/2026-12-04-tai/…m9-misa.md` |
| G-005 | 16/11/2026 | Tài | M6 | Sửa các task M6 Cần sửa + ghi DL theo D-m6-021…025 (lượt rà 4) | Sheet cập nhật, rà lượt 5 Đạt | 06/12/2026 | Đang làm | nhập từ sổ m6; 01/12 còn 10 task chờ sửa — Toàn xác nhận còn mở; 04/12 giao gấp lại, đổi hạn lần 1: 0 commit cho 10 task từ lượt rà 27/11, xong khi = rà lượt 6 Đạt; tệp `ra-soat/2026-12-04-tai/…m6-sua-10-task-can-sua.md` |
| G-006 | 03/12/2026 | Phúc | M3 | Nạp tồn thử cho 19 SKU (tối thiểu A3, CS, LUON) còn hạn dùng trên .99 | 19 SKU có tồn thử hợp lệ, đơn thử bấm 1 tự xác nhận | | Đang làm | V49; m8 chờ để gọi thử bấm 1; tin Toàn gửi 03/12 08:2x |
| G-007 | 03/12/2026 | Phúc | M3 | Khoá hoặc đổi mật khẩu các tài khoản mẫu (admin mẫu, khách mẫu) | tài khoản mẫu không đăng nhập được bằng mật khẩu cũ | | Đang làm | V13; tin 03/12 |
| G-008 | 03/12/2026 | Phúc | M3 | Gán chéo quyền hàng chờ nhân viên giữa Toàn và Phúc | hai tài khoản có đủ quyền như tin | | Đang làm | V14; tin 03/12 |
| G-009 | 03/12/2026 | Phúc | M3 | Bật email cảnh báo + lịch chạy 5 phút trên .99 | nhận được email cảnh báo thử | | Đang làm | V54; tin 03/12 |
| G-010 | 03/12/2026 | Phúc | M3 | Sao lưu CSDL M3 kéo về máy Phúc mỗi đêm, giữ ít nhất 14 bản | có bản sao lưu đêm trên máy Phúc | | Đang làm | V39; tin 03/12 |
| G-011 | 03/12/2026 | Phúc | M3 | Diễn tập công tắc tắt khẩn (buổi tối vắng người), ghi kết quả từng bước | biên bản diễn tập | | Đang làm | V55; theo hướng dẫn diễn tập trong repo; tin 03/12 |
| G-012 | 03/12/2026 | Phúc | M3 | Giao nội bộ Vĩnh Long / Cần Thơ và giá vốn Basa | cấu hình xong trên .99 | | Đang làm | V50, V51; tin 03/12 |
| G-013 | 03/12/2026 | Tài | M3 | Đăng ký đường nhận tin SPX và bắn thử | SPX bắn thử, M3 nhận được | 08/12/2026 | Đang làm | V57 (M3-168); tin Toàn gửi Tài 03/12; 04/12: mã SPX đủ, còn đăng ký URL + bắn thử sau khi Phúc lên .99; tệp `ra-soat/2026-12-04-tai/…m3-van-chuyen.md` |
| G-014 | 03/12/2026 | Tài | M4 | Canh câu trả lời AI tư vấn sau lượt lên .99 | báo kết quả canh | 06/12/2026 | Đang làm | M4_LLM_COMPOSE; tin 03/12; 04/12: đặt hạn theo lượt Phúc lên .99 (G-003) |
| G-015 | 03/12/2026 | Tài | M5 | Token cổng trạng thái đơn cho M5 | M5 gọi được cổng trạng thái đơn | 06/12/2026 | Đang làm | tin 03/12; 04/12: mã hai phía có từ 13–14/11, đường by-code đã khoá 14/11; còn Phúc sinh token + bật cờ, Tài đặt .98; tệp `ra-soat/2026-12-04-tai/…m5-token-cong-trang-thai-don.md` |
| G-016 | 03/12/2026 | Tài | M3 | Nối SePay khi có tài khoản thử | — | | Huỷ | 04/12 Toàn: SePay không làm nữa (D-lead-070) |
| G-017 | 03/12/2026 | Phúc | M3 | Huỷ và hoàn đơn bằng tay, bắt nhập lý do | chạy được trên .99, có test | 06/12/2026 | Đang làm | lô 1 (Toàn chỉ giao 2 việc này cho Phúc); V28, vùng Nguy hiểm → verifier trước khi dùng thật |
| G-018 | 03/12/2026 | Phúc | M3 | Đăng nhập admin + mật khẩu tối thiểu 8 ký tự | bộ test đăng nhập xanh, áp trên .99 | 06/12/2026 | Đang làm | lô 1; V29 + V46, vùng Nguy hiểm → verifier |
| G-019 | 04/12/2026 | Tài | M9 | Bảng ngày thật MISA-00…08 + tình trạng tài khoản AMIS, ClientID; xin chị Giang AMIS, đăng ký ClientID | bảng gửi Toàn (04/12) + đã nộp đăng ký ClientID | 05/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song; tệp `ra-soat/2026-12-04-tai/…m9-misa.md` |
| G-020 | 04/12/2026 | Tài | M3 | Phí ship: hãng lỗi lấy phí nội bộ (V34), sửa đọc tiền GHN, phí vận đơn qua usableFee, SPX qua CarrierHttp | vào `dev`, có test; verifier trước khi bật (tiền) | 07/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song; tệp `ra-soat/2026-12-04-tai/…m3-van-chuyen.md` |
| G-021 | 04/12/2026 | Tài | M3 | Thanh toán VNPAY: chữ ký hằng thời gian, khoá mã truy cập đơn, QR tĩnh đọc cờ .env (06/12), job hỏi lại VNPAY khi mất IPN (08/12) | vào `dev`, có test | 08/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song; tệp `ra-soat/2026-12-04-tai/…m3-thanh-toan.md` |
| G-022 | 04/12/2026 | Tài | M3 | Hoàn tiền VNPAY online trên sandbox | chạy trên sandbox, có quyền + nhật ký, có test | 10/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song; tệp `ra-soat/2026-12-04-tai/…m3-thanh-toan.md` |
| G-023 | 04/12/2026 | Tài | M5 | Sửa 2 lỗi lượt quay 02/12, quay video, nộp App Review pages_messaging | biên nhận "đã nộp" của Meta | 06/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song; tệp `ra-soat/2026-12-04-tai/…m5-app-review-smk.md` |
| G-024 | 04/12/2026 | Tài | M5 | Chạy SMK 16 ca trên .98, rồi cập nhật Go/No-go M5 (07/12) | bảng 16 dòng kèm log; Go/No-go có SHA ứng viên | 06/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song; tệp `ra-soat/2026-12-04-tai/…m5-app-review-smk.md` |
| G-025 | 04/12/2026 | Tài | M3 | YDH: tệp luật an toàn trong docs/quy-tac trên dev, gửi chú Dũng duyệt (kèm sửa câu "QR SePay" trong luật giảm 2%) | tệp trên `dev`, chú đã nhận | 06/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song; tệp `ra-soat/2026-12-04-tai/…ydh-sieu-tri-tue.md` |
| G-026 | 04/12/2026 | Tài | M3 | YDH: màn hỏi đáp + API chạy với khoá Claude thật trên máy Tài, trả lời có trích dẫn trên 101 bài | ảnh màn + bảng kết quả bộ ca gửi Toàn | 08/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song; tệp `ra-soat/2026-12-04-tai/…ydh-sieu-tri-tue.md` |
| G-027 | 04/12/2026 | Tài | M3 | YDH: người dùng nội bộ thử trên .99 (sau khi chú duyệt luật, Phúc lên) | người có quyền YDH.ASK hỏi được trên .99 | 12/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song; tệp `ra-soat/2026-12-04-tai/…ydh-sieu-tri-tue.md` |
| G-028 | 04/12/2026 | Tài | M4 | Số ca bộ chặn an toàn chat (web + Page) trên dev mới nhất + nộp báo cáo tuần 22–29/11 | 0 ca hỏng ghi bản mã; tệp báo cáo trong thư mục báo cáo tuần | 05/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song |
| G-029 | 04/12/2026 | Tài | M4 | AI tư vấn: lưu bền trạng thái hội thoại + bật audit | khởi động lại không mất trạng thái, có test | 08/12/2026 | Đang làm | lô 04/12 (D-lead-070), chạy song song |
