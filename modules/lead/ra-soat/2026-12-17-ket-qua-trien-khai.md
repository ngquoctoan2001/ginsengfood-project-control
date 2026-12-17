# Kết quả triển khai đợt A · 17/12/2026 · Nguyễn Quốc Toàn

**Chưa mở bán.** Hai ca đạt trong phạm vi dữ liệu thử là đối chiếu tồn và kiểm lịch công việc. Chưa có đơn mới xuyên M3, M8, M12 hoặc video hợp lệ xuyên M7, M5. [Kế hoạch và tiêu chí](../ke-hoach/2026-12-17-van-hanh-toan.md) · [Công cụ và cách kiểm lại](../../../tools/doi_chieu/README.md).

## Đã thực hiện

- Từ 12:35 đến 12:49 (+07) đối chiếu dưới quyền đọc. M3 .99 `5c202a0d7`, M12 .99 `1d4376d4d`, M8 .99 `8be42a07`, M7 .63 `9ca5492a`. M5 .98 đổi từ `2b769228` sang `13c8fd332561`. Đã kiểm lại dữ liệu và quy tắc mã trên bản sau. Từng máy có giao dịch đọc riêng, không khóa cả hệ thống cùng lúc.
- Nguồn .66 và sổ chủ hệ thống được làm mới. M3 `toandeptrai` còn tệp đang làm, không kéo hay gộp `dev`. M12, M7, M8 có phiên xử lý riêng. M5 đang có phiên, đọc bản máy thử theo mã Git. **CHƯA PULL** các checkout module. Không đổi nhánh, đẩy, triển khai, chạy CI hay thay cờ. Không ghi ứng dụng, Sheet hoặc gửi bên ngoài.
- Dùng ba bộ kiểm và đầu đọc thống kê trong Project Control. Chạy `python -X utf8 -B -m unittest discover -s tools/doi_chieu` đạt 33/33 bài cục bộ gồm 9 kho, 8 giờ gọi, 10 chương trình, 4 kiểm đầu đọc và 2 phép tái hiện. Đây là kiểm công cụ. Lượt máy thử cuối `python -X utf8 -B tools/doi_chieu/doc.py` lúc 12:49 đọc đủ năm nguồn.

## Kho, xưởng, kế toán · LEAD-WP04

| Ca | Kết quả | Hành động còn lại |
|---|---|---|
| K01 | **Đạt đối chiếu thử**. M3 dùng ID kho nội bộ, quy đổi qua ops_core_warehouse_links đang hoạt động trước khi so M12. 4/4 mã, 12/12 lô khớp kho, đơn vị, hạn dùng, số khả dụng và đang giữ. Lượt chụp cách lúc đọc 73 giây. 8/8 lượt giữ khớp đủ dòng, lượng, trạng thái và dấu phiếu xuất. | Không lấy số thử làm số đầu kỳ. Kho xác nhận lô thật. Cần đơn mới đi hết quy trình, ca đồng thời và điều chỉnh sau xuất. |
| K02 | **Cần xử lý cách đếm**. V528 `ebafda330` đã vào dev `7763dc871`, qua `cdb9507ae`. Mã quà `53051c531` chuyển từ V527 sang V529. Máy thử vẫn ở bản cũ. | Phúc rà phần bán hàng, Tài rà vận đơn. Chạy lại trên bản có cả hai thay đổi. |
| K06 | **Đạt kiểm liên kết và tồn tại tệp**. 478 dòng có mã băm đúng dạng, kích thước dương, liên kết đúng phiếu trong gói. So dấu băm đường dẫn tương đối của 478 URI với danh sách tệp không rỗng ở kho đang dùng trên .99, tìm thấy 478/478. Không xuất tên hoặc nội dung tệp. | Chưa kiểm nội dung sau giải mã. Không suy từ liên kết sang quyền đọc. [Bộ T01–21, M01–20](../../m12/ke-hoach/2026-12-16-bang-chung-app-xuong-admin.md) cần 1, 5, 12 tệp mỗi đường trên thiết bị và khôi phục thử. |
| K07 | **Chặn đồng bộ**. 28 nguồn khác nhau của MATERIAL_ISSUE_ACCOUNTING, 28 lượt DryRun báo MISA_MAPPING_MISSING, gần nhất 03/12. Bảng misa_mapping có 0 dòng tại lúc kiểm. | Kế toán và Tài xác nhận danh mục. Đối chiếu loại và mã nguồn theo EfMisaIntegrationRepository.MappingGate.cs dòng 34–46, kiểm trường bắt buộc và một lượt thử mới. Không tự tạo ánh xạ hay gửi thật. |

**Tái hiện K02 bằng dữ liệu giả.** Một đơn bán lẻ đã xác nhận và một đơn nhà phân phối còn giữ cùng mã. Bổ sung một lượt hết hạn đúng biên và một lượt đã nhả. `python -B tools/doi_chieu/mau.py` cho 2 dòng tổng, 1 bán lẻ và 1 nhà phân phối. Mô phỏng điều kiện tại OpsCoreStockSnapshotJdbcRepository.java dòng 32–33,72–76. OpsCoreHoldSlipJdbcRepository.java dòng 42,57,64 chỉ lấy RETAIL. Cột webHeldSlips được đưa ra OpsCoreStockTab.tsx dòng 171–176. Cần thống nhất phạm vi nhãn và danh sách. Chưa tái hiện trên giao diện V528.

**Hai ca phải giữ khi ghép.** OrderRecallStopScanJdbcRepository.java dòng 111,143 chỉ quét bán lẻ. Kiểm luồng riêng khi lô nhà phân phối bị thu hồi sau xác nhận. DistributorFulfillmentRules.java xin 48 giờ nhưng OpsCoreReservationServiceImpl.java dòng 322–374 có bước giới hạn. Cần đo hạn kho thật cấp, gia hạn đến trần và nhả. Chưa kết luận lỗi chỉ từ hằng 48 giờ.

## Tổng đài · LEAD-WP05

**G01 thiếu mẫu mới.** M3 có 23 lệnh gửi, M8 có 16 tác vụ xác nhận. Ghép bằng mã tác vụ, 11 cặp cũ khớp loại chương trình, giờ bắt đầu, hết hạn và mốc kết thúc phiên. Trong đó ba cặp đã tạo việc gọi, tám cặp chạy thử. Mười lệnh chỉ chạy thử và hai lệnh nhận 422 không có dòng tương ứng ở M8. Năm dòng chỉ có ở M8 từ 10/10. Chưa có cơ sở kết luận mất tác vụ.

Không có cặp từ 17/12, không dùng 11 cặp lịch sử để duyệt luật mới. Theo [D-m8-208…210](../../m8/QUYET_DINH.md), đợi V88 và bản có W-0651. Kiểm G01–G03 với giờ từng bên, thời điểm chọn 24/7, hạn gọi, thời gian chờ phản hồi và thời gian giữ thực tế. V59 không dùng điều kiện cũ giữ quá 48 giờ. [Phiếu kiểm V13](../../m8/wp/V13-hai-loi-ket-qua.md).

## Nội dung và kênh · LEAD-WP06

- **N01 đạt dữ liệu và lịch**. M3 công bố Tết Dương lịch 2027 bản 1, 23 mã, 22 còn suất. M7 đủ 352 việc không trùng, không có mã hết suất. Từng mã đủ 3 loại nội dung và 13 lời đọc. So trực tiếp ngày, mã khung, giờ thành viên của M3 với giờ hẹn M7. Đúng 13/13 phiên dài 25 + 45 phút và 286/286 lời đọc. Có 22 việc DONE loại POST. Trạng thái này không chứng minh đã đăng. Chỉ 64 việc thuộc bốn mã mở trước, 288 việc cháo để chuẩn bị.
- **N03 thiếu hồ sơ và lệch quy tắc mã**. Thử biểu thức của đường tạo video từ một câu trên 22 mã còn suất, M7 loại 22/22 vì có dấu gạch chéo. M5 loại thêm trường hợp chữ Đ khi kiểm độc lập. Xem SentenceVideoRequestRules.cs:142 → ShortVideoBriefRules.cs:424, SentenceVideoService.cs:121,205–206 và m7-inbound.controller.ts:16,200,332. Đây là thử biểu thức, chưa gửi 22 yêu cầu. Đường nhận sự kiện đã xử lý được các mã này. Trong gh_product_compliance_profile chỉ có một mã ACTIVE là mã giả, không khớp trực tiếp mã nào của chương trình. Cần kiểm ánh xạ, hồ sơ và nội dung được duyệt trước khi dùng sản phẩm thật.
- **N04 đúng đích, chưa truyền**. Yêu cầu thử mới có đúng một kênh, khớp bằng mã tham chiếu của TEST_PAGE hoạt động duy nhất. Đang dựng với mã giả, chưa có gói tệp khả dụng, chưa duyệt, chưa gửi. M5 có 0 bài khớp. Chờ tệp để kiểm 200/206 và kết quả hai chiều. Không dùng kênh cũ.
- **GY-M7-013 đã xác minh sai khác**. Trên M7 cục bộ `6fe38351` dùng hai biểu thức gốc ở OpenApiContractTests.cs dòng 573,584, mỗi biểu thức đếm 337 dòng danh mục, dòng 486,510 vẫn đòi 336. SentenceVideoApiTests.cs dòng 16–19 đặt T008 sau T049. Đã chuyển bằng chứng vào hộp thư M7, chưa sửa mã ứng dụng hay chạy lại bộ hợp đồng.

## Chuyển tiếp

Đã để phiếu nội bộ trong [M12](../../../hop-thu/m12-2026-12-17-kho-va-misa.md), [M3](../../../hop-thu/m34-2026-12-17-kenh-giu-va-han-goi.md), [M8](../../../hop-thu/m8-2026-12-17-doi-chieu-han.md), [M7](../../../hop-thu/m7-2026-12-17-ma-video-va-hop-dong.md), [M5](../../../hop-thu/m5-2026-12-17-ma-va-tep-m7.md). Chưa xác nhận phiên nhận đã xử lý. Các ca K03–05, K08, G02–04, N02, N05 và diễn tập còn chờ đúng phiên bản, dữ liệu và người giữ quyền theo kế hoạch. Phiên Admin M12 và quản trị M3 trước đó về đăng nhập. Không ký thay người làm hoặc dùng tài khoản sai vai.
