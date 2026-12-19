# Phiếu Toàn gửi chú Dũng

Dùng [mẫu Word](../../chung/mau-word/) của D-lead-214. Kiểm mã việc ở thư mục chính và trong **Đã xong** trước khi đặt. Mỗi việc giữ một bản. Tên gồm trạng thái, ngày, mã và mô tả tiếng Việt có dấu, ngăn bằng ` - `. Ngày viết theo `YYYY-MM-DD`. Hướng dẫn sử dụng đặt cùng chỗ, không gắn trạng thái. Quy ước này chỉ dùng trong **Toàn cần Chú xem và trả lời**.

## Khi tạo phiếu

Giữ điều khiển Word của mẫu. Xóa dữ liệu minh họa, kiểm lại các liên kết và chừa trống các ô. Bật **Theo dõi thay đổi** và **Tất cả đánh dấu**. Giữ màu đỏ trong vùng trả lời và dấu chọn. Kiểm trên bản sao bằng Word, thử điền, lưu và mở lại. Màu riêng của dấu sửa còn phụ thuộc cách Word hiển thị theo tác giả.

| Phần | Mã ô trong Word |
| --- | --- |
| Câu hỏi thứ nhất | `PC_Q1_A`, `PC_Q1_B`, `PC_Q1_C`, `PC_Q1_NOTE` |
| Người xác nhận đạt | `PC_T1_HUMAN` dành cho chú và `PC_T1_AI` dành cho AI trên máy chú |
| Kết quả khác | `PC_T1_FAIL`, `PC_T1_UNTESTED`, `PC_T1_WAIT` |
| Nhận xét | `PC_T1_AI_NOTE` cho AI đánh giá và `PC_T1_NOTE` cho chú |

Mỗi câu tiếp theo dùng Q2, Q3. Mỗi lần nghiệm thu độc lập dùng T2, T3. Thay số trong **toàn bộ** mã của nhóm, gán mã điều khiển Word riêng cho từng ô. Giữ mỗi ô nhập trong một ô bảng riêng. Để Word cập nhật cả trạng thái lẫn dấu chọn. Một ký tự vuông gõ bằng tay không thay được ô chọn Word.

## Sau khi lưu và đóng

- Máy Toàn đọc phần đang hiển thị sau sửa, bỏ chữ đã xoá. Mỗi câu cần đúng một lựa chọn hoặc một phương án viết rõ. Chú có thể viết “Chốt” rồi ghi cách khác. Lời nhắn riêng chưa rõ chọn gì được xếp **Có ý kiến**, chọn mâu thuẫn được xếp **Cần kiểm tra**.
- Khi chú hoặc AI của chú thử đạt thì dùng ô của người kiểm. Nếu AI cần chờ chú, tích **Chờ chú Dũng**, giữ dấu chờ và nêu lý do. Máy lưu việc đã chuyển chú theo tên gốc và số phần. Lần sau chỉ ô của chú mới đủ. Word phân biệt theo ô, không xác thực người bấm.
- Thiếu một câu hoặc một lần nghiệm thu thì phiếu vẫn ở ngoài. Chỉ khi đủ hết mới chuyển nguyên tệp vào **Đã xong**. Tên mới thay trạng thái cũ, giữ ngày, mã và mô tả. Không dùng kết quả phiếu này để thay chữ ký ở hệ thống khác.
- Nếu có tệp cùng tên, bị khoá, sai mẫu hoặc có thay đổi khi đọc thì giữ nguyên để kiểm lại. Không sửa tệp `~$` của Word. Không tự tạo thêm phiếu khi chưa thấy tên đổi.

## Máy Toàn

Bản chạy nằm ở `%LOCALAPPDATA%\ProjectControl\PhieuChuDung`. Lối tắt `ProjectControl-PhieuChuDung.lnk` trong Startup của người dùng chạy `pythonw -I -B -X utf8 theo_doi.py --watch` khi đăng nhập. Thư mục mạng ở `folder.txt` trên máy Toàn. Máy cần đăng nhập và thấy ổ chung. Chương trình nghe thay đổi, kiểm lại sau tối đa 45 giây khi chờ Word nhả khoá và rà lại sau khi kết nối. Không cần mở cuộc trò chuyện Codex.

Xem thời gian và số lượng ở `last.json`. Các tệp trong `states` lưu nhóm ô và phần đã chuyển chú, giữ lại khi cập nhật công cụ. Mục `pending` dành riêng cho đợt thay mẫu đầu tiên có kiểm tra bản sao và mã tệp. Sau đợt này công cụ chỉ đổi tên hoặc chuyển tệp, không sửa nội dung. Thư mục **Đã xong** được giữ nguyên khi quét. Không đưa bản lưu phiếu thật vào Git.

Kiểm cục bộ bằng `python -IBX utf8 tools/phieu_chu_dung/test_xep_phieu.py -v`. Khi thay chương trình, kiểm lại các bản sao và đối chiếu hai tệp Python với bản đang chạy trước khi khởi động lại đúng tiến trình của công cụ.
