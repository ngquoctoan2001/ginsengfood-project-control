# LEAD-WP11 · Từ đơn COD đến vận đơn của bốn sản phẩm

18/12/2026 · Nguyễn Quốc Toàn · Sau [WP10](LEAD-WP10.md) · [Kế hoạch vận hành](../ke-hoach/2026-12-17-van-hanh-toan.md) · [Biên bản nghiệm thu](../ra-soat/2026-12-18-don-goi-kho-van-don.md)

## Phạm vi

Chạy tại máy với M3, M8 và M12. Dùng bốn lô nhập ngoài có mã lô, không có mã mẻ. Thực hiện hai lượt độc lập, đổi chéo GHN và SPX giả lập giữa đơn lẻ và đơn gộp. Không phát cuộc gọi, không đặt giao bên ngoài, không đẩy mã hoặc đưa lên máy thử.

## Công việc và kết quả mỗi lượt

| Bước | Tiêu chí đối chiếu | Kết quả |
| --- | --- | --- |
| 1. Chuẩn bị kho và tạo đơn | Mỗi mã có 20 hộp. M3 tạo bốn đơn lẻ và hai đơn đủ bốn mã. M12 giữ đúng nguồn từng dòng ngay khi đặt. | Đạt 6 đơn, 12 dòng |
| 2. Chuyển yêu cầu cho M8 | Từng đơn có một tác vụ. Nhận lại cùng yêu cầu không tạo việc gọi mới. Bấm 1 cho năm đơn, bấm 0 cho đơn gộp cuối. | Đạt 6/6, gửi lại kết quả không xử lý hai lần |
| 3. Xác nhận, xuất hoặc nhả kho | M3 đọc lại trạng thái M12. Mỗi dòng xuất có phiếu và bút toán của đúng phần đã giữ. Đơn hủy trả đủ tồn khả dụng. | Đạt 8 dòng xuất, 4 dòng nhả |
| 4. Kiểm chặn và tạo vận đơn | Chặn khi chưa có kết quả cuộc gọi, khi kho chưa xác nhận và khi đơn đã hủy. Mỗi đơn đủ điều kiện chỉ có một vận đơn đúng tiền. | Đạt 11 lần chặn sớm, 1 lần chặn sau hủy, 5 vận đơn và 5 lần chặn trùng |
| 5. Đối chiếu lại độc lập | So bản ghi đơn, dòng hàng, tác vụ, kết quả, vận đơn với sổ M12. Đảo hai hãng trên bộ dữ liệu mới. | Hai lượt đều đạt. Còn 18 hộp mỗi mã, không treo giữ |

## Bàn giao

Đã đóng hai môi trường PostgreSQL tạm và giữ bằng chứng tại máy. Những lỗi thiết lập bộ kiểm cùng giới hạn của kết luận được ghi trong biên bản. Cần xác nhận cấu hình hai đầu và kết nối thật của môi trường dùng chung khi được phép.
