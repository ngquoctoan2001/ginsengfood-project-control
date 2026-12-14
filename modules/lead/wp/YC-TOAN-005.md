# YC-TOAN-005 · Thử bản chưa gộp và đọc được phiên bản máy thử

**Đã trình lúc 15:41, máy nhận lần 1 lúc 15:45, chờ chú xem.** Mức Nguy hiểm (cấu hình triển khai) · G5. Theo dõi bằng YC-TOAN-005, không tạo trùng task nghiệp vụ.

## Phạm vi hiện hành · D-lead-116 và D-lead-117

Toàn đã hoàn tất phần hạ tầng của lần hỗ trợ theo quy tắc v2.1. [Biên nhận](../ra-soat/2026-12-14-yc-toan-005.md) ghi 4 nhánh thử được bảo vệ, 8 biến, quyền trên GitLab và phiếu Word. AI máy chú viết bước chạy qua yêu cầu gộp, gửi người phụ trách kiểm, thử bằng tài khoản chú, đối chiếu bản trên máy và ghi kết quả. Chưa nghiệm thu lượt triển khai từ `may-thu`.

## Phạm vi cũ trước khi thay mẫu ngày 14/12
1. C:\Projects\Project Control, checkout chính main, mốc 71ab7f8. Khoá theo tools/khoa_tep.py.
2. Dùng bản tích hợp cố định theo mã Git, cách ly với ứng dụng và dữ liệu chung. Kiểm trước khi thử, đối chiếu bản thực tế không cần SSH ở máy quản lý, ghi biên nhận. Giữ lịch cũ, không tạo nhánh.
3. Chỉ ghi tools/trien_khai/ban_thu.py, test_ban_thu.py, phien_ban.py, test_phien_ban.py và README.md trong cùng thư mục và sổ phiếu do phiên điều phối giữ. Không ghi vào mã module.
4. Đọc AGENTS.md, chung/LUAT_SUBAGENT.md, tools/trien_khai/README.md và D-lead-113, D-lead-114.
5. Kiểm lọc bằng `python -IB -m unittest discover -s tools/trien_khai`. Chỉ mô phỏng khi kiểm cục bộ. Giữ khoá và cờ an toàn, không push hay thao tác máy thật từ agent con.
6. Bằng chứng gồm lệnh, kết quả đạt và lỗi, tệp đổi, việc còn chờ chủ máy.
7. Phiên chính giữ chỉ mục và kiểm lại. Không ghi bí mật hoặc dữ liệu khách.
8. Báo tối đa 25 dòng theo chung/LUAT_SUBAGENT.md.

## Diễn biến
- 14/12 13:24 · Đã hỏi phiên LEAD, M12, M7 và M8. Không thay bản đang chạy của phiên khác.

- 13:29 · Ghim M12 nền 97ae9f6f3 và ứng viên 5d86abb9e. Coder đã bàn giao hai phần ở 9c4e12f và e6e8269. M12 tiếp tục dùng bản chung 94ee7bb7d trên .99, M7 kiểm nhánh chính, M8 không giữ lượt triển khai, LEAD giữ việc khác.
- 13:32 · Kiểm quyền trên máy chủ với job M8 #402. Developer bị từ chối play_job và update_build. Tài khoản tự động Maintainer của kho được cho phép cả hai. Chưa bấm chạy.
- 13:40 · M12 chạy riêng trên Docker Desktop, GET /login trả 200. SHA ứng viên chưa đẩy. Chưa kiểm nghiệp vụ người nhận bàn giao trong môi trường này.
- 13:41 · Đọc lại phien-ban.json từ ổ chung không SSH, đủ 6 nhóm. M7 đối chiếu được SHA đầy đủ từ thẻ ngắn.
- 13:42 · Kiểm lại bằng main M8 đã có trên .66, ff0b2a4f. Lần đầu thiếu hai giá trị thử cho xác thực. Sau khi cấp hai giá trị giả ngẫu nhiên riêng trong container tắt mạng, GET /health/live đạt. Không có ứng viên M8 mới.
- 13:44 · CI M7 #102 có 8 bước đạt, 1 chạy, 2 chờ. Chưa có runner riêng và lệnh đã cài. Chưa bật cờ.
- 13:45 · 33/33 ca công cụ chung và 9/9 ca bộ cài M7 đạt. Chưa có lượt thử .99 hoặc xác nhận của người xem.

## Bước dự kiến theo mẫu cũ
Chốt cách để người duyệt xem trong môi trường cách ly. Chưa cho phép mở cổng hoặc chạy thêm bản khác.

## Kết quả 14/12

Lượt kiểm độc lập trên 515854f có hai lỗi trung bình về dọn container và ảnh khi mất kết nối hoặc có người khác cùng dùng. Đã sửa ở d84f3da, 37/37 ca kiểm đạt, thêm 9/9 ca bộ cài M7. M12 và M8 thử lại cục bộ đạt. Toàn đã duyệt riêng 5d86abb9e. Lúc 13:54 /login trả 200 tại .99, đã dọn riêng và đối chiếu 13:55. 14:28 đã cấu hình M7 và thử hai ca từ chối qua khoá riêng. Chờ nơi xem tương tác, lượt riêng M8 và CI M7 đạt trước khi duyệt bật job. Chưa đánh dấu hoàn thành. [Biên nhận](../ra-soat/2026-12-14-yc-toan-005.md).
