# Điều phối M1–M9 · 15/12/2026
**14:1x (+07) · Môi trường thử.** Chú đổi sang phiếu một trang (QĐ-85 A), đóng tám phiếu YC-TOAN, đã nhận 5 mã quyền gộp; 13:52 giao YC-M9-001 cho Toàn. [Nhật ký](nhat-ky/2026-12-14.md) · [Việc ngoài code](VIEC_NGOAI.md) · [Biên bản theo lịch gần nhất](deploy-tu-dong/2026-12-13.md).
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

### Tám phiếu YC-TOAN mẫu cũ · 15/12 10:3x

AI máy chú ghi «AI nhận: đủ» cho 001 lúc 09:41 và 002–007 lúc 09:56; 008 nhận đủ lúc 10:54 từ bản lưu có dấu sửa, đóng luôn YC-HT-001, YC-M7-001, YC-M8-001 (chưa giao); bản máy chú sinh lại (không dấu sửa) ở «Nguyễn Quốc Toàn…\Đã xong\2026-12-15». Bản chữ đỏ + Track Changes của Toàn ở «…\Đã xong\2026-12-14» (D-lead-125). Bản gốc chưa điền 001–007 còn ở «…\2026-12-14»; 008 không còn bản gốc vì máy chú chuyển đi khi đóng. Việc chờ điều kiện của Toàn: `quan-ly-he-thong/trao-doi/VIEC-CHO-DIEU-KIEN.md`.

| Mã | Đã trả lời | Còn lại |
|---|---|---|
| 001 | 5 mã quyền gộp, cấu hình 3 kho; máy chú nhận đủ 5 mã | Toàn cấp lại mã trước 13/01/2027 |
| 002 | Không cần cấp quyền, cả team vào được ổ chung | — |
| 003 | Lịch đưa bản 18:00, 03:00; đăng ký lại `deploy-tu-dong-2` | lượt đầu 18:00 15/12 |
| 004 | Lịch dọn .66 lúc 05:30 chạy tốt | — |
| 005 | 4 nhánh `may-thu`, 8 biến | AI máy chú viết bước chạy; sau đó Toàn cài lại `m7-deploy-63` trên .63 (sudo) |
| 006 | Dữ liệu .99 là thử, giữ tên miền; bằng chứng đã sao lưu, Toàn đã cất khoá | — |
| 007 | Sao lưu do Anh Tuấn lo; không nâng RAM .98, không nới .66 | máy chú chờ Toàn chuyển đường dẫn sao lưu ngoài máy cho Phúc (YC-PHUC-002) |
| 008 | Bỏ eSIM; cổng 80 và ssavimart.com giữ nguyên; tài khoản đọc Drive | QĐ-90 ssavimart chờ chú; giấy định danh, báo giá VNPT/Viettel; khoá Drive trên .63 khi AI xong phần đọc Drive; nhạc chờ chú chọn nguồn; eSIM trong kho M8 do AI máy chú bỏ sau khi V82 được đẩy lên (Toàn review) |

**YC-M9-001 hộp thư gửi M9** · Chú chốt QĐ-94 A 14:29: gửi bằng `no-reply@ssavigroup.com`, hiện chỉ tới chú. Lần 1 AI chấm thiếu (phát sinh), lần 2 chú giao Phúc nạp `.env` .99; AI máy chú thêm `FINANCE_REPORT_*` vào compose. Toàn còn đưa mật khẩu riêng cho Phúc ([tệp cho Phúc](ra-soat/2026-12-15-hop-thu-m9/2026-12-15_hop-thu-m9_Phuc.md), D-lead-130, 131). **YC-HT-002 máy .66** · dọn xong, /data trống 164 GB; lịch dọn mỗi giờ theo ngưỡng 60 GB; số đo 5 máy ở `http://192.168.1.66:9095`. Phiếu đã điền, chờ bạn bấm «Xong – gửi AI» (D-lead-133). **16/12 ba phiếu mới** · YC-HT-003 đã đặt hai biến CI kho bán hàng và nâng vai trò gửi biến ở kho bán hàng, ops-core; YC-M3-007 Có (toandeptrai V521 đã vào dev `f6277ad59` lúc 08:42); YC-M7-002 Không sao. Đã điền, chờ bạn ghi số Zalo và bấm «Xong – gửi AI» (D-lead-136). **Chia CI** · .63 tối đa 3 job nặng, .66 mỗi job 6 GB; M7 và M5–M6 đã bật biến tự deploy; **.66 Anh Tuấn nâng xong 13:2x** (D-lead-135): RAM 38 GiB cố định → RAM động tối đa 70.000 MB (13:22 đang 59,4 GiB), đĩa 500 → 700 GB, /data 275 → 489 GB (Anh Tuấn tự nới, trống 300 GB), CPU vẫn 20; GitLab, runner chạy lại; nâng GitLab 19.6.4 + giảm puma: tối 16/12 không nâng vì CI bận suốt 21:30–23:00 (ivr #162, ops-core #164), vẫn 19.6.2; dòng puma đã ghi trong gitlab.rb nhưng chưa reconfigure, chờ đêm khác (D-lead-137, 138). **Runner Sysbox .66** · dựng 14:2x (D-lead-139), tạm dừng 14:4x vì job .NET hỏng trong Sysbox, chờ bạn chọn cách sửa (D-lead-141). **.63 lên 20 nhân 15:13**, hàng job nặng 3 → 5 chỗ (D-lead-143); máy chú có khoá vào ssv bốn máy (D-lead-142). Bước 3 cắt lượt kiểm thừa giao M7, M34 (D-lead-140). Theo dõi 17/12: RAM trống thấp nhất .66 dưới 6 GB thì hạ may-66 xuống 3 job; job nặng hết giờ ở #137, #138 trở đi hoặc M7 trên .63 chậm, lỗi lúc CI chạy thì trình bạn hạ cpus may-63-docker 5 → 3, bp-ci-66 4 → 3 (16/12 09:22 ba job build ops-core dùng hết 10 nhân .63, tải 104).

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
- [Việc giao](viec-giao.md) còn 51 dòng quá hạn theo sổ, chưa kiểm lại từng kết quả. Sheet 15 dòng bị chặn. Chưa thấy báo cáo 07–12/12 trong thư mục tuần và trên Sheet. Không có thư lead mới. LEAD-WP01–03 đã đạt. Thiếu thư mục M4-PLAN và deploy. Phiên M7 giữ khoá kiểm và thư mục rà. Các tệp dở gồm manifest, biểu tượng và sổ tuần M1–M2, hai sổ tuần M3, ba tệp khoá gói và sổ tuần M7, sổ tuần M8. Không sửa các tệp này.

**Đề xuất** · `/tinh-hinh` đối chiếu G-064 và G-075–078, `/phien m8` rà mốc so sánh và chờ bản Phúc đưa lên, `/ke-hoach lead` chấm lại điểm liên module. Chờ kết quả M7 đang kiểm, tránh chạy trùng.
