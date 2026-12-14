# Điều phối M1–M9 · 14/12/2026

Đối chiếu lúc 12:10 (+07) từ các phiên Claude, nhật ký module, GitLab .66 và phiên bản ứng dụng trên .99, .63, .98. [Nhật ký bàn giao](nhat-ky/2026-12-14.md) · [Lượt triển khai gần nhất có biên bản](deploy-tu-dong/2026-12-13.md).

**M3 `fd986a104` đã có trên `toandeptrai` của GitLab .66.** Nhánh `dev` ở `39927f931`, hơn bản đang chạy 14 commit. [Đã báo Phúc](../m34/nhat-ky/2026-12-14.md) gộp phần còn thiếu và đưa lên .99. Chưa có xác nhận cập nhật máy thử. Ba bản sửa quy trình M1–M2, M7 và M8 mới ở máy Toàn. Giữ hai lịch 18 giờ và 3 giờ.

## Bản đang chạy và công việc còn dở

| Phần | Đã kiểm trên máy thử | Phần mới và việc tiếp theo |
|---|---|---|
| M1–M2 | .99 chạy `94ee7bb7d`. Bốn ứng dụng đều báo khoẻ. Phúc đã thấy đúng mốc 17/12 cho 50 hộp B1 rồi thấy lệnh chuyển sang Đã huỷ. | `main d13a82eed` đi trước 4 commit. Phiếu vệ sinh đã gắn được mẻ và công đoạn, chỉ ghi nhận. Đã sửa cách truyền biến tạo pipeline tại `d5de9e391`, bổ sung kiểm sau gộp tại `97ae9f6f3`. Chưa áp dụng migration gắn mẻ trên .99. |
| M3 | .99 chạy `7a4125c1e` cả web và máy chủ. M3 đã nhận kết quả xuất kho của đơn thử. | `dev 39927f931` đi trước 14 commit. Điều kiện chỉ gọi báo quà cho đơn trả trước và phần sửa màn Luật gọi đã có trên dev. Nút Tạo từ mẫu `fd986a104` đã ở nhánh `toandeptrai` trên .66, chưa có trên `dev`. [Phúc phụ trách đưa bản lên .99](../m34/ra-soat/2026-12-12_task_Phuc.md). |
| M4 | Chung bản M3. Đã có phần trả lời mốc hàng theo bốn mức. | [Phiếu Tài](../m12/ra-soat/2026-12-12_phieu-giao-viec_Tai.md) nêu phần nối chat với mốc thật từ M3. Chưa có kết quả thử từ câu hỏi đến dữ liệu kho. |
| M5 | .98 chạy `ca2c8322`, trùng `main` kho marketing. | Đã gộp phần hẹn đăng bài, quảng cáo và từ cấm. Hai đề nghị !16, !17 thuộc lượt sau, Tài xem lại. |
| M6 | .98 chạy `2c355bc5` ở cả API và worker. | Đã có M6-176. So với `ca2c8322` không có thay đổi trong thư mục `m6/`. Chưa kiểm lại luồng quảng cáo. |
| M7 | .63 chạy `b9f4b99a` ở web, API và worker. Đã có tạo video từ một câu lệnh và sửa kiểm ảnh. | `main df318e55` chỉ thêm tài liệu và công cụ triển khai. Lượt dựng gần nhất dừng ở Muse với `UI_CHANGED`, chưa có video chuyển M5. Đã sửa ca kiểm ảnh `4b3b6307` và thêm tác vụ triển khai có điều kiện `761781d3`. Cần kiểm lại CI và cấu hình bộ chạy trên .63. |
| M8 | .99 chạy `103d1e75`. API báo khoẻ. | `origin/main ab03ef78` đi trước 24 commit. `ff0b2a4f` qua quét cục bộ. Bốn cảnh báo giá trị `IVR_NOTICE_DELIVERED` vẫn còn khi so draft.50 và draft.53. Giữ cờ gọi tắt. |
| M9 | Chung bản M3. Lịch sử bản này có MISA-01 và MISA-02. | Đã có mã kết nối và chứng từ. Chưa có bằng chứng nghiệm thu với AMIS thật. Phúc xem lại !7, Tài phụ trách kết nối. |

## Ba việc cần theo tiếp

1. **M1–M2** · Kiểm biên nhận pipeline mới trên .66 và thẻ của bốn dịch vụ .99 sau lịch chạy. [Kết quả chạy thử 12/12](../m12/ra-soat/uat-chrome-1212/so-ket-qua.md) ghi 60/60 màn mở được. Khi thao tác, hồ sơ đã xác minh vẫn cho thêm bằng chứng và danh sách người nhận thiết bị lẫn tài khoản nhà cung cấp. Phần nhà cung cấp chưa thử đủ.
2. **M8 và M3** · Hai bên đã ghim cùng hợp đồng draft.53 ở mã nguồn. Trên .99 cần đối chiếu cả hai phiên bản, thử đọc mẫu và lưu nháp. Chỉ dùng dữ liệu thử. Không gửi duyệt, bật luật hay gọi thật.
3. **M7** · Chưa gộp !2, !3, !4. !2 thiếu số liên hệ và có thể gắn nhầm liên kết sản phẩm. !3 chưa có bước lấy sự kiện đang chờ và thiếu mốc trước 7 ngày. !4 cần đối chiếu nguồn M3 và cách gửi lại khi một kênh của M5 gặp lỗi. Ba nhánh kế tiếp nhau, cần kiểm cả bản ghép sau khi sửa.

## Hồ sơ chú Dũng ngày 14/12

- Kho `quan-ly-he-thong` ở `ceee4c3`. Quy tắc v1.1 mục A4, A5 yêu cầu ba vòng trên cùng mã commit. Thay đổi thường được xem lại sau khi gộp. Thay đổi rủi ro cao cần người phụ trách duyệt trước. Mục B3 giữ cách gộp và người đưa bản lên hiện tại trong giai đoạn chuyển tiếp. Giữ người phụ trách từng máy và lịch 18 giờ, 3 giờ. Quyền mới cấp riêng cho từng kho, chưa xác nhận máy quản lý đã nhận.
- Đối chiếu 13 phiếu xem lại với .66, cả 13 khớp mã commit. Cả 13 thuộc nhóm rủi ro cao. Có 12 phiếu ghi đạt vòng 1, riêng M9 !7 thiếu biên bản. Cả 13 chưa ghi đạt vòng 2 và 3. Phúc có 5, Tài có 5, Toàn có 3 ở M7.

### Tám việc của Toàn ngày 14/12

| Mã đối chiếu | Nội dung | Kết quả kiểm riêng, chưa ghi vào phiếu của chú |
|---|---|---|
| YC-TOAN-006 | Dữ liệu và bản sao .99 | Xưởng chưa dùng thật. Giữ toàn bộ dữ liệu thử. Khôi phục được bản sao cơ sở dữ liệu M1–M2 ngày 13/12 vào máy tạm, 230 bảng và 187 migration. Chưa kiểm phần tệp, khoá và toàn máy. |
| YC-TOAN-007 | Phần hạ tầng cần anh Tuấn phối hợp | Còn bản sao máy ảo .99 và bản ngoài máy, bộ nhớ .98, cổng 80 và việc chuẩn bị máy chính thức. Giữ nguyên truy cập ngoài Internet. |
| YC-TOAN-001 | Quyền gộp và chạy tác vụ | Cấp riêng cho 5 kho ứng dụng. Không đổi tài khoản cá nhân hay bảo vệ nhánh. Máy quản lý cần nhận trước 11 giờ 11 phút 58 giây ngày 15/12 và xác minh hai lớp chặn đẩy trực tiếp. |
| YC-TOAN-002 | Phản hồi của Phúc, Tài | Theo Toàn, từng người tự làm phần mình sau khi chú chốt mẫu. |
| YC-TOAN-003 | Đưa bản lên sau khi gộp | [Công cụ và cách kiểm](../../tools/trien_khai/README.md) đã có. Đã kiểm bằng mô phỏng GitLab và kiểm cục bộ. Chưa chạy lượt thật bằng tài khoản mới. Hai lịch cũ sẽ ghi thêm biên nhận vào ổ chung. |
| YC-TOAN-005 | Thử trước khi gộp | Đã đọc 6 nhóm ứng dụng và ghi `phien-ban.json` vào thư mục BẢN ĐANG CHẠY trên ổ chung. Có thiết kế bản ghép. Chưa mở nhánh thử hay đưa bản chưa gộp lên .99. |
| YC-TOAN-004 | Dọn đĩa .66 định kỳ | Đã bật lịch 5 giờ 30 hằng ngày, giới hạn 5 mục bộ đệm CI không dùng từ 7 ngày. Lượt xem trước có 30 mục, 0 đủ điều kiện, 0 bị xoá. Ổ dữ liệu còn 28 GB. |
| YC-TOAN-008 | SIM, tên miền, Drive và nhạc | Đã đặt nhắc hạn chứng chỉ. Chưa xác nhận số hiện trên máy nhận và cước. Cổng 80 còn trả 400, tên miền phụ chưa chuyển đúng. Cần tài khoản Drive công ty, 4 thư mục và nguồn nhạc do chú chọn. |

## Mốc giữ lại từ các phiên trước

- M7 tập trung video ngắn dưới 3 phút. Chương trình 70 phút tiếp tục hoãn. M8 đã đóng phần xác nhận hạn mức nhà mạng. Giữ nguyên các nội dung Toàn đã hoãn trong [sổ quyết định](QUYET_DINH.md).
- [Nhật ký 10/12](nhat-ky/2026-12-10.md) và [sổ việc giao](viec-giao.md) giữ các đầu việc cũ. Mốc B1 đã thử xong. Chưa xác nhận phần đặt trước của G-075 và kết quả chat đọc mốc thật của G-076. Chưa đối chiếu lại G-077 về cách tính quảng cáo và G-078 về tư vấn, chuyển nhân viên.
- Các câu còn lưu từ 10/12 gồm đề xuất video ngắn (lead.155), hạn G-075 và G-076 (lead.156), bán thử bốn sản phẩm (lead.157). Chưa có quyết định mới trong sổ điều phối cho ba câu này.
- Các mốc ở trên chỉ ghi mức kiểm thực tế, chưa xác nhận nghiệm thu vận hành.
