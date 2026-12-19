# WP-NHATKY-1912 · Báo lỗi nhập liệu và người thực hiện

**M12-224 · CHỜ RÀ · Nguyễn Quốc Toàn · 19/12/2026** · [Bằng chứng và kiểm thử](../ra-soat/2026-12-19-loi-nhap.md)

| Đầu phiên 15h35 | Kết quả |
| --- | --- |
| Mốc | Máy cá nhân `f9ad49f04`, GitLab và API .99 `398df8a13`. Mức 53% chấm ngày 09/12, chưa chấm lại. |
| Việc song song | M12-223 đang sửa nhóm nguyên liệu, trang chi tiết và giữ sổ chung. Giữ nguyên công việc dở. Các ca BC06, BC08, BC10 và BC12 theo phiếu cũ. |
| Vướng | Trang ghi nhật ký tự gửi mã đơn vị chưa có trong danh mục. Câu chung che chi tiết lỗi. |
| Quyết định | Dùng danh sách nhân viên nội bộ đang hoạt động. Vai mới chỉ được xem vùng trồng và nguồn gốc. Giữ nguyên dữ liệu lô, thử lưu thành công trên dữ liệu tách biệt. |
| Gói được giao | Kiểm trên Chrome, sửa giao diện và API, rà cách thông báo khi nhập sai, kiểm tra tài khoản. |

## Tiêu chí

- Tái hiện hồ sơ được chỉ định, rà danh mục đơn vị. Tưới dùng mã m3 nếu có. Không tự quy đổi hay đổi số người dùng nhập. Gửi và đọc lại trong cơ sở dữ liệu dùng một lần.
- Khi thiếu hoặc sai, thông báo nêu ô và lý do. Dưới ô có thông tin sửa, đúng dòng khi nhập bảng. Giữ nội dung sau lỗi. Không đưa dữ liệu thô của máy chủ lên màn hình.
- Phân biệt người ghi và người thực hiện. Danh sách nội bộ theo quyền. Kiểm vai và người dùng độc lập với kết quả sửa mã.
- Kiểm lọc ở máy, đọc thay đổi, ghi riêng kết quả máy chung và các bước chưa kiểm. Giao diện loại 3. Việc tạo vai và cấp quyền trên máy thử loại 2, giữ đúng phạm vi đã duyệt.

## Kết quả

Đã tái hiện bằng Chrome và đọc lại danh mục, quyền, số dòng lô. Kiểm đơn vị API 13/13, HTTP và PostgreSQL tách biệt 2/2. Cả hai ứng dụng đã dựng thành công tại máy. Quyết định D-m12-241. Nhật ký `678659f19`, sổ tuần `37ace8bb7`. Các lượt kiểm lọc có thể trùng ca.

Chưa tạo xong người dùng do hai trường cần nhập trực tiếp. Giữ trạng thái chờ rà tới khi có kiểm chéo, CI cùng phiên bản và kiểm giao diện sau triển khai. Không lấy kết quả kiểm cục bộ thay cho nghiệm thu.
