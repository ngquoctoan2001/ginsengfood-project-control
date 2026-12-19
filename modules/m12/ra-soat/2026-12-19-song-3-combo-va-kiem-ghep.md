# Sóng 3 ngày 19/12/2026 — Hạn túi combo và kết quả kiểm ghép M12

**Đã chặn ký và loại túi quá hạn khỏi số bán được tại máy.** Một túi có hạn sớm nhất 15/01/2027 vẫn có thể bán đến hết ngày 15 nếu không bị chặn vì lý do khác. Từ 00h00 ngày 16 theo giờ Việt Nam, kho còn 1 túi nhưng bán được 0. Không cần phát sinh giao dịch để đổi số này.

**Chưa đủ điều kiện phát hành.** Tự mở QR sau khi tạo tệp in còn chờ quyết định. Chưa nghiệm thu máy in, thiết bị xưởng hay luồng M3 với dữ liệu thật. Chỉ commit cục bộ trên `main`. Chưa đẩy mã hay chạy CI. Không đổi quyền, cấu hình hoặc triển khai trên máy dùng chung.

## Điều đã kiểm trước và sau sửa

Chạy lại cùng nhóm [đối chứng 18/12](2026-12-18-audit-m12-kiem-tra-lai.md) trên dữ liệu thử. Bản nền `c1287b678` qua 7/11. Bản mới qua 10/11. Ba lỗi thay đổi đúng hướng. Ghi riêng ca chưa đạt để không lẫn với 28 ca của bộ combo trong repo.

| Thao tác | Trước | Sau |
|---|---|---|
| Ký phiếu trước hạn và đúng ngày hạn | 200 | 200 |
| Ký sau hạn đầu tiên một ngày | 200, ghi nhận bán được 1 túi | 409, không có chữ ký, bút toán nhập túi hay QR mới |
| Quét khi một thành phần đang bị giữ chất lượng | Kho bán được 0 nhưng trang vẫn báo hợp lệ | 404, ẩn trang và lý do nội bộ |
| Quét khi khóa bán đi qua lô liên quan | Trang vẫn báo hợp lệ | 404, cùng phạm vi chặn với kho |
| Có thông báo thu hồi được duyệt cho gói thứ hai | Có cảnh báo | Chỉ gói thứ hai được đánh dấu. Hết hạn không tự sinh cảnh báo thu hồi |
| Bật tự động, mới tạo tệp in, chưa có xác nhận máy in | Ghi đã in và QR công khai | **Chưa đạt**. Vẫn trả 200, còn chờ chọn thời điểm xác nhận |

### Quy cách thử và nguồn ngày

- Bổ sung 15 ca PostgreSQL. Thử 4, 6 và 9 gói, cả phiếu nháp và túi đã ký. Đây là cấu hình thử, chưa chốt quy cách thương mại.
- Đối chiếu lại từng gói khi ký, gồm mã gói, lô, phiếu nguồn và cặp ngày. Đổi ngày của gói khác dù không làm thay đổi hạn sớm nhất vẫn bị chặn. Thiếu căn cứ hoặc cặp ngày của phiếu trái với mẻ thì từ chối lập. Có kiểm trường hợp dùng ngày từ bằng chứng in hợp lệ khi phiếu thiếu ngày.
- Nháp giữ phần gói đã dành cho nó đến khi hủy. Ký quá hạn bị từ chối, không trừ thêm gói. Hủy nháp giải phóng phần đã dành. Lập lại từ gói quá hạn trả 422.
- Hai màn Đóng gói và Kho thành phẩm hiển thị tổng tồn, bán được, quá hạn, chặn theo lô và hạn sớm nhất. Một túi có thể vừa quá hạn vừa bị chặn. Tổng tồn chỉ tính một lần. Màn mở qua đêm tải lại lúc sang ngày hoặc khi quay lại thẻ, ẩn số cũ khi tải lỗi.
- Hạn sớm nhất trên bảng lấy trong tất cả túi còn tồn. Việc chặn bán xét từng túi. Hết hạn một túi không loại cả nhóm cùng tên. Hai trường mới là `inStockBagCount` và `expiredBagCount`. Hợp đồng công khai không đổi.

## Commit cục bộ trong ginsengfood-ops-core

| Commit | Nội dung |
|---|---|
| `567c604e1` | Chặn ký sau hạn, đối chiếu nguồn, tách số tồn và số bán được, cập nhật hợp đồng và kiểu sinh từ API |
| `366d7723a` | Dùng cùng cách đọc hạn chế lô cho QR và kho, ưu tiên cảnh báo đã duyệt đúng lô |
| `349ae935f` | Dùng chung bảng tồn ở hai màn, làm mới khi đổi ngày và hướng dẫn xử lý phiếu nháp |
| `45b11170c` | Đồng bộ danh mục API. Công cụ bổ sung cả bốn thao tác chứng từ đã có trong OpenAPI nhưng thiếu trong danh mục, tổng 699 thao tác |
| `dbc51abc5` | Hai mục theo dõi M12-169 của đợt này, giữ nguyên phần dở có sẵn |

## Kiểm ghép các phần đã sửa

Hai lượt dùng cùng các thư viện máy chủ. Bộ chính đạt 298/298. Đã đối chiếu bằng tên từng ca, gồm đủ 51 ca kho của sóng 1, 72 ca hạn và Pilot của sóng 2, 28 ca combo, 146 ca phạm vi thu hồi và 1 ca quyền xem chứng từ xưởng. Trong 146 ca có 11 trạng thái nhân 13 phạm vi và 3 ca kiểm đầu vào. Không có ca bị bỏ qua.

Khi kiểm tên, phát hiện bộ lọc theo lớp chỉ lấy được một ca xưởng. Chạy thêm 14 ca trên bản đó, gồm 9 ca kiểm biên nhận, thử gửi lại và phân biệt loại hồ sơ, 5 ca kiểm Admin trả từng tệp đúng một lần. Dùng 1, 5 và 12 tệp. Không trùng tên với lượt chính. Tổng cộng 312 ca tích hợp và 11 ca hợp đồng.

- Với bốn mã nhập ngoài, lô còn hồ sơ hiệu lực dù gỡ khóa toàn mã vẫn có số bán được 0. Yêu cầu nhả bị chặn ở bước áp dụng. Đóng hồ sơ không tự đưa hàng cách ly về bán. Chỉ sau phiếu nhả hợp lệ mới đủ 8 hộp trong tình huống thử.
- Luồng thực tế hoàn tất gói qua nửa đêm, hạn ghi trên tem, giữ cả đơn, xác nhận, xuất và kiểm số kg trên phiếu Pilot đều được kiểm lại trong bộ chính. Chưa thay quy tắc lô cũ thiếu căn cứ, quyền duyệt hoặc dải sản xuất đại trà.

| Bộ chọn chạy | Kết quả | Phạm vi |
|---|---:|---|
| Tích hợp HTTP và PostgreSQL | 312/312 | Dùng cùng bản ứng dụng. Có cả tình huống hạn túi, giữ, khóa và thu hồi trong cùng ca |
| Hợp đồng thu hồi trên PostgreSQL | 11/11 | Quy tắc nhận yêu cầu và phạm vi lô hiện có |
| Đơn vị máy chủ theo lượt | 1.816/1.816 | Hạn, combo, thu hồi, kho, Pilot và phần liên quan |
| Quy tắc mã và hợp đồng | 101/101 | Kiểm ranh giới mã, đồng hồ, điều kiện công thức và hợp đồng |
| Giao diện quản trị | 117/117 | Hai màn combo, kho và Pilot. Kiểm kiểu đạt |
| App xưởng | 164/164 | Đổi hồ sơ, bằng chứng và hàng chờ. Kiểm kiểu đạt sau khi sinh lại mã |
| Trang QR công khai | 180/180 liên quan | Lúc kiểm ghép đạt 430/433. Sau khi sửa riêng M12-221 đạt 434/434, gồm một ca bổ sung |
| Đối chiếu đơn theo lô | 39/39 | Mẫu ngoại tuyến `6b8ffea1c`. Không dùng làm bằng chứng đã nối M3 |

**Kết quả lúc ghép.** Hai ca chờ danh sách biểu tượng rỗng và một ca phát hiện kiểu nội tuyến trong đường dẫn tạo ảnh tạm. Đã xử lý riêng ở M12-221 bên dưới. Không cộng lại 180 ca QR vào bộ đầy đủ hoặc 28 ca combo vào lượt ghép.

**Giới hạn bằng chứng.** Bộ thử ghép chạy nhiều tình huống với dữ liệu riêng. Luồng đơn M3 và thao tác trực tiếp ở thiết bị vẫn cần thử trên cùng bản. Chưa thấy đường giữ hay xuất túi combo trực tiếp trong luồng giữ hàng cho web. Không tự bổ sung đường bán mới. [Sóng 1](2026-12-19-song-1-truoc-phat-hanh.md) và [sóng 2](2026-12-19-song-2-han-lo-va-pilot.md) giữ bằng chứng từng phần.

### Cách đối chiếu

- So khớp 23 tệp với `45b11170c` và tệp OpenAPI xuất lại. Ba ứng dụng khớp dấu kiểm của API. Danh mục đạt kiểm 699 thao tác và 4 ngoại lệ đã ghi.
- Chỉ dùng cơ sở dữ liệu tạm, bật yêu cầu chạy thật với PostgreSQL. Khi biên dịch tách 12 tệp C# đang sửa về đúng nội dung Git bằng cấu hình MSBuild tạm, bỏ hai tệp C# chưa được theo dõi của phiên khác. Đã đối chiếu 12 bản với commit và xác nhận các thư viện ứng dụng dùng ở hai lượt trùng nhau. Lượt ghép nạp thêm bài thử WP14 về lô ngoài. Hai cảnh báo có sẵn ở `OperationalConfigP1bTests.cs` và `QcCriterionP8aTests.cs`.
- Mỗi commit ứng dụng đã qua bước quét bí mật cục bộ. Máy thiếu bản Gitleaks ghim nên hook bỏ qua riêng bước đó. Graphify đã cập nhật. Thiếu bộ đọc SQL cho 177 tệp nên kết luận dựa vào mã và kết quả PostgreSQL.
- Bảng tên ca, kết quả, đối chiếu trước và sau cùng danh sách băm tại `modules/m12/ra-soat/evidence/2026-12-19-song-3/` trên máy Nguyễn Quốc Toàn. Dùng `control.tsv`, `combo1.tsv`, `joined.tsv`, `evidence3.tsv`, `group-results.tsv`, `api3.tsv` và `files.sha256`. Không công bố nhật ký thô.

## Cần chú Dũng quyết và phần chưa nghiệm thu

Đã đặt bốn bản Word riêng trong “Toàn cần Chú xem và trả lời” và đọc lại từng tệp. Mỗi bản có ba lựa chọn, một đề xuất và ô trả lời trống. Đây là đề xuất, chưa áp dụng thay quyết định.

| Việc | Đề xuất và giới hạn |
|---|---|
| M12-169, mốc mở QR | Quét lại tem đã dán và đối chiếu đúng túi. Sau khi chốt cần thử hết giấy, máy lỗi, chỉ tải tệp và in lại. Chưa đóng phần tem thật M12-160 |
| M12-159, lô cũ thiếu hoặc lệch ngày | Tạm dừng từng lô để xác minh chứng từ. Chưa thay ngày lịch sử hay tự chặn hàng loạt |
| M12-161, nhiều cỡ gạo | Chỉ trình cỡ có thử đạt và đủ chữ ký, chờ duyệt việc suy ra khoảng. Chưa chốt định mức đại trà |
| M12-219, người được nhả cách ly | Đề nghị phân theo lý do cách ly, giữ điều kiện người lập khác người duyệt và hết mọi chặn. Chưa cấp thêm quyền |
| M2-T03 và M12-220, đơn liên quan | Phiên đối chiếu giữ phiếu riêng. Chờ phạm vi, cách phân loại và dữ liệu thực từ M3. Không lập phiếu trùng |

Đã đọc lại M12-169 ở trạng thái Chờ review. Cần người kiểm độc lập ở cổng Nguy hiểm, CI cùng mã, đối chiếu máy in và thao tác xưởng, kho, M3 trước khi nghiệm thu. Xem [kế hoạch và các điều kiện](../ke-hoach/2026-12-19-sau-van-de-truoc-phat-hanh.md).

## M12-221 — Đã sửa ba lỗi giao diện QR ngày 19/12

Sau lượt ghép, Nguyễn Quốc Toàn giao kiểm ai đang sửa và xử lý ba lỗi nếu chưa ai nhận. Đã rà khóa, phiên liên quan và lịch sử Git. Hai tệp thử biểu tượng cài đặt có từ 26/11, chưa commit. Không thấy phiên khác đang sửa. Đã lưu nguyên bản hai tệp tại máy và kiểm lại SHA-256. Logo thật vẫn chờ duyệt theo D-m12-166.

| Nội dung | Kết quả |
|---|---|
| Trước sửa | 430/433. Hai ca phát hiện hai ảnh tạm trong cấu hình cài đặt. Một ca phát hiện kiểu nội tuyến trong mã tạo ảnh. Bài kiểm bổ sung cũng phát hiện đường dẫn tạm |
| Sau sửa `4886e7cb9` | 434/434 qua ở cả hai lượt Vitest trong môi trường chuẩn. Giữ nguyên ba điều kiện kiểm hiện có. Thêm một ca ngăn ảnh nháp được phục vụ riêng dù không khai báo trong cấu hình |
| Kiểm kiểu và bản dựng | TypeScript và Next.js đạt. Đã dùng `next typegen` để sinh lại danh sách đường dẫn cục bộ còn trỏ tới tệp nháp từ 03/12 |
| Kiểm HTTP bản dựng chạy riêng | Trang chính trả 200, có chính sách bảo mật nội dung và liên kết cấu hình. `/manifest.webmanifest` trả 200, đúng tên Truy xuất, ngôn ngữ Việt, danh sách biểu tượng rỗng. `/pwa-icon.png` và hai biến thể 192, 512 đều trả 404. Đã tắt tiến trình |
| Theo dõi | Sổ tuần `e396ca1ba` chỉ ghi hai mục M12-221. Đọc lại Sheet khớp commit và trạng thái Hoàn thành. Chưa đẩy mã, chạy CI hay triển khai |

Một lần chạy lại dùng nhầm địa chỉ API của bản dựng khiến sáu ca ảnh so sai địa chỉ. Chạy trong môi trường kiểm thử chuẩn đã qua cả sáu, giữ nguyên mã và các ca kiểm ảnh. Nhật ký nằm tại `.artifacts/m12-qr1912/` trong kho ứng dụng trên máy.

Chưa thử cài trên điện thoại. Còn chờ logo thật 192×192 và 512×512. Việc mở QR khi mới tạo tệp in ở M12-169 vẫn chờ chốt riêng.
