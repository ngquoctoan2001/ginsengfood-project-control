# V13 — Lần bấm 0 trên đơn đã thanh toán và phím bấm sát hạn

Trạng thái **CHỜ REVIEW**. Hai lỗi đã đạt kiểm cục bộ trên M3 `toandeptrai` `251df81f9a0538ef58cb3695c8028f6cfd32b03a` (M3-277) và M8 `main` `a37485dc424021f32f2fd53ac677b2d5eee329bc` (M8-077, W-0622). Toàn giao 07/12/2026. Bản nền M3 `72fe06840`, M8 `05ab3199`.

1. **Mục tiêu.** Áp IVR-17 và Q2 trong callback và đối soát. [Quyết định và ca biên](../ra-soat/2026-12-03-ra-soat-ma-nguon-m8-m3-admin-ivr.md).
2. **Phạm vi M3.** Xử lý kết quả đơn, phiên đang giữ, lý do chờ nhân viên và kiểm hồi quy PostgreSQL. Giữ cửa xác nhận, nhả hàng và hoàn tiền hiện có.
3. **Phạm vi M8.** Chuẩn hoá kết quả và dữ kiện giờ bấm trong snapshot. Ghim test callback và GET kết quả theo cùng nghĩa draft.52.
4. **Tiêu chí IVR-17.** Đơn online đã thanh toán bấm 0 hợp lệ lần đầu giữ đơn/tiền/hàng. Một cuộc gọi lại riêng với cùng phiên bản đơn và lần 0 hợp lệ mới được hủy và tạo yêu cầu hoàn một lần. Xử lý kết quả trùng và phiên cũ. COD bấm 0 hợp lệ tiếp tục theo luồng hiện tại.
5. **Tiêu chí Q2.** Phím từ lúc hết hạn trở đi chuyển nhân viên xác minh. Bấm trong hạn và gửi trễ vẫn được tính nếu phiên còn hợp lệ và chưa được chốt. So callback với đối soát và kiểm cả phím 0, 1.
6. **Kiểm.** Test lọc ở hai repo, ghim cả hai commit rồi kiểm payload M8 qua parser M3 và kiểm hiệu ứng trên PostgreSQL cô lập. Dùng dữ liệu giả. Chạm luồng thanh toán nên phần mở gọi khách thật giữ cổng độc lập trước vận hành.
7. **Phụ thuộc.** E01–E10 .99 và chữ ký bậc 90 theo V13/V57 vẫn cần bản M3 và tồn thử. V55 ở bước chuẩn bị.
8. **Bàn giao.** Hai commit local. Phạm vi ngoài đợt này gồm push, deploy và thay chứng thư.

## Diễn biến

- M8 `a37485dc424021f32f2fd53ac677b2d5eee329bc`. Test từ bản ghim đạt 24 ca chuẩn hoá/lịch/GET và 21 ca lời thoại. Kiểm PII, bảng truy vết và liên kết tài liệu đạt. M8 bỏ câu kết báo đã hủy trên đơn online. M3 và M8 giữ cấu hình gửi giờ bấm cho hồ sơ nối đang dùng.
- M3 tái hiện bốn ca đỏ trên nền. Phần sửa dùng migration `V459` để ghi tác vụ bấm 0 đầu tiên và lý do chờ. Hạn tác vụ M3 gửi cho M8 tách với thời gian cộng thêm dành cho watchdog.
- M3 đạt **274/274** ca ở bảy lớp hồi quy trên SHA đã ghim, gồm đơn mang trạng thái `CONFIRMED` do thanh toán vẫn bị chặn xuất hàng sau lần 0 đầu. Bộ Spring Golden Hour mở rộng dừng ở lỗi loopback của JDK 25 trên Windows. Lỗi tái hiện được bằng Java HttpClient đứng riêng. [Log hồi quy M3](C:/Projects/ginsengfood-business-platform/back-end/target/v13-focused-verification.log).
- Kiểm cặp **4/4**, không bỏ qua. JSON do serializer thực của M8 sinh từ SHA đã ghim, parser và service M3 áp kết quả trên PostgreSQL cô lập có migration V459. Kiểm 0 đầu giữ đơn, gửi trùng, 0 hợp lệ ở cuộc gọi lại tạo một yêu cầu hoàn và một lần nhả giữ, phím trước hạn gửi muộn, phím đúng hạn, payload chuyển đối soát và phím trong thời gian đệm của watchdog. Lượt đầu bộ kiểm cặp dùng sai cột để đếm hoàn tiền. Đã sửa truy vấn test qua `payments` và kiểm lại trên cùng hai commit. [Log kiểm cặp](C:/Projects/_wt/_luu/v13-20261207/exact-pair-recheck.log) · [Hai SHA](C:/Projects/_wt/_luu/v13-20261207/pair-shas.txt).
- E01–E10 trên .99 và chữ ký bậc 90 còn mở. V55 vẫn chuẩn bị cho 08/12, chưa thay hai chứng thư ARI.
