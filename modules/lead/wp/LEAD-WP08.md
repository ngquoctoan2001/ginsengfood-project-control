# LEAD-WP08 · Các ca còn lại tại máy

ĐÃ KIỂM TẠI MÁY · CHỜ BẢN CHUNG · 17/12. Nguyễn Quốc Toàn giao sửa dứt điểm hai ca M7 không ổn định và nghiệm thu tiếp các việc khả thi tại máy. Cho phép đồng bộ tiếp dev vào toandeptrai. Không đẩy hay đưa lên máy thử.

1. Dùng các checkout chính ở C:\Projects, giữ khóa theo từng vùng, chế độ S theo chung/LUAT_SUBAGENT.md.
2. M7 tìm nguyên nhân qua gọi lặp hai ca thay cấu hình sản phẩm và duyệt quảng cáo, cần ca tái hiện độc lập trước sửa. Dùng cửa tài nguyên M7.
3. M5 và M7 cùng một video nội bộ, đối chiếu bộ nhận, byte, phản hồi và khi mất phản hồi. Không gọi Meta.
4. M3 thử quà V529, kho và thu hồi theo lô khi SKU còn lô khác. M12 kiểm T06, T07, hai mẻ, khôi phục và quyền bằng HTTP, PostgreSQL cách ly.
5. Nền [WP07](LEAD-WP07.md). Dùng lệnh kiểm lọc. Không bật cờ chung, không gọi khách hay ký thay vai nghiệp vụ.
6. Phiên chính giữ Git và tracker. Đánh dấu ca chưa có bản, dữ liệu hoặc quyền. Ghi [biên bản](../ra-soat/2026-12-17-kiem-bo-sung.md).
7. Cổng Nguy hiểm vẫn chờ kiểm độc lập trước tác động thật.

## Diễn biến
- 13:51 · Đã kiểm trước và sau, không chồng khóa. M3 tiến thẳng từ 7763dc871 tới ccec0266b, giữ nguyên dấu kiểm của 28 tệp đang làm.
- 14:06 · M7 đã tái hiện lỗi 422 khi UUID kết thúc bằng một dãy chữ số. Sau sửa, quy tắc đạt 358/358. Mở rộng ca ngắt báo quà M8.
- 14:10 · M3 V529 và kho kiểm lại theo từng lớp, 470/470 trên 26 lớp trước khi bổ sung kiểm giao theo lô. Giao diện 22/22. Phiên m34 đã sửa hai nhóm kiểm đang thay đổi. M5 giữ lý do từ chối khi mất phản hồi.
- 14:13 · Nhóm M12 đạt 34/34, gồm T06 → T07 hai mẻ, phục hồi tệp và tranh hộp cuối. M8 đạt 167/167. M3 ghép kết quả M8 hai đơn trùng số theo cả hai thứ tự và gửi lặp. Video thử 6 giây qua M7 và M5, xác nhận tải đủ và một phần, lặp kết quả.
- 14:18 · M7 tái hiện ca duyệt trả 200 khi kế thừa cờ bật. Sau khi cố định cấu hình mỗi máy chủ thử và hoàn trả dữ liệu, đạt 5/5 cả khi bên ngoài bật. Tiếp tục thử đảo thứ tự.
- 14:21 · Đã đọc lại M3-023, M12-207, M8-097, M5-209 chờ rà soát. Đang kiểm K05. Không có thao tác đẩy hay triển khai.
- 14:25 · Chạy đủ 12 vòng ghép xen kẽ sau sửa cấu hình, TC-SHV-025 ở cả đầu và cuối, cùng tệp M7 → M5 đạt lại. Đã dời bộ lặp tạm về thư mục nội bộ. M12 thêm 79/79 ca thu hồi, khóa bán, lý do chặn và nguồn tồn.
- 14:34 · M7 tích hợp video và chương trình 53/53, định dạng 5 tệp đạt. Đọc lại M7-270 chờ rà soát.
- 14:39 · K05 kiểm thêm 138/138 sau sửa. Yêu cầu thật của bộ gọi M3 qua kiểu M12, kiểm ngược 6 phản hồi có dữ liệu thử và chặn khi 503. Không đổi cờ. Danh mục Docker đủ 661 lớp, 468 tệp migration qua kiểm tĩnh. Lưu mốc cục bộ 30 tệp.
- 14:40 · Đã đọc lại cả 6 dòng chờ rà soát. Phiên M8 nâng gói trên bản 3552ba1ea64d, nhật ký quét riêng ops-agent không còn cảnh báo HIGH hoặc CRITICAL. [Kết quả và giới hạn](../ra-soat/2026-12-17-kiem-bo-sung.md). Không đổi trạng thái vận hành.
