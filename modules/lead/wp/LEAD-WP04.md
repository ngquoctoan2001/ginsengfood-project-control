# LEAD-WP04 · Kho, quà và đơn nhà phân phối

Trạng thái ĐẠT phần công cụ đối chiếu, còn chờ nghiệm thu tích hợp · Đợt A · Mức Thường cho đối chiếu chỉ đọc. Các thao tác có tác động thật giữ cổng Nguy hiểm.
Bậc mục tiêu phần tích hợp 40 → 50 · 4 giờ · Đối chiếu M12-054/055, M12-190. Project Control không có tracker ghi việc riêng. Không đổi trạng thái việc module từ phiếu này.

## Brief
1. C:\Projects\Project Control · main c054ff8. Nguồn M12 8fa3695ea, M3 5c202a0d7, quà 07d3d6b78, nhà phân phối ebafda330.
2. K01/K02 kiểm tồn và phân bổ hai chiều, ánh xạ kế toán, phân biệt nhánh quà và phân phối. Thử thiếu dòng, lô, sai trạng thái, trùng và nhiều lô.
3. Chỉ ghi tools/doi_chieu/kho.py và tools/doi_chieu/test_kho.py theo khóa lead/LEAD-WP04. Phiên chính giữ bộ đọc, sổ, index và bằng chứng máy thử.
4. Đọc [kế hoạch](../ke-hoach/2026-12-17-van-hanh-toan.md) và [bản rà](../ra-soat/2026-12-17-phan-toan.md).
5. Chạy python -B -m unittest discover -s tools/doi_chieu -p test_kho.py với dữ liệu giả. Không mạng, không dữ liệu cá nhân, không đổi ứng dụng, cấu hình, CI hoặc gọi thật.
6. Nộp số ca đạt, lỗi và giới hạn từng phép kiểm. Không có mẫu thì báo thiếu, không suy ra đạt.
7. Tuân thủ chung/LUAT_SUBAGENT.md chế độ S trên checkout chính, không commit.
8. Trả danh sách tệp, cách gọi, kết quả, điểm còn chờ trong 25 dòng.

## Diễn biến
- 17/12 · Khai khóa, ghim bản và giao kiểm. [Kết quả theo ca](../ra-soat/2026-12-17-ket-qua-trien-khai.md).

- 17/12 · Lượt 1 trên dữ liệu giả đạt 9/9 ca kho, giữ và xuất.

- 17/12 · Ghép tại Project Control main `2405b96`. 33/33 kiểm công cụ. K01 khớp bốn mã, 12 lô, 8 lượt giữ. K06 đủ 478 tệp không rỗng. K02 tái hiện 2/1 phiếu, K07 có 28 lượt chạy thử lỗi. V528 đã vào M3 dev 7763dc871, quà đổi sang V529 ở 53051c531.

## Bước tiếp
Kiểm lại số phiếu ở hai kênh sau xử lý. Chạy K03 trên bản mới và K07 sau khi có ánh xạ.
