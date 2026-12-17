# M3 · Giữ kho, quà và hạn xác nhận

- K02 · V528 `ebafda330` vào dev qua `cdb9507ae`, còn nguyên ở `7763dc871`. Lọc cùng một mã hàng, một đơn bán lẻ CONFIRMED và một nhà phân phối RESERVED còn hạn. `OpsCoreStockSnapshotJdbcRepository.java:32–33,72–76` đếm hai phiếu web, `OpsCoreHoldSlipJdbcRepository.java:42,57,64` chỉ lấy bán lẻ. Tái hiện bằng `python -B tools/doi_chieu/mau.py`. Xác định ý nghĩa chỉ số và thống nhất nhãn với danh sách. Nếu là riêng bán lẻ, lọc kênh cho cả hai nhánh OR. Không loại lượng giữ thực của nhà phân phối khỏi tồn kho.
- K05 · `OrderRecallStopScanJdbcRepository.java:111,143` chỉ lấy RETAIL. Kiểm lô nhà phân phối bị thu hồi sau xác nhận trước vận đơn. Giữ nguyên việc chặn lô lỗi và cho lô sạch bán tiếp. Kiểm trần tổng khi gia hạn, kể cả khi tác vụ kho mất phản hồi.
- K04 · Nhánh quà mới `53051c531` đã đổi số sang V529, không kiểm theo V527 cũ. Chạy ca hàng mua trùng mã quà, hết suất khi đặt, hủy và hoàn một phần.
- G01 · M3-023 cần một lệnh giờ vàng trưa, một tối, một 24/7 với M8 thử. Chỉ ghi thời điểm, kết quả và mã đối chiếu nội bộ. Kiểm giờ khách chọn riêng. Phúc rà phần M3, Tài rà vận đơn theo phân công.

[Ca kiểm và bằng chứng](../modules/lead/ra-soat/2026-12-17-ket-qua-trien-khai.md) · [Kế hoạch](../modules/lead/ke-hoach/2026-12-17-van-hanh-toan.md).

**Bổ sung 17/12 · [Đã sửa tại máy](../modules/lead/ra-soat/2026-12-17-sua-va-nghiem-thu.md).** M3-347 sửa đếm phiếu bán lẻ, kiểm từng dòng nhà phân phối và hỏi DELIVERY trước vận đơn. Chưa rõ một lô bị thu hồi khi mã vẫn giao được. M3-023 sửa nhận dạng số tự khai và chuyển cờ tháng 12 mặc định tắt. Cần bản ghép V529, không bật cờ từ ghi chú này. Chưa đẩy hoặc triển khai.
