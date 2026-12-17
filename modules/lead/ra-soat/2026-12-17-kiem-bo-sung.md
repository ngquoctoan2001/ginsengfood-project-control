# Nghiệm thu bổ sung tại máy ngày 17/12/2026

Nguyễn Quốc Toàn · [LEAD-WP08](../wp/LEAD-WP08.md) · [Kế hoạch](../ke-hoach/2026-12-17-van-hanh-toan.md) · [Lượt trước](2026-12-17-sua-va-nghiem-thu.md)

**Chưa đủ điều kiện mở bán.** Đánh giá dưới đây chỉ áp dụng cho thư mục làm việc trên máy. Không đẩy, không triển khai, không sửa cờ dùng chung, không dùng điện thoại khách, không gửi MISA, không đăng bài hoặc chi tiền. Tách riêng kết quả CI, bản máy thử và chữ ký của người thực hiện.

## M7 · Hai ca không ổn định

| Ca kiểm | Dấu hiệu và cách xử lý | Cách kiểm lại |
|---|---|---|
| N03 · Mã kho của bài đã duyệt | Lượt 14 gặp HTTP 422 với lý do `DIGIT_RUN`. Bộ kiểm nội dung coi hậu tố UUID chứa ít nhất 10 chữ số liên tiếp là số điện thoại. Chỉ nhận ngoại lệ khi giá trị ở đúng `post.product_pages.<mã>.sku_id` là UUID chuẩn, khác rỗng. Giữ kiểm văn bản và liên kết. | Cố định hai UUID đuôi 12 chữ số khác nhau. Lưu được cả hai mã thương mại có dấu gạch chéo, gồm mã có Đ. Đổi UUID hoặc bỏ ánh xạ đều làm mất hiệu lực duyệt cũ. Kiểm âm ở URL, số điện thoại và cài đặt Muse. |
| N04 · Duyệt quảng cáo khi tắt nhận kết quả M5 | Không lặp lại lỗi sau 36 lượt riêng. Trước sửa, nếu bật nhận kết quả trong môi trường tiến trình thử thì máy chủ của ca “tắt” cũng bật, trả **200 thay vì 409**. Đặt rõ trạng thái của từng máy chủ thử. Ca kiểm trần chi trước đó để lại trần trong cơ sở dữ liệu chung của nhóm. Các ca liên quan nay trả lại trần, đường dẫn và số liên hệ trong `finally`. | Cùng một yêu cầu. Khi tắt phải nhận 409, giữ PRODUCING và không có lệnh gửi. Khi bật mới duyệt được, đúng một yêu cầu đăng và một yêu cầu quảng cáo. Sau sửa, cùng nhóm đạt 5/5 khi môi trường ngoài bật và 5/5 khi tắt. Lượt đối chứng cuối lúc 14:42. |

Đã tái hiện được hai điều kiện gây lỗi. Lượt lỗi duyệt đầu tiên ở WP07 không lưu đủ chi tiết để xác định nó có cùng nguyên nhân hay không. Không thêm cơ chế chạy lại để biến lỗi thành đạt, không bỏ khẳng định về quyền, trạng thái hay số lệnh.

- Bộ quy tắc M7 đạt 358/358. Bộ tích hợp mặc định `SentenceVideoApiTests` và `EventProgram` chạy lại đạt **53/53**, không bỏ ca. Gồm nhận và phát lại chương trình, phiên bản mới thay phiên cũ, giấu bản nháp cũ, phê duyệt đúng nội dung và các đường video. Dùng nguồn chương trình mô phỏng. Sau sửa UUID, trước khi tách cấu hình, đã qua 80 vòng ghép xen kẽ hai mã với kiểm duyệt. Sau khi tách cấu hình, 12 vòng ghép tiếp theo cũng đạt. Kiểm trần chi ở cả đầu và cuối chuỗi, có thử cả hai mã. Đếm theo vòng lặp, không cộng vào số ca độc lập. Kiểm định dạng 5 tệp đạt.

## M7 gửi video cho M5 · N04 và N05

- Đăng ký một tệp thử 6 giây, 180 khung hình, H.264/AAC 540 × 960. Dùng dữ liệu duyệt thử, mã `B1/CS/RM/ĐX` và trang thử. M7 tạo yêu cầu, M5 xử lý, M7 phát tệp, M5 kiểm toàn bộ byte và SHA-256. Đọc đầy đủ trả 200, đọc 16 byte đầu trả 206.
- Kênh Meta giả nhận đúng một lần. Cho mất phản hồi của lượt trả kết quả đầu. Hai lần gửi lại cùng nội dung vào EP-341 chỉ để lại một kết quả PUBLISHED trong dữ liệu thử. Kênh phát hành là giả. Đường yêu cầu đầu đi qua bộ chuyển tiếp cục bộ, chưa kiểm mạng giữa máy chủ. Lượt ghép cuối đạt sau sửa cấu hình cùng với 12 vòng kiểm lặp.
- Hai kiểm tra M5 trước sửa làm lộ việc ghi đè lý do FAILED bằng lỗi truyền. Sau sửa giữ lý do khi thử lại cả bài bị từ chối và quảng cáo bị hủy. Bản ghi cũ đã mất lý do sẽ để trống. Kiểm dịch vụ và kiểm kiểu bài kiểm đạt.
- Chạy lại theo yêu cầu bằng `M5_PAIR` khi biên dịch dự án kiểm tích hợp M7. Đặt `M5_CHECKOUT` tới thư mục M5 có phụ thuộc kiểm thử, `M7_M5_TEST_VIDEO` tới video thử nói trên. Lọc `M5ReadsTheApprovedVideoAndReplaysOneResultAfterALostAcknowledgementAsync` qua m7-heavy. Bộ mặc định chạy độc lập với M5.

## M3, M12 và M8

| Việc | Kết quả tại máy | Giới hạn |
|---|---|---|
| K03 · S09 | Giữ sẵn 9/10. Hai dòng của hai đơn cùng tranh hộp cuối nhận 201/409, gửi lại nhận 200/409. Đã giữ 10, còn 0, đối soát khớp. | API M12 trên PostgreSQL riêng. Chưa chạy một đơn xuyên qua M3, M8, M12. |
| K04 · V529 | Theo duyệt của Nguyễn Quốc Toàn, trước 14:00 đã đồng bộ tiếp 5 commit dev vào toandeptrai từ `7763dc871` tới `ccec0266b`. Kiểm trước và sau giữ nguyên 28 tệp. Đã kiểm mua và tặng trùng mã, từ chối dòng quà có giá theo hợp đồng lỗi tính giá, không lưu đơn hoặc giữ quà. | Chưa chứng minh nghiệp vụ trả thiếu quà, ngân sách và điểm cùng đối soát kho trên bản chung. |
| K06 · T06 → T07 | Hai lệnh sản xuất độc lập, mỗi lệnh một mẻ theo ràng buộc dữ liệu. Dùng lại bằng chứng qua HTTP, chặn ảnh lẫn và mã mẻ tráo. Hai FRM-16, Admin đọc lại đúng hai ảnh sau khôi phục ZIP mã hóa. M12 đạt 34/34 gồm S09 và ca hai mẻ. | Giữ nguyên CSDL và khóa thử. Chưa khôi phục cả CSDL, nâng/lùi phiên bản, kiểm điện thoại hoặc ký thay người làm. |
| G02 · E02/E03 | Hai đơn COD 24/7 dùng cùng số thử, hai tác vụ khác nhau. Bộ ghi M8 tạo kết quả 1/0, M3 đọc trên PostgreSQL. Kiểm cả hai thứ tự và lặp từng phản hồi. Đúng đơn xác nhận, đúng đơn hủy, đúng một tác động nhả ở bảng thử. | Chưa quay số, chưa đi qua lịch thực thi và kho thật. |
| G04 · Báo quà | M8 đạt 167/167. Ngắt ngay, giây 3 hoặc giây 9 trong đoạn 12 giây theo hai thứ tự kết thúc đều không ghi nghe hết. Nghe xong ghi đúng. Dùng đồng hồ điều khiển được, kiểm thời gian đã phát. | Lượt dựng ban đầu đặt kênh đồng bộ sau khi đổi bộ trả lời giả làm 4 ca mới hết giờ. Đã tạo kênh trước khi đổi, giữ nguyên hạn. Còn thiết bị, lời đọc, SIM và đầu số. |

## K05 · Vận đơn nhà phân phối

- Lần trước chỉ biết quyền giao theo mã hàng. Khi một mã có cả lô bị thu hồi và lô sạch, M3 cần kiểm đúng phân bổ của đơn trước lần gửi đầu và trước khi gửi lại.
- M3 tra các dòng giữ bằng mã đơn nhà phân phối, đối chiếu ID dòng, nguồn, mã, đơn vị, lượng, vị trí, mã lô và mẻ sản xuất tại M12. Kiểm cả lô khi có nhiều lô. Kiểm bên ngoài giao dịch. Lúc khóa phải còn cùng chứng cứ giữ và phân bổ.
- Duy trì kiểm DELIVERY theo mã. Từ chối lô thu hồi, khóa bán hoặc giữ chất lượng. Khi M12 tính lượng tự do bằng 0 do hàng đã giữ hoặc xuất, đối chiếu hạn thật của đúng lô theo ngày Việt Nam và các điều kiện còn lại. Thiếu bằng chứng phải dừng.
- **Trước khi thử vận đơn cần xác minh khả năng đọc tồn theo lô.** Cờ `OPS_CORE_STOCK_BALANCES_ENABLED` tách riêng với cờ giữ. Nếu tắt, không đọc được, dữ liệu không đầy đủ hoặc hàng nhập ngoài thiếu mã mẻ thì không xác nhận giao được. Không đổi cờ trên máy chung. Đây là giới hạn cần xử lý nếu bán hàng nhập ngoài.
- M12 kiểm thêm 79/79 ca về nguồn tồn, lý do chặn, khóa bán và thu hồi, dùng bản dựng 14:04 trên PostgreSQL thử. M3 kiểm 26 lớp qua nhiều lượt trước khi bổ sung đường kiểm lô, lấy kết quả cuối mỗi lớp đạt 470/470. Có 22/22 ca giao diện ở hai tệp. Sau khi phiên m34 hoàn tất thay đổi giữa lượt, hai lớp từng lỗi đạt lại 58/58, đã nằm trong 470.

**Nghiệm thu lại K05** · 138/138 ca trên 11 lớp, không bỏ qua, trong đó 11 ca vận đơn dùng PostgreSQL 17 riêng. Không cộng với 470 ca nêu trên. Hai lượt Maven chung thư mục đầu ra làm thiếu lớp hỗ trợ khi tìm ca kiểm. Đã biên dịch riêng 8 tệp ứng dụng và 11 lớp kiểm vào thư mục tạm bằng javac --release 21 và chạy JUnit Platform 6.0.3 với các phụ thuộc Surefire. Giữ nguyên checkout chính. Có kiểm lô sạch, lô thứ hai bị thu hồi, đổi phân bổ trước khi khóa, nhiều dòng chung lô, sai kho hoặc SKU, thiếu trang, hết hạn và không gọi kho bên trong giao dịch.

- Đã ghép thêm hai bộ trao đổi JSON. Yêu cầu của bộ gọi M3 được kiểu `AvailabilityCheckV1Request` M12 đọc đúng mã hàng, kho và mẻ. Dùng kiểu phản hồi thật `ExternalV1SuccessEnvelope<SellableStatusV1Response>` với dữ liệu thử đưa lại M3. Đạt 6/6 gồm lô sạch khi còn hồ sơ thu hồi cấp mã, lô bị thu hồi, khóa bán, giữ chất lượng, hết tồn tự do và trả nhầm mẻ. HTTP 503 không cho giao. Đoạn này dùng mô phỏng HTTP, chưa gửi một yêu cầu thật giữa hai máy chủ.
- Cần kiểm đủ kết nối M12, kiểm quyền giao, giữ hàng và đọc tồn theo lô. Hạn chung mặc định 7 giây, tối đa 3 trang và 200 dòng tồn mỗi cặp mã hàng và kho. Kiểm đọc phục vụ vận đơn dùng mức ưu tiên giao dịch, giữ giới hạn truy cập, không đổi hành vi tác vụ nền.
- Danh mục kiểm Docker đủ 661 lớp. Kiểm 468 tệp migration, đến V530, không báo lỗi. **V530 là phần đang làm của phiên m34 về giữ theo nhóm**, có trong checkout khi kiểm. Không coi V530 là phần đi theo 5 commit đồng bộ V529. Cần ghép đúng bản sổ giữ trước khi kiểm trên máy thử.

## Mốc kiểm và cách đọc kết quả

- M3 `ccec0266b` trên toandeptrai. M12 `8fa3695ea`, M5 `f277f88b7`, M7 `d331459cb`, M8 `6c5f05def`. Có thay đổi chưa commit trong từng thư mục. Các mốc này là nền mã nguồn. Không suy ra CI, tình trạng máy chủ hay kết quả trên nhánh chung từ các con số này.
- M8 dùng bản dựng Release tại máy. Từ `b6c60d1d` đến `6c5f05def` không khác mã trong src và tests. Lượt quét lúc 14:15 trên ảnh ops-agent của `6c5f05def` còn một cảnh báo HIGH ở sqlite-libs. Phiên M8 sửa gói tại `3552ba1ea64d`. Đọc nhật ký Trivy của đúng ảnh ops-agent lúc 14:40, kết quả 0 HIGH và 0 CRITICAL. Chỉ kết luận cho ảnh này, chưa có bằng chứng quét toàn bộ ảnh cùng bản của WP08.
- Đã ghi và đọc lại M3-348, M3-023, M12-207, M8-097, M7-270 và M5-209 ở trạng thái chờ rà soát.
- Ghi chú [kiểm lại hai nhóm giữ kho](../../../hop-thu/xong/m34-2026-12-17-qd113c-kiem-nha-giu.md). Thư mục cục bộ cùng ngày giữ bảng SHA-256 cho 30 tệp của WP08, tệp thử, nguồn kiểm lặp và kịch bản hai đơn, kiểm lô M3 với M12. Bảng này ghi riêng với 43 tệp WP07 và có đường dẫn trùng. Không đưa thư mục này vào Git.

## Điều kiện tiếp tục

1. K01–05 cần kiểm xuyên từ đơn, gọi, giữ tới xuất trên cùng bản. Dùng hai lô cùng mã, khóa một lô, kiểm cả đơn đã phân bổ và lần gửi lại. Xác minh hủy sau xuất, hết giữ, hoàn hàng, tiền và điểm theo quyết định nghiệp vụ.
2. K06–08 cần kiểm 02/03/11/12, quyền trên điện thoại, mất mạng, khôi phục đầy đủ, 28 ánh xạ kế toán và mẻ thử có tem. Không phát lại chứng từ cũ. Cần xác nhận thật của chủ nghiệp vụ.
3. G01–04 cần ba cặp tác vụ mới trưa, tối, 24/7, kiểm ranh giới giờ trên cùng đồng hồ và khi giữ hết hạn. Xác nhận phiên bản và bộ ảnh M8, số, giọng và thiết bị trước khi gọi.
4. N01–05 cần hồ sơ đã duyệt cho bốn mã, phát lại phiên đổi hoặc dừng từ M3 sang M7, kiểm trên mạng máy thử, đúng hạn và đúng trang. Không tự bật tích hợp có phí hoặc đăng thật.
5. Theo quy tắc 3.0 đã cập nhật trong phiên, cần chuẩn bị yêu cầu gộp riêng, kiểm độc lập cùng phiên bản và phê duyệt tương ứng khi được phép đưa mã đi. Chưa có bước nào chuyển mã lên nhánh chung trong lần này.

Lúc 14:41 đối chiếu lại SHA-256 của cả 30 tệp WP08 với bảng đã lưu, không có tệp lệch. Các kết quả ở đây bổ sung cho WP07. Các nhóm có thể trùng ca. Không cộng thành số kịch bản vận hành độc lập.
