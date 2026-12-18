# M12 · Kiểm tra lại các kết luận trước vận hành

[Đánh giá tổng hợp](2026-12-18-audit-m12.md) · [Phụ lục nguồn và quyết định](2026-12-18-audit-m12-kiem-chung.md) · [Đối chiếu 109 ca](2026-12-18-audit-m12-109-ca.md)

**Có căn cứ tiếp tục thử nội bộ. Chưa đủ căn cứ mở bán.** Phần này đi từ phát hiện ở mã tới phản hồi HTTP, dữ liệu đọc lại và ca đối chứng. Trọng tâm bán bốn sản phẩm nằm ở mục 4–5. Với cháo và combo, xem mục 1–3. Các điều kiện vận hành, người ký và phép thử còn thiếu được giữ riêng khỏi kết quả kỹ thuật.

| Nhóm kiểm bổ sung trên PostgreSQL | Đạt tiêu chí | Lệch tiêu chí | Điều đã kiểm được |
|---|---:|---:|---|
| Mẻ, hạn trên tem và lệnh giữ | 2 | 4 | Có lần giữ được hàng đã quá ngày trên tem giả lập |
| Đề nghị định mức Pilot | 3 | 2 | Hai hồ sơ thử có giới hạn không khớp mẻ duy nhất được lưu chính thức |
| Hạn của gói trong túi | 2 | 1 | Ký và tính một túi bán được sau hạn sớm nhất |
| Tạo tem, ngừng hiển thị và thông báo thu hồi | 5 | 3 | Dựng tem đã công khai. Hai dạng chặn chưa ẩn trang |
| Đơn đã xuất và danh sách ảnh hưởng | 1 | 1 | Thiếu dấu hiệu cần đối chiếu khi đã có nguồn xuất |
| Cách ly và nhả hàng nhập ngoài | 4 | 3 | Hai trạng thái mở cho nhả, lô mới cùng mã bị kéo vào cách ly |
| **Tổng 31 tình huống riêng** | **17** | **14** | Có nhiều tình huống cùng nguyên nhân |

Đây là **14 lần lệch so với tiêu chí kiểm**, gồm cả tiêu chí đề nghị làm rõ. Ví dụ, thu hồi cần chỗ đối chiếu đơn đã xuất và in tem cần phân biệt dựng tệp với in thành công. Không gọi cả 14 là lỗi độc lập, không tính vào 109 ca nghiệm thu. Không lấy kết quả thử làm quyết định kinh doanh.

## 1. Ngày hết hạn còn lệch tới bước giữ hàng

**Đề nghị chặn phát hành cháo cho tới khi qua đủ sáu ca dưới đây.** Các ca dùng lô cháo do xưởng sản xuất. Lô thành phẩm nhập ngoài có trường hạn riêng. Không suy rộng kết quả từ cháo sang bốn sản phẩm nhập ngoài.

Bắt đầu bằng [luồng KCS, phát hành và xác nhận nhập kho](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/integration/Ginsengfood.Operational.Integration.Tests/QcBatchReleaseWorkflowIntegrationTests.PrintedQrSellable.cs#L133-150). Mỗi ca có một lô khả dụng 5 đơn vị, QR ở trạng thái đã in và chuỗi truy xuất đủ. Dữ liệu thử đặt lại giờ tạo mẻ, giờ in, ngày sản xuất và hạn tại bản ghi lần in, cách nhau theo giờ Việt Nam. Mẫu hạn dùng 10 ngày chỉ dùng để so sánh. Sau đó đọc lại bản ghi, kiểm trang QR công khai, API theo mẻ, API tổng mã hàng, dữ liệu kho chuẩn bị xuất cho M3 và [điều kiện giữ hàng](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Application/Commands/WarehouseInventory/InventoryAllocationCommandSupport.cs#L63-83). Tạo tham chiếu đơn thử hợp lệ qua [sự kiện đầu vào giả lập](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/integration/Ginsengfood.Operational.Integration.Tests/ExternalFinishedGoodsTestSupport.cs#L156-179) rồi gửi yêu cầu giữ 1 qua API quản trị. Đọc lại số dư bằng kết nối riêng. Không gọi web bán hàng hay máy in.

Ngày kiểm 18/12/2026. Các ngày trong bảng cùng tháng 12. Cả sáu lượt QR đều trả 200 và có hai ngày đã ghi trên tem. Kết luận của API theo mẻ và theo mã khớp nhau trong cả sáu lượt.

| Ca | Tạo mẻ | NSX / hạn trên QR | Cấu hình khi hỏi | Hạn xuất cho M3 | Kho báo bán | Giữ hàng | Khả dụng / đã giữ sau thử |
|---|---|---|---|---|---|---|---|
| H1 · còn hạn, cùng ngày | 08 | 08 / 18 | 10 ngày | 18 | Có | 201 | 4 / 1 |
| H2 · qua nửa đêm | 07 | 08 / 18 | 10 ngày | **17** | **Không** | 409 | 5 / 0 |
| H3 · quá hạn, trước đổi | 06 | 07 / 17 | 10 ngày | **16** | Không | 409 | 5 / 0 |
| H4 · quá hạn, tăng cấu hình | 06 | 07 / 17 | 20 ngày | **26** | **Có** | **201** | **4 / 1** |
| H5 · còn hạn, giảm cấu hình | 10 | 11 / 21 | 5 ngày | **15** | **Không** | 409 | 5 / 0 |
| H6 · quá hạn, cùng ngày | 07 | 07 / 17 | 10 ngày | 17 | Không | 409 | 5 / 0 |

H3 và H4 giữ nguyên lịch của lô. Trước khi tăng cấu hình ở H4, kho báo lô đã hết hạn. Ngay sau khi tăng, kho cho giữ. Ở H3, kết quả từ chối đúng nhưng ngày xuất cho web sớm một ngày. Bốn ca lệch gồm cả trường hợp này. Các lần từ chối ở bảng trả `INVENTORY_NOT_SELLABLE`. Một lượt dựng thử trước đó thiếu tham chiếu đơn, trả 422 kể cả ca tốt. Đã thay bằng sự kiện đơn hợp lệ rồi chạy lại, không tính 422 đó là bằng chứng chặn quá hạn.

**Nguyên nhân và tiêu chí sửa.** [D-m12-199](../QUYET_DINH.md) và [quy tắc NSX](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/docs/quy-tac/ngay-san-xuat.md) lấy mốc hoàn tất. [QR](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Readers/Trace/EfPublicTraceProjectionReader.cs#L272-280) dùng ngày đã in, còn [tổng mã hàng](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Repositories/Sellable/EfSellableRepository.Aggregate.cs#L156-167), [từng mẻ](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Repositories/Sellable/EfSellableRepository.SellableStatus.cs#L429-436), [kiểm tại kho](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Repositories/Inventory/EfInventoryRestrictionReader.cs#L341-365) và [bảng xuất tồn](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Services/Inventory/EfExternalStockBalanceSnapshotReader.cs#L186-222) tính lại. [Bài kiểm cũ](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/integration/Ginsengfood.Operational.Integration.Tests/QcBatchReleaseWorkflowIntegrationTests.cs#L1573-1586) còn giả định ngày tạo là ngày sản xuất.

Dùng một cặp ngày đã xác nhận của lô, lưu cả căn cứ và phiên bản. Không tự gia hạn lô cũ theo thay đổi của sản phẩm. Chạy lại H1–H6, thử tiếp từ giữ đến xác nhận, xuất, huỷ, in lại và đọc bên M3. Chưa chứng minh có hàng thật quá hạn đã xuất. Cần xác nhận cách xử lý lô cũ thiếu ngày và trường hợp đổi hạn có quyết định riêng.

## 2. Đề nghị và duyệt định mức Pilot

[M12-QT-014](http://192.168.1.66/ssavigroup/quan-ly-he-thong/-/blob/16d568071bf0490294b784185cd39e7825d3960d/modules/m12/HO-SO.md#L59) và [hợp đồng đề nghị đại trà](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/packages/api-contracts/src/Ginsengfood.Operational.Contracts/Sellable/RecipePilotContracts.cs#L145-148) quy định nếu chỉ thử một cỡ thì hai đầu khoảng phải bằng cỡ đó. Năm ca dưới đây kiểm cả API trình, API duyệt và dữ liệu đọc lại. Dùng công thức thử có mức neo 195 kg trên máy STH-01. Giả lập hai nguồn đọc lệnh và phiếu kết quả, mỗi lần chỉ cấp một mẻ. Hai danh tính thử tách riêng cho người trình và người duyệt. Kết quả `OFFICIAL` chỉ tồn tại trong cơ sở dữ liệu thử.

| Ca | Căn cứ cấp cho hệ thống | Đề nghị kg/mẻ | HTTP trình / duyệt | Kết quả đọc lại |
|---|---|---|---|---|
| P1 | 195 kg, đã xác nhận | 195–195 | 201 / 200 | Đúng, chính thức 195–195 |
| P2 | 195 kg, phiếu nháp | 195–195 | 422 / không gọi | Đúng, không có yêu cầu |
| P3 | 195 kg, sai phiên bản | 195–195 | 422 / không gọi | Đúng, không có yêu cầu |
| P4 | 195 kg, đã xác nhận | 194–196 | 201 / 200 | **Lệch, chính thức 194–196** |
| P5 | 196 kg, đã xác nhận | 195–195 | 201 / 200 | **Lệch, chính thức 195–195** |

[Bước kiểm phiếu](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Application/Commands/Recipe/RecipeCommands/RecipePilotCommands.cs#L385-418) đã chặn hai đối chứng P2 và P3. P4 cho thấy chỉ kiểm khoảng có chứa mức neo là chưa đủ. P5 kiểm giả định khó hơn về dữ liệu đầu vào. Chưa chứng minh xưởng có thể tạo đủ dữ liệu P5 qua toàn bộ luồng ký thật. Kiểm lại bằng phiếu thật cùng sản phẩm, máy và phiên bản. Khi trình và khi duyệt, máy chủ cần so số kg trên từng phiếu đủ điều kiện. Từ chối hồ sơ đơn cỡ có hai đầu khác cỡ đã thử. Khi có nhiều cỡ, ghi rõ căn cứ cho từng đầu khoảng.

## 3. Túi combo từ ký phiếu đến QR khách

Dùng bốn mẻ đã phát hành, mỗi mẻ có một gói dành cho combo và nội dung công khai đã duyệt. Người lập và người ký là hai danh tính thử khác nhau. Tách kiểm hạn nguồn, lệnh tạo tem và đọc lại trang công khai sau khi tình trạng một thành phần thay đổi.

### Hạn sớm nhất

Tạo nháp khi bốn lô còn hạn. Đặt đồng hồ của ứng dụng thử vào 00h02 giờ Việt Nam ngày 14, 15 và 16/01/2027, sớm nhất một gói hết hạn 15/01. Cả ba lượt ký đều trả 200. Đọc lại ngày ký đã lưu đúng từng mốc. Cả màn đóng gói và màn kho đều nhận 1 túi bán được, 0 túi khoá. **Lượt ngày 16 cần bị chặn hoặc loại khỏi số túi bán được.** Không đổi giờ máy hoặc đồng hồ PostgreSQL. Không kiểm xuất cho khách.

[Lập nháp](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Application/Commands/PackagingPrinting/PackagingComboSlip.cs#L64-66) có so hạn theo ngày. [Khi ký](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Application/Commands/PackagingPrinting/PackagingComboSlipSign.cs#L81-104) kiểm lại nguồn và sự khớp hạn đã ghi. [Đếm túi](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Application/Commands/PackagingPrinting/PackagingComboSlipSign.cs#L230-246) xét khoá nhưng thiếu điều kiện ngày tương ứng. [Màn kho](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/apps/admin-web/src/features/finished-goods-warehouse/FinishedGoodsWarehouseStockPage.comboBags.tsx#L33-34) gọi số này là “Túi bán được”. Cần thử thêm túi đã ký trước hạn rồi để qua ngày và lô có hạn sớm đổi trong khi còn nháp.

### Tạo tem và đọc lại

| Điều kiện | API dựng tem | Đã đánh dấu in | QR công khai | Nhận xét |
|---|---|---|---|---|
| Chưa cấu hình mẫu | 409 | Chưa | 404 | Đúng, thiếu mẫu thì dừng |
| Có mẫu, tắt tự bật | 200 | Có | 404 | Công tắc chặn đúng công khai |
| Có mẫu, bật tự động | 200 | Có | **200** | Chỉ nhận chuỗi ZPL, không có máy in hay lời xác nhận in thành công |

Mỗi ca đọc QR trước thao tác đều nhận 404. [API tạo ZPL](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Application/Commands/PackagingPrinting/PackagingComboSlipSign.cs#L136-166) ghi thời điểm in và có thể công khai ngay. [Admin](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/apps/admin-web/src/features/packaging-printing/screens/packaging-jobs/ComboSlipsPanel.tsx#L55-65) báo “đã dựng tem”. [Quy tắc trên công tắc](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Application/OperationalConfig/Keys/PublicTraceOperationalConfigKeys.cs#L70-81) dùng điều kiện QR đã in. Đây là khoảng cách giữa hai mốc. Cần chốt mốc ghi nhận và kiểm máy in mất giấy, lỗi in, người dùng chỉ tải tệp, in lại và tắt tự động. Không lấy 200 làm bằng chứng có tem vật lý.

### Khi lô thứ hai trong túi bị giữ, khoá hoặc thu hồi

Dựng tem bằng API, xác nhận QR đã công khai rồi đổi đúng một tình trạng trong PostgreSQL thử. Đọc cùng QR ẩn danh và cùng số dư sau thay đổi. Chỉ ca cuối có thông báo thu hồi đã duyệt trong dữ liệu giả.

| Tình trạng phát sinh | Túi bán được / bị chặn | Trang QR | So với quy tắc |
|---|---|---|---|
| Khoá SKU một thành phần | 0 / 1 | 404 | Đúng |
| Khoá thẳng mẻ | 0 / 1 | 404 | Đúng |
| Giữ chất lượng không gắn hồ sơ thu hồi | 0 / 1 | **200 VALID** | Còn hiển thị trang bình thường |
| Khoá theo chuỗi truy xuất, mẻ có trong phạm vi | 0 / 1 | **200 VALID** | Còn hiển thị trang bình thường |
| Có thông báo thu hồi đã duyệt | 0 / 1 | 200 RECALLED | Đúng 1 lô bị ảnh hưởng, các cờ bốn gói lần lượt 0, 1, 0, 0. Đúng mã lô trong thông báo, không hiện lý do nội bộ |

[Kho](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Repositories/Inventory/EfInventoryRestrictionReader.cs#L116-135) xét từng lô, gồm cả [phạm vi gián tiếp](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Policies/Recall/SaleLockBatchCoverage.cs#L103-113). [QR túi](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Readers/Trace/EfPublicTraceComboBagReader.cs#L29-35) xét giữ khi có liên kết hồ sơ, khoá mẻ và SKU. Cần đưa điều kiện về cùng cách xác định. [D-m12-200](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/docs/quy-tac/truy-xuat-cong-khai.md#L54-60) yêu cầu trang chung chưa có thông tin khi chỉ giữ hoặc khoá. Không gắn cảnh báo thu hồi nếu chưa có quyết định. Thử thêm hai túi trùng SKU, chỉ một túi chứa lô bị khoá, rồi gỡ khoá và đọc lại.

## 4. Hàng nhập ngoài, đơn ảnh hưởng và nhả cách ly

### Theo dấu lô đã xuất

Hai ca cùng mã hàng với hai lô khác nhau. Nhập một hộp A. Một ca không xuất. Ca còn lại giữ, xác nhận và xuất qua dịch vụ thử. Đọc đúng mã lô A và trạng thái `ISSUED` từ dòng bằng chứng giao. Sau đó nhập ba hộp B, tạo hồ sơ thu hồi theo SKU, phân tích ảnh hưởng và gọi API danh sách ảnh hưởng.

| Trạng thái trước phân tích | Đối tượng trong phạm vi | Thiếu dữ kiện được báo | Dòng ảnh hưởng khách | HTTP đọc |
|---|---|---:|---:|---:|
| Không có đơn xuất | SKU, A, B | 0 | 0 | 200 |
| Đã xuất đúng 1 dòng của A | SKU, A, B | 0 | 0 | 200 |

Trong ca có xuất, hệ thống đã có một nguồn cần đối chiếu. **Đã xuất khỏi kho chưa chứng minh đã giao tới khách.** Phép thử không yêu cầu tự tạo khách bị ảnh hưởng từ lệnh xuất. Cần chỉ ra chứng từ phải đối chiếu với M3 hoặc báo thiếu dữ kiện trước khi kết luận không có khách. [Thu thập các lô](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Services/Recall/RecallImpactSnapshotBuilder.cs#L98-129) và [tính danh sách ảnh hưởng](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Application/Queries/Recall/RecallWarRoomQueries.cs#L270-307) giải thích vì sao hai kết quả giống nhau. Đây là khoảng trống nghiệm thu theo [M12-QT-024](http://192.168.1.66/ssavigroup/quan-ly-he-thong/-/blob/16d568071bf0490294b784185cd39e7825d3960d/modules/m12/HO-SO.md#L69). Thử lại với một đơn đã giao, một đơn đang giữ, một đơn trả một phần và một đơn của lô B. Kiểm cả quà tặng và nhà phân phối.

### Bảy ca riêng về cách ly và bán lại

Mỗi lượt nhập A 10 hộp, ghi xuất 4 qua kênh khác, còn 6. Với năm ca đầu, nhận lại 2 theo đúng bút toán xuất. Tạo đề nghị nhả dựa vào **phiếu cách ly tự sinh** rồi dùng người thứ hai duyệt. Đọc trạng thái hồ sơ, số dư và số bán được ở API kiểm tồn cho M3. Ở lượt dựng thử trước, dùng mã phiếu nhận trả làm nguồn nhả đã bị từ chối ngay 409. [Kiểm loại phiếu nguồn](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Domain/Inventory/OpInventoryAdjustment.HoldRelease.cs#L55-59) là đúng. Lượt đó không kiểm được điều kiện thu hồi nên đã thay bằng phiếu cách ly theo [luồng chính thức](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Application/Commands/WarehouseInventory/ApplyInventoryAdjustment/InventoryAdjustmentRestrictionGate.cs#L149-179).

| Ca | Trạng thái khi nhận trả | Khả dụng / cách ly sau trả | Lập / duyệt / áp dụng | Số bán được trước → sau nhả |
|---|---|---|---|---|
| C1 | Không có hồ sơ | 8 / 0 | Không nhả | 8 → 8 |
| C2 | `IMPACT_ANALYSIS`, chưa khoá SKU | 6 / 2 | **201 / 200 / 200** | **0 → 8** |
| C3 | `NOTIFICATION_REQUESTED`, còn khoá SKU | 6 / 2 | 201 / 200 / 409 | 0 → 0 |
| C4 | `NOTIFICATION_REQUESTED`, đã gỡ khoá SKU có số quyết định | 6 / 2 | **201 / 200 / 200** | **0 → 8** |
| C5 | Đã đóng, trạng thái dựng trong dữ liệu thử | 6 / 2 | 201 / 200 / 200 | 0 → 8 |

Ở C2–C5, [kiểm bán lô ngoài](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Application/Inventory/ExternalLotSellability.cs#L26-46) chặn cả dòng tồn khi còn lượng cách ly. Vì thế nhả hai hộp có thể đưa cả tám hộp về bán được. Không có hiện tượng tự tăng thêm tám hộp. C3 xác nhận khoá toàn mã vẫn chặn ở bước áp dụng. C4 đã gỡ đúng quyền và có quyết định thử. Chỉ thay trạng thái hồ sơ ở hai ca mô phỏng đóng, không sửa trạng thái bằng SQL ở C1–C4.

**C2 và C4 cần làm rõ trước khi bán.** [Phần lõi](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Domain/Recall/RecallRestrictionSemantics.cs#L5-24) tách giai đoạn hồ sơ khỏi hiệu lực từng lệnh chặn. [Quy tắc cách ly](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/docs/quy-tac/thu-hoi-cach-ly-khoa-sku.md#L7-13) ghi lô còn hồ sơ hiệu lực chưa được nhả. [Mã cho lô ngoài](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Repositories/Inventory/EfInventoryRestrictionReader.cs#L92-112) ghi nhận từng có liên quan theo SKU, còn [khi nhả](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Repositories/Inventory/EfInventoryHoldReleaseRepository.cs#L29-62) kiểm cờ chặn đang bật. Hồ sơ mở và lệnh khoá toàn mã có thể khác trạng thái. Cần xác định rõ điều kiện dừng theo từng lô và ai duyệt. Chưa kết luận có người vượt quyền.

**C6 và C7 tách phạm vi lô.** Cùng lịch sử A còn 6, không nhận trả. Nhập mới B cùng SKU, 3 hộp. Không có hồ sơ cũ thì B khả dụng 3, cách ly 0, số bán toàn mã là 9. Khi hồ sơ cũ của A được đặt `CLOSED` trước lúc B được tạo, B khả dụng 0, cách ly cả 3, số bán là 6. B chưa từng có trong ảnh chụp lúc mở hồ sơ. C7 trái với kỳ vọng kiểm đúng lô ở [bản ghi triển khai](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/docs/quy-tac/thu-hoi-cach-ly-khoa-sku.md#L35-40). Cần lặp bằng thủ tục đóng đầy đủ, hai lô cũ và một lô mới, đối chiếu cả nhập tăng và hàng trả. Không dùng kết quả này để tự nhả hàng.

## 5. Đối chiếu độc lập các số trong WP13

Đọc lại tệp kết quả của [WP13](../../lead/ra-soat/2026-12-18-wp13-ket-qua.md) và tự ghép dữ liệu theo lượt thử. Đây là kiểm lại tập bằng chứng đã có. Không cộng với 80 đơn của WP12 hoặc suy ra số đơn thật.

- **Đơn và tiền.** 98 khoá lượt–đơn duy nhất, tổng 152 dòng. Trong 53 đơn có vận đơn, 23 ở đóng gói, 20 giao và 10 hoàn. Còn 45 chưa có vận đơn, gồm 28 huỷ và 17 đã xác nhận. Trong 17 đơn này có 4 dòng ghi đã xuất, 13 dòng còn giữ. Các ca dừng giữa đường phục vụ thử bất thường, cần kiểm tiếp kết cục từng đơn.
- **Đối soát 30 hành trình cuối.** Ghép theo lượt, đơn và đối chiếu hãng, vận đơn, SKU. Giá hàng 7.200.000 đồng cộng 930.000 đồng phí bằng 8.130.000 đồng phải thu. Từng dòng khớp. Hai mươi đơn đã thu và xác minh 5.420.000 đồng. Mười đơn hoàn không ghi thu, huỷ 2.710.000 đồng. Có 120 bộ lượt, vận đơn và loại sai khác duy nhất, 20 mỗi loại thiếu tiền, thừa tiền, sai ngày, sai đơn, thiếu dòng, lặp dòng. Đếm lại các dòng phát hiện, chưa bắn lại giao dịch.
- **Tồn.** Cả 80 dòng lô đều khớp hai phép tính. Tồn cuối bằng đầu kỳ trừ xuất cộng trả. Khả dụng bằng tồn cuối trừ giữ và trừ chặn. Sáu lượt có giao và hoàn gồm 24 dòng lô, tổng đầu 480 trừ 48 xuất cộng 16 trả bằng 448 còn lại. Cả 24 khớp tệp tồn và tệp giao, không còn giữ. Chỉ cộng để kiểm số học của các lượt độc lập.
- **Kế toán.** Đối chiếu 28 mã nguồn thử của WP09 với 28 dòng gốc. Không trùng mã. Cả 28 ghi chờ đối chiếu. Sáu cột loại chứng từ, kho, vật tư, đơn vị, tài khoản và chiều phân tích chưa điền trong tập nguồn này. Không suy ra AMIS thiếu 28 mã. Cần xác nhận từng dòng, thời gian hiệu lực và người duyệt.
- **Giới hạn của mô phỏng.** Ở lượt cuối, 220 dòng đã ghi gồm 88 từ nhóm 05 và 132 từ nhóm 07. Tính lại đủ 188 nhóm theo nguồn, lượt, SKU và loại, khớp số sự kiện, tiền và lượng. Đếm cả lượt thử mới phân biệt đủ 220 mã sự kiện, chỉ đếm `event_id` còn 184. Có 12 mã dùng lại giữa các lượt thử của nhóm 05. Không dùng số này làm bằng chứng trùng chứng từ thật. Cần kiểm cơ chế chống ghi đôi với cùng mã nghiệp vụ qua lần gửi lại và khởi động lại bên AMIS.

Đã dùng đúng bộ dữ liệu `wp13/ship` gồm `orders`, `payments`, `statement-checks`, `warehouse`, `lots` và bộ `wp13/restore/source-161450436958` cho kế toán. Tệp cục bộ chứa dữ liệu chi tiết không được đính kèm. [QT-CHUNG-065](http://192.168.1.66/ssavigroup/quan-ly-he-thong/-/blob/16d568071bf0490294b784185cd39e7825d3960d/nhat-ky-chung/HO-SO-CHUNG.md#L188) vẫn cần bằng chứng kết nối thật theo phạm vi cho phép.

## 6. Đối chiếu từng ca thao tác và kiểm tự động

[Biên bản 13 ca](../wp/M12-OPS-1612.md) dùng Chrome trên .99 ở bản `00156babd`. Bảng này liên hệ các bài kiểm thực sự chạy ở lượt Admin đầu với từng ca. Số trong ngoặc là số ca đạt của cả tệp kiểm liên quan. Các tệp được dùng lại ở nhiều hàng. Không cộng thành kết quả UAT.

| Ca | Bước đã ghi ở .99 ngày 16/12 | Phần có bài kiểm liên quan ngày 18/12 | Cần làm trên bản chọn |
|---|---|---|---|
| 01 | Chặn lập quyết toán khi thiếu mẻ | [Điều kiện nút quyết toán](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/ui/production-order-batch-settlement-action.test.tsx) (15) | Tạo một phiếu hợp lệ, kiểm số gói và hộp |
| 02 | Còn đường từ phiếu 11 đã ký tới nháp của lệnh huỷ | [Phiếu 11](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/src-features/operational-forms/productionOrderForm-render.test.tsx) (16), [liên kết hồ sơ](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/src-features/operational-forms/wp-ui1-flow-links.test.tsx) (17) | Kiểm lại lệnh huỷ có cả nháp lẫn phiếu ký cùng bước |
| 03 | Thiếu nháp được phép sửa | [Dữ liệu dòng thiết bị](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/src-features/operational-forms/equipment-readiness-check-lines.test.ts) (21) | Thử hai lựa chọn, đổi qua lại rồi lưu nháp hợp lệ |
| 04 | Đổi lọc bỏ chi tiết phiếu cũ | [Thiết bị và bảo dưỡng](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/src-features/production/equipment-maintenance-page.test.tsx) (33) | Thử khi phản hồi truy vấn trước về muộn |
| 05 | Thẻ số liệu theo bộ lọc ngày và kho | [Danh sách và bộ đếm](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/src-features/raw-material/raw-intakes-page-dialogs.test.tsx) (11) | So từng thẻ với danh sách khi sang trang |
| 06 | Đổi nguồn hoặc mã nguyên liệu chỉ đặt lại dữ liệu liên quan | [Phiếu nguyên liệu](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/src-features/raw-material/create-intake-dialog-behavior.test.tsx) (19) | Kiểm đơn vị và số lẻ sau khi chọn lại |
| 07 | Tiếp tục sửa giữ dữ liệu, bỏ thay đổi rồi mở lại thì trống | Cùng tệp ca 06 có kiểm mở lại sau khi tạo thành công | Kiểm riêng nhánh bỏ thay đổi khi chưa lưu |
| 08 | Đổi nhà cung cấp hoặc từng dòng bao bì | [Phiếu bao bì](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/src-features/raw-material/create-packaging-intake-tax-preview.test.tsx) (8), [kho trùng tên](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/ux123/warehouse-auto-pick.test.tsx) (5) | Kiểm đúng mã kho từ đầu tới chứng từ |
| 09 | Danh mục tách nguyên liệu và bao bì | Cùng tệp ca 06 có kiểm nháp nguyên liệu còn thùng B2 | Kiểm thêm chặn ở máy chủ và cổng nhà cung cấp |
| 10 | Sửa mã hoặc độ sâu chặn xuất kết quả cũ | [Truy xuất và xuất tệp](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/ui/traceability-ui-behavior.test.tsx) (42) | Kiểm mã lô, độ sâu và lựa chọn ẩn khoảng trống |
| 11 | Thiếu phiếu chờ kiểm tra | Cùng tệp ca 04 có kiểm đổi kết luận yêu cầu nhập lại | Người thứ hai thao tác trên phiếu chờ thật của đợt thử |
| 12 | Chỉ mô phỏng phản hồi chậm cục bộ | Cùng tệp ca 10 có kiểm kết quả cũ khi sửa điều kiện | Xuất CSV A, chuyển B, xuất JSONL rồi quay A. Phản hồi cũ không tải tệp hoặc báo lỗi nhầm lô |
| 13 | Nháp lệnh huỷ bị chặn | [Phân biệt hai loại nháp](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/src-features/operational-forms/form-instances-list-ux.test.tsx) (14) | Lọc từng loại với dữ liệu có thật và đi thẳng từ liên kết cũ |

**Kiểm thêm ba mã trong [sổ 109 ca](2026-12-18-audit-m12-109-ca.md).** Đã thêm hai phép thử thành phần vào bộ kiểm trong bộ nhớ, dùng cùng mã giao diện. Với C02-F08-T04 và T05, khi chọn rõ loại chạy thử, mức 1 và 20 gửi đúng dữ liệu đến hàm thử. Các mức `0`, `21`, `1,5` và `1.5` hiện cảnh báo, nút bị khoá, không gọi hàm gửi. SKU chờ Pilot làm mờ lựa chọn sản xuất và hiện hướng dẫn. Lượt đầu chưa chọn đủ loại mẻ nên hai mức hợp lệ cùng bị khoá, đã loại khỏi kết luận. Xem [kiểm khoảng](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/apps/admin-web/src/features/demand-mrp-stock-alert/batchPlan.ts#L146-166) và [trạng thái chờ Pilot](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/src-features/batch-plan/create-demand-batch-plan.test.tsx#L84-92). Chưa xác nhận giá trị cấu hình có hiệu lực trên lab.

**E05-F22-T04 vẫn thiếu lọc kết quả.** Hai phiếu vệ sinh cùng khu vực, một Đạt và một Chưa đạt, đều có mặt trong bảng. Tìm thấy bộ lọc khu vực, không có bộ lọc kết quả. [Thanh lọc](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/apps/admin-web/src/features/production/screens/equipment/EquipmentMaintenancePage.tsx#L443-458) và [truy vấn danh sách](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Api/Endpoints/EquipmentMaintenanceEndpoints.cs#L61-66) chưa cung cấp lọc riêng theo kết quả. Cột kết quả đã có. Khi sửa, thử lọc riêng Chưa đạt, đối chiếu tổng toàn bộ trang rồi xoá lọc. Bài kiểm bổ sung chỉ xét bước lọc. Chưa chạy hết thao tác lập và lưu bằng tài khoản xưởng.

## 7. Cách đọc lỗi trên giao diện, tệp và bộ kiểm

### Hai rủi ro khác nhau về ảnh mẻ

1. **Nhập sai ngữ cảnh trên điện thoại.** Các ca tự động bổ sung ở [phụ lục đầu](2026-12-18-audit-m12-kiem-chung.md) chuyển từ hồ sơ A sang B khi dữ liệu nhập của A còn trên màn hình. Bốn ca đổi trực tiếp sai, bốn ca tìm lại trước khi đổi đều đạt. Cần kiểm yêu cầu thật, bản ghi, mã tệp và màn Admin trước khi kết luận có tệp sản xuất bị gắn nhầm.
2. **Tải khác nội dung khi kho tệp bị xáo trộn.** Đã đối chiếu hai lần thử WP13 với hai ảnh có kích thước bằng nhau nhưng mã băm khác nhau. Ở lượt 15h53, yêu cầu ảnh A trả 200 và mã băm khớp **ảnh B**, trong khi số tệp xác minh và biên nhận cùng bằng 0. Mất hẳn tệp trả 404. Tại lượt 16h13 sau sửa cục bộ, cả đổi ảnh và mất tệp cùng trả 404, không có biên nhận thành công. Khi tệp đúng trở lại, mỗi mẻ có 1/1 tệp. Gửi lại không đổi tổng 2 tệp, 2 liên kết, 4 sự kiện và 2 phiếu. Các đối chiếu dùng `swapped`, `missing`, `resume0/1`, `recover0/1` ở hai lượt. Không có ảnh khách được dùng trong báo cáo.

Tại [mốc .99](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Integrations/EvidenceStorage/EvidenceFileAccess.cs#L90-111), đường đọc chưa đối chiếu mã băm như phần sửa trên máy. Phần sửa đang có chỉ bổ sung xác minh nội dung cho `OperationalForms`. Cần kiểm riêng tệp nhận bao bì và thử lại khi lắp bản ghép. Chưa có bằng chứng kịch bản đảo tệp đã xảy ra trong vận hành.

### Quyền xem bảng điều hành

Bộ đơn vị chạy lại bằng PostgreSQL 18 tạm, yêu cầu các ca có cơ sở dữ liệu phải thực thi. **12.014/12.015 đạt.** Ca gương sự kiện ban đầu thiếu kết nối tường minh. Đã chạy lại toàn bộ cùng tệp biên dịch, ca này đạt. Ca còn trượt là [danh sách quyền R-SALES-MGR](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/unit/Ginsengfood.Operational.Unit.Tests/Warehouse/WarehouseReceiptHandlerBehaviorTests.ProvisionalCostRead.cs#L84-91) chỉ chấp nhận ba quyền xem giá vốn, nhập kho và tồn thành phẩm.

[D-lead-178](../../lead/QUYET_DINH.md) và [D-m12-237](../QUYET_DINH.md) đã cấp thêm quyền xem bảng điều hành ngày 18/12. [Dữ liệu phân quyền](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/db/seeds/02_roles_permissions.sql#L1495-1505) đúng quyết định. Cần cập nhật kỳ vọng cho quyền thứ tư `DASHBOARD_VIEW`, giữ kiểm cấm quyền ghi. Không bỏ quyền được duyệt để làm bài kiểm đạt. Đây là lỗi đồng bộ bài kiểm, chưa chứng minh tài khoản thực tế đã nhận quyền.

### Bản web M3 thay đổi trong lúc rà

Lúc 15h39 còn `400f5ca65`. Đến 17h22, web và API M3 ở `426add084` trên nhánh `may-thu` sau [pipeline 276](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/pipelines/276) kết thúc lúc 17h16. Giữa hai bản có 15 tệp khác, liên quan chương trình bán, [cảnh báo hết quà](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/blob/426add084ce19179685fe754f25574f95562d568/back-end/src/main/java/com/ginsengfood/project/promotion/repository/jdbc/EventProgramGiftJdbcRepository.java) và [nhắc giá trong giỏ](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/blob/426add084ce19179685fe754f25574f95562d568/front-end/src/features/cart/storefront/cartProgramPrice.ts). Cần thử lại thay đổi phiên bản chương trình, ngưỡng quà, giá trong giỏ và tiền cuối cùng.

Đã so mã đối tượng Git của năm tệp [kiểm tra giao](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/blob/426add084ce19179685fe754f25574f95562d568/back-end/src/main/java/com/ginsengfood/project/order/service/support/AdminShipmentDeliveryStockCheck.java#L129-149), [giữ hàng](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/blob/426add084ce19179685fe754f25574f95562d568/back-end/src/main/java/com/ginsengfood/project/inventory/adapter/out/client/opscore/reservation/OpsCoreReservationHttpAdapter.java), [dừng đơn](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/blob/426add084ce19179685fe754f25574f95562d568/back-end/src/main/java/com/ginsengfood/project/order/repository/jdbc/OrderRecallStopScanJdbcRepository.java#L59-80), [chứng cứ thu hồi mẻ](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/blob/426add084ce19179685fe754f25574f95562d568/back-end/src/main/java/com/ginsengfood/project/inventory/service/impl/OpsCoreBatchRecallEvidenceService.java#L55-76) và [xử lý vận đơn](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/blob/426add084ce19179685fe754f25574f95562d568/back-end/src/main/java/com/ginsengfood/project/order/service/impl/ShipmentServiceImpl.java). Cả năm giống bản M3 đầu ngày. Lớp [kiểm giao nhà phân phối](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/blob/0946e67b95b7ebf16429ba97c1e551fe0db7d5c1/back-end/src/main/java/com/ginsengfood/project/inventory/service/impl/DistributorBatchDeliveryCheck.java) còn thiếu trên bản máy thử. `0946e67b9` của [!80](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/80) chưa nằm trong lịch sử bản chạy. Không chuyển kết luận thử cục bộ sang bản ghép đang chạy.

**Đọc lại lúc 18h09 ngày 18/12.** Hai dịch vụ M3 còn ở `426add084`, bốn dịch vụ M12 ở `398df8a13`. Cả sáu báo khoẻ. Hai yêu cầu gộp !62 và !80 của M3 còn mở. API M12 trả HTTP 200 trên `/health/ready`, nhưng riêng `MISA_SYNC` là `UNKNOWN` với trạng thái `DEFERRED_BY_OWNER_ORDER`. Chỉ báo máy in không thay cho một lần in và quét. Trên .66, [#266](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/266) vẫn là lượt M12 mới nhất, chỉ gồm bốn bước nhanh. Lượt có 14 bước gần nhất [#164](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/164) trượt ở mã khác `1d4376d4d`.

## 8. Quy trình phát hành và tình trạng sổ việc

**Đường đưa mã lên GitLab.** Hồ sơ chủ hệ thống tại `9fd7dee2e` giữ nguyên tệp M12 và bảng điểm ngày 18/12 so với mốc đầu. Điểm mới liên quan phát hành là [QT-CHUNG-083, QĐ-143 A](http://192.168.1.66/ssavigroup/quan-ly-he-thong/-/blob/9fd7dee2e8ba726e851bda5692eeb1bd5e6e3896/nhat-ky-chung/HO-SO-CHUNG.md#L206). Lúc 17h26 đọc chính sách GitLab .66 cho `main` của ops-core và contracts. Cả hai cấm đẩy thẳng, cấm đẩy ép và chỉ cho gộp theo vai trò được cấp. Chưa thử thao tác ghi.

- [PHIEN M12](../PHIEN.md) còn hướng dẫn đẩy hai nơi. Máy hiện cũng có hai đích đẩy cho `origin` là .66 và GitHub. [CLAUDE.md mục 10](../../../CLAUDE.md) đã yêu cầu chỉ đẩy .66 nhưng còn câu cho đẩy thẳng `main` của ops-core. Cần đồng bộ lại hướng dẫn và cấu hình theo quy định mới. Khi đưa mã lên, dùng đúng kho GitLab .66, đi qua yêu cầu gộp và luồng phê duyệt của chủ hệ thống. Lượt này không thay remote, không thử đẩy.
- [WP14](../../lead/wp/LEAD-WP14.md) còn tách kiểm ghép nguồn M3, M7 và M12. Ca dùng kho giả chỉ chứng minh phía gọi. Không dùng để đóng nghiệm thu hàng thật.
- Sheet M12 lúc 17h32 và 18h09 có 219 dòng. Trong 54 việc mở có 35 đang làm, 12 chưa bắt đầu, 7 bị chặn. Có 40 việc mở đã qua ngày hẹn. Còn 50 chờ rà, 110 hoàn thành và 5 huỷ. M12-219 đã chuyển lại chờ rà, M12-190 vẫn bị chặn và M12-194 chờ rà với kết quả Cần sửa.
- Đối chiếu hai cột trạng thái và duyệt cho thấy M12-019, M12-053, M12-080 ghi Hoàn thành nhưng còn Cần sửa. M12-111 chờ rà nhưng đã có Đạt. Chỉ 18/110 dòng Hoàn thành có Đạt, 89 dòng chưa duyệt. Trong 50 dòng chờ rà có 10 Cần sửa và 39 chưa duyệt. Cần tra bằng chứng kết thúc của từng việc. Không tự đổi Sheet. Điểm 57,2 là mốc chấm của chủ hệ thống, không tính bằng tỷ lệ công việc đã đóng.

## 9. Phạm vi thử lại và cách kiểm chứng

Dùng checkout chính của M12, tên nhánh `main`, mốc `398df8a13`. Ghi dấu vân tay tệp trước và sau từng lượt. Dùng bản dựng riêng cho bộ kiểm gốc và cho ca bổ sung. Không sửa nguồn ứng dụng. Các ca có cơ sở dữ liệu dùng PostgreSQL 18 tạm tại máy, tách riêng từng lượt. Không kết nối cơ sở dữ liệu .99. Các yêu cầu HTTP chạy trong máy chủ kiểm thử của ứng dụng, dùng danh tính và chứng từ thử.

Dấu vân tay danh sách khác biệt backend so với mốc trên là `F07F224768AEE2` ở đầu các lượt. Bao gồm 11 tệp khác trong phạm vi đối chiếu, trong đó có phần sửa WP12 về giao, nhập trả, phát lại và WP13 về ảnh. Kiểm các tệp này trên máy chỉ phản ánh bản có thay đổi cục bộ. Không coi là kết quả CI trên đúng mã đã đưa lên .99.

**Cách đếm 31 ca.** Lượt `new06` dùng bản kiểm có mã băm DLL bắt đầu `C4E936C166DDB4`, thực hiện 24 ca, 13 khớp và 11 lệch. Lượt `new09` dùng bản bổ sung cách ly `AB53409DDA2C99`, 7 ca, 4 khớp và 3 lệch. Thay thế các lượt thử hẹp trước, không cộng lượt dựng sai tham chiếu và sai loại phiếu. Lỗi thiết lập PostgreSQL lúc đầu cũng bị loại. Những bài này do người rà bổ sung để kiểm giả định và tách điều kiện, không nằm trong bộ chuẩn.

Các bước có thể lặp từ [bộ dữ liệu mẻ](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/integration/Ginsengfood.Operational.Integration.Tests/QcBatchReleaseWorkflowIntegrationTests.PrintedQrSellable.cs#L133-151), [duyệt Pilot](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/integration/Ginsengfood.Operational.Integration.Tests/RecipePilotRevisionIntegrationTests.Official.cs), [QR túi](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/integration/Ginsengfood.Operational.Integration.Tests/PackagingComboSlipIntegrationTests.Bag.cs#L115-193), [xuất lô ngoài](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/integration/Ginsengfood.Operational.Integration.Tests/ExternalFinishedGoodsLotIntegrationTests.AllocationEvidence.cs), [nhả cách ly](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/integration/Ginsengfood.Operational.Integration.Tests/ExternalFinishedGoodsAdminPathIntegrationTests.cs#L151-174) và [khoá SKU](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/integration/Ginsengfood.Operational.Integration.Tests/ExternalFinishedGoodsRecallSaleLockIntegrationTests.cs#L29-96). Dữ liệu vào và kết quả mong đợi ở mục 1–4. Mã thử riêng, dấu vân tay, nhật ký, TRX, JUnit và kết quả đọc lại ở thư mục cục bộ `modules/m12/ra-soat/evidence/2026-12-18-audit-m12/`, không kèm trong Git.

### Kết quả bộ kiểm gốc

| Phần | Kết quả | Cách đọc |
|---|---|---|
| Ứng dụng xưởng | 1.912/1.912, 162 tệp | Tự động tại máy. Chưa kiểm thiết bị Android của xưởng |
| Admin lượt 1 | 7.249/7.250, 787 tệp | Hai tiến trình. Không thấy mã tham chiếu khi hộp thoại tạm dừng xuất nguyên liệu báo lỗi |
| Admin lượt 2 | 7.248/7.250, 787 tệp | Một tiến trình. Ca tạm dừng đã đạt, hai ca khác trượt. |
| QR công khai | 430/433, 33 tệp | Có hai tệp giao diện đang sửa trên máy |
| TypeScript | 3/3 ứng dụng | Dùng cấu hình kiểm kiểu của từng ứng dụng, không xuất mã |
| Đơn vị máy chủ | 12.014/12.015 | Còn bài kiểm quyền nêu tại mục 7 |
| Quy ước và cấu trúc mã | 1.096/1.096 | Bộ chuẩn loại nhóm riêng `OwnerDecision`. Không dùng để kết luận đã duyệt nghiệp vụ |
| Hợp đồng API | 733 đạt, 1 bỏ qua, 0 trượt | Không lọc ca. PostgreSQL 18 tạm. Kết thúc 18h40, 734 ca trong báo cáo. X01 chưa chạy |
| Tích hợp chọn lọc | 540/540 | PostgreSQL tạm. Chưa chạy hết các ca tích hợp |

Từng nhóm có phạm vi chồng lấn. Không cộng hai lượt Admin hoặc cộng lại 400 ca đã chọn trong vòng đầu. Bộ 540 có 138 ca giữ hàng ngoài, 168 ca quy trình KCS và phát hành, 31 ca sửa phiên bản Pilot, 52 ca bàn giao MISA, 13 ca phiếu combo và 14 ca HTTP bằng chứng. Trong 14 ca có phép thay hai tệp cùng cỡ ở kiểm sơ chế hai mẻ. Mã bổ sung của WP13 gọi kiểm này trong một ca lớn, không cộng thêm một ca lẻ.

**Ca đọc hồ sơ thu hồi X01.** Bài [đọc hồ sơ và khoá bán](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/api-contract/Ginsengfood.Operational.ApiContract.Tests/RecallSaleLockV1ApiContractTests.cs#L92-104) so phản hồi đã chốt và đối chiếu dữ liệu trước và sau khi đọc. Bộ chạy ghi bỏ qua do thiếu [bộ dữ liệu riêng có xác nhận](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/api-contract/Ginsengfood.Operational.ApiContract.Tests/RecallSaleLockV1ApiContractTests.cs#L724-742). Cần dựng đúng dữ liệu X01 trên PostgreSQL dùng riêng rồi mới tính ca này. Có 59 ca truy xuất công khai, 11 ca phạm vi thu hồi và 20 ca [tạo khoá](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/backend/api-contract/Ginsengfood.Operational.ApiContract.Tests/RecallSaleLockV1CreateApiContractTests.cs#L118-155) đạt. Các ca đó và bảy ca cách ly ở mục 4 không thay thế kiểm đọc này.

**Thay đổi khi đang chạy.** Bộ hợp đồng API bắt đầu chạy lúc 16h43. Bộ tích hợp chọn lọc bắt đầu lúc 16h58. Cả hai dùng bản dựng có 11 tệp khác mốc gốc. Ba tệp `EvidenceEncryptionEnvelope.cs`, `FileSystemEvidenceStorage.cs` và `EvidenceStorageBehaviorTests.cs` thay đổi khoảng 17h31, đưa số khác biệt lên 14 khi bộ tích hợp kết thúc lúc 17h39. Không có thay đổi nào trong 11 tệp đầu ở lần so cuối lượt 540. Hai bản dựng `E42C03A65F645C` của bộ hợp đồng API và `68F1886CDA7141` của bộ tích hợp chưa có ba thay đổi này.

**Bổ sung khi bộ hợp đồng API kết thúc lúc 18h40.** So với lúc bắt đầu, vẫn còn nguyên 11 tệp ban đầu và phát sinh 5 tệp khác. Ngoài ba tệp lưu trữ trên, có thêm `EfInventoryRestrictionReader.cs` và `ExternalFinishedGoodsLotIntegrationTests.RecallScope14.cs` trong lượt WP14 xử lý hàng nhập ngoài. Dấu vân tay danh sách cuối là `C071969384D7EE`. Báo cáo `baseapi.trx` có SHA-256 bắt đầu `531097a584b7`. Bộ hợp đồng đã biên dịch trước các thay đổi này. Các ca C2, C4 và C7 mô tả hành vi trước khi sửa. Cần chạy lại C1–C7 trên bản ghép, giữ ca đối chứng C3 và kiểm đúng lô bằng hồ sơ đóng đủ thủ tục. Đợt này chưa xác minh kết quả sửa của WP14.

**Các ca Admin không ổn định.** [Hộp thoại tạm dừng](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/ui/material-issue-correlation.test.tsx#L90-102) trượt một lần do thiếu chữ tham chiếu. Chạy riêng cả tệp 5 lượt, mỗi lượt đạt 3/3. Lượt sau, [tạo công thức FIXED](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/ui/recipe-behavior.test.tsx#L831-835) vượt 10 giây và [ảnh QR nội bộ](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/admin-web/component/src-features/packaging-printing/qr-registry-public-trace-level.test.tsx#L160-168) chưa xuất hiện lúc bài kiểm tìm theo vai trò ảnh. Chạy riêng hai tệp 3 lần, mỗi lần đạt 35/35. Đối chiếu tên tệp và tên bài trong hai báo cáo JUnit khớp toàn bộ 7.250 ca. Có 3 ca trượt ít nhất một lần, không ca nào trượt cả hai lượt. Chưa đủ căn cứ kết luận lỗi thao tác của người dùng hay chỉ do quá thời gian chờ trong môi trường kiểm. Ghi riêng kết quả lượt lớn và lượt thử lại. Không xoá kết quả trượt.

**Ba ca QR công khai.** Hai bài [trang chính](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/public-trace/component/public-trace-home-and-states.test.ts#L244) và [khả năng cài đặt](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/public-trace/static-guards/install-readiness.test.ts#L16) chờ danh sách biểu tượng trống. Một [bài quét tĩnh](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/tests/frontend/public-trace/static-guards/public-trace-design-static.test.ts#L118-130) phát hiện thuộc tính `style` trong đường tạo ảnh PNG trên máy chủ. So với Git, cây làm việc thêm hai kích thước ảnh trong [manifest](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/blob/398df8a1374bda8ab107d6579d0a57eeb232dab8/apps/public-trace/app/manifest.ts) và có tệp chưa đưa vào Git `app/pwa-icon.png/route.tsx`. Chưa có căn cứ quy lỗi này cho mã .99. Chốt ảnh và cách kiểm riêng cho đường sinh ảnh. Kiểm lại với trình duyệt và chính sách hiển thị của bản chọn.
