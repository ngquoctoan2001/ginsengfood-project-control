# Điều phối M1–M9 · 14/12/2026

**15:54 (+07) · Môi trường thử.** [YC-TOAN-005 đã trình lần 1](ra-soat/2026-12-14-yc-toan-005.md). YC-TOAN-001 cần xác nhận máy quản lý đã nhận quyền riêng trước **11:11:58 ngày 15/12**. [Nhật ký](nhat-ky/2026-12-14.md) · [Việc ngoài code](VIEC_NGOAI.md) · [Biên bản theo lịch gần nhất](deploy-tu-dong/2026-12-13.md).
**GitLab .66 đã có cả ba bản sửa M1–M2, M7, M8.** M3 `dev` và `toandeptrai` cùng ở `2ad6fa7ab`. [Đã kiểm bản gộp](../m34/nhat-ky/2026-12-14.md). Phúc phụ trách đưa M3 lên .99. Giữ lịch 18:00 và 03:00.

## Bản đang chạy và công việc còn dở

Đọc lại 6/6 nhóm dịch vụ lúc 12:52 bằng `phien_ban.py`. Tất cả cùng thẻ trong từng nhóm. [Điểm liên module 35%](SAN_SANG.md) từ 25/11 và điểm từng luồng dưới đây là lần chấm cũ. Chưa nghiệm thu vận hành. M1–M2 và M3–M4 mỗi cặp dùng chung một điểm.

| Module | Điểm gần nhất | Bản trên máy thử → nhánh chính .66 | Bằng chứng và việc tiếp theo |
|---|---|---|---|
| M1 | 53% · 09/12 | .99 `94ee7bb7d` → `97ae9f6f3` | Cả 4 dịch vụ khoẻ. Còn 6 commit, gồm phiếu vệ sinh gắn mẻ và sửa tạo pipeline. Chưa thấy CI trên SHA mới. |
| M2 | 53% · 09/12 | Cùng M1 | Phúc đã thấy mốc 17/12 cho 50 hộp B1 và trạng thái huỷ. Đã đối chiếu xuất kho đơn thử với M3. Chưa thử đủ đặt trước. |
| M3 | 45,5% · 07/12 | .99 `7a4125c1e` → `2ad6fa7ab` | Web và máy chủ cách `dev` 16 commit. Bản mới có **Tạo từ mẫu**, chỉ báo quà với đơn trả trực tuyến thành công. Chờ Phúc cập nhật cả hai. |
| M4 | 45,5% · 07/12 | Cùng M3 | Đã có trả lời bốn mức. [Tài](../m12/ra-soat/2026-12-12_phieu-giao-viec_Tai.md) còn phải xác minh từ câu hỏi đến mốc kho qua M3. |
| M5 | Chưa chấm lại | .98 `ca2c8322` = `main` | Đã có hẹn đăng, quảng cáo và từ cấm. M5-196 (!18) chờ quyền bộ chạy tới .98. Chưa thấy đủ biên bản 16 ca. |
| M6 | Chưa chấm lại | .98 `2c355bc5` → `ca2c8322` | API và worker cùng bản M6-176. Không có thay đổi trong `m6/` giữa hai mốc. Chưa nghiệm thu doanh thu từ M3 và bài S4. |
| M7 | 56,3% tạm · 10/12 | .63 `b9f4b99a` → `a787565ff` | 14:30 · Đã kiểm lệnh giới hạn trên .63, runner #10, hai biến File được bảo vệ và kết nối bằng khoá riêng. CI #105 lỗi validate và Architecture. Chưa bật triển khai. Muse dừng ở `UI_CHANGED`, chưa chuyển video sang M5. |
| M8 | 70,25% · 07/12 | .99 `103d1e75` → `ff0b2a4f` | API khoẻ. Cách 32 commit, chưa thấy CI trên SHA mới. M8-080 còn 4 cảnh báo `IVR_NOTICE_DELIVERED` khi so draft.50 hoặc .52 với .53. |
| M9 | Chưa chấm | Cùng M3 | Bản thử có MISA-01, MISA-02. Còn !7 và bước thử AMIS sau khi chị Giang báo xong. |

## Việc liên module và hồ sơ chú Dũng

- M3 và M8 ghim draft.53, kho hợp đồng ở `2a5826f`. Khi cả hai bản đã lên .99, thử đọc mẫu và lưu nháp bằng dữ liệu thử. Không gửi duyệt, bật luật hay gọi thật. Dòng L-01 còn ghi đang làm trong [sổ cũ](wp/theo-doi-luat-goi.md) theo draft.49.
- [M1–M2 ngày 12/12](../m12/ra-soat/uat-chrome-1212/so-ket-qua.md) mở 60/60 màn. Hồ sơ đã xác minh vẫn cho thêm bằng chứng và danh sách nhận thiết bị lẫn tài khoản nhà cung cấp. Chưa thử đủ cổng nhà cung cấp.
- Quy tắc v2.1 mục A8 và B3 từ 14/12. Chú Dũng và AI máy chú xử lý nghiệp vụ và mã. Team kiểm an toàn kỹ thuật, hỗ trợ quyền và hạ tầng. [D-lead-116 và D-lead-117](QUYET_DINH.md) áp dụng trên máy Toàn. Chuyển tiếp theo B3 cho đến khi đường thử được kiểm chứng.
- Mốc 12:53 · 13 phiếu PX cũ được thay bằng 5 phiếu PR và 4 phiếu KT. GitLab mở 15 MR, gồm 8 kho bán hàng, 4 marketing, 3 M7. Trong đó 13 của chú. Thứ tự bán hàng !41 → !42 → !44 → !45 (V511–514). !37, !38 vướng xung đột. !23, !7 cần kiểm lại. [Chi tiết Phúc và Tài](../m34/ra-soat/2026-12-14_ra-soat-nhanh_Phuc.md).
- KT-TOAN-001 · Theo hồ sơ của chú lúc 15:25, phiếu đã vào «Đã xong». M7 !2, !3, !4 đã gộp. Theo dõi nghiệp vụ còn lại ở GY-M7-008.

### Tám phiếu hỗ trợ ghi tên Nguyễn Quốc Toàn

| Mã đối chiếu | Nội dung | Bằng chứng và bước tiếp theo |
|---|---|---|
| YC-TOAN-006 | Dữ liệu và bản sao .99 | Xưởng chưa dùng thật. Giữ toàn bộ dữ liệu thử. Khôi phục được bản sao cơ sở dữ liệu M1–M2 ngày 13/12 vào máy tạm, 230 bảng và 187 migration. Chưa kiểm phần tệp, khoá và toàn máy. |
| YC-TOAN-007 | Hạ tầng cần Anh Tuấn phối hợp | Chờ bản sao máy ảo .99, RAM .98, cổng 80 và máy chính thức. Giữ truy cập hiện tại. Bản ngoài máy gác tới trước vận hành. |
| YC-TOAN-001 | Quyền gộp và chạy tác vụ | Đã xác nhận tài khoản của chú là Maintainer tại 9/9 kho. Phiếu cho phép dùng quyền này. Đã cấp riêng quyền cho 5 kho theo D-lead-109. Đối chiếu việc tiếp nhận và hai lớp ngăn đẩy thẳng trước khi thử một yêu cầu đủ điều kiện. Tránh cấp trùng. |
| YC-TOAN-002 | Quyền lưu Word | Mẫu mới yêu cầu quyền sửa và lưu trong thư mục 10 cùng tên Word từng người. Đã lưu, đọc lại phiếu 005 của Toàn. Chưa xác nhận cấu hình từng máy. Giữ quyền kho hồ sơ. |
| YC-TOAN-003 | Đưa bản lên sau khi gộp | [Công cụ và cách kiểm](../../tools/trien_khai/README.md) đã có. Đã kiểm bằng mô phỏng GitLab và kiểm cục bộ. Chưa chạy lượt thật bằng tài khoản mới. Hai lịch cũ sẽ ghi thêm biên nhận vào ổ chung. |
| YC-TOAN-005 | Thử trước khi gộp | [Máy chú nhận trình lần 1 lúc 15:45](ra-soat/2026-12-14-yc-toan-005.md). Bốn nhánh `may-thu` được bảo vệ và tám biến đúng phạm vi. AI máy chú viết bước chạy, thử và ghi mã bản. Chưa nghiệm thu triển khai. |
| YC-TOAN-004 | Dọn đĩa .66 | 12:54 ngày 14/12 đã dọn 47 volume Docker của các lượt kiểm thử cũ. `/data` còn trống 100,5 GiB, mức sử dụng giảm từ 90% xuống 62%. Giữ lịch 05:30 dọn tối đa 5 mục bộ đệm Runner không dùng từ 7 ngày. Lịch này không xét volume ẩn danh. |
| YC-TOAN-008 | SIM, tên miền, Drive và nhạc | Đã đặt nhắc hạn chứng chỉ. Chưa xác nhận số hiện trên máy nhận và cước. Cổng 80 còn trả 400, tên miền phụ chưa chuyển đúng. Cần tài khoản Drive công ty, 4 thư mục và nguồn nhạc do chú chọn. |

## Đã chốt lúc 13:00 · [Sổ quyết định](QUYET_DINH.md)
- **lead.156 A** · Phúc kiểm đặt trước G-075 và Tài kiểm chat đọc mốc kho G-076 ngay sau khi Phúc cập nhật M3 trên .99. Lúc 12:59 vẫn là `7a4125c1e`. [Sổ việc giao](viec-giao.md) ghi mốc theo lần cập nhật.
- [M1–M2](../m12/QUYET_DINH.md) · m12.317 A sửa L1-01, L1-04 trước lượt thử kế. m12.318 A dùng nhà cung cấp thử có tài khoản cổng riêng, Toàn tự tạo. D-m12-223/224.
- [Bản trình chú Dũng](ra-soat/2026-12-14_luat-xuong-va-goi-xac-nhan_chu-Dung.md) · m12.316 chờ chú quyết việc tách người lập và duyệt. [m8.176 ý 2](../m8/QUYET_DINH.md) chờ chú duyệt bốn luật gọi, điều kiện miễn gọi và câu báo huỷ. D-m12-222 và D-m8-197. Chưa gửi, chưa đổi cờ.

## Cần bạn quyết hoặc xác nhận
- G-077/078 chờ kết quả luật quảng cáo và thử tư vấn. lead.155 còn chờ chú về video ngắn. lead.157 đã thử một đơn, phần trang sản phẩm đã giao Phúc.
- [M1–M2](../m12/TRANG_THAI.md) · Còn m12.292, .297, .300 về liên hệ, luật, quyền xem và .309 xác nhận đính chính cho Tài. Nhật ký 12/12 đã đóng .305 và chốt .310.
- [M3–M4](../m34/TRANG_THAI.md) · m34.183 đặt lại mốc nghiệm thu sau khi có bản thử và các ca chặn đạt. m34.180 chỉ xem xét gỡ đường cũ sau 7 ngày log sạch.
- [M5](../m5/TRANG_THAI.md) · m5.66 A đưa tài liệu luật lên nhánh chính để chú đọc, m5.67 A rà lại việc Tài. [M6](../m6/TRANG_THAI.md) · m6.22 A khép câu cũ theo G-077, .23 A theo cảnh báo thu hồi, .24 A chờ doanh thu M3, luật và S4 trước khi đặt mốc.
- [M7](../m7/VIEC_CON_LAI.md) · m7.328 ưu tiên ánh xạ mã hàng, .326 chọn video duyệt. Còn .307, .309–311, .324 về sản phẩm, quyền, lưu trữ, nguồn xu hướng và Flow. [M9](../m9/TRANG_THAI.md) · m9.12 chốt lại hạn phần giả lập, .14 và .16 đối chiếu !7 với Phúc, đổi V472 lên trên số lớn nhất trước khi gộp.
- Từ sổ 10/12, cần đối chiếu trước khi mở lại lead.125 (nơi lưu bản khai M6), lead.127 (DL-122), lead.128 (phạm vi YouTube) và m7.342 (proxy Muse). Giữ các phần đã hoãn theo [quyết định](QUYET_DINH.md).
- [Việc giao](viec-giao.md) còn 51 dòng quá hạn theo sổ, chưa kiểm lại từng kết quả. Sheet 15 dòng bị chặn. Chưa thấy báo cáo 07–12/12 trong thư mục tuần và trên Sheet. Không có thư lead mới. LEAD-WP01–03 đã đạt. Thiếu thư mục M4-PLAN và deploy.

Phiên M7 giữ khoá kiểm và thư mục rà. Các tệp dở gồm manifest, biểu tượng và sổ tuần M1–M2, hai sổ tuần M3, ba tệp khoá gói và sổ tuần M7, sổ tuần M8. Không sửa các tệp này.

**Đề xuất** · `/tinh-hinh` đối chiếu G-064 và G-075–078, `/phien m8` rà mốc so sánh và chờ bản Phúc đưa lên, `/ke-hoach lead` chấm lại điểm liên module. Chờ kết quả M7 đang kiểm, tránh chạy trùng.
