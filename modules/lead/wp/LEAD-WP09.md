# LEAD-WP09 · Kiểm tại máy theo thứ tự 2 → 1 → 3 → 4

Ngày 17/12/2026 · Nguyễn Quốc Toàn · ĐÃ KIỂM TẠI MÁY · CHƯA MỞ BÁN · [Nền WP08](LEAD-WP08.md)

1. Nhóm 2 kiểm quyền đọc tồn, lô không có mã mẻ, hai bản cập nhật cùng số V530 và việc đổi số giữ theo nhóm sang V531. So dữ liệu trước và sau trên cơ sở dữ liệu thử độc lập.
2. Nhóm 1 ghép đơn, kết quả tổng đài, kho và vận đơn qua định danh chung tới mức các giao diện tại máy cho phép. Ghi rõ ranh giới giữa bán lẻ và nhà phân phối. Chặn gửi khi thiếu chứng cứ hoặc bị thu hồi.
3. Nhóm 3 phục hồi CSDL thử sang đích mới và kiểm số liệu, kèm tệp xưởng. Rà 28 nguồn, tách phần điền được với phần phải do kế toán xác nhận. Kiểm thiết bị đang có.
4. Nhóm 4 kiểm lịch và phản hồi cuộc gọi, bốn hồ sơ sản phẩm, phân quyền trang và luồng thử. Không gọi SIM, không đăng hoặc duyệt bài thật.

Dùng các checkout hiện có. Chỉ dùng máy cục bộ, bộ giả và CSDL mới. Không gộp, đẩy, triển khai hoặc truy cập máy thử. Chế độ S, phiên chính giữ khóa, Git và ghi sổ.

## Kết quả và bàn giao

- 22:08 · Nhóm 2 đạt kiểm kỹ thuật tại máy. Chặn vận đơn nhà phân phối khi thiếu mẻ. Hai số V530 được thử theo thứ tự V530 sự kiện và V531 giữ kho trong DB riêng.
- 22:15 · Nhóm 1 đạt qua cầu nối cục bộ. Hai đơn cùng số, một xuất ba hộp, một nhả hai hộp. Vận đơn giả chỉ được tạo một lần. Còn kiểm trên cùng bản triển khai.
- 22:23 · Nhóm 3 đã phục hồi hai DB thử, kiểm thiết bị bằng phần mềm và rà 28 mã kế toán. Còn thiết bị và phê duyệt thực.
- 22:34 · **M8 đã kiểm xong và nhả khóa m8/cdx-09.** Bốn tệp V73 và báo quà trong checkout hiện có sẵn để phiên m8 nhận rà tiếp. Bộ kiểm 330/330 ca đơn vị và 109/109 ca tích hợp đạt. Đạt 3 lịch ghép với M3, 18 mốc phân loại và 6 lượt từ chối quá hạn hoặc đúng hạn. M8-097 chờ rà soát. Phiên này không đẩy hoặc triển khai.
- 22:35 · M7 đạt 101/101, cặp M7 và M5 đạt, trở về cấu hình kiểm thông thường đạt 4/4. M5 đạt 452 lượt kiểm. Đã đọc lại M3-348, M3-023, M12-206, M12-207, M8-097, M7-270 và M5-209 chờ rà soát. Đã kiểm dấu SHA-256 của 63 tệp nội bộ. Giữ kết luận và nhật ký của WP09 ở đây để không ghi chồng phiên lead đang cập nhật sổ chung.
- [Biên bản có điều kiện nghiệm thu và giới hạn](../ra-soat/2026-12-17-kiem-tai-may-2-1-3-4.md).
