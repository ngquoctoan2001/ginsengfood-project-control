# YC-TOAN-005-nguon · Ghim ứng viên chưa gộp, chỉ một nhánh main

Trạng thái: ĐẠT PHẦN GHIM NGUỒN · Mức: Nguy hiểm (cấu hình triển khai) · G5. Phiếu tổng chưa nghiệm thu. Theo dõi tại phiếu YC-TOAN-005 của chú, không tạo trùng task nghiệp vụ module.

## Brief
1. C:\Projects\Project Control, checkout chính main, mốc 71ab7f8. Khoá theo tools/khoa_tep.py.
2. Chỉ đọc Git trong checkout chính. Kiểm nguồn .66, nhánh, SHA, ứng viên cục bộ hoặc MR từ cùng kho. Không tạo ref, checkout, commit hay thay index. Đầu ra phải gắn đúng cây, SHA gốc và SHA nguồn.
3. Chỉ ghi tools/trien_khai/nguon_thu.py và tools/trien_khai/test_nguon_thu.py và sổ phiếu do phiên điều phối giữ. Không ghi vào mã module.
4. Đọc AGENTS.md, chung/LUAT_SUBAGENT.md, tools/trien_khai/README.md và D-lead-113, D-lead-114.
5. Kiểm lọc bằng `python -IB -m unittest discover -s tools/trien_khai -p test_nguon_thu.py`. Chỉ mô phỏng khi kiểm cục bộ. Giữ khoá và cờ an toàn, không push hay thao tác máy thật từ agent con.
6. Bằng chứng gồm lệnh, kết quả đạt và lỗi, tệp đổi, việc còn chờ chủ máy.
7. Phiên chính giữ chỉ mục và kiểm lại. Không ghi bí mật hoặc dữ liệu khách.
8. Báo tối đa 25 dòng theo chung/LUAT_SUBAGENT.md.

## Diễn biến
- 14/12 13:24 · Đã hỏi phiên LEAD, M12, M7 và M8. Không thay bản đang chạy của phiên khác.

## Bước kế tiếp
Đã kiểm xong nguồn cho lượt này. Với bản sau, xác nhận lại nền và SHA được duyệt.

## Kiểm của phiên chính ngày 14/12
- 13:29 · Coder báo 6/6. Phiên chính chạy lại 6/6 và xác minh trên kho M12 nội bộ tại main. .66 trả 97ae9f6f3ca49b9d7d50664c6f3207b520bbe76f, bản 5d86abb9ec5afb9f4b3553a3c21362de741d9ed9 chứa nền đó, cây a873bc315bd6a2667ecd4c68040664c79f58f004. Đây là commit chưa đẩy. Không có MR để xác nhận.
- Chuyển qua cổng kiểm độc lập cùng YC-TOAN-005. Phần vận hành chỉ nhận commit từ main nội bộ và đối chiếu lại .66.

## Kết quả 14/12

Bộ chọn nguồn ở 9c4e12f được kiểm độc lập trên 515854f. Đã dùng đúng cây của 5d86abb9e khi main cục bộ tiến thêm một commit. Không lấy thay đổi đang dở. [Biên nhận](../ra-soat/2026-12-14-yc-toan-005.md).
