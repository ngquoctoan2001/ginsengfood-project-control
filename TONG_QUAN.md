# Tổng quan hệ thống Ginsengfood M1–M9

Mốc dữ liệu: 29/11/2026 23:xx (`/tong-hop-tuan` 14–29/11, gộp hai tuần) · chỉ phiên `lead` sửa tệp này.
Máy chủ: .99 nhà máy + bán hàng (M1–M2 `4bb29f8df` 27/11 20:08, M3/M4/M9 `4e5d26aee` 27/11 19:15 do phiên m34 lên theo ngoại lệ, M8 28/11 18:46), .98 mkt (M5 + M6) + proxy HTTPS `edge`,
.63 CI + M7; xem [bảng máy hiện hành](chung/MAY_CHU.md). **Hạn dự án 30/11/2026** (D-lead-025). Mọi trang chỉ dev/test (D-lead-066).
Bản gửi Chú: `C:/Projects/bao-cao-tuan/2026-11-14_2026-11-29/bao-cao-tong-hop-2026-11-14_2026-11-29.md` + `.docx` (12 trang, chưa gửi);
số đã đối chiếu: `modules/lead/ra-soat/2026-11-29-kiem-cheo-tuan.md`, bản rà Phúc, Tài trong thư mục kỳ (Tài 27/40 khớp, 7 lệch, 6 không kiểm được). Màu dưới đây là của phiên lead, không đưa vào bản gửi Chú.

## Bảng 10 dòng

| Module | Làm gì | Người | Phiên | 30/11 | Tình hình một câu |
|---|---|---|---|---|---|
| M1–M2 | nhà máy, kho, truy xuất, QC | Toàn | `m12` | VÀNG | 9 lượt .99; UAT máy thử 2.253/0/5/68/0; 0 mẻ, 0 phiếu thật; nghiệm thu 27/11 không diễn ra; mẻ thật 30/11 |
| M3 bán hàng | giao diện + backend | Phúc | `m34` | ĐỎ | 109 commit (hết trên `dev`), 8 lượt .99; ~600 tệp chưa lưu trên máy Phúc; bộ đủ 28/11 backend 68 đỏ (~60 phần Phúc); chưa chạy thử luồng khách |
| M3 vận chuyển + thanh toán | VNPAY, GHN, SPX, VTP | Tài | `m34` | VÀNG | 11 việc trên `dev`; đơn VNPAY sandbox 600 PAID 27/11; GHN/VTP báo phí; khách qua email chưa đặt được trên .99; VNPAY thật 0 commit |
| M3 nối M8 + M12, máy chủ | M3 → M8, M3 ↔ M12, .99 | Toàn | `m34` | VÀNG | nối M8 bật 28/11 (giả lập); sửa khách chỉ email `19e984c6a` chờ Phúc lên; 0/10 E chạy lại; hỏi tồn 13.661 lượt, kho trống |
| M4 | AI tư vấn | Tài | `m34` | ĐỎ | 52 việc; 8/20 (21/11) chưa đo lại dù !177–!183 đã trên .99; 3 việc ở `dev015`; đường Page (Toàn) 10 vòng verifier |
| M5 | cổng Facebook | Tài | `m5` | VÀNG | tin + bình luận thật nội bộ 26/11; diễn tập dừng khẩn 27/11 đạt; SMK .98 1/14; không Tech Provider (D-m5-069) ⇒ chưa App Review; PR #199/#200 cờ AI tắt |
| M6 | đo quảng cáo / ROAS | Tài | `m6` | ĐỎ | vá bảo mật cao + 4/5 TB; doanh thu chỉ dữ liệu giả, M3 chưa phát sự kiện; còn ≥ 68,5 giờ |
| M7 | video Giờ Vàng | Toàn | `m7` | ĐỎ | Mốc 1 xong kỹ thuật 25/11, chờ Toàn ký; video 3 dựng 115 giây, trượt kiểm lời; Mốc 2 có code, dữ liệu tổng hợp |
| M8 | gọi xác nhận đơn | Toàn | `m8` | VÀNG | 7 lượt .99; gọi thử nội bộ + trunk MobiFone cài sẵn, tắt; 0 cuộc thật; 0 đơn vào trên bản mới |
| M9 | hoa hồng, chi trả, kế toán, MISA | chú Dũng, Phúc, Tài | `m9` | VÀNG | trên .99 từ 21/11; không code mới từ 17/11 (trừ dọn test 26/11); MISA 0 commit |

## Luồng khách đầu-cuối

| # | Bước | Module | Chạy thử được chưa | Còn thiếu gì |
|---|---|---|---|---|
| 1 | Xem video Giờ Vàng | M7 | video ngắn công cụ thật, chưa người duyệt | Toàn nghe, ký; máy video (Anh Tuấn) |
| 2 | Nhắn Messenger / bình luận | M5 | Page thử, nội bộ, AI tắt | hướng Meta cho khách ngoài; verifier trước khi bật AI |
| 3 | AI tư vấn | M4 | web 8/20 (21/11); Page chuyển người | chạy lại 20 kịch bản; Toàn chọn cách chấm đường Page |
| 4 | Đặt hàng trên web | M3 | thử tay; khách mới chỉ email bị chặn | Phúc lên bản; luồng khách NT-99 |
| 5 | Gọi xác nhận | M3, M8 | nối bật, MOCK; 0 đơn trọn vòng | Phúc lên bản; gọi 2 số nội bộ 30/11–01/12 |
| 6 | Thanh toán | M3 | COD; VNPAY sandbox (đơn 600) | VNPAY thật + đối soát (0 commit) |
| 7 | Vận chuyển | M3 | GHN, VTP báo phí; SPX chưa thử | tài khoản hãng thật; dữ liệu SPX |
| 8 | Chăm sóc sau mua | M3 | chưa | phạm vi; 05/12 |
| + | Kho giữ/trừ hàng | M1–M2, M3 | hỏi tồn chạy, kho trống; M3 ghim hợp đồng cũ | phiếu nhập thật; 07/12; NK-c chưa có mã |
| + | Đo quảng cáo | M6 | chi phí chạy; doanh thu dữ liệu giả | BP phát sự kiện đơn (chưa có người nhận) |

## 5 rủi ro lớn nhất

| Rủi ro | Ảnh hưởng | Cách xử lý | Ai |
|---|---|---|---|
| Chưa có người thật dùng, chưa đơn nào đi trọn luồng trên bản mới | lỗi lộ muộn | mẻ thật 30/11; luồng khách + E01–E10 trên .99 | Toàn, Phúc |
| Bản sửa chờ một người lên .99; ~600 tệp Phúc chưa lưu | khách mới chưa đặt được; bản 30/11 thiếu phần mới | gom một lượt có phiếu kiểm; lưu phần cần cho 30/11 | Phúc |
| CI thu gọn từ 21/11; BP backend chưa chạy đủ đạt từ 13/11 | lỗi sau gộp chưa biết | bộ đủ + verifier ở cổng trước khi bật | Toàn, Phúc |
| BP, M8 (và M5/M6 trên .98) chỉ sao lưu trên chính máy | máy hỏng là mất dữ liệu | Anh Tuấn xác nhận chụp `/data`; chưa có thì kéo đêm | Anh Tuấn, Toàn |
| Phụ thuộc ngoài: MobiFone, định danh, hãng ship, Meta | chưa gọi thật, giao qua hãng, mở khách ngoài | gọi tay, giao tay, nội bộ | Toàn, Tài |

Việc cần Toàn quyết, gom từ mọi luồng: `modules/lead/TRANG_THAI.md`. Việc chờ bên ngoài: `modules/lead/VIEC_NGOAI.md`.
