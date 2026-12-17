# Điều phối M1–M9 · 17/12/2026 · 10:47 (+07)

**[LEAD-WP08](wp/LEAD-WP08.md) · [Nghiệm thu bổ sung tại máy](ra-soat/2026-12-17-kiem-bo-sung.md).** Đã đồng bộ V529. Đã kiểm hộp cuối, hai mẻ, hai đơn cùng số, ngắt báo quà, hai ca không ổn định M7 và cùng tệp video qua M5. Vận đơn đã kiểm từng lô tại máy. Còn xác nhận quyền đọc tồn và V530 trên bản chung. Không đẩy hoặc triển khai. Chưa mở bán.

**13:41 · [LEAD-WP07](wp/LEAD-WP07.md) · [Kết quả từng phần](ra-soat/2026-12-17-sua-va-nghiem-thu.md).** Đã sửa tại máy trên M3, M12, M8, M7 và M5. Không đẩy hoặc đưa bản lên máy thử. Các mốc dưới giữ theo giờ quan sát. Chưa nghiệm thu vận hành thật.

**12:49 · [Kế hoạch của Nguyễn Quốc Toàn](ke-hoach/2026-12-17-van-hanh-toan.md) · [Kết quả đợt A](ra-soat/2026-12-17-ket-qua-trien-khai.md).** Đã chạy LEAD-WP04–06, bộ đọc `2405b96`. Đạt đối chiếu 12 lô, 8 lượt giữ và 13 phiên. Gỡ cách đếm phiếu bán lẻ sau V528, ánh xạ MISA, V88, GY-M7-013, hồ sơ và mã sản phẩm đường video. Cần ca mới xuyên kho, gọi và truyền tệp. M3 dev `7763dc871`, quà V529 `53051c531` trên nhánh riêng. M7 .63 `9ca5492a`, M5 .98 `13c8fd332561`.

**Bổ sung 11:38 · [Phần Nguyễn Quốc Toàn](ra-soat/2026-12-17-phan-toan.md).** Tồn thử 4/4 mã và 8/8 lượt giữ khớp. Kiểm hạn gọi M3 → M8. QT-CHUNG-073 đưa quà và đơn nhà phân phối nối kho, vận đơn vào trước vận hành. M7 `46ae1464` vẫn đủ 352 việc, chỉ 64 thuộc bốn mã bán trước. M5 `2b769228` chưa có bằng chứng tải video. Bảng chung dưới đây giữ mốc 10:47.

**ĐỎ · Chưa mở bán.** Bán thử đầu tháng 01/2027 theo QT-CHUNG-063. Bốn thực phẩm chức năng đi trước. Cháo sau pilot, sản xuất và nhập kho. [Biên bản từng ca](ra-soat/2026-12-17-van-hanh.md) · [G1–G8](SAN_SANG.md) · [Điều kiện ngoài mã](VIEC_NGOAI.md) · [Nhật ký](nhat-ky/2026-12-17.md).
Mức liên module 35% ngày 25/11 và các điểm dưới đây là lịch sử. Chưa có đủ bằng chứng để chấm lại tổng. Sáu nhóm dịch vụ trên máy thử đồng nhất trong từng nhóm. Không dùng tình trạng container để nghiệm thu bán thật.

| Module | Điểm cũ | Bản thử → nguồn .66 | Kết luận và việc kế |
|---|---|---|---|
| M1 | 53% chung M1–M2 | .99 `1d4376d4d` → `8fa3695ea` | Kiểm lô, tem và tệp. #164 lỗi nhiều nhóm, #169 lỗi tải gói. Phiên xưởng đang sửa. |
| M2 | cùng M1 | cùng M1 | Xác nhận tồn lô bốn mã. Kiểm giữ, nhả, xuất, thu hồi, G-075/076. Admin về đăng nhập. |
| M3 | 45,5% chung M3–M4 theo sổ 14/12 | .99 `5c202a0d7` → dev `8cd9fb46f` | Giá 24/7, giỏ và ngưỡng giao đạt. 4 nhãn giá cũ. #183 chờ triển khai. Chú thử PR-M3-010. |
| M4 | cùng M3 | cùng M3 | Mở được khung chat. Chưa thử hồi đáp, mốc kho, giới thiệu, an toàn nội dung và trần chi. |
| M5 | Chưa chấm lại | .98 `6a94b909` = main | !24 đã gộp, #191 đạt, #190 đang kiểm. YC-M5-003 lần 3 giao Tài. Kênh thử đăng giả lập. |
| M6 | Chưa chấm lại | .98 `2c355bc5` → `6a94b909` | m6/ không đổi. Thiếu đường nhận doanh thu xác minh, đối soát hoàn, chi phí và S4. |
| M7 | 56,3% tạm | .63 `b621b21d` = main | #188 đạt. Đếm đủ 352 việc trên hai bản. YC-M7-004 việc 2 còn video, M5 nhận và trả kết quả. |
| M8 | 70,25% | .99 `8be42a07` → `428ddb0e` | R5 khớp. #162 lỗi dotnet. W-0651 ở máy `87a70c1f` chưa lên .66, chờ R6 và E01–E10. |
| M9 | Chưa chấm | cùng M3 | YC-M9-001 phần thư đã đủ. MISA còn thiếu chuyển đổi, kiểm chi và đối soát COD. |

## Thứ tự điều phối

1. M34, M12, M8 kiểm giá, giữ kho và kết quả xác nhận trên cùng đơn thử. Chốt đúng bản trước khi thử lại. Số tiền, tồn và lô phải khớp cả khi hủy, hoàn, báo trùng hoặc trễ.
2. M9 làm bộ chuyển đổi ngay, tuần 21/12 nhận AMIS và KT-1…11. Tài chuẩn bị đăng ký web theo YC-CHU-006, kiểm SPX và các kênh.
3. Claude Lead và M7 đang nối M5. Tránh tạo lượt trùng. M6 kiểm doanh thu, chi phí và thu hồi. Anh Tuấn chuẩn bị máy và sao lưu ngoài máy. Diễn tập dừng và khôi phục trước quyết định mở.

## Quyền và việc dở

- Codex được Nguyễn Quốc Toàn giao nghiệm thu thay phần Lead trong lượt này. Đã kiểm trực tiếp các ca trong biên bản. Cần phiên Chrome đăng nhập sẵn cho quản trị M3 và xưởng. Chưa có phép đăng Page thật, gọi khách, chuyển tiền, nối đối tác thật hoặc bật vận hành. Chú Dũng duyệt rủi ro cao, người làm xưởng ký số đo thật.
- QĐ-119/120 đã chốt Claude API có trần. Không mở lại m9.12 theo phương án hoãn MISA. Các việc m12.316, m8.176 về tách người và luật gọi cần đối chiếu ý kiến chú trước khi áp dụng. G-077/078 chưa đủ kết quả.
- Git đã fetch, pull FF kho hồ sơ đến `b672463`, contracts `2a5826f`, marketing `6a94b909`. Chưa pull M12, M34, M7, M8 vì tệp dở hoặc khóa. Bán hàng đúng toandeptrai. Chi tiết trong biên bản. Không sửa phần Claude đang giữ. Thiếu checkout deploy và M4-PLAN.
- LEAD-WP01–03 đã đạt theo phiếu. Sổ luật gọi còn mốc cũ, theo V13/V57 và R5 hiện hành. Không có thư Lead mới. Sheet 19 dòng Bị chặn lúc 10:40. [Sổ việc giao](viec-giao.md) chưa chấm lại theo từng việc.
- [Quyết định](QUYET_DINH.md) D-lead-127…151 giữ các việc hạ tầng trước đó. Tám YC-TOAN cũ đã đủ, lưu ý cấp lại quyền trước 13/01/2027. YC-HT-005 đã gửi lúc 10:36. Giữ lịch 18:00 và 03:00, theo dõi tải .63 và .66, chưa nâng GitLab trong khi CI bận.
