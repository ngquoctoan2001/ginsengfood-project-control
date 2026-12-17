# LEAD-WP06 · Chương trình, nội dung và đường gửi video

Trạng thái ĐẠT phần công cụ đối chiếu, còn chờ nghiệm thu tích hợp · Đợt A · Mức Thường cho đối chiếu chỉ đọc. Các thao tác có tác động thật giữ cổng Nguy hiểm.
Bậc mục tiêu phần tích hợp 50 → 75 · 5 giờ · Đối chiếu M7-265/266/268. Project Control không có tracker ghi việc riêng. Không đổi trạng thái việc module từ phiếu này.

## Brief
1. C:\Projects\Project Control · main c054ff8. Nguồn M7 2f168b1c và .63 9ca5492a, M5 5d2cbddd và .98 2b769228.
2. N01/N04 kiểm mã, loại việc, phiên và tách danh sách bán trước, kiểm thiếu, lặp, ngừng bán, trạng thái truyền tệp qua hai đầu.
3. Chỉ ghi tools/doi_chieu/bai.py và tools/doi_chieu/test_bai.py theo khóa lead/LEAD-WP06. Phiên chính giữ bộ đọc, sổ, index và bằng chứng máy thử.
4. Đọc [kế hoạch](../ke-hoach/2026-12-17-van-hanh-toan.md) và [bản rà](../ra-soat/2026-12-17-phan-toan.md).
5. Chạy python -B -m unittest discover -s tools/doi_chieu -p test_bai.py với dữ liệu giả. Không mạng, không dữ liệu cá nhân, không đổi ứng dụng, cấu hình, CI hoặc gọi thật.
6. Nộp số ca đạt, lỗi và giới hạn từng phép kiểm. Không có mẫu thì báo thiếu, không suy ra đạt.
7. Tuân thủ chung/LUAT_SUBAGENT.md chế độ S trên checkout chính, không commit.
8. Trả danh sách tệp, cách gọi, kết quả, điểm còn chờ trong 25 dòng.

## Diễn biến
- 17/12 · Khai khóa, ghim bản và giao kiểm. [Kết quả theo ca](../ra-soat/2026-12-17-ket-qua-trien-khai.md).

- 17/12 · Lượt 1 trên dữ liệu giả đạt 7/7 ca cơ cấu việc. Lượt 2 đối chiếu trực tiếp lịch M3.

- 17/12 · Ghép tại Project Control main `2405b96`. 33/33 kiểm công cụ. Lượt 2 đạt 10/10 ca trên dữ liệu giả. M7 khớp 13 phiên, 352 việc, 286 giờ hẹn. Chưa có tệp chuyển sang M5. Cần xử lý hồ sơ và quy tắc mã video.

## Bước tiếp
Phiên M7 xử lý GY-M7-013 và chốt mã cùng M5. Kiểm N04 khi có tệp hợp lệ trên trang thử.
