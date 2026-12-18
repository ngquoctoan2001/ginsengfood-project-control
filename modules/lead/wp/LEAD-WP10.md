# LEAD-WP10 · Giao hàng nhập ngoài không có mã mẻ

18/12/2026 · Nguyễn Quốc Toàn · Kế tiếp [WP09](LEAD-WP09.md) · [Kế hoạch vận hành](../ke-hoach/2026-12-17-van-hanh-toan.md)

## Phạm vi

- Kiểm BeautySAM, BojoSAM, NeuroSAM và PowerSAM theo mã và định danh M12 trong bốn hồ sơ TPCN của M3. Xử lý theo nguồn tồn EXTERNAL, không lập danh sách ngoại lệ theo tên hàng.
- Chỉ chạy tại máy, dùng PostgreSQL riêng và hãng giả. Giữ nguyên cấu hình máy thử, không gộp nhánh, không đẩy mã, không tạo vận đơn ngoài hệ thống thử.
- M3 làm ở `toandeptrai`. M12 và hợp đồng làm ở `main`. Giữ phần đang làm của các phiên khác.

## Tiêu chí nghiệm thu

| Việc | Điều kiện đạt |
| --- | --- |
| 1. Tái hiện và chốt dữ liệu hai bên | M3 cũ từ chối lô hợp lệ thiếu mã mẻ. M12 cũ chưa cho thấy quyền giao của chính phần đã giữ hết. Hợp đồng mới vẫn đọc được phản hồi cũ. |
| 2. M12 kiểm phiếu giữ và xuất | Chỉ chủ phiếu tra đúng nguồn mới được nhận quyết định cho lô nhập ngoài. Chặn khi lô, kho, hạn, khóa, lượng giữ hoặc chứng từ xuất không đạt. |
| 3. M3 kiểm trước khi gọi hãng | Đối chiếu đúng nguồn, kênh, phiếu, lượng, mã hàng, kho, vị trí, lô, hạn và số dư. Không lấy kết quả của lô khác. Giữ nguyên quy tắc hàng sản xuất và đặt đơn mới. |
| 4. Nghiệm thu từng mã | Mỗi mã qua hai trạng thái xác nhận giữ và đã xuất, cả nhà phân phối và bán lẻ. Không gửi khi bị chặn. Gửi lại sau mất phản hồi không sinh mã đơn thứ hai. |
| 5. Rà kết quả | Đối chiếu dữ liệu HTTP, kết quả kiểm từng kênh và số bản ghi thử. Ghi riêng điều kiện còn thiếu trên bản triển khai chung. |

[Biên bản nghiệm thu và phạm vi bằng chứng](../ra-soat/2026-12-18-van-don-nhap-ngoai.md)

## Bàn giao ngày 18/12

- 08:28 · M12 đạt 10/10 ca HTTP. 120 phản hồi mới thay toàn bộ bộ thử đầu. Đã ghi nhận cả bước cách ly và nhả lô thứ hai có người duyệt riêng.
- 08:30 · M3 đạt 326/326 ca hồi quy và 24/24 ca tạo vận đơn giả. Từng mã đạt sáu ca. Kết quả hai lượt khớp từng dòng. Ghi và đọc lại M3-353 và M12-211 ở trạng thái chờ rà soát.
- Chỉ ghi tài liệu vào lịch sử Project Control tại máy. Các tệp sửa của ba kho mã vẫn ở checkout chính. Lưu danh sách và SHA-256 trong thư mục bằng chứng. Không đưa tệp thử vào Git.
