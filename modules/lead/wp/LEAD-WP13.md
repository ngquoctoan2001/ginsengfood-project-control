# LEAD-WP13 · Kiểm giao, hoàn, thu tiền và khả năng phục hồi

Nguyễn Quốc Toàn · 18/12/2026 · **ĐÃ KIỂM TẠI MÁY · CÒN ĐIỂM CHẶN** · [Kết quả 13 mục](../ra-soat/2026-12-18-wp13-ket-qua.md) · [Kế hoạch từng ca](../ke-hoach/2026-12-18-wp13-truoc-van-hanh.md) · [WP12](LEAD-WP12.md)

**Phạm vi** Bốn sản phẩm BeautySAM, BojoSAM, NeuroSAM và PowerSAM. Kiểm cục bộ bằng dữ liệu giả. Sửa phần tiền, quyền, tồn, triển khai hoặc đổi cờ thật thuộc nhóm Nguy hiểm, cần đúng phạm vi được giao và người kiểm độc lập.

**Mốc** B–D, dự kiến 18–25/12, 43 giờ công. Tham chiếu M3-023, M3-353, M12-211, M12-219, M8-106. Đã ghi và đọc lại M3-023, M12-219 ở trạng thái chờ rà. M7 và M8 có phiên riêng đang giữ sổ. Bậc 75 và 90 cần bằng chứng trên bản chung và nghiệm thu riêng.

## Phân việc và khóa

Đường dẫn gốc `C:\Projects\Project Control`. Phiên chính giữ sổ và ghi biên bản. Từng mục chỉ ghi trong thư mục thử riêng `modules/lead/ra-soat/<ngày>-du-lieu/wp13/<mục>/`. Khai khóa khi bắt đầu, nhả sau khi xong. Không ghi đè WP12. Không tạo nhánh, bản sao hay worktree.

| Mục | Kết quả phải trả | Phụ thuộc | Giờ | Hạn đề xuất |
|---|---|---|---:|---|
| 01 | Ma trận phiên bản, cấu hình, quyền đúng và sai, đường HTTP tại máy | Mốc WP12 | 2 | 18/12 |
| 11 | Lý do từ chối khi gửi lại M5 → M7, 4 mã × 4 nhánh | Bộ mô phỏng riêng | 3 | 18/12 |
| 06 | Quà khác mã, ngân sách, trả thiếu quà, điểm và phí | 01 | 4 | 19/12 |
| 07 | Trả trước, giữ kho, giao, hoàn và cấn nợ nhà phân phối | 01 | 5 | 21/12 |
| 12 | Bốn mã ở hai phiên và bán ngoài phiên, xác nhận nguồn dữ liệu | Đối chiếu M7 đợt 1 | 2 | 21/12 |
| 02 | Xử lý tám đơn chờ, tranh quyền quyết định và kết quả đến muộn | 01 | 4 | 22/12 |
| 03 | Hạn giữ, mất giữ, trần và cảnh báo | 02 | 3 | 22–23/12 |
| 08 | Suất gọi, giây nghe và báo cáo qua ngày | 02, luồng M8 | 3 | 22/12 |
| 04 | Giao hoặc hoàn với hai hãng, xử lý 12 ca dừng giao | 01 | 4 | 23/12 |
| 05 | Thu hộ, thanh toán trực tuyến, hoàn và chênh lệch | 04, 06 | 3 | 23/12 |
| 10 | Dòng kế toán có nguồn và ca gửi lại | 05, 07, WP09 | 2 | 23/12 |
| 09 | Khôi phục cả tệp và cơ sở dữ liệu, đúng vai | Kế thừa kiểm M12 | 4 | 24/12 |
| 13 | Tải nhỏ, khởi động lại, báo ngoại lệ và so sổ | 01–12, tách phần chờ ngoài | 4 | 25/12 |

## Cách triển khai theo kế hoạch

1. Đọc [cổng vận hành](../../../chung/CONG_PRODUCTION.md), [luật phối hợp](../../../chung/LUAT_SUBAGENT.md), hướng dẫn từng repo và mục 2 của kế hoạch. Ghim lại mã bản, tệp thay đổi, mã băm và luật hiệu lực. Đường dẫn bên dưới tính từ `C:\Projects\`.
2. M3 `ginsengfood-business-platform` nhánh `toandeptrai` tại `dd1dbbdeb`, M12 `ginsengfood-ops-core` nhánh `main` tại `398df8a13`. Có thay đổi WP12 chưa commit. Hợp đồng `ginsengfood-contracts` tại `36d42b6`. M8 `ginsengfood-ivr` tại `785fefb8`, M7 `ginsengfood-golden-hour-video` tại `3a7aa9a2`, M5 `module5` tại `fabe11f4`, đều trên `main` khi rà.
3. Phiên chính giữ bộ dựng dữ liệu, bảng chung, kiểm tích hợp, Git và sổ. Mỗi bộ kiểm đủ chỉ một chủ `@bo-kiem-du` trong repo tương ứng. Tránh các tệp nóng WP12, các thay đổi M7–M8 đang mở, migration, seed quyền và cấu hình dùng chung. Có lỗi thì lưu ca tái hiện, phạm vi sửa và chuyển đúng chủ theo quy tắc 3.1.
4. Chạy theo mục 4 của kế hoạch. Dùng các bài PostgreSQL M3 về quà, nhà phân phối và thu hộ làm bước kiểm nhanh. So mã hàng và nguồn giữ trên M12, đối chiếu lượt gọi và kết quả M8. Nhóm nội dung đọc đúng bản ghi M5 và M7. Kiểm đủ phạm vi sau sửa và chạy lại các nhánh liên quan. Không chạy CI ngoài máy, ghép nhánh, đẩy, triển khai, thay giờ máy hoặc gọi dịch vụ thật.
5. Từng mục trả mã ca, sản phẩm, lệnh, bản kiểm, kết quả kỳ vọng và thực tế, số đạt, hỏng và bỏ qua, tệp chứng minh, việc còn thiếu và tiến trình còn mở. Giữ riêng dữ liệu chi tiết. Dừng các tiến trình thử do mình tạo khi kết thúc.

## Diễn biến

- 18/12 · Đã đối chiếu sổ, mã và bằng chứng WP12, lập kế hoạch. Chưa chạy ca WP13, chưa ghi mã ứng dụng.
- 18/12 15:37 · Nguyễn Quốc Toàn giao thực hiện cả 13 mục tại máy. Không đẩy, không triển khai. Ghim lại các bản trên, chia bộ kiểm riêng cho 06–07, 09–10 và 11–12. Phiên chính chuẩn bị 01 và ghép các lượt sau.
- 15:46 · Đã ghép HTTP nội bộ với đầu nhận thử M8 và M12. Kiểm M12 trả 401/403/200 và 12 nguồn đúng chủ. M5 tái hiện bốn ca sai trước sửa, sau sửa 236/236 kiểm liên quan và 16/16 ca nối bằng JSON tới M7. Quà khác mã đạt lượt đầu 21/21. Lượt nhân viên đầu chỉ qua bước chờ, đánh dấu chạy lại sau khi nạp lớp thử mới.
- 15:58 · Đã ghép 24 hành trình đơn từng mã và 6 đơn gộp qua hai hãng giả. 20 giao đủ tiền, 10 hoàn, kho nhận lại đúng 16 hộp. Giữ 23 vận đơn thuộc các lượt khác ở đóng gói.
- 16:06 · Đối chiếu hết hạn và hết hàng. Tám lần kho xác nhận hết hàng sau khi chờ qua thời gian cho phép giữ lại đều chặn xác nhận và gọi lại, hủy được. Kiểm thêm các lần cùng bấm, lượt đang mở và tin lặp.
- 16:15 · Kiểm độc lập phát hiện thêm va chạm khi phản hồi tạo, hủy và nhả đến chậm. Đã sửa, kiểm lại 128/128 trên mã cuối, nối lại quà và nhà phân phối với kho. 220 sự kiện thử ghi đúng một lần. Tệp bị tráo trả 404 sau sửa.
- 16:17 · M12 phục hồi đủ 230 bảng, 757 dòng và 2 tệp. Chốt 14 ca tệp và 6 ca hạn giữ. Đã dừng bộ thử riêng, nhả lượt M12. Chưa kiểm đủ 25 giờ hoặc máy chung.
- 16:24 · Chốt 20 lượt bán lẻ, 98 đơn, 152 dòng, 80 dòng lô. M3 → M7 còn chặn tám dòng thiếu mã kho nội bộ, cần đầu cấp số bán và trần. Kế toán cần bằng chứng duyệt 28 mã. Chưa đẩy hay đưa bản lên máy thử.
