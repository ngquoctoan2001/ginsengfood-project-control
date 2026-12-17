# LEAD-WP05 · Hạn xác nhận giữa bán hàng và tổng đài

Trạng thái ĐẠT phần công cụ đối chiếu, còn chờ nghiệm thu tích hợp · Đợt A · Mức Thường cho đối chiếu chỉ đọc. Các thao tác có tác động thật giữ cổng Nguy hiểm.
Bậc mục tiêu phần tích hợp 50 → 75 · 2 giờ · Đối chiếu M3-023, M8-096. Project Control không có tracker ghi việc riêng. Không đổi trạng thái việc module từ phiếu này.

## Brief
1. C:\Projects\Project Control · main c054ff8. Nguồn M3 5c202a0d7, M8 b3bf0cb8, máy thử 8be42a07.
2. G01 ghép SUBMIT và tác vụ theo ID, so thời gian UTC, tách dữ liệu cũ từ trước 17/12 và thiếu ca. Kiểm giờ biên, lệch hạn, trùng và thiếu đối ứng.
3. Chỉ ghi tools/doi_chieu/goi.py và tools/doi_chieu/test_goi.py theo khóa lead/LEAD-WP05. Phiên chính giữ bộ đọc, sổ, index và bằng chứng máy thử.
4. Đọc [kế hoạch](../ke-hoach/2026-12-17-van-hanh-toan.md) và [bản rà](../ra-soat/2026-12-17-phan-toan.md).
5. Chạy python -B -m unittest discover -s tools/doi_chieu -p test_goi.py với dữ liệu giả. Không mạng, không dữ liệu cá nhân, không đổi ứng dụng, cấu hình, CI hoặc gọi thật.
6. Nộp số ca đạt, lỗi và giới hạn từng phép kiểm. Không có mẫu thì báo thiếu, không suy ra đạt.
7. Tuân thủ chung/LUAT_SUBAGENT.md chế độ S trên checkout chính, không commit.
8. Trả danh sách tệp, cách gọi, kết quả, điểm còn chờ trong 25 dòng.

## Diễn biến
- 17/12 · Khai khóa, ghim bản và giao kiểm. [Kết quả theo ca](../ra-soat/2026-12-17-ket-qua-trien-khai.md).

- 17/12 · Lượt 1 trên dữ liệu giả đạt 8/8 ca ghép giờ và thời hạn.

- 17/12 · Ghép tại Project Control main `2405b96`. 33/33 kiểm công cụ. 11 cặp lịch sử khớp giờ và loại, chưa có cặp sau mốc 17/12.

## Bước tiếp
Sau V88, kiểm đúng bản đang chạy rồi đo một tác vụ trưa, một tối và một 24/7 mới.
