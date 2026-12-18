# WP13 · Từ đơn đã đóng gói đến giao hàng, thu tiền và xử lý hàng hoàn

Nguyễn Quốc Toàn · Lập ngày 18/12/2026 · **Đã kiểm cả 13 mục tại máy** · [Kết quả và phần chưa nghiệm thu](../ra-soat/2026-12-18-wp13-ket-qua.md)

[Phiếu WP13](../wp/LEAD-WP13.md) · [Bảng sẵn sàng](../SAN_SANG.md) · [Kế hoạch từ 17/12](2026-12-17-van-hanh-toan.md) · [Biên bản WP12](../ra-soat/2026-12-18-wp12-bon-san-pham.md)

## 1. Việc cần chứng minh tiếp

WP12 khớp 80 đơn và 124 dòng. **38 vận đơn mới ở bước đóng gói.** Cần biết giao xong có thu đúng tiền không, hàng quay về có nhập lại đúng một lần không và đơn chờ có người xử lý được không. Chưa có sự cố thực tế nào được suy ra từ các đơn giả này.

| Điểm dừng WP12 | WP13 sẽ làm gì |
|---|---|
| 38 đơn có vận đơn, mỗi hãng 19 | Tạo lại đơn tương đương. Chạy các nhánh giao thành công, giao không được, hoàn, lệch tiền và báo trùng qua cả GHN và SPX mô phỏng. |
| 12 đơn đã xuất, chưa có vận đơn | Dựng lại 8 đơn bị hãng từ chối và 4 đơn bị thu hồi. Kiểm lúc được gửi lại, lúc phải dừng và lúc kho nhận hàng về. |
| 8 đơn chờ người xử lý | Dựng lại 4 mã × 2 lý do chờ. Thử xác nhận, hủy, gọi lại, mất giữ và hai người thao tác cùng lúc. |
| 22 đơn hủy | Dùng làm mẫu đối chứng khi có tin đến muộn hoặc khi phục hồi. Không tạo lại vận đơn, thu tiền hoặc cộng tồn lần hai. |

**Bốn mã** gồm BeautySAM, BojoSAM, NeuroSAM và PowerSAM, đều là hàng nhập ngoài có số lô và không có mã mẻ. Cơ sở dữ liệu tạm của WP12 đã đóng. Tạo lại dữ liệu từ bộ kiểm và số liệu đối chứng, không thao tác trên đơn thật. Mỗi nhánh phải có mã lượt riêng.

**Ba khoảng trống cần ưu tiên.** Giao, hoàn và công nợ có thể lệch dù đã có vận đơn. Kho và tổng đài có thể hết hạn ở hai thời điểm khác nhau. Một phiên khác có thể thay đổi bản đang kiểm khiến kết quả cũ không còn áp dụng. Vì vậy ghim bản trước, kiểm tiền và số lượng từ hai nguồn rồi mới kết luận.

## 2. Căn cứ rà ngày 18/12

| Nguồn | Đã xác minh và giới hạn |
|---|---|
| M3 `toandeptrai` tại `dd1dbbdeb`, M12 `main` tại `398df8a13`, hợp đồng `36d42b6` | Cả 4 tệp M3 và 9 tệp M12 của WP12 khớp mã băm lúc rà. Phần sửa còn ở thư mục làm việc. Chỉ mã commit chưa đủ để dựng lại WP12. [WP10](../ra-soat/2026-12-18-van-don-nhap-ngoai.md) đã kiểm tạo vận đơn nhà phân phối từ dữ liệu dựng sẵn. [WP12](../ra-soat/2026-12-18-wp12-bon-san-pham.md) chủ yếu kiểm đơn lẻ thu tiền khi giao. |
| M3, kho và hãng | `CarrierStatusMapper.java:41–72` có trạng thái giao và hoàn. `GoldenHourCodReconciliationPostgresTest.java:125–231`, `EventProgramGiftPostgresTest.java:108–219` và `DistributorFulfillmentPostgresTest.java:185–341` đã kiểm từng phần. Cần đi từ lúc đặt đến sổ tiền và kho trên cùng đơn. |
| M8 `785fefb8` | `OrderIvrRecallService.java:934–1045,1384–1471` và `OrderIvrDialReconciliationService.java:57–75`. [Sổ M8](../../m8/ra-soat/2026-12-18-viec-con-lai.md) ghi phiên riêng đang xử lý lịch và hợp đồng. WP12 đã gia hạn 8 phiếu khi hai bên cùng giờ. Lần chỉ tăng giờ M3 thêm 25 tiếng nhận 422, chưa chứng minh được qua đêm. |
| M12, dữ liệu | [WP08](../ra-soat/2026-12-17-kiem-bo-sung.md) đã phục hồi tệp. [WP09](../ra-soat/2026-12-17-kiem-tai-may-2-1-3-4.md) đã phục hồi hai cơ sở dữ liệu thử riêng. Cần kiểm chung dữ liệu và tệp tại cùng mốc. 28 mã nguồn kế toán chưa có bằng chứng duyệt trong bảng kiểm, chưa thể kết luận thiếu 28 ánh xạ. |
| M7 `3a7aa9a2`, M5 `fabe11f4` | **Rủi ro cần tái hiện.** M5 `src/content-hub/content-hub.service.ts:823–844` dùng `lastCode` cho cả lý do nghiệp vụ và lỗi gửi. Sau lỗi 503, lần gửi lại có thể thay lý do từ chối bài. `test/content-hub/content-hub-service.probe.ts:525–530` chưa khẳng định lý do ở lần sau. M7 `SentenceVideoService.cs:418–445` ghi lý do lần nhận đầu. |
| Sổ nghiệp vụ `quan-ly-he-thong` tại `a44a5a0b` | `nhat-ky-chung/HO-SO-CHUNG.md:195–196,203–204`, `modules/m3/HO-SO.md:141–144`, M9-QT-029 và quy tắc làm việc 3.1. M3-QT-073, 074, 076 đã có quyết định. Khi chạy phải đối chiếu lại bản có hiệu lực. |

## 3. Lịch đề xuất và thứ tự

Bảng dưới giữ dự tính công kiểm và đối chiếu ban đầu. Lượt tại máy đã thực hiện ngày 18/12. Tổng **43 giờ công**, chưa tính thời gian chờ, điều tra lỗi mới và sửa mã. Nếu phải chờ qua đêm thì ghi riêng giờ thực. Mỗi ngày tối đa năm đầu việc cho một người. Ngày 19/12 là phương án tranh thủ thứ Bảy.

| Mốc dự kiến | Việc cần hoàn tất | Giờ công | Điều kiện chuyển bước |
|---|---|---:|---|
| 18/12 · Đợt 1 | 01 ghim bản và quyền, 11 thử M5 gửi lại lý do | 2 + 3 | Hai bộ dữ liệu tách biệt. Nếu M5 bận, đưa 11 sang 21/12. |
| 19 và 21/12 · Đợt 2 | 06 quà khác mã ngày 19, 07 nhà phân phối và 12 dữ liệu M7 ngày 21 | 4 + 5 + 2 | 06 và 07 dùng lần lượt kho thử. 12 dùng bộ dữ liệu M7 độc lập. Nếu không làm thứ Bảy, đưa 06 sang 21, 07 sang 22, 02–03 và 08 sang 23, 04–05 và 10 sang 24. Chuyển 09 sang sáng 25 trước 13. Chốt lại hạn 13 theo kết quả và báo trễ K05. |
| 22/12 · Đợt 3 | 02 xử lý đơn chờ, 03 gia hạn và trần giữ, 08 đối soát gọi | 4 + 3 + 3 | 02 rồi 03. Làn M8 chuẩn bị bảng 08 riêng, ghép sau 02. Bắt đầu ca dài khi máy và cơ sở dữ liệu riêng có thể chạy liên tục. |
| 23/12 · Đợt 4 | 04 giao và hoàn, 05 đối soát tiền, 10 kế toán thử | 4 + 3 + 2 | 04 rồi 05. Chuẩn bị 10 bằng dữ liệu mẫu trước, nhận số cuối từ 05 và 07. |
| 24/12 · Đợt 5 | 09 phục hồi dữ liệu cùng tệp, xử lý ca đỏ và lấy kết quả qua đêm | 4 | Đọc được bằng chứng sau phục hồi và so sổ. Giữ thời gian còn lại cho ca bị trễ. |
| 25/12 · Đợt 6 | 13 diễn tập gián đoạn, tải nhỏ, đối chiếu và chốt | 4 | Mỗi ca có kết quả, bản kiểm và bằng chứng. 25–29/12 dành cho phần cần chủ hệ thống và bản chung khi được phép. |

Đường găng là **01 → 06 → 07 → 02 → 03 → 04 → 05 → 13** theo lịch dùng chung M3 và M12. Về nghiệp vụ, 02–03, 04–05 và 06–07 đều bắt đầu được sau 01. Có thể đổi thứ tự khi phiên khác giữ khoá. Làn nội dung 11–12 độc lập. 08, 09, 10 chuẩn bị dữ liệu riêng. Mỗi kho mã chỉ có một lượt giữ khóa bộ kiểm đủ. Không giữ khóa chỉ để đợi đồng hồ. Nếu trễ, cập nhật lịch còn lại theo số giờ thực. Không bỏ ca để giữ ngày.

## 4. Tiêu chí nghiệm thu từng việc

Mỗi tình huống liên quan sản phẩm phải ghi kết quả theo **từng mã**. Đơn chung bốn mã chỉ tính một lần. Những bài về vai, phục hồi và tải dùng cùng bộ dữ liệu bốn mã. Không nhân số ca hạ tầng lên bốn lần.

### 01 · Ghim bản và thử đường nối tại máy

- Ghi nhánh, mã bản, tệp thay đổi, mã băm nguồn, thư viện, hợp đồng, lược đồ và cấu hình thử đã bỏ bí mật. So với danh mục WP12 trước khi dùng lại. Khi tệp thay đổi, chỉ chạy lại nhóm chịu ảnh hưởng.
- Khởi động các dịch vụ thử trên máy với cơ sở dữ liệu tách biệt. Thử một đơn thu hộ mỗi mã qua đường HTTP nội bộ của M3, M8 và M12. Kiểm riêng phần nào vẫn phải dùng bộ chuyển yêu cầu bằng tệp. Không tính đoạn đó là đã kiểm mạng hay đăng nhập.
- Dùng danh tính thử riêng cho hai chủ phiếu. Thử không đăng nhập, thiếu quyền đọc tồn theo lô, khác chủ, sai kho, tắt đọc số dư hoặc thiếu trang dữ liệu. Đủ quyền phải thấy đúng dòng và đúng lô. Thiếu quyền hoặc không đủ bằng chứng giao thì không gọi hãng. Ghi mã trả về và số lần gọi từng đầu.
- Bàn giao bảng phiên bản, quyền và trạng thái từng điểm nối. Thiếu dịch vụ thì giữ ca ghép ở mức chờ, tiếp tục phần kiểm riêng.

### 02 · Tám đơn chờ nhân viên

- Tạo lại hai nhóm không nghe và hết cửa gọi trên mỗi mã. Từ cùng điều kiện đầu, tách nhánh xác nhận, hủy, gọi lại và mất giữ. Thử tài khoản chỉ xem, hai người bấm cùng lúc, kết quả M8 đến muộn sau khi nhân viên đã xử lý.
- Hai yêu cầu gọi lại chỉ mở một tác vụ, truy được tác vụ gốc. Bấm xác nhận và hủy đồng thời chỉ có một quyết định cuối. Lưu vai, giờ, lý do, xử lý cuộc còn mở. Không cộng lượt hay tạo phiếu do gửi lặp.
- Mất giữ thì ngăn xác nhận và gọi lại, vẫn cho xử lý hủy theo quyền. Hủy nhả đúng lượng. Xác nhận chỉ cho giao khi có đủ bằng chứng từ kho. Không chạm đơn thử đang dành cho người kiểm trên máy chung.

### 03 · Giữ hàng qua đêm

- Kiểm trước, đúng, sau hạn hiện tại và trần giữ lấy từ cấu hình. So hạn từ M3 với bản ghi M12 sau mỗi lần gia hạn, kể cả khi tác vụ thu dọn chưa chạy, tiến trình vừa khởi động lại hoặc bị mất phản hồi.
- Mô phỏng phải cùng mốc thời gian ở các bên. Nếu một đầu đọc giờ hệ thống trực tiếp, dùng hạn ngắn có hỗ trợ hoặc chạy đủ 25 giờ tại máy, ghi rõ cách đã dùng. Không thay đồng hồ máy. Không dùng việc chỉ tăng giờ M3 làm bằng chứng đã giữ qua đêm.
- Một dòng vẫn đúng nguồn, không nhân giữ. Khi chạm trần chỉ phát cảnh báo cần thiết một lần. Qua trần mất giữ, đơn 24/7 chờ nhân viên chưa được giao hoặc tự hủy. Nếu chưa chạy đủ 25 giờ, để riêng kết luận về thời gian thực.

### 04 · Từ đóng gói đến giao hoặc hoàn

- Bốn mã × hai hãng giả × ba kết thúc gồm giao xong, giao thất bại rồi giao lại thành công, chuyển hoàn rồi kho thực nhận. Tối thiểu 24 hành trình riêng, thêm đơn gộp. Gửi tin trùng, đảo thứ tự, sai mã, sai xác thực và đến sau khi đã chốt.
- Thử lại 12 ca dừng giao của WP12. Khi hãng từ chối, chỉ thử lại khi đủ điều kiện. Khi chưa rõ hãng đã tạo vận đơn hay chưa, tra cứu trước khi gửi lại. Hàng bị thu hồi tiếp tục dừng kể cả khi mã đó có lô khác bán được.
- Chỉ một kết quả hợp lệ cho từng lần vận chuyển. Tin hãng báo hoàn không tự làm tăng tồn. Kho nhận và áp dụng phiếu trả đúng bút toán mới tăng lượng thực có, lô bị khóa vẫn chưa được bán. Không dùng bằng chứng cũ cho hàng đã trả.

### 05 · Đơn, tiền thu hộ và thanh toán trực tuyến

- Đối chiếu từng vận đơn với bảng kê giả, gồm đúng tiền, thiếu, thừa, thiếu dòng, lặp, lệch ngày và sai đơn. Tách giá hàng, phí giao, giảm giá, tiền thu và khoản chờ xử lý. Không tính một mã vận đơn nhiều lần theo số dòng.
- Với từng sản phẩm, thử thanh toán trực tuyến thành công, từ chối, hết giờ rồi đến muộn và thông báo lặp. Dùng đầu thanh toán giả. Không thu hộ lần nữa trên đơn đã trả đủ. Không tự giao khi thanh toán hoặc tồn chưa rõ.
- Đối chiếu bảng thu tiền với đơn, vận đơn, phiếu kho và lịch sử thanh toán. Dòng lệch phải hiện rõ lý do, chưa được ghi đủ tiền. Xử lý lại cùng bảng không ghi tăng lần hai. Đơn đã hoàn phải truy ra tiền trả và hàng nhận theo từng chứng từ.

### 06 · Quà khác mã và giới hạn chương trình

- Xoay BeautySAM → BojoSAM → NeuroSAM → PowerSAM → BeautySAM, đầu trái là hàng mua, đầu phải là quà. Giữ một mẫu quà cùng mã từ WP12. Dùng luật chương trình trên dữ liệu thử có hiệu lực, kiểm kết quả tính của M3 trước khi gửi kho.
- Kiểm thiếu một hộp, đúng ngưỡng, bội số, quà hết giữa lúc đặt, hai khách tranh suất cuối, hết ngân sách, hủy, thanh toán lỗi, giá Giờ Vàng và quá suất. So số quà, tiền, điểm và số khóa trước và sau.
- Theo M3-QT-073 và 076, quà giá 0 vẫn trừ tồn, không tính vào ngưỡng miễn phí giao hoặc điểm. Hết quà thì chặn đơn có quà, không giữ sót hàng mua. Trả một phần làm mất điều kiện được tặng phải kèm quà, nếu thiếu thì chặn và báo rõ. Quà đã dùng chuyển nhân viên xử lý.

### 07 · Nhà phân phối từ trả trước đến tất toán

- Dựng đơn từ đầu cho từng mã. Kiểm bảng M9-QT-029 ngay dưới, đúng và trên từng ranh giới, cả bậc thỏa thuận. Kiểm thiếu một đồng, vừa đủ, trả thừa, có nợ quá hạn, dòng 1.000 và 1.001 hộp, tách nhiều lô, hết hạn, hủy trước và sau vận đơn.
- Kiểm đầy đủ các bậc bằng bảng tính đối chứng. Chạy xuyên suốt mỗi mã với ba nhóm trả đủ, trả trước theo bậc và thỏa thuận. Thiếu điều kiện không giữ kho, có nợ quá hạn không cho tạo đơn mới. Đủ điều kiện chỉ giữ một lần. Chặn dòng vượt trần. Không đưa đơn nhà phân phối vào quy trình bán lẻ.
- Theo M3-QT-074, thu hộ bằng 0, khai giá theo đơn trong trần hãng. Khi giao thành công kiểm ngày bắt đầu tính nợ và ngày đến hạn. Hoàn cả đơn phải hủy phần nợ chưa thu, phần đã trả thành tiền thừa và chỉ cấn một lần vào đơn sau. Kiểm chứng từ nhập trả độc lập. Hoàn một phần ghi nhận là việc xử lý tay theo quy tắc hiện hành.

### 08 · Số lượt gọi, hạn gọi và chi phí

- Dựng cặp yêu cầu và kết quả mới cho trưa, tối và 24/7. Kiểm trước, đúng, sau hạn của từng loại chương trình, qua nửa đêm Việt Nam và lệnh gọi lại. Lấy đúng phiên bản luật khi tạo tác vụ. Tách việc gọi xác nhận đơn với báo tin người nhận quà.
- So bằng chứng đã quay số của M8 với suất M3. Đã quay nhưng không nghe chỉ tính một suất cho đơn. Chỉ nhả khi mọi tác vụ kết thúc chưa quay và không còn gọi lại. Thiếu chứng cứ thì để chờ. Đơn biếu thu hộ không gọi người nhận, đơn trực tuyến đã thanh toán mới xét báo quà theo QT-CHUNG-080.
- So từng dòng báo cáo M3 với M8 theo ngày bắt đầu quay, số giây nghe và phép làm tròn từng cuộc. Đơn giá giả ghi rõ. Không làm trùng phần V53 cần bảng kê thật hoặc phần V62, V73, M8-080 và cuộc kiểm buổi tối đang có người giữ.

### 09 · Khôi phục đồng thời dữ liệu và tệp xưởng

- Nhận kết quả phiên kiểm M12 ngày 18/12 trước khi chạy. Chỉ bổ sung phần còn thiếu. Dùng tài khoản riêng của người làm, người duyệt và người không có quyền. Dựng hai mẻ T06 → T07 và hai phiếu FRM-16 bằng dữ liệu thử tách khỏi bốn mã nhập ngoài.
- Dựng lược đồ sạch và nâng cấp từ mốc thử cũ gần nhất của từng dịch vụ nếu có bản hợp lệ. So phiên bản, chỉ mục, ràng buộc và số bản ghi quan trọng. Thiếu bản cũ phải ghi rõ nhánh nâng cấp chưa được kiểm.
- Sao lưu cơ sở dữ liệu, kho tệp và danh sách mã băm cùng mốc. Phục hồi trong môi trường sạch. So số dòng, bộ đếm, khóa liên kết, lịch sử, tệp gốc và quyền xem. Mở được đúng tệp từ Admin. Sai vai không xem được cả nội dung lẫn số liệu bị giới hạn.
- Thử mất tệp, sai tệp, gửi lại, đóng ứng dụng giữa lần gửi và đổi mẻ. Phải báo thiếu, không nhầm ảnh, không nhân bản. Đo thời gian phục hồi và khoảng dữ liệu mất. Không suy rộng sang phục hồi máy chính thức, thiết bị Android hay chữ ký thật.

### 10 · Kiểm bảng 28 mã kế toán

- Đọc bản đối chiếu WP09, giữ nguyên nguồn. Phân từng dòng thành có chứng cứ hợp lệ, thiếu xác nhận, hết hiệu lực, trùng hoặc không khớp. Đối chiếu kho, hàng, đơn vị, loại chứng từ, ngày hiệu lực và người duyệt. Không tự gán tài khoản hoặc sửa 28 chứng từ cũ.
- Dùng dữ liệu kế toán giả riêng để thử bán, thu tiền, xuất, hủy, nhập trả và gửi lại. So số tiền và số sự kiện từ 05, 07. Thử thiếu ánh xạ, bổ sung bản giả rồi chạy lại. Thiếu điều kiện phải hiện cần xem lại, hợp lệ chỉ ghi một lần.
- Bàn giao bảng 28 dòng có nguyên nhân và đầu mối. Ghi riêng số kiểm được bằng giả lập và số có nguồn xác nhận. KT-1…11, tài khoản thật, AMIS và việc chấp nhận ánh xạ thuộc kế toán, Tài và chủ hệ thống.

### 11 · M5 trả kết quả về M7 sau lỗi truyền

- Dùng bốn bài thử từ bốn mã. Mỗi bài chạy bốn nhánh gồm lỗi 503 trước khi M7 ghi, mất phản hồi sau khi đã ghi, gửi trùng và sai mã bài. Lưu nội dung lần đầu, lần gửi lại và kết quả M7 nhận cuối.
- Sau khi từ chối bài, lý do `REJECTED_BY_APPROVER` phải được giữ nguyên. Mã lỗi đường truyền chỉ dùng để chẩn đoán. So mã việc, mã bài, phiên bản, đích nhận và số bản ghi. Mỗi đích hợp lệ chỉ có một kết quả, không đăng lại. Sai mã không được ghi đè.
- Nếu tái hiện được, bàn giao bài kiểm thất bại và đường đi dữ liệu cho phía M5 xử lý. Nếu bộ giả chưa chạm đầu nhận M7, ghi rõ giới hạn. Không gọi Meta, không tạo quảng cáo hoặc đăng Page.

### 12 · Dữ liệu bán M3 sang M7

- Dựng bốn mã ở hai phiên cùng ngày, thêm bán ngoài phiên, dữ liệu trùng và sai kiểu. Tách số đơn khỏi số hộp. Đối chiếu từng mã, từng phiên và tổng ngày. Kiểm giá, hạn, trạng thái dừng bán và phiên bản đang dùng.
- Đặt trần thử 4 sản phẩm, thử 4 và 5. Hạ trần còn 3 trước khi duyệt thì bản 4 mã phải được kiểm lại. Ghi rõ giá trị đến từ M3 hay cấu hình dự phòng. Xác minh đầu cung cấp số bán theo ngày DL-399. Nếu chưa có đầu gửi, chỉ chấm phần M7 đọc mẫu.
- Kế thừa [đợt 1 của M7](../../m7/SAN_SANG.md) ở WP60, WP62 và WP63. Không chạy lại phần giao diện, nhắc duyệt hoặc dựng clip đang có chủ. Chưa dùng Flow, chưa phát nội dung, chưa coi hồ sơ và quyền Page là hợp lệ.

### 13 · Khởi động lại giữa chừng và đối chiếu cuối ca

- Trong môi trường tách biệt tại máy, ngắt tiến trình thử sau khi kho ghi nhưng trước khi M3 nhận kết quả, sau khi hãng giả nhận lệnh và sau khi M8 có kết quả chưa gửi. Khởi động lại, xử lý hàng chờ và phát lại cùng khóa. Không dừng tiến trình của phiên khác.
- Chạy một lượt đơn tuần tự làm mốc. Sau đó thử lần lượt 4 và 8 yêu cầu đồng thời, gồm đơn khác mã và cùng tranh một mã. Đo thời gian trung vị, mức 95%, lỗi và thời gian xử lý hết hàng chờ. Ghi cấu hình máy và số mẫu, chưa dùng để kết luận năng lực máy thật.
- Kiểm người trực tìm được đơn qua mã liên kết, thấy cảnh báo mất giữ, lệch tiền hoặc thông báo chưa giao. Thử dừng nhận đơn mới trong môi trường riêng, xử lý đơn dở, khôi phục và đối chiếu trước khi tiếp tục. Không thay cờ ở máy dùng chung.
- Kết thúc bằng bảng từng đơn, bảng từng lô, bảng tiền và bảng ngoại lệ. Số lượng không âm, không nhân phiếu, không cộng tiền hai lần, không còn chênh lệch chưa giải thích. Mỗi ca lỗi phải có ca tái hiện, nơi xử lý và kết quả chạy lại trên đúng bản sửa.

## 5. Quy tắc đếm và bằng chứng

1. Ghi riêng mã lượt, mã đơn, kênh, mã dòng, mã hàng, mã nguồn giữ, phiếu kho, lô, giao dịch, tác vụ gọi, lần gửi, vận đơn, thời điểm và trạng thái. Không cộng doanh số giữa các lần đặt lại dữ liệu.
2. Với từng lô, tồn cuối bằng tồn đầu cộng nhập và nhập trả đã áp dụng, trừ xuất đã áp dụng, cộng hoặc trừ điều chỉnh hợp lệ. Tách tồn thực, đang giữ, khóa và khả dụng. Đếm quà vào số hộp, loại quà khỏi tiền hàng. Ghi phiếu trả theo bút toán gốc.
3. Với từng đơn, so tiền phải thu với tiền thực ghi nhận trong bộ thử, tiền trả lại, dư chuyển tiếp và nợ còn mở theo đúng kênh. Tách tiền hãng báo với tiền đã đối soát. Dòng chưa rõ để chờ xử lý, không ghi 0 thay cho số liệu thiếu.
4. Lưu chứng cứ riêng ngoài Git ở `modules/lead/ra-soat/<ngày>-du-lieu/wp13/<mục>/`. Đầu ra dự kiến gồm `phien-ban.csv`, `tung-don.csv`, `tung-lo.csv`, `doi-soat-tien.csv`, `ngoai-le.csv`, bảng kết quả bốn mã và danh sách SHA-256. Biên bản công khai chỉ ghi dữ liệu giả và số tổng hợp.
5. Mỗi ca ghi **Đạt**, **Không đạt**, **Chưa chạy** hoặc **Chờ bên ngoài**. Mục có phần chưa kiểm phải nêu đúng phần. Lỗi sai tiền, sai tồn, sai quyền, gọi nhầm người hoặc phát sai nội dung chặn kết luận sẵn sàng. Không nới tiêu chí kiểm để chuyển sang Đạt.

## 6. Giới hạn và người cần phối hợp

| Mốc cần có, dự kiến | Đầu mối | Bằng chứng còn cần ngoài WP13 |
|---|---|---|
| 21/12 | Trương Công Phúc, Nguyễn Phát Tài | Chốt bản nghiệp vụ M3, điều kiện trả trước, giá và giới hạn, dữ liệu DL-399, tài khoản thử đối tác khi được phép. |
| 22–23/12 | Nguyễn Quốc Toàn, kho, xưởng, KCS và kế toán | Ký xác nhận số đầu kỳ và lô, chạy trên thiết bị đúng vai, hồ sơ bốn sản phẩm, KT-1…11 và nguồn ánh xạ có hiệu lực. |
| Trước 24/12 | Nguyễn Phát Tài, Nguyễn Quốc Toàn, anh Tuấn | Quyền kênh, cấu hình kết nối được duyệt, tài khoản nhà mạng, bảng kê thật, nơi lưu bản sao ngoài máy, người trực chính và dự phòng. |
| 25–29/12 nếu đã được duyệt | Nguyễn Quốc Toàn, Nguyễn Phát Tài và chú Dũng | Kiểm chéo theo phân công 3.1, CI đúng bản, thử cùng bản triển khai, thử đối tác được phép, chủ hệ thống thử và ký phần thuộc thẩm quyền. |

Các mốc trên là đề xuất để sắp việc. Không gửi yêu cầu cho người khác từ kế hoạch này. Xem [việc ngoài mã](../VIEC_NGOAI.md). Chưa có quyết định nghiệp vụ mới cần xin để bắt đầu bằng dữ liệu giả. Việc đưa bản lên máy thử, gọi thật, thanh toán, tạo vận đơn thật, dùng Page hoặc gửi MISA cần quyền riêng.

**Mức tối thiểu để đề nghị thử trên bản chung** gồm bốn mã đúng lô, đúng giá và quà, đơn bán lẻ và nhà phân phối có thể giao hoặc hoàn, không lệch tiền, mất kết nối khôi phục được, chặn sai quyền và có danh sách ngoại lệ. Chỉ khi có bằng chứng riêng của các cổng vận hành và chủ hệ thống mới xét mở bán. Chưa ấn định ngày chạy thật.
