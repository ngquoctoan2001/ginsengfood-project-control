# WP-VIEC-CAN-LAM · Hộp việc cần xử lý và SignalR M1–M2

Toàn duyệt triển khai ngày 03/12/2026. Đích là chức năng chạy đúng quyền trên `.99`, có bằng chứng trước và sau triển khai. Phạm vi đợt đầu là Quản trị với FRM-13, FRM-21, FRM-22, duyệt bằng chứng liên quan và hàng Phê duyệt. App Xưởng đi tiếp trên màn Việc của tôi sau khi lõi đã qua lab. [Kế hoạch đã chốt](../ke-hoach/2026-12-03-viec-can-lam-va-signalr.md)

Mốc khảo sát `554b71ad5` trên `main`. Ứng viên `9fa6d852f65cc00256bfef305481771091d23cb0`, nền phát hành `d7bab4354ec8551c1d0df0ffec1d647b102d789b`. Mã theo dõi M12-141.

## Theo dõi từng task

| ID | Task | Điều kiện hoàn tất | Trạng thái | Bằng chứng |
| --- | --- | --- | --- | --- |
| 01 | Chốt phạm vi và lập tracker | Ghim mã nguồn, định nghĩa việc theo tài khoản, phân ranh giới ghi | ĐẠT | Rà mã `554b71ad5`, kế hoạch và phiếu này |
| 02 | API đọc việc cá nhân | Tính FRM theo ô ký, bằng chứng và duyệt theo quyền. Tổng khớp, phiếu cũ xuất hiện, trả đúng route | ĐẠT | 31/31 unit và ca PostgreSQL có phiếu cũ, ô ký theo vai và người rà soát độc lập |
| 03 | Biểu tượng và trang Việc cần làm | Có số chờ, lọc theo loại, mở đúng chứng từ, phân biệt tải/lỗi/rỗng | ĐẠT | Vitest 43/43 gồm thanh điều hướng, hàng phê duyệt và CSP. Kiểm kiểu và đồng bộ hợp đồng các ứng dụng đạt |
| 04 | Hub và cập nhật sau commit | Phiên nội bộ, cookie và CSRF đúng tuyến. Đồng bộ sau chuyển trạng thái, reconnect và dự phòng | ĐẠT | Hai kết nối trong bộ kiểm hợp đồng nhận đúng tín hiệu sau commit. Hộp xem nhanh trên .99 báo kết nối đang hoạt động. REST tải dữ liệu và cập nhật số chờ |
| 05 | App Xưởng | Đối chiếu màn Việc của tôi và điều kiện đăng nhập trên thiết bị | ĐÃ RÀ · LƯỢT SAU | Màn dùng REST và hai header phiên thiết bị. Theo kế hoạch, mở realtime App Xưởng ở lượt riêng |
| 06 | Kiểm tích hợp và quyền | Test nguồn việc, phiên và quyền, giao dịch bị từ chối, hai kết nối, đường proxy | ĐẠT LAB | HTTP và WebSocket với PostgreSQL riêng 7/7. Phiên ngoài origin và thiếu CSRF bị chặn. Yêu cầu bị từ chối giữ việc ở phiên duyệt. Kiểm proxy thực tế ghi ở task 08 |
| 07 | Ghim ứng viên và chuẩn bị lên .99 | Kiểm checkout, phạm vi commit, build theo SHA, bản chạy và đường lui | ĐẠT | Dựng 5 ảnh từ `git archive 9fa6d852f`. ID và nhãn revision trên .99 khớp 5/5. Đường lui `d7bab4354`. Delta có 0 migration |
| 08 | Triển khai và kiểm sau chuyển | Đúng SHA trên .99, health và auth, mở đúng phiếu, có kết nối hoặc dự phòng theo thiết kế | ĐẠT | 23:05 ngày 03/12 chạy đúng `9fa6d852f`. API live/ready 200, tài khoản Toàn thấy 2 việc và mở đúng phiếu phát hành `PHLO-20261203-000026` |
| 09 | Chốt tracker và bằng chứng | Cập nhật các mục đã đạt, phạm vi lượt sau và trạng thái vận hành | ĐẠT | Đã đọc lại M12-141 ở trạng thái Hoàn thành, 100%. Các mục mở rộng ghi riêng trong phạm vi kiểm chứng |

## Phạm vi kiểm chứng

- Việc ký dùng FRM-13, FRM-21 và FRM-22. Ca PostgreSQL đối chiếu một FRM-13 có phiên bản cũ và bằng chứng đã gửi. Ca nghiệp vụ kiểm vai hiện hành, bắt buộc bằng chứng và ô đã ký.
- Phê duyệt kiểm yêu cầu chung và yêu cầu công thức đủ điều kiện, gồm duyệt công thức và chốt chạy thử sang chính thức. Ngoại lệ, đóng hồ sơ thu hồi và quyết toán mẻ có luồng riêng để mở ở lượt sau.
- Hệ thống đối chiếu lại danh sách mỗi 30 giây khi ngắt SignalR và 120 giây khi đang kết nối, trong tab hiện hành. Ca tải lại sau một tín hiệu bao gồm hủy lần đọc cũ đang chạy. Chỉ tiêu p95 đánh giá sau khi có số đo vận hành.

## Bằng chứng triển khai .99

- Kịch bản `trien-khai.sh` hoàn tất lúc 23:05:25 giờ Việt Nam. Bản sao lưu trước chuyển là `ops-pilot-daily-20261203T160459Z-95c54562.dump`, 52.543.922 byte. EF báo cơ sở dữ liệu đã cập nhật đủ lược đồ. ID container PostgreSQL đối chiếu trước và sau trùng nhau.
- Bốn ứng dụng dùng đúng tag `9fa6d852f65cc00256bfef305481771091d23cb0` và báo healthy. Caddy và PostgreSQL đang chạy. M3 gọi M12 nhận HTTP 200. Trang Quản trị, Xưởng và một QR truy xuất công khai đều HTTP 200. API danh sách việc từ phiên ẩn danh trả HTTP 401.
- Chrome ở tài khoản Nguyễn Quốc Toàn hiển thị 2 việc chờ ký. Mở từ hộp xem nhanh đến đúng mã phiếu `PHLO-20261203-000026` ở trạng thái Chờ xác nhận phiếu. Kiểm trên .99 dừng tại bước đọc. Ca gửi tín hiệu khi trạng thái đổi và ca giao dịch thất bại chạy trên PostgreSQL riêng.
- Nhật ký đợt kiểm ghi 10 lượt truy vấn việc thành công và 2 lượt yêu cầu bị hủy. Logger chung ghi `OperationCanceledException` ở mức Error khi trình duyệt bỏ lần đọc đang thực hiện.
- Tag quay lui là `d7bab4354ec8551c1d0df0ffec1d647b102d789b`. Năm ảnh phát hành đã có trên .99 theo đúng ID đã đối chiếu.

## Diễn biến

- 03/12 · Mở triển khai theo phạm vi đã chốt. Tách phần truy vấn nghiệp vụ, giao diện và truyền tín hiệu để kiểm riêng.
- 03/12 · Kiểm trực tiếp .99 thấy bản sửa truy xuất `d7bab4354` đã chạy. Dùng mốc này khi so phạm vi ứng viên Việc cần làm.
- 03/12 · Commit `9fa6d852f` có đúng 44 tệp đã đối chiếu. OpenAPI 659 operation, danh mục khớp. Dựng ảnh từ cây của commit.
- 03/12 · 23:05 · Đã triển khai và kiểm trực tiếp trên .99. Sheet M12-141 đọc lại Hoàn thành 100%.
