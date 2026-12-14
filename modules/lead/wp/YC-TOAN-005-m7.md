# YC-TOAN-005-m7 · Chuẩn bị lệnh triển khai M7 giới hạn trên .63

Trạng thái: CHỜ KIỂM ĐỘC LẬP · Mức: Nguy hiểm (cấu hình triển khai) · G5. Chưa nghiệm thu. Theo dõi tại phiếu YC-TOAN-005 của chú, không tạo trùng task nghiệp vụ module.

## Brief
1. C:\Projects\Project Control, checkout chính main, mốc 71ab7f8. Khoá theo tools/khoa_tep.py.
2. Tận dụng deploy_63.sh mà phiên M7 đã viết. Chuẩn bị cách cài lệnh cố định bằng quyền quản trị của Toàn, kiểm tra và bàn giao. Không cài lên máy chủ, không tạo hay đọc khoá.
3. Chỉ ghi tools/trien_khai/m7_63/ và sổ phiếu do phiên điều phối giữ. Không ghi vào mã module.
4. Đọc AGENTS.md, chung/LUAT_SUBAGENT.md, tools/trien_khai/README.md và D-lead-113, D-lead-114.
5. Kiểm lọc bằng `python -IB -m unittest discover -s tools/trien_khai/m7_63`. Chỉ mô phỏng khi kiểm cục bộ. Giữ khoá và cờ an toàn, không push hay thao tác máy thật từ agent con.
6. Bằng chứng gồm lệnh, kết quả đạt và lỗi, tệp đổi, việc còn chờ chủ máy.
7. Phiên chính giữ chỉ mục và kiểm lại. Không ghi bí mật hoặc dữ liệu khách.
8. Báo tối đa 25 dòng theo chung/LUAT_SUBAGENT.md.

## Diễn biến
- 14/12 13:24 · Đã hỏi phiên LEAD, M12, M7 và M8. Không thay bản đang chạy của phiên khác.

## Bước kế tiếp
Kiểm mã và kết quả cục bộ trước khi dùng trên máy thử.

## Kiểm của phiên chính ngày 14/12
- 13:33 · Coder và phiên chính đều chạy 9/9 ca đạt. Mã SHA-256 của deploy_63.sh trùng bộ cài. main và origin/main của M7 cùng cb8ec0da6600a32e80b4ce7f8cf863508c32e83a. Lúc 13:32 lượt #102 trên .66 còn kiểm tích hợp.
- Chờ qua cổng kiểm độc lập cùng YC-TOAN-005. Cần Nguyễn Quốc Toàn nhập sudo ở .63 cho lệnh giới hạn. Còn khoá, runner và biến được bảo vệ. Chưa đổi máy thật và chưa bật cờ.
