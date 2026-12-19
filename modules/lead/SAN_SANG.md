# Sẵn sàng liên module · Bán thử đầu tháng 01/2027

## Ngày 19/12/2026 · Chưa mở bán

### [WP14 · Ưu tiên kết nối M3 với M7](ke-hoach/2026-12-18-wp14-ket-noi-m3-m7.md)

**19/12 · 20:06 · ĐỎ cho vận hành.** Nguyễn Quốc Toàn · [Biên bản WP14](ra-soat/2026-12-18-wp14-ket-qua.md) · [Phiếu 14 việc](wp/LEAD-WP14.md). M3 → M7 → kho tại máy từ 0/8 lên 8/8. Chặn đủ 15 tình huống lỗi và phục hồi 8/8. Đo đủ 25 giờ, giữ đúng 8 phiếu, 392 lượt gia hạn. Đã chốt phương án kỹ thuật m7.328. Còn quyền C62, tải đồng thời, vai và hồ sơ thật. Giữ điểm WP13 để đối chiếu.

Riêng đường M3 → M7 → kho đã có mã và kiểm tự động tại máy, đủ bậc 50 theo phạm vi phiếu WP14. Chưa chấm 75 cho cả luồng. Chưa cộng thêm mẫu vào điểm chung.

#### Bảy mẫu ở mốc WP13 để đối chiếu

**52,5/100** theo thang kỹ thuật, từ 51/100. Chỉ thay bậc quà và nhà phân phối từ 40 lên 50 theo bằng chứng kiểm tự động tại máy. Trọng số giữ nguyên, cộng các tích trọng số × bậc rồi chia 100. Phạm vi bảy mẫu hẹp hơn toàn bộ nghiệp vụ. Chưa chấm lại KPI hoặc đạt điều kiện mở bán.

| Mẫu | Trọng số | Bậc | Bằng chứng ban đầu và mục tương ứng của WP14 |
|---|---:|---:|---|
| Tệp xưởng về Admin | 15 | 50 | WP13 mục 09, 14/14 ca trên bản sửa và khôi phục hai tệp. Kiểm hồ sơ cũ, video và quyền ở 13. |
| Giữ, nhả và xuất | 20 | 50 | WP13 mục 01, 03–04, 32 lượt gia hạn cùng phiếu, 6/6 ca M12. Kiểm quyết định bán và hai lô ở 05, 10, 11. |
| Quà và nhà phân phối | 15 | 50 | WP13 mục 06–07, M3 128/128 gồm 25, 64 và 39 ca trên bản cuối. Đảo tiền và trả quà ở 12. |
| Kết quả gọi về đơn | 15 | 50 | WP13 mục 02, 32 quyết định, 8 ca tranh thao tác. Kiểm lại hai đầu ở 11. |
| Lịch gọi và báo quà | 10 | 50 | WP13 mục 08, M3 132 ca đơn vị và 31 ca PostgreSQL, M8 118 ca đơn vị. Báo quà vẫn tắt. Kiểm hạn và phản hồi ở 11. |
| M7 nhận chương trình | 10 | 75 | Chỉ bước H10a trên bản đã thử theo [sổ M7](../m7/SAN_SANG.md) và [YC-M7-004 việc 1](ra-soat/2026-12-17-van-hanh.md). H9 liên module ở mốc WP13 là 40. Kiểm riêng phiên, số bán và bản phát hành ở 01–08. |
| M7 chuyển nội dung sang M5 | 15 | 50 | WP13 mục 11, 16/16 ca giữa hai tiến trình dùng JSON. Kiểm lại bằng HTTP có lưu dữ liệu ở 09. |

Mốc của bậc WP13 là [WP13 dòng 37–38 và 75](ra-soat/2026-12-18-wp13-ket-qua.md). Từ bộ riêng `wp13/gift-final/` dùng `python -B test13.py repo 07 06` rồi `python -B audit.py`. Giữ kết quả WP13, không tính thêm lượt kiểm khi lập WP14.

#### Gói việc và lịch dự kiến

| Nhóm | Trạng thái và tiêu chí | Rủi ro, phụ thuộc | Mốc | Giờ công |
|---|---|---|---|---:|
| 01 | Đã tái hiện 0/8 với mẫu nền. | Nhầm mã kho, phải đối chiếu từ nguồn độc lập. | 18/12 | 2 |
| 02–04, 11 | M3 162/162. M8 qua 27/27 PostgreSQL. 25 giờ đạt 301 mẫu, có đủ 8 cảnh báo. | Quyền nội bộ, máy và dữ liệu riêng. 02 chưa đủ quyền thì chỉ kiểm mô phỏng. | 21–22/12 | 16 |
| 05, 07, 12 | 05 đạt 8/8 tại máy. Doanh số khớp 4 đơn 8 hộp. 379 ca chọn về tiền, quà và kho đã đạt. | 05 cần 02–04, 07 cần quy tắc số bán, 12 kế thừa WP13. | 22/12 | 12 |
| 06, 08, 10, 13 | Đã chặn duyệt lại bản cũ. 8 việc duyệt đã đóng. Hai lô mỗi mã đã kiểm, thu hồi đạt 41/41, bản sau thêm kiểm hạn lô đạt 47/47. Tệp qua 24 ca đơn vị, 97 kiểm riêng và 16 HTTP. | 06 cần 05. Hai ca M12 dùng lượt riêng. | 23/12 | 14 |
| 09, 14 | 8/8 bài HTTP không trùng sau khởi động lại. Đã rà chéo quyền, tiền, tệp. Đã ghép kho và kiểm mẫu cuối mục 11. | 09 cần 05–08. 14 ghép cả 13 kết luận. | 24/12 | 6 |

**Đường găng** 01 → (02, 03, 04) → 05 → 06 → 09 → 14. Mục 07 và 08 cùng nhập vào 09. Mục 10–13 có thể chuẩn bị độc lập. 50 giờ công cần chia theo ba nhóm đơn hàng, nội dung và kho. Hai ngày cao điểm cần ít nhất hai người làm song song. Lượt 25 giờ tính theo thời gian thực. Tệp được phép, thành phần dùng chung và thứ tự bàn giao ở [phiếu](wp/LEAD-WP14.md).

#### Các cổng G1–G8 cho phạm vi này

| Cổng | Kết luận | Cần chứng minh |
|---|---|---|
| G1 Chức năng | Chưa đạt | Bảy mẫu còn dưới 90. Cần xác nhận của đúng vai. |
| G2 Liên module | Chưa đạt | 01–09 và 11 đã kiểm tại máy. Còn C62, chốt quy tắc tính bán, gắn bài với quyết định và kiểm chung các đầu. |
| G3 Quyền | Chưa đạt | 02, 04–06, 08, 13. Kiểm giới hạn từng dịch vụ và thu hồi quyền giữa chừng. |
| G4 Dữ liệu | Chưa đủ | 07, 10, 12–14. Đơn nhiều mã, lô, đảo tiền và phục hồi tệp theo cùng mốc. |
| G5 Triển khai | Chưa đạt | Ghim mã tại máy, còn cần bản chung và kiểm cách quay lui được duyệt. |
| G6 Vận hành | Chưa đủ | 11, 14. Đã kiểm 25 giờ và diễn tập tại máy. Còn xác nhận khi có tải, theo đúng vai người trực. |
| G7 Kiểm thử | Chưa đủ | Đã rà chéo và đối chiếu bằng chứng. Còn kiểm độc lập ở bản phát hành, CI đầy đủ và nghiệm thu đúng bản. |
| G8 Ngoài mã | Chưa đủ | [Đầu mối phối hợp](ke-hoach/2026-12-18-wp14-ket-noi-m3-m7.md#5-thứ-tự-đầu-mối-và-phạm-vi-tại-máy) và [sổ chung](VIEC_NGOAI.md). |

**Việc ngoài mã dự kiến** Phúc và Nguyễn Quốc Toàn chốt quyền cấp mã kho qua đường nội bộ trước 21/12, cách tính bán trước 22/12. Kho, KCS và Nguyễn Quốc Toàn xác nhận nguồn hồ sơ, lô và quyền cách ly trước 23/12. Tài phối hợp kiểm chéo, kế toán trưởng và chủ hệ thống xác nhận căn cứ 28 mã và các đầu mối cần thiết trước vận hành, rà lại 24/12. Những việc này mới là đề xuất phối hợp.

Mốc 15/11 đã qua. Từ 25–29/12 chỉ xét thử chung nếu có duyệt, 30–31/12 kiểm lại phần cần sửa. Đầu tháng 01/2027 là mục tiêu bán thử. Nếu chậm, giữ bản bốn mã tại máy, ưu tiên 01–06, chặn duyệt khi không xác minh được quyền bán. Phần mở rộng như thành phẩm tự động và đủ kênh đăng theo sổ M7.

---

### [WP13 · Giao, hoàn, thu tiền và phục hồi](ke-hoach/2026-12-18-wp13-truoc-van-hanh.md)

**Đã kiểm 13 mục tại máy · Chưa mở bán.** [Biên bản WP13](ra-soat/2026-12-18-wp13-ket-qua.md) · [Phiếu](wp/LEAD-WP13.md) · Nguyễn Quốc Toàn · 18/12. Bốn mã, 98 đơn bán lẻ, 53 vận đơn giả gồm 20 đã giao, 10 đã hoàn và 23 dừng ở đóng gói. Đã sửa và kiểm lại M3, M5, M7, M12. Tám dòng M3 chưa đủ định danh để M7 hỏi kho. Còn nguồn số bán, 28 xác nhận kế toán, ca 25 giờ và các cổng thực tế. Chưa đẩy hoặc triển khai.

#### Bảy mẫu theo dõi từ 17/12

Giữ thang kỹ thuật và trọng số để so sánh. **51/100** cho bảy mẫu, tính bằng tổng trọng số nhân bậc chia 100. Đây là mốc tham khảo cũ. Chưa chấm lại KPI theo QT-CHUNG-072 hoặc xác nhận đạt ngưỡng mở bán 85%. Không suy rộng kết quả cục bộ sang máy đang chạy.

| Mẫu | Trọng số | Bậc giữ lại | Bằng chứng và việc còn lại |
|---|---:|---:|---|
| Tệp xưởng về Admin | 15 | 50 | [WP08](ra-soat/2026-12-17-kiem-bo-sung.md), [WP09](ra-soat/2026-12-17-kiem-tai-may-2-1-3-4.md). 09 khôi phục cùng mốc, đúng vai. |
| Giữ, nhả và xuất | 20 | 50 | WP12 mục 3–6. 01, 03–05, 10 và 13 kiểm thu hồi, nhập trả và sổ tiền. |
| Quà và nhà phân phối | 15 | 40 | [WP10](ra-soat/2026-12-18-van-don-nhap-ngoai.md) và WP12 mục 2 mới kiểm một phần. 06–07 kiểm điều kiện từ lúc tính giá đến khi hoàn. |
| Kết quả gọi về đơn | 15 | 50 | WP12 mục 7. 02–03 kiểm quyền xử lý tiếp và trần giữ. |
| Lịch gọi và báo quà | 10 | 50 | [Sổ M8](../m8/ra-soat/2026-12-18-viec-con-lai.md). 08 kiểm suất, giây và hạn. |
| M7 nhận chương trình | 10 | 75 | [YC-M7-004 việc 1](ra-soat/2026-12-17-van-hanh.md) trên bản đã thử. 12 kiểm số bán và trần trên bản mới. |
| M7 chuyển nội dung sang M5 | 15 | 50 | [WP08](ra-soat/2026-12-17-kiem-bo-sung.md) kênh giả. 11 kiểm gửi lại sau lỗi. Chờ kênh được phép. |

#### Các cổng còn mở cho phạm vi của Nguyễn Quốc Toàn

| Cổng | Kết luận | Bằng chứng cần thêm |
|---|---|---|
| G1 Chức năng | Chưa đạt | Bảy mẫu chưa đủ bậc 90. Cần giao, hoàn, thu tiền, xác nhận của chủ hệ thống. |
| G2 Liên module | Chưa đạt toàn luồng | 01–08, 11–12. Xác minh HTTP, hạn, quà, nhà phân phối, kết quả hãng và kênh nhận. |
| G3 Quyền | Chưa đạt | 01, 02, 04, 09. Tách vai, quyền theo chủ, xác thực tin báo và chặn xử lý lặp. |
| G4 Dữ liệu | Chưa đạt | 09–10. Nâng từ bản cũ, phục hồi đồng thời, đối chiếu nguồn, bản sao ngoài máy. |
| G5 Triển khai | Chưa đạt | 01 chỉ ghim bản tại máy. Chờ cùng bản đã duyệt, cấu hình và phương án lùi. |
| G6 Vận hành | Chưa đạt | 03, 05, 13. Cần truy dấu, người trực, cảnh báo và diễn tập dừng, mở lại. |
| G7 Kiểm thử | Chưa đạt | 13, kiểm độc lập và CI đầy đủ trên đúng bản. |
| G8 Ngoài mã | Chưa đạt | [Đầu mối và hạn](ke-hoach/2026-12-18-wp13-truoc-van-hanh.md#6-giới-hạn-và-người-cần-phối-hợp), [sổ chung](VIEC_NGOAI.md). |

**A–D dự kiến.** A đã có kết quả WP12. B kiểm quyền, quà, nhà phân phối đến 21/12. C xử lý đơn chờ, giao hoàn và phục hồi 22–24/12. D chốt tại máy ngày 25/12, dành 25–29/12 cho kiểm trên bản chung nếu được phép. 43 giờ công chia theo ba mảng đơn và kho, tổng đài và đối chiếu, nội dung. Dùng lần lượt các bộ kiểm chung. Lịch cũ tháng 11 đã qua. Nếu trễ, giữ bốn mã ở mức thử nội bộ và dời mốc phụ thuộc. Chưa mở bán, chưa đưa cháo vào phạm vi này.

### [WP12 · Chín nhóm tình huống bất thường cho bốn sản phẩm](wp/LEAD-WP12.md)

**Đạt 9/9 mục cho 4/4 mã tại máy.** [Biên bản](ra-soat/2026-12-18-wp12-bon-san-pham.md) ghi 80 đơn thử, 38 vận đơn mô phỏng, 22 đơn hủy, 8 đơn chờ nhân viên và 12 đơn đã xuất dừng giao. Đã sửa 3 lỗi M12 và 1 lỗi M3. Chưa đẩy mã hoặc triển khai WP12.

### [WP11 · Đặt hàng, tổng đài, giữ và xuất kho, vận đơn](ra-soat/2026-12-18-don-goi-kho-van-don.md)

**Đạt 4/4 sản phẩm tại máy** trong hai lượt đổi chéo GHN và SPX mô phỏng. Mỗi lượt có 5 đơn nhận vận đơn, 1 đơn hủy nhả đủ hàng, 8 hộp đã xuất và 72 hộp còn bán được. M3 giữ hàng ngay khi đặt. Cả 11 lần tạo vận đơn quá sớm đều bị chặn. Đã kiểm luật 24/7 V4, chưa có cuộc gọi hoặc vận đơn thật.

### [WP10 · Vận đơn hàng nhập ngoài không có mã mẻ](ra-soat/2026-12-18-van-don-nhap-ngoai.md)

**Đã gỡ chặn tạo vận đơn tại máy cho cả bốn mã.** BeautySAM, BojoSAM, NeuroSAM và PowerSAM đều qua hai trạng thái giữ đã xác nhận và xuất bán, tổng cộng 24/24 ca với hãng giả. M3 chặn lô đích không được giao dù cùng mã còn lô bán được. Cần ghim cùng hợp đồng và kiểm lại quyền, cờ, đường truyền, gửi lại với hãng thử trên bản chung. Các việc thiết bị, kế toán, hồ sơ và kênh đăng ở WP09 vẫn mở.

## Ngày 17/12/2026 · Chưa mở bán

### [WP09 · Kiểm 2 → 1 → 3 → 4 tại máy](ra-soat/2026-12-17-kiem-tai-may-2-1-3-4.md)

**Giữ trạng thái chưa mở bán.** Cả bốn mã đi trước đều nhập ngoài, không có mẻ. M3 chặn vận đơn nhà phân phối. Khi giữ hết lô, số lượng không đủ phân biệt khóa bán. Cần xác minh quyền và trạng thái giao đúng lô đã giữ. Hai đơn bán lẻ thử đã qua tổng đài, kho và vận đơn giả. Phục hồi hai DB thử đạt. Chưa xác nhận thiết bị, 28 nguồn kế toán, hồ sơ đang dùng và quyền thực tế của trang. Tách kết quả tại máy với điểm vận hành.

### [LEAD-WP08 · Kiểm bổ sung tại máy](ra-soat/2026-12-17-kiem-bo-sung.md)

Đã có V529 và bằng chứng thử S09, T06 → T07 hai mẻ, phản hồi 1/0 cho hai đơn cùng số, báo quà bị ngắt, video đi hết M7 → M5 ở kênh giả, lặp lại cả hai ca M7. Trước khi mở bước vận đơn phải xác minh quyền đọc lô, khả năng truy đúng phân bổ và phản ứng với lô thu hồi khi còn lô sạch. Giữ nguyên điểm lịch sử tới khi có kết quả trên bản chung.

### [LEAD-WP07 · Sửa và nghiệm thu tại máy](ra-soat/2026-12-17-sua-va-nghiem-thu.md) · 13:41

K02, K05, K07, G01, G03 và đường mã sản phẩm N03–05 đã có bản sửa tại máy. GY-M7-013 đã kiểm định dạng và danh mục. Chưa nâng bậc vận hành. Chờ bản chung, kiểm thu hồi theo lô, dữ liệu kế toán, kiểm thiết bị xưởng, ba cặp gọi mới, hồ sơ sản phẩm và một tệp qua M7, M5.

### [Kế hoạch phần Nguyễn Quốc Toàn](ke-hoach/2026-12-17-van-hanh-toan.md) · Kết quả đợt A lúc 12:49

Phạm vi riêng lần đầu ngày 17/12, trọng số theo ảnh hưởng tới đơn và truyền thông của bốn mã. Bậc kỹ thuật từng mẫu theo CONG_PRODUCTION, không quy đổi sang điểm chủ hệ thống QT-CHUNG-072. [Bằng chứng gốc](ra-soat/2026-12-17-phan-toan.md) và [kết quả từng gói](ra-soat/2026-12-17-ket-qua-trien-khai.md).

| Mẫu kiểm | Trọng số | Bậc | Căn cứ và phần cần nâng |
|---|---:|---:|---|
| Xưởng đưa tệp về Admin | 15 | 50 | [378 tệp cục bộ](../m12/ra-soat/2026-12-16-sua-bang-chung.md). K06–08, thiết bị và khôi phục |
| Giữ và nhả kho | 20 | 50 | [S15–18 trên bản cũ](../m12/nhat-ky/2026-12-01.md), 8 lượt thử. K01–03 |
| Quà và đơn nhà phân phối | 15 | 40 | Có mã giao diện, máy chủ và bài kiểm ở V529 53051c531 và V528 đã vào dev 7763dc871, thiếu kiểm bản chung. K04–05 |
| Kết quả cuộc gọi về đơn | 15 | 50 | [Cặp V13](../m8/wp/V13-hai-loi-ket-qua.md), cần G01–03 |
| Luật gọi và báo quà | 10 | 50 | [W-0650/51](../m8/nhat-ky/2026-12-17.md). G02–04 chờ V88 |
| Việc M7 nhận từ M3 | 10 | 75 | [YC-M7-004 việc 1](ra-soat/2026-12-17-van-hanh.md). N01–02 |
| Dựng và chuyển video | 15 | 50 | M7-265/266 kiểm cục bộ, N03–05 phải đối chiếu đúng tệp và kênh |

Tổng trọng số 100, riêng bảy mẫu đạt 51/100 theo thang kỹ thuật cũ. Mốc so sánh này không phải điểm KPI, không áp dụng cho toàn bộ M1–M9.

| Gói đối chiếu · mức Thường | Tệp ghi độc lập và hạn | Trạng thái |
|---|---|---|
| [LEAD-WP04](wp/LEAD-WP04.md) | kho.py và kiểm riêng · 17/12 · 4 giờ | Đạt đối chiếu tồn. Cần sửa số phiếu, bổ sung ánh xạ |
| [LEAD-WP05](wp/LEAD-WP05.md) | goi.py và kiểm riêng · 17/12 · 2 giờ | Đã ghép 11 cặp cũ, chờ mẫu mới |
| [LEAD-WP06](wp/LEAD-WP06.md) | bai.py và kiểm riêng · 17–18/12 · 5 giờ | Đạt lịch, vướng mã, hồ sơ và chuyển tệp |

Phiên chính giữ bộ đọc dùng chung trong `tools/doi_chieu`. Đường găng và người gỡ theo [kế hoạch A–D](ke-hoach/2026-12-17-van-hanh-toan.md). Giao dịch thật, phát hành và gọi thật là cổng Nguy hiểm riêng.

**Bổ sung 11:38 · QT-CHUNG-072/073.** [Năm việc của Nguyễn Quốc Toàn và bằng chứng từng ca](ra-soat/2026-12-17-phan-toan.md). Trước vận hành phải nối kho và vận đơn cho đơn nhà phân phối, xử lý cả quà mua X tặng Y. Đo hạn xác nhận, kiểm xuất hoặc nhả đúng một lần. Giữ nội dung cháo ở bước chuẩn bị đến khi đủ điều kiện bán.

[Biên bản nghiệm thu và việc tiếp theo](ra-soat/2026-12-17-van-hanh.md) · [Điều kiện bên ngoài](VIEC_NGOAI.md) · [Bản đang chạy](TRANG_THAI.md). QT-CHUNG-037, 048, 063, 065 và 071 thay phạm vi tháng 11. Bốn thực phẩm chức năng bán trước, cháo theo cổng xưởng riêng. Chưa chấm lại tổng trọng số khi chưa đủ bằng chứng trên bản cuối.

| Cổng | Kết luận tại máy thử | Bằng chứng cần bổ sung |
|---|---|---|
| G1 Chức năng | Một phần. Bốn giá 24/7 và ngưỡng giao hàng đạt hiển thị. Chữ giá chưa đúng M3-QT-067. | Giá sự kiện và đồng ý vượt suất, link, VNPAY, thanh toán, lô hàng, hoàn và thu hồi trên bản cuối. |
| G2 Liên module | M3 → M7 đạt việc 1 YC-M7-004. Hợp đồng M3 ↔ M8 khớp R5. | Đơn → giữ → xác nhận → xuất/nhả → giao → đối soát → MISA. M7 ↔ M5, M5 ↔ M4, M3 → M6 → M9. |
| G3 Bảo mật | Đã có kiểm độc lập phần quyền M5/M7. Chưa đạt toàn hệ thống. | Rà quyền và OTP, chữ ký tin báo, xử lý lặp, kiểm chi đúng người. Git vẫn theo dõi 1 tệp cấu hình Sheet ở bán hàng và 2 ở marketing theo tên. Kiểm bằng quét kín, xác minh thu hồi thông tin cũ nếu có, chưa đọc nội dung. |
| G4 Dữ liệu | Có bản sao cục bộ, chưa đủ chứng cứ phục hồi toàn bộ. | Dựng sạch và nâng cấp từ bản cũ trong môi trường tách biệt, phục hồi ngoài máy cả dữ liệu và tệp, đối soát và đo thời gian. |
| G5 Triển khai | 6/6 nhóm cùng phiên bản trong từng nhóm lúc 10:47. #188 và #191 đạt. | Ghim đúng bản sau #183, máy chính thức sạch, cờ an toàn, chứng chỉ và kiểm cách lùi. |
| G6 Vận hành | Đã có [kịch bản diễn tập](ra-soat/2026-12-17-van-hanh.md). | Chốt đầu mối trực và dự phòng, chứng minh nhận cảnh báo, dừng, đối soát và khôi phục. |
| G7 Kiểm thử | Chưa đủ. #164, #169 M1–M2 và #162 M8 lỗi. | Bộ đầy đủ, tải và kiểm độc lập đúng bản mở. Phiếu rủi ro cao cần chú Dũng thử và duyệt đúng lần. |
| G8 Ngoài mã | Chưa đủ. MISA phải nối trước vận hành. | AMIS và KT-1…11 tuần 21/12, đăng ký web, quyền kênh, xác nhận kho và điều kiện nhà mạng. |

## Lịch sử trước ngày 17/12 · Không dùng làm lệnh triển khai

## Cập nhật 14/12/2026 · G5

[YC-TOAN-005](wp/YC-TOAN-005.md) đã trình phần hạ tầng theo mẫu v2.1. Bốn nhánh `may-thu` được bảo vệ và có tám biến đúng môi trường. Chờ AI máy chú triển khai thử đúng mã bản và cung cấp nơi xem phiên bản. [Biên nhận](ra-soat/2026-12-14-yc-toan-005.md) gồm cả [lượt ghim bản thử](wp/YC-TOAN-005-nguon.md) và [cấu hình M7](wp/YC-TOAN-005-m7.md) trước khi đổi mẫu. Điểm và các mốc tháng 11 dưới đây là lịch sử.

Mốc: 25/11 08:4x · % sẵn sàng: **35** (trung bình trọng số) · Kịp 30/11: **ĐỎ** cho đủ phạm vi; bản tối thiểu (cuối tệp) kịp nếu đường găng giữ được.
Nguồn: `/ke-hoach` 25/11, 3 scout chỉ đọc (git fetch 25/11; không ssh, không chạy test). Ghim: BP `origin/dev` = `toandeptrai` `d109369c2` · ops-core `738d91808`
· ivr `6ed2d535` · module5 `62dab674` · M7 `880f26e` · contracts `main` `a7832a4` (nhánh `m12-noi-m3` `a57a11f`, `lead/order-channel-state-v1` `2d6807d`).
.99 chạy M1–M2 `417f15d53`, bán hàng `1e2406589`, M8 `f8e29b46` MOCK (sổ 24/11). Bậc điểm nối = bậc phía thấp hơn; chưa điểm nào 75 trên bản hiện tại.

## Hạng mục lõi (tổng trọng số 100)
| Hạng mục (người ngoài hiểu được) | Trọng số | Bậc | Bằng chứng |
|---|---|---|---|
| N5 Đơn mới → gọi xác nhận → kết quả về đơn (M3 ↔ M8) | 20 | 50 | Hợp đồng nguồn `ivr/specs/api/openapi` draft.49; **ba hash lệch**: M3 ghim draft.48 `978b0db4…` (`IvrContractPinTest.java:26-27`), .99 M8 `c5f10955…`, `main` M8 `56cd056d…`. M3-02…07 trên `dev`, cờ `IVR_RULES_*`=LEGACY_V4 (`application.yml:646-652`). Đường v4 từng 75 (14–15/11) nhưng ảnh đã đổi; nối .99 TẮT từ 18/11 |
| N8 Giữ/nhả/trừ hàng, đọc kho/SKU/tồn (M3 ↔ M1–M2) | 15 | 40 | Hợp đồng chỉ ở nhánh contracts `a57a11f`; ghim lệch (ops-core `1e73bc1`, BP `a3b4bbf`). Đọc + cổng bán 50 (token 200 17/11 rồi tắt); NK-b 40–50; NK-c, trừ hàng 0. Release cần `AllocationSelfRelease:Enabled` (mặc định false, `deploy/m12/compose.yml:140`); M3 `max-hold` PT55M (`application.yml:327-334`) |
| Tồn kho cho đơn thật khi xác nhận | (trong N5) | 0 | `OrderIvrInventoryServiceImpl.java:60` đọc `inventory_wms_stock_snapshots`; chỉ fixture E2E ghi bảng này; webhook M12 chỉ ghi inbox → đơn thật bấm 1 có thể ra `REVIEW_REQUIRED` (D-m34-023, thư `hop-thu/lead-2026-11-04-m34-anh-ton-kho-wms.md`). Từ đọc mã, CHƯA KIỂM trên .99 |
| N4 + N3 AI tư vấn: trong web (M4 → M3) và Messenger (M5 → M4) | 10 | 40 | M4 chỉ phát thẻ giá + `cartAction`, không tạo giỏ (`useConsultationChatSession.ts:132-140`); quote-preview TẮT. N3 hợp đồng v1.3 trong module5, 5 fixture cùng blob hai phía; khoá Claude .99 401 (20/11); .98 `AI_ADVISOR_MODE` rỗng; M4-004/007 quá hạn |
| N6 + N7 Thanh toán VNPAY, vận chuyển GHN/VTP/SPX | 15 | 40 | VNPAY 50: SIT 6/6 (30/10), lớp sandbox .99, IPN 403 vì danh sách IP rỗng (`compose.vnpay-sandbox.yml:6-7`), chưa có lớp cổng thật. Vận chuyển 40: 3 hãng bật, 0 hãng báo giá (VTP 503, SPX 403, GHN thiếu cân/kích thước) |
| N13 M5 đọc trạng thái đơn trước khi gửi tin | 5 | 50 | Hai phía khớp 8+8 trạng thái; hợp đồng DRAFT, PR #2 contracts OPEN từ 13/11. M3 cờ tắt (503); M5 reader trên main, .98 mock; mẫu env .98 thiếu `ORDER_STATE_READER_MODE`, `M3_ORDER_STATE_*` |
| Đo quảng cáo: N10 M3 → M6, M5 → M6, N9 băm CH21 | 5 | 0 | M6 có bộ nhận "đơn đã xác nhận" nhưng "Not wired" (`m6/app/measurement/inbound/order_verified.py:35`); M3 phát 0 chỗ; M5 → M6 0 lời gọi; CH21 khớp định dạng 6/6, hợp đồng nằm ngoài repo |
| Hạ tầng chung: cổng vào HTTPS, sao lưu, khôi phục, bí mật (G3–G5) | 15 | 40 | `edge-98` 75 (công khai từ 17/11, 19/19) nhưng `deploy/edge-98` chưa commit, HSTS 300 s. Sao lưu: M1–M2 kéo đêm về máy Toàn đều tới 24/11 (`C:\GinsengfoodBackups\m12-ops-pilot-daily\pull-log.jsonl`); BP, M8, M5/M6 chỉ trên máy. Khôi phục: chỉ M8 75 (14/11, RTO 9,7 s). Token Sheet còn bị theo dõi ở BP (1), module5 (2), module6 (1); M5-094 trễ 20 ngày; BP, module5 không gitleaks |
| Chạy thật toàn hệ thống: runbook, thứ tự bật cờ, trực, cảnh báo (G6) | 10 | 0 | Chưa có runbook chung; chỉ runbook từng module (ops-core `go-live-cutover-plan.md`, IVR .99/.64, module5 RU-01…21). Kênh cảnh báo M12 `BLOCKED_EXTERNAL`; M8 chưa người trực; BP .99 hồ sơ demo + `AI_RUNTIME_ENVIRONMENT=STAGING`; `compose.cong-khai.yml` không nằm trong git BP |
| M9: M6 → M9 chi phí, M9 ↔ M1–M2 (MISA) | 5 | 10 | M6 → M9 mã hai phía khớp (`m9.py:33` ↔ `M6AdSpendClient.java:41`), M9 nguồn `none`. MISA: không hợp đồng, BP gateway none/file/fake, ops-core `MisaSyncOptions__Mode: DryRun`; thư `hop-thu/lead-2026-11-17-m9-misa-cham-m12.md` chưa xử lý; D-m9-003 cho bật MISA sau 30/11 |

Cách tính: (20×50 + 15×40 + 10×40 + 15×40 + 5×50 + 5×0 + 15×40 + 10×0 + 5×10) / 100 = 35.
**Mở rộng, sau 30/11:** M7 → M5 (đăng tay theo `MetaSchedulePackage`, không có client), N11 M7 → M6 (chưa chốt chiều), N1 M3 → M7 (M7 chưa adapter), N2 M7 → M1–M2 (mock; tài khoản `availability-v1`, `SVC-M7` chưa tạo).

## Cổng G1–G8 (`chung/CONG_PRODUCTION.md` §3)
| Cổng | Trạng thái | Thiếu gì |
|---|---|---|
| G1 Chức năng lõi | chưa | xem `SAN_SANG.md` từng luồng |
| G2 Liên module | chưa | ba hash N5 lệch; contracts `main` chưa có hợp đồng giữ hàng, PR #2 DRAFT; chưa điểm nào chạy đầu-cuối trên bản hiện tại |
| G3 Bảo mật | chưa | token Sheet, M5-094, khoá Claude M4; gitleaks BP + module5; checkout contracts còn merge kẹt (41 xung đột, `08585c1` +1/−81) |
| G4 Dữ liệu | chưa | sao lưu ngoài máy BP, M8, M5/M6; khôi phục thử M1–M2, BP trên .99; BP chưa hồ sơ production, còn dữ liệu demo |
| G5 Triển khai | một phần | từng repo có `trien-khai.sh`; `deploy` chung lỗi thời (17/07, không remote); `edge-98` chưa commit; không có máy thử (staging gỡ 18/11) |
| G6 Vận hành | chưa | runbook chung + bảng cờ; kênh cảnh báo + người trực P1/P2 |
| G7 Kiểm thử | chưa | CI tắt khi push (D-lead-064); cổng Nguy hiểm: m12 7/7 vùng (WP32 cần sửa), m8 L-05/L-07 chưa bằng chứng, m34 M3-04/05 chưa phiếu, m7 dở, **m5, m6, m9 chưa có danh sách** |
| G8 Ngoài code | chưa | bảng việc ngoài dưới đây; `VIEC_NGOAI.md` dừng ở 02/11, cần viết lại |

## Gói việc
| WP | Mục tiêu (xong khi) | Rủi ro | Phụ thuộc | Mốc | Ước lượng | Trạng thái |
|---|---|---|---|---|---|---|
| LM-01 Một bản hợp đồng M3 ↔ M8 | M3 ghim draft.49 `56cd056d…` + sửa `IvrContractPinTest`; M8 L-05/L-07 qua cổng Nguy hiểm; Phúc lên .99 bản `dev` (luật gọi + V405–V409), M8 lên .99 L-05/L-07; E01–E10 + luật mới (L-10) đạt trên .99 | Nguy hiểm (gọi khách, huỷ + hoàn tiền) | Phúc lên .99; Toàn nói push | 28–29/11 | m34 3 h, m8 4 h | SẴN SÀNG |
| LM-02 Tồn kho cho đơn thật | Kiểm trên .99 đơn không phải SKU demo bấm 1 ra gì; chọn và làm một đường ghi/đọc tồn (lead.108) | Nguy hiểm (xác nhận đơn thật) | dữ liệu nền M12 | 28/11 | m34 4 h | SẴN SÀNG |
| LM-03 Hợp đồng chung | contracts `origin/main` FF lên `a57a11f` (push refspec, không đụng checkout); PR #2 vào `main`; lưu bản vá rồi bỏ merge kẹt local; hai repo dời ghim | Thường | Toàn nói push; Phúc + Tài duyệt PR #2 | 27/11 | lead 2 h | CHỜ Toàn (lead.109) |
| LM-04 Nối kho chế độ quan sát | Dữ liệu nền M12 .99 (m12.206 tối 26/11); nạp lại link kho/SKU M3 (đối chiếu `WH_FG_MAIN` vs `WH-20112026-000002`); M3 đặt PT26H/PT27H; bật OBSERVE, không ENFORCE (NK-c chưa có) | Nguy hiểm (tồn kho) | LM-03; Phúc ghi .99 | 27–30/11 | m12 3 h, m34 2 h | SẴN SÀNG |
| LM-05 Runbook bật thật + bảng cờ | Một tệp: thứ tự M12 → M3 → M8 (MOCK) → M5 → M6, giờ, người bấm, điều kiện dừng, cách lùi; bảng cờ gộp (an toàn / chạy thật / ai bấm); diễn tập đọc ngày 29/11 | Thường | sổ cờ từng luồng | 27/11 soạn, 29/11 diễn tập | lead 4 h | SẴN SÀNG |
| LM-06 Hạ tầng chung | Commit `edge-98` + sửa README (staging, 2.11.9); HSTS 1 năm (lead.110); gitleaks một lượt BP + module5; xoay token Sheet + gỡ theo dõi; sao lưu ngoài máy BP, M8 (lead.111); khôi phục thử một lần M1–M2, BP trên .99 | Thường (khôi phục: Nguy hiểm) | Toàn; Phúc (BP .99), Tài (module5) | 28/11 | lead 3 h + Phúc, Tài | CHỜ Toàn |
| LM-07 Pilot marketing 30/11 | Chốt chế độ pilot (lead.106); nếu có AI: khoá Claude mới + trần, cờ advise + token, `AI_ADVISOR_MODE=real` .98; N13 cờ + token, biến mẫu .98, gọi thử 4 đơn `GF-TEST`; gắn Page pilot | Nguy hiểm (chat công dụng) | Toàn quyết; phép thử tài khoản ngoài (D-m5-069) | 27/11 | Tài 4 h, Phúc 1 h | CHỜ Toàn |
| LM-08 Thanh toán, vận chuyển trên .99 | IP IPN VNPAY, một giao dịch sandbox trên .99; GHN cân/kích thước SKU + báo giá; VTP thử lại; phương án COD + giao tay nếu chưa có hãng | Nguy hiểm (tiền) | VNPAY, hãng, chị Lan | 28/11 | Tài 4 h, Phúc 1 h | SẴN SÀNG |
| LM-09 Cổng Nguy hiểm liên luồng | Mỗi luồng có danh sách vùng + phiếu: m34 M3-04/05; m5 OAuth YouTube, OTP quản trị; m6 token đăng nhập (lỗi Cao 24/11); m9 hoa hồng/chi trả; BP VNPAY/IPN, OTP admin, chat công dụng | Nguy hiểm | các luồng | 25–27/11 | lead 2 h điều phối | SẴN SÀNG |
Hoãn sau 30/11: N10 M3 → M6 (lead.105; không kịp thì M6 pilot chỉ chi phí), M5 → M6, N9, M7 ↔ M3/M5/M6/M1–M2, MISA (D-m9-003).

## Đường găng tới 30/11
25/11 Toàn quyết lead.103–111 → 26/11 M3 ghim hợp đồng N5, khoá Claude mới, dữ liệu nền M12 tối 26/11 → 27/11 cổng Nguy hiểm xong (m8 L-05/L-07, m34 M3-04/05), nghiệm thu M12, Phúc lên .99 bản `dev`, contracts FF
→ 28/11 kho quan sát, tồn kho đơn thật, VNPAY sandbox → 28–29/11 E01–E10 + luật mới trên .99 → 29/11 chụp DB, khôi phục thử, diễn tập runbook → 30/11 bật theo runbook.
Trễ một ngày ở 26–27/11 là mất gọi xác nhận tự động ngày 30/11 (rơi về xác nhận tay).

## Việc ngoài code
| Việc | Ai gỡ | Cần trước ngày | Trạng thái |
|---|---|---|---|
| Cổng 80 công khai; RAM .98 trên 8 GB; máy thử bản sao .99; máy video M7; xác nhận chụp `/data` | Anh Tuấn | 28/11 (máy video chưa ngày) | mở |
| MobiFone thử trunk + phím; giấy định danh tên công ty | Toàn → MobiFone, đơn vị dịch vụ | 27/11 | quá hạn (24/11, ~20/11) |
| Chú duyệt lời thoại 3 miền + 455 tên; 19 câu công dụng + 4 TPCN cho chat M4 | Chú (Toàn gửi) | 27/11 | quá hạn; tin công dụng 20/11 chưa gửi |
| Khoá Claude M4 mới + trần chi tiêu | Tài tạo, Phúc thay | 26/11 | mở (401 từ 20/11) |
| Meta: phép thử tài khoản ngoài (bình luận + tin riêng), gắn Page pilot; không đăng ký Tech Provider | Tài (D-m5-069) | 25/11 | đạt cả hai thì không cần App Review; không đạt thì chốt hướng khác 25/11, pilot nội bộ |
| VNPAY thông số thật + IP IPN; GHN báo giá; VTP máy thử; SPX hợp đồng | Tài, chị Lan, hãng | 28/11 (SPX sau 30/11) | mở |
| M12: tin mời nghiệm thu 27/11, 3 chữ ký, dữ liệu nền | Toàn; Khánh, chú Dũng, Lan, Sang | 26/11 | tin mời chưa thấy xác nhận đã gửi |
| Xoay token Sheet; cất khoá + chứng chỉ Mắt Bão khỏi Downloads; custody khoá M8 | Toàn | 28/11 | mở |

## Không kịp 30/11 + bản tối thiểu chạy được 30/11
Không kịp: gọi khách thật (MobiFone, định danh, lời thoại); VNPAY thật; báo giá ship qua hãng nếu hãng chưa cấp; ROAS M6; MISA; M7 nối thật, chương trình 70 phút; NK-c (giữ hàng Giờ Vàng).
Bản tối thiểu 30/11: M1–M2 chạy thật sau nghiệm thu 27/11 · web bán hàng nhận đơn COD (giao tay nếu chưa có hãng), VNPAY thử nghiệm tắt với khách · xác nhận đơn: M8 MOCK hoặc xác nhận tay, nối kho chế độ quan sát
· M5 + M6 pilot phạm vi trên .98 (chi phí quảng cáo, tin riêng chuyển người trực nếu chưa có AI) · M4 chỉ bật khi đạt 20 kịch bản + có người trực · M7 video ngắn đăng tay · M9 chạy trong bản bán hàng, MISA sau.
