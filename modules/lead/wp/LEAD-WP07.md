# LEAD-WP07 · Sửa và nghiệm thu lại tại máy

CHỜ RÀ SOÁT · phần sửa của WP04–06 · 17/12. Nguyễn Quốc Toàn giao sửa trực tiếp, đã báo Tài, đồng ý đồng bộ dev tại máy. Chưa đẩy hoặc đưa bản lên máy thử.

## Brief
1. Checkout chính C:\Projects, M3 toandeptrai 7763dc871, M5 main 13c8fd33, M7 main 6fe38351. M12 và M8 kiểm có lọc, không đè phiên khác.
2. Tách số phiếu bán lẻ. Thống nhất mã dùng dấu gạch chéo và Đ. Sửa GY-M7-013. Kiểm lại đúng các nhóm liên quan và kiểm tích hợp giả lập.
3. Khóa theo repo. Phạm vi M3 phiếu, vận đơn nhà phân phối và tổng đài, M12 trạng thái thử lại, M8 chuỗi gọi, M5 đầu nhận, M7 quy tắc mã và kiểm. Không sửa dữ liệu, cấu hình chung, cờ hoặc quyền.
4. Đọc AGENTS, CLAUDE, sổ module và [kết quả trước](../ra-soat/2026-12-17-ket-qua-trien-khai.md).
5. Chạy nhóm bị tác động, không CI toàn bộ. Chỉ dữ liệu thử cô lập. Phần tác động thật giữ cổng Nguy hiểm.
6. Ghi tệp, mốc, ca và kết quả thực tế ở [biên bản](../ra-soat/2026-12-17-sua-va-nghiem-thu.md).
7. Theo chung/LUAT_SUBAGENT.md chế độ S. Phiên chính giữ index và tracker.
8. Bàn giao phần còn thiếu theo từng gói, không suy từ kiểm cục bộ sang máy chạy.

## Diễn biến
- 12:58 · M3 đồng bộ tiến thẳng 19 commit. M5 tiến thẳng hai commit. Giữ nguyên nhật ký dở.
- 13:05 · M3 Compose truyền được cờ chính sách tháng 12, mặc định tắt. Đã báo phiên giữ khóa trước và giải khóa cũ của M3-345 sau khi kiểm gói đã bàn giao.
- 13:12 · N03 đối chiếu ba nguồn. Lưu cục bộ cấu hình bổ sung bốn mã và 28 mã chứng từ cần đối chiếu. Không đưa dữ liệu chi tiết vào Git.
- 13:15 · M5-208 đã kiểm giới hạn mã, trần chi, trang và callback giả lập. M12-206 đã tái hiện và sửa đường thử lại khi thiếu ánh xạ, kiểm cả sau bổ sung.
- 13:22 · M3-347 PostgreSQL tách đúng phiếu. Bổ sung K05 kiểm dòng giữ, quyền giao trước vận đơn. M8-097 kiểm W-0650/51.
- 13:26 · M3-023 ghép trực tiếp kết quả bộ ghi M8 với M3 và PostgreSQL cách ly. V13 đạt 4/4. Kiểm G03 có sai miễn gọi và sai chuỗi không nghe, đã bổ sung ca hồi quy từng bên.
- 13:31 · M3 kiểm giữ và tạo vận đơn, M7-269 kiểm 337 đường, hồ sơ và chuyển mã, M5 kiểm kiểu 121 tệp. Đang kiểm lại ca thay đổi cấu hình M7 không ổn định và nhóm kho M12.
- 13:39 · M12 thêm 130 ca giữ kho, thu hồi và tệp đạt. M8 sau sửa 403 đơn vị, 67 hợp đồng và 46 tích hợp đạt. Xem phạm vi [từng bước](../ra-soat/2026-12-17-sua-va-nghiem-thu.md).
- 13:44 · GY-M7-013 đạt kiểm định dạng và chạy lại 122 hợp đồng. Nhóm lỗi không ổn định đạt thêm bốn lượt 3/3. V13 đạt lại 4/4 sau sửa. Ghép V73 qua cổng nhận M3 và PostgreSQL, 5/5 chuỗi hỗn hợp không hủy đơn. Sáu dòng Sheet đã đọc lại. Mã ứng dụng để tại máy, 43 tệp có dấu kiểm nội bộ. Đồ thị M5, M7, M8 đã làm mới, M3 và M12 lớn, tạm hoãn khi thiếu bộ nhớ cho các phiên cùng chạy.
