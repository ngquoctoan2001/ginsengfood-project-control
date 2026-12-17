# Đối chiếu ba đường nối của Nguyễn Quốc Toàn

Từ thư mục Project Control trên máy đã có quyền đọc các máy thử, chạy bằng Python 3.11 trở lên, không cần gói ngoài.

```powershell
python -X utf8 -B -m unittest discover -s tools/doi_chieu
python -X utf8 -B tools/doi_chieu/mau.py
python -X utf8 -B tools/trien_khai/phien_ban.py
python -X utf8 -B tools/doi_chieu/doc.py
```

Hai lệnh đầu chỉ dùng dữ liệu giả. Hai lệnh cuối cần SSH bằng khóa đã có và máy đã xác minh. Không truyền câu SQL, thông tin đăng nhập hay địa chỉ tùy ý. Bộ đọc giữ dữ liệu trung gian trong bộ nhớ, chạy SELECT trong giao dịch chỉ đọc, tự hủy giao dịch và chỉ in thống kê. Mã thoát 1 báo có nguồn không đọc được. Mã 0 chỉ cho biết đọc thành công. Kiểm cả số mẫu, thời gian, độ mới và bản đang chạy trước khi kết luận.

| Nhóm | Đọc thế nào |
|---|---|
| K01 | So M3 sau khi quy đổi mã kho qua liên kết đang hoạt động với lô nhập ngoài của bốn mã tại M12. Khóa gồm mã hàng, kho, lô, đơn vị và hạn dùng. So khả dụng, đang giữ. Đối chiếu lịch sử EXTERNAL_ORDER_ITEM theo nguồn, ID đại diện, số dòng, lượng và trạng thái. Nhiều lượt tách nhiều lô cùng nguồn chưa gán được giữ ở nhóm chưa khớp. |
| K06/K07 | Kiểm metadata và liên kết phiếu trong SQL, không đọc nội dung tệp. MISA đếm lịch sử xuất nguyên liệu DryRun. Khi có lượt mới phải tách theo thời điểm và mã nguồn trước khi đóng lỗi cũ. |
| G01 | Kiểm cùng mã tác vụ của M3 và M8. cap_moi bằng 0 là thiếu mẫu từ ngày 17/12/2026 giờ Việt Nam. Kiểm 24/7 từ thời điểm bắt đầu chỉ để sàng lọc. Đối chiếu giờ khách chọn trước khi kết luận. Kiểm tác vụ đã ẩn dữ liệu hoặc chạy thử riêng nếu thiếu một phía. |
| N01 | Tết Dương lịch 2027 bản 1. Kiểm mỗi mã còn suất có một bài, ảnh, video và 13 lời đọc đúng mã phiên. Giờ đối chiếu theo lịch thành viên ở M3. Khi đổi bản cần cập nhật phạm vi. |
| N03/N04 | Đếm mã có hồ sơ hiệu lực trùng trực tiếp và kiểm yêu cầu thử cụ thể ngày 17/12. Nhận nhiều dòng hoặc không có dòng thì chưa kết luận. Mã khớp chưa đủ để xác nhận nội dung tệp. |

Các truy vấn riêng từng máy có thể lệch thời điểm. Nếu vừa có giao dịch, đợi một lượt đồng bộ hoàn tất và kiểm lại. Phép thử trong `mau.py` mô phỏng đúng hai biểu thức lọc SKU và cách đếm đã ghi ở các phiên bản cố định. Khi đổi bản phải đối chiếu lại mã nguồn. [Kế hoạch và phạm vi](../../modules/lead/ke-hoach/2026-12-17-van-hanh-toan.md).
