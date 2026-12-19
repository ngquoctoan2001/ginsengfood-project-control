# Từ máy thử đến vận hành · Nguyễn Quốc Toàn

Ngày lập 17/12/2026 · mục tiêu bán thử đầu tháng 01/2027 · **chưa mở bán**. Phạm vi M12, M8, M7, M3 ↔ M12, M3 ↔ M8, M3 ↔ M7 và M7 ↔ M5. Bốn mã đi trước là BeautySAM, BojoSAM, NeuroSAM và PowerSAM. Cháo phải qua mẻ thử, kiểm chất lượng, đóng tem và nhập kho riêng.

[Hiện trạng đầu ngày](../ra-soat/2026-12-17-phan-toan.md) · [Kết quả thực hiện](../ra-soat/2026-12-17-ket-qua-trien-khai.md) · [Cổng G1–G8](../SAN_SANG.md) · [Phụ thuộc](../VIEC_NGOAI.md)

**Kết quả đợt A, 12:49** · K01 đạt trên dữ liệu thử, N01 đúng lịch. K02 cần xử lý số phiếu giữ. G01 thiếu cặp mới. K06 kiểm được tệp trên đĩa, K07 thiếu ánh xạ. N03 bị chặn bởi mã và hồ sơ sản phẩm. N04 đúng trang thử, chưa có tệp chuyển. Xem [kết quả và điều kiện kiểm lại](../ra-soat/2026-12-17-ket-qua-trien-khai.md).

**Bổ sung 13:41 · [Đã sửa và kiểm tại máy](../ra-soat/2026-12-17-sua-va-nghiem-thu.md).** K02 tách đúng phiếu. K03, K05, K06 và K07 đã có kiểm tích hợp cục bộ. G01–04 sửa đường chuyển cờ, số tự khai và kết quả cuộc gọi hỗn hợp. V13 đạt 4/4 trên cặp cục bộ. N02–05 sửa mã truyền hai đầu, đối chiếu bốn mã kho và kiểm kênh giả. GY-M7-013 đạt định dạng và hợp đồng. Các bước cần bản ghép, quyền, hồ sơ thật, người ký và thiết bị vẫn mở.

**[Kiểm bổ sung tại máy · WP08](../ra-soat/2026-12-17-kiem-bo-sung.md)** · V529 đã có trong bản đồng bộ. Đã chạy S09, kiểm quà cùng mã, vận đơn theo lô, hai mẻ T06 → T07, khôi phục tệp, kết quả 1/0 cho hai đơn cùng số, ngắt báo quà giây 3 và 9, hai ca M7 và một video qua M7 → M5. Các kết luận đầu ngày dưới đây giữ để so sánh. Xem biên bản mới trước khi lên lịch thử lại.

**[WP14 · Ưu tiên nối M3 với M7](2026-12-18-wp14-ket-noi-m3-m7.md)** · Kế hoạch ngày 18/12 gồm 14 việc, 50 giờ công. Dành 34 giờ cho bốn mã ở hai phiên, từ cấp đúng mã kho đến duyệt, tính số bán và chuyển nội dung thử sang M5. Mục tiêu đầu tiên là 8/8 dòng qua HTTP tại máy, chặn cả trường hợp tráo hai mã kho hợp lệ. [Biên bản tại máy](../ra-soat/2026-12-18-wp14-ket-qua.md) ghi nhận 8/8, chặn 15 tình huống lỗi và đạt 25 giờ với 301 mẫu. Còn quyền C62 và kiểm tải đồng thời. [Phiếu điều phối](../wp/LEAD-WP14.md).

**[WP13 · Sau đóng gói, đối soát và phục hồi](2026-12-18-wp13-truoc-van-hanh.md)** · [Đã thực hiện 13 mục tại máy ngày 18/12](../ra-soat/2026-12-18-wp13-ket-qua.md). 30 vận đơn đã kiểm cuối, 20 giao và thu đủ, 10 hoàn. Sửa và kiểm lại điều kiện trả trước, phản hồi cũ, ảnh bị tráo, lý do trả bài và mã sản phẩm. Còn kết nối dữ liệu nội bộ M3 → M7, chứng cứ kế toán, ca dài và nghiệm thu trên bản chung. [Phiếu điều phối](../wp/LEAD-WP13.md).

**[WP12 · Chín nhóm tình huống cho bốn sản phẩm ngày 18/12](../ra-soat/2026-12-18-wp12-bon-san-pham.md)** · Đã kiểm 80 đơn tại máy. 38 đơn có vận đơn mô phỏng, 22 đơn hủy, 8 đơn chờ nhân viên và 12 đơn đã xuất dừng giao. Đã sửa cách xử lý phản hồi bị mất, phiếu đã xuất, phiếu hết hạn và bằng chứng giao sau nhập trả. Cần rà mã, kiểm cấu hình và xác thực trên cùng bản khi được phép. Chưa đẩy hoặc triển khai WP12.

**[WP11 · Từ đơn COD đến vận đơn ngày 18/12](../ra-soat/2026-12-18-don-goi-kho-van-don.md)** · Hoàn tất tại máy với 4 đơn lẻ, 1 đơn gộp được xác nhận và 1 đơn gộp bị hủy. Chạy lại từ kho mới khi đổi chéo hai hãng mô phỏng. Hai lượt đều khớp số giữ, xuất, nhả và thu hộ. Cần kiểm tiếp cấu hình hai đầu và đường truyền trên bản dùng chung khi được phép.

**[WP10 · Nghiệm thu vận đơn nhập ngoài ngày 18/12](../ra-soat/2026-12-18-van-don-nhap-ngoai.md)** · Đã xử lý điểm chặn ở WP09 cho bốn mã tại máy. Chỉ cho giao khi M12 xác nhận đúng lô của phần đã giữ hoặc đã xuất. Đã kiểm 8 ca nhà phân phối và 16 ca bán lẻ với hãng giả. Bước còn lại của phần này là kiểm quyền và vận đơn trên bản triển khai chung sau khi được duyệt.

**[WP09 · Kiểm 2 → 1 → 3 → 4 tại máy](../ra-soat/2026-12-17-kiem-tai-may-2-1-3-4.md)** · Hai đơn COD qua tổng đài, kho và hãng giả, phục hồi hai cơ sở dữ liệu thử, kiểm ba lịch gọi và 4 hồ sơ. Ưu tiên gỡ chặn vận đơn nhà phân phối cho thành phẩm nhập ngoài khi đã giữ hết lô. Không suy ra an toàn từ lượng khóa bằng 0. Còn quyền và ứng dụng trên bản triển khai chung, thiết bị, 28 nguồn kế toán, giấy và kênh được phép.

## Đích của từng đợt

| Hạn dự kiến | Kết quả cần bàn giao | Điều kiện chuyển bước |
|---|---|---|
| 17/12 · A | Ba gói đối chiếu kho, tổng đài, nội dung. Ghi kết quả trên bản đang chạy và chỗ khác mã mới | Mỗi lỗi có ca tái hiện, đầu mối và bằng chứng cần lấy lại. Không lấy ca giả lập thay kết quả máy thử |
| 18–21/12 · B | Khép đơn bán lẻ với kho và gọi xác nhận. Kiểm quà, nhà phân phối và kênh thử khi có bản phù hợp | Một mã xuyên suốt, chế độ thử, đúng vai. Thiếu bản thì giữ ca chờ, chuyển sang các ca độc lập |
| 22–24/12 · C | Đối chiếu lô, chứng từ, tổng đài và lịch nội dung. Diễn tập lỗi và khôi phục | Số lượng và tiền khớp, không tạo trùng, có cảnh báo và phục hồi được |
| 25–29/12 · D | Chạy lại trên bản ứng viên, bàn giao hồ sơ cho chủ hệ thống thử, chốt trực vận hành | Đủ bằng chứng từng cổng. 30–31/12 dành cho kiểm lại lỗi, chưa ấn định ngày mở |

Các ngày là mốc kiểm và dự phóng, cập nhật cuối ngày theo QT-CHUNG-072. Tối đa năm việc/người/ngày. Mỗi hàng dưới là một bước của gói, ước lượng là giờ thao tác ban đầu, chưa gồm chờ bản hoặc chờ duyệt. Ba làn có thể song song, mỗi làn bám đúng phạm vi. Khi trễ phải dời mốc phụ thuộc. Không rút bớt ca bắt buộc.

## 1 · [LEAD-WP04](../wp/LEAD-WP04.md) · Đơn, kho và xưởng

| Mã · hạn · giờ | Thực hiện theo thứ tự | Đạt khi và bằng chứng |
|---|---|---|
| K01 · 17/12 · 2 | Ghim bản M3 và M12. So lượt đồng bộ mới nhất, tồn theo từng mã và lô, đơn vị, số giữ, xuất và nhả hai chiều | Đủ bốn mã. Chênh lệch bằng 0, không mất dòng hoặc xuất trùng. Tách ảnh chụp cũ và dữ liệu thử khỏi tồn thật |
| K02 · 17/12 · 2 | Đọc V528 nhà phân phối đã vào dev và V529 quà sau khi đổi số từ V527, đối chiếu hợp đồng M12. Kiểm mã nguồn dòng, hạn, kênh, phân bổ nhiều lô, gửi lại cùng mã | Ghi rõ sai khác, người xử lý và đúng mã bản. Phúc rà M3, Tài rà vận đơn, chú Dũng chốt QĐ-123…126 và các thay đổi rủi ro cao |
| K03 · 18/12 · 3 | Cùng G02 kiểm S01–18. Đặt nội bộ, giữ, bấm xác nhận, xuất, hủy, hết hạn, hai đơn tranh hộp cuối, thiếu thành phần combo, khóa và thu hồi một lô | Một lần xuất hoặc nhả. Hủy sau xuất có chứng từ điều chỉnh. Lô sạch còn bán, lô thu hồi bị chặn. Lưu số dòng từng bước và độ trễ đồng bộ |
| K04 · 21/12 · 3 | Với bản quà đã kiểm, thử thiếu X, đủ X, bội số, cùng mã, hết quà giữa lúc đặt, vượt ngân sách, hủy, thanh toán lỗi, trả thiếu quà, Giờ Vàng | Quà 0 đồng vẫn trừ tồn. Không vượt số lượng hoặc ngân sách. Xử lý 409 và hoàn đúng một lần. Áp phí giao, điểm và hoàn theo QĐ-123/124 đã duyệt |
| K05 · 21/12 · 3 | Đơn nhà phân phối trả trước thiếu/đủ, 1.000/1.001 hộp, gia hạn, lô hết hạn, hủy trước/sau vận đơn, hãng trả chậm hoặc gửi lặp, hoàn toàn bộ | Không trộn kênh bán lẻ. Chưa đủ điều kiện thì không xuất. Kiểm mã vận đơn duy nhất, tiền thu hộ và công nợ theo QĐ-125/126. Chỉ dùng hãng giả lập |
| K06 · 18 và 22/12 · 5 | M12-190 chạy lại 02/03/11/12, hai loại nháp và kho trùng tên. Kiểm L1-01/04/08, BC06/08/10/12 và K08 bằng vai xưởng, Admin, điện thoại, mất mạng rồi gửi lại | Ghi ma trận 21 đường × 3 trường hợp, đọc được mọi tệp bằng đúng vai, không tải lại, có cảnh báo quá hạn. Kiểm chéo hai mẻ T06 → T07. Không thay chữ ký người làm |
| K07 · 23/12 · 4 | Kho ký số đầu kỳ theo lô, NSX, HSD. Kế toán và Tài chốt KT-1…11, xác định chỗ thiếu ánh xạ từng chứng từ. Đối chiếu chạy thử mới và thử lại lỗi | Đủ mã kho, hàng, đơn vị, tài khoản theo loại, khớp số chứng từ và tiền, không gửi trùng. Đối chiếu danh mục 17 loại toàn hệ thống với phần M12 phát sinh |
| K08 · 24/12 hoặc sau mẻ thử · 3 | Tách đợt cháo. Đo nhu cầu ròng, hao hụt, chất lượng, đối chiếu lô đóng gói và tem quét vật lý từng mã có lô | Có phiếu kiểm và nhập kho đúng lô, QR mở đúng trang, đường mua và truy xuất. Mã chưa đủ điều kiện tiếp tục giữ ngoài đợt bán |

## 2 · [LEAD-WP05](../wp/LEAD-WP05.md) · M3 và tổng đài M8

| Mã · hạn · giờ | Thực hiện theo thứ tự | Đạt khi và bằng chứng |
|---|---|---|
| G01 · 17/12 · 2 | M3-023 đối chiếu tác vụ gửi và nhận, thời điểm bắt đầu, hết phiên và hạn. So bộ luật đang hoạt động với bản nháp và W-0651 | Phiên kết thúc 13:00 hết hạn 01:00 hôm sau, chỉ gọi lại trong ngày. Kết thúc 21:00 hết hạn 09:00 hôm sau. Tách 24/7 và hạn giữ vật lý 24 giờ/lượt, 48 giờ tổng |
| G02 · 18/12 · 3 | Sau V88, xác minh bản, hợp đồng và luật thực dùng. E02 bấm 1, E03 hai đơn cùng số bấm 1/0. Đo trước/đúng/sau biên khung 13–14, 20–21, 08–09 | Không gọi ngoài lịch hoặc khi đã hết hạn. Không dùng nhầm đơn. Kiểm trả kết quả về M3 và tồn ở K03. Có bản ghi hai phía đã ẩn dữ liệu |
| G03 · 21/12 · 3 | Thử sai phím, bận, không nghe, phản hồi muộn, mất mạng, gửi lại, chuyển nhân viên, V13 hoàn tiền và V59 hết giữ | Mỗi đơn chỉ chuyển trạng thái hợp lệ một lần. Không giữ kho quá trần, không ghi không-nghe nếu lịch sử hỗn hợp sai điều kiện. Chuyển xử lý thủ công khi cần |
| G04 · 22/12 · 3 | W-0650 kiểm báo quà trả trước đúng người, quà chưa trả, ngắt giây 3/9, lặp tác vụ và tắt xử lý. Xác nhận lời đọc, đầu số và bộ âm thanh | Không lấy việc khi tắt, không gọi lặp hoặc nhầm người. Ngắt sớm không ghi đã nghe đủ. Kiểm độc lập và có phép riêng trước cuộc gọi thật |

## 3 · [LEAD-WP06](../wp/LEAD-WP06.md) · M3, M7 và M5

| Mã · hạn · giờ | Thực hiện theo thứ tự | Đạt khi và bằng chứng |
|---|---|---|
| N01 · 17/12 · 2 | M7-268 so Tết Dương lịch bản 1 từ M3 tới M7 theo mã, loại, lịch và trạng thái. Tách mã bán trước khỏi mã cháo | Kiểm 22 mã còn suất × 16 việc, đúng 64 việc bốn mã và 288 việc chuẩn bị. Không biến trạng thái chờ duyệt thành đã đăng |
| N02 · 18/12 · 3 | Gửi lại cùng bản trong môi trường thử, bản tăng, bản cũ, thay giá, hết suất, dừng bán, khôi phục sự kiện bị từ chối. Kiểm DL-399 với Phúc | Không nhân việc. Bản cũ mất hiệu lực. Kiểm tối đa bốn mã mỗi phiên, lịch 25 + 45 phút. Số bán khớp mã phiên thực từ M3 |
| N03 · 18 và 21/12 · 4 | M7-266 chọn tư liệu hợp lệ, đối chiếu nội dung và nhạc được phép, kiểm chi phí API, kịch bản, giọng, phụ đề, từng cảnh. Kiểm lại Flow sau mốc tạm dừng | Một video hoàn chỉnh qua kiểm chất lượng trên đúng nền tảng. Lưu mã bản và dấu kiểm tệp. Clip hình giả chỉ dùng thử đường truyền |
| N04 · 17–18/12 · 3 | M7-265 lần theo yêu cầu mới đúng trang thử Sâm & Sức Khoẻ. Kiểm mã có dấu / và Đ. EP-352 không quyền, tệp thiếu, tệp hợp lệ, tải từng phần và hết hạn | Đúng trang, đúng tệp. 401/404 đúng tình huống, 200/206 và nội dung khớp, tệp hết hạn bị từ chối. Không dùng yêu cầu cũ trỏ trang khác |
| N05 · 22/12 · 3 | Tài kiểm M5. Kiểm phê duyệt hai bên, gửi mô phỏng, EP-341 trả thành công, thất bại, trả lặp, mất phản hồi rồi thử lại | Đúng mã yêu cầu và tệp, một kết quả cuối, không tự đăng lần hai. Có bằng chứng tải video riêng. Cần quyền và chấp thuận riêng để đăng thật |

**Bổ sung 12:42 · GY-M7-013, hạn kiểm 18/12, 1 giờ**. Phiên M7 xử lý thứ tự khai báo và hai phép đếm danh mục API. Điều kiện qua là định dạng đúng, cả hai danh sách khớp 337 đường của bản đang kiểm, có EP-352 và nhóm hợp đồng đạt. Kiểm lại con số nếu có thêm đường mới.

## 4 · Nghiệm thu và điều hành sau khi ghép

1. **23–24/12 · 4 giờ**. Nguyễn Quốc Toàn và đầu mối hạ tầng kiểm quyền sai vai, tải đồng thời, mất kết nối, cảnh báo và khôi phục dữ liệu lẫn tệp trong môi trường cách ly. Đo thời gian phục hồi, đối chiếu số bản ghi và tệp trước/sau.
2. **25–28/12 · 5 giờ**. Chạy lại đơn chuẩn, hủy, thiếu tồn, quà, nhà phân phối, xác nhận và nội dung trên cùng bộ phiên bản. Ghi giờ địa phương, mã ca, bản, kỳ vọng, thực tế, nguồn chứng cứ, người thử và việc tồn. Đổi bản thì kiểm lại chỗ chịu ảnh hưởng.
3. **29/12 · 2 giờ**. Chú Dũng thử và quyết phần có rủi ro. Chốt trực chính, dự phòng, người có quyền dừng và khôi phục. Đối chiếu QT-CHUNG-072, ngưỡng 85% và từng cổng bắt buộc. Không lấy điểm trung bình để bỏ qua sai tồn, sai tiền hoặc phát nhầm.
4. **Khi được phép mở**. Mở giới hạn bốn mã. Theo dõi từng đơn đầu, đối soát sau ca và ngày kế tiếp. Có sai tồn, gọi nhầm, sai giá hoặc đăng sai thì dừng luồng bị ảnh hưởng theo quyền, giữ bằng chứng, đối soát trước khi mở lại.

Ước lượng ban đầu 63 giờ thao tác cộng dồn, gồm 25 giờ K, 11 giờ G, 16 giờ N kể cả GY-M7-013 và 11 giờ diễn tập, rà cuối. Đây là công của nhiều phiên. Từ 17 đến 29/12 có chín ngày trong tuần, trong đó ngày 17 đã qua nửa ngày. Với một người làm tuần tự gần như hết thời gian dự phòng. Các mốc 18 và 21/12 cần chia ba làn. Ưu tiên K03, G02 và cổng sửa lỗi, không tăng số việc giao cá nhân. Chưa thể cam kết ngày vận hành vì chưa có bản chung và giờ chủ hệ thống thử.

Đường găng là K01/K02 → K03 cùng G01/G02 → K04/K05/K07 → diễn tập. N01 → N02/N03 → N04/N05 chạy song song. Mỗi khi thiếu quyền, dữ liệu hoặc bản thử, ghi rõ người giữ và ca cần chạy lại. Không bật cờ, đưa mã lên máy chủ, gửi đối tác hoặc ký thay người thực hiện từ kế hoạch này.
