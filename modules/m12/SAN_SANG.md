# Sẵn sàng — M1–M2 Operational Core

## 22/12 · Rà toàn bộ

Điểm chính thức **58,1/100** (M1 59,2 · M2 64,2 · hai hạng mục chung 47,5). Thang nội bộ H1–H10 giữ **53%**: đối chiếu điều kiện lên bậc, chưa hạng mục nào đủ (chưa có Pilot do xưởng chạy, `.99` chưa có công thức chính thức, chưa có ca ghép M3 đúng cặp, CI bộ đủ dừng ở 15/12, M12-010 0/11). Phiếu lượt 2 trên Y: M1 2 Đạt, 7 Chưa đạt; M2 4 Đạt, 5 Chưa thử được. Chi tiết và việc còn lại ở [TRANG_THAI](TRANG_THAI.md).

## 21/12 · [M12-230](wp/WP-LINK-230.md)

Admin giữ trang của liên kết Word khi đăng nhập. Đã kiểm tại máy với 52 địa chỉ trong hai phiếu M1, M2. Mã `ee8989f3a` đạt 236/236 ca liên quan, kiểm kiểu và build. Chờ rà độc lập, đưa lên máy thử khi được duyệt và kiểm chéo qua Word. Giữ nguyên mức sẵn sàng.

## 21/12 · [M12-228](wp/WP-KIEM-NHAN-228.md)

Theo D-m12-244, đã thêm tệp theo dòng kiểm nhận, giới hạn lượng đạt, tra hàng từng vị trí, phân công kiêm nhiệm, quyền song ngữ và sửa bố cục Admin. Năm commit đến `71a501564`, sổ tuần `eb9a4da98`. Đạt 10.276 ca tại máy, có kiểm nâng cấp và bảo vệ dữ liệu tự thêm trên PostgreSQL riêng. Bổ sung hồ sơ migration ở `e6b4f52a1`, đạt 53/53 ca cấu trúc. GitLab .66 và .99 cùng `edfe61279` lúc 14:44, [CI nhanh 297](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/297) đạt 4/4. Còn kiểm theo vai. Bao bì hiện theo lô riêng.

## 21/12 · [M12-227](nhat-ky/2026-12-21.md)

Đã kiểm tại máy đến `47118ec10`, sổ tuần `20725e5d6`. Theo D-m12-243, chỉ chia nguyên liệu theo công thức từng SKU. Năm bảng kho xếp mới nhất trước. Đã đổi biểu tượng menu và bố trí lại nhật ký lô trồng. Chờ kiểm theo vai trên bản được duyệt. Chưa đẩy mã hoặc thay đổi .99 trong lượt này.

## 19/12 · M12-226

Đã triển khai `72b266e85` lên .99 qua [pipeline 286](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/286). Máy thử đã có các phần dưới đây. Chưa nghiệm thu theo vai. Hai commit WP14 chỉ ở máy Toàn. [Chi tiết](nhat-ky/2026-12-19.md).

## 19/12 · [M12-225](wp/WP-BANG-1912.md)

Bảng Admin theo D-m12-242 đã có trên GitLab .66. Chờ kiểm chéo các vai, độ rộng màn hình và mã thiếu khoá. Giữ điểm cũ đến khi nghiệm thu.

## 19/12 · [M12-224](wp/WP-NHATKY-1912.md)

Đã tái hiện, bổ sung m³ và kiểm hai quyền xem trên máy thử. Ghi và đọc đúng một lần trên dữ liệu tách biệt. Chờ nhập trực tiếp thông tin riêng để hoàn tất tài khoản, kiểm chéo và kiểm trên bản chạy mới. [Bằng chứng](ra-soat/2026-12-19-loi-nhap.md).

## 19/12 · [M12-223](wp/WP-NHOM-223.md)

D-m12-240 đã có trên GitLab .66. Đã ghép nhóm công thức, lượng thực nhận, app xưởng và 24 trang chi tiết. Chờ kiểm trên bản chạy theo vai.

## Ưu tiên 19/12/2026 · Sáu vấn đề trước phát hành

**[Rà sau ba sóng](ra-soat/2026-12-19-ra-lai-m12-sau-ba-song.md)** · [M12-222](wp/WP-M12-RA-1912.md) chờ rà. Bản tại máy `30a4a85d7` sửa thêm bảy nhóm và dọn cảnh báo, kiểm ghép 163/163, hợp đồng 65/65 và X01 đạt. Giữ năm việc chờ chú. Cần kiểm chéo, CI đúng bản và nghiệm thu vận hành. Chưa đẩy hoặc triển khai.

**[Sóng 3 đã kiểm tại máy](ra-soat/2026-12-19-song-3-combo-va-kiem-ghep.md)** · [WP-QT-QR](wp/WP-QT-QR.md) chặn ký và loại túi hết hạn khỏi số bán được. Đã kiểm ghép 312/312 ca và 11/11 hợp đồng. Đối chứng riêng còn mốc xác nhận in. M12-221 đã sửa 3 lỗi giao diện QR tại `4886e7cb9`, kiểm lại 434/434 đạt. Đã đặt bốn phiếu Word để chú Dũng cho ý kiến. Chưa nghiệm thu chung.

**[Sóng 2 đã kiểm tại máy](ra-soat/2026-12-19-song-2-han-lo-va-pilot.md)** · 964/964 ca chọn lọc đạt. Hạn lô `5be4ee554`. Pilot `54e3f019c` và `4ffffb830`. Chờ quyết định lô lịch sử, nhiều cỡ và phần nối đơn M3. Chưa triển khai.

**[Sóng 1 đã kiểm tại máy](ra-soat/2026-12-19-song-1-truoc-phat-hanh.md)** · 252/252 ca chọn lọc đạt. [Cách ly](wp/M12-CACH-LY-1912.md) `0503f171f` · [Đối soát mẫu](wp/M12-DOI-SOAT-1912.md) `46efae63c` · [Đổi hồ sơ xưởng](wp/BC10.md) `71f05f2e9`. Chưa đẩy mã, chưa triển khai.

**M12 chưa đủ điều kiện mở bán.** Theo [QT-CHUNG-072 và 073](http://192.168.1.66/ssavigroup/quan-ly-he-thong/-/blob/a25e93fe91facb226e07f7075a970003666a4a83/nhat-ky-chung/HO-SO-CHUNG.md#L195-196), [điểm gần nhất](http://192.168.1.66/ssavigroup/quan-ly-he-thong/-/blob/a25e93fe91facb226e07f7075a970003666a4a83/nhat-ky-chung/kpi/diem/2026-12-18.json) là **58,1/100** ngày 21/12 (`bao-cao-tien-do/2026-12-21.md` kho hồ sơ chú; 18/12 là 57,2), ngưỡng 85. Phần bốn mã nhập ngoài ưu tiên cách ly và truy đơn theo lô. Phần cháo kiểm riêng ngày trên tem, hạn túi và duyệt Pilot. App xưởng sửa độc lập.

**[Kế hoạch chi tiết, tiêu chí đạt và phạm vi từng gói](ke-hoach/2026-12-19-sau-van-de-truoc-phat-hanh.md)** · [Kiểm ngày 18/12](ra-soat/2026-12-18-audit-m12-kiem-tra-lai.md) · [WP14](../lead/ra-soat/2026-12-18-wp14-ket-qua.md) · [Điều phối chung](../lead/ke-hoach/2026-12-17-van-hanh-toan.md)

Lúc 08h01 ngày 19/12, .99 chạy M12 `398df8a13` và M3 `426add084`. M12 trên GitLab .66 cùng SHA, CI 266 đạt bốn bước nhanh của bản đó. Đến 08h40, đã đọc lại Sheet 220 dòng. M12-203 và M12-219 đang làm, M12-220 chờ rà. Hai lần đóng hồ sơ qua API đã đạt tại máy. Chưa có CI của các commit mới.

### Tám tiêu chí M12 và việc còn thiếu

Giữ nguyên cách tính của lần chấm. Tám tiêu chí cùng trọng số, E2E-01 tính riêng. Mỗi điểm gồm phần xây dựng, máy thử, chủ hệ thống thử và nghiệm thu thật. Hai phần cuối đều 0 tại mốc chấm. [Căn cứ từng hạng mục](ra-soat/2026-12-18-audit-m12-kiem-chung.md#1-chấm-lại-tám-tiêu-chí). Thang H1–H10 bên dưới giữ làm lịch sử.

| Hạng mục | Trọng số | Xây dựng + máy thử | Điểm | Gói hoặc điều kiện còn thiếu |
|---|---:|---:|---:|---|
| M1-T01 · Truy nguồn | 12,5 | 50 + 20 | 70 | Mục 1, 3 và 6. Truy cả hai chiều từ lô, kiểm đúng hồ sơ nhận ảnh |
| M1-T02 · Nhu cầu ròng | 12,5 | 27,5 + 10 | 37,5 | K08. Đối chiếu nhu cầu với đơn thật theo phạm vi được duyệt, ngoài sáu mục |
| M1-T03 · Công thức Pilot | 12,5 | 50 + 20 | 70 | Mục 5. Khoảng kg chỉ dựa trên hồ sơ đủ điều kiện |
| M2-T01 · Thiết bị và KCS | 12,5 | 50 + 20 | 70 | Mục 6 và K06. Thử bằng đúng vai trên thiết bị và Admin |
| M2-T02 · Quyết toán và chặn lô | 12,5 | 42,5 + 20 | 62,5 | Mục 1, 2 và K08. So lượng, hạn, hao hụt và quyền nhả lô |
| M2-T03 · Thu hồi | 12,5 | 50 + 10 | 60 | Mục 2 và 3. [Hai tham chiếu gắn tay](ra-soat/2026-12-18_thu-hoi-thu-M2-T03.md) chưa chứng minh tự tìm đơn nhập ngoài |
| HM-M12-01 · MISA | 12,5 | 25 + 10 | 35 | K07, WP07. Đối chiếu AMIS, số chứng từ và tiền, ngoài sáu mục |
| HM-M12-02 · Combo và QR | 12,5 | 50 + 10 | 60 | Mục 4 và K08. Chặn túi hết hạn, in và quét thực tế |
| **Tổng** | **100** | **43,1 + 15** | **58,1** | **Chưa có điểm nghiệm thu** |

### Gói xử lý và đường găng

Bậc dưới đây theo [thang kiểm nội bộ](../../chung/CONG_PRODUCTION.md#1-thang-sẵn-sàng) cho phần chức năng được rà. 30–40 là đang làm, 50 có kiểm tự động đạt trong phạm vi ghi. Không cộng các bậc này vào điểm chính thức. Các gói có tác động đến kho, dữ liệu hoặc phê duyệt cần kiểm độc lập. Giờ là ước lượng công, hạn dưới đây là mốc đề xuất để điều phối.

| Mục và bậc | Gói, tệp cần phối hợp | Bắt đầu khi | Đầu ra kiểm được | Mốc dự kiến |
|---|---|---|---|---|
| 2 · 50 cục bộ | M12-219, WP14 mục 10 · `EfInventoryRestrictionReader.cs` | Đã kiểm 51/51, gồm đóng hồ sơ qua API | Xác nhận vai duyệt, kiểm chéo với M3 và người dùng đúng quyền trên cùng bản | Đã kiểm cục bộ 19/12 |
| 3 · 30, có hai nguồn chưa nối | M12-220, M12-211/216, M3-023 · phân tích thu hồi và sổ giữ M3 | Mẫu mới `6b8ffea1c` đạt 39/39. Phạm vi lô và cách xác định đơn chờ duyệt | Tìm đủ đơn theo từng lô hoặc chỉ rõ chỗ thiếu trên M3 và M12 | Mẫu 19/12, ghép sau duyệt |
| 6 · 50 ở cấp thành phần | M12-201/203 · `shopfloor-evidence-points.tsx` | Đã kiểm 8/8 ca chính trong 164 ca liên quan | So tệp trên Android và Admin, giữ nháp, kiểm đúng quyền từng vai | Đã sửa 19/12, dự kiến thử 22/12 |
| 1 · 50 cục bộ | M12-159 · `5be4ee554` | 21/21 PostgreSQL gồm H1–H6, qua ngày, in lại, giữ cả đơn | Xưởng và KCS đối chiếu tem thật. Kiểm đồng bộ M3 và chờ duyệt ngoại lệ lô lịch sử | Đã kiểm tại máy 19/12 |
| 5 · 50 cục bộ | M12-161 · `54e3f019c`, `4ffffb830` | 51/51 PostgreSQL và 89/89 Admin, có P1–P5 và đổi căn cứ | Đối chiếu phiếu ký tại xưởng. Chú Dũng duyệt định mức đại trà và phạm vi nhiều cỡ | Đã kiểm tại máy 19/12 |
| 4 · Đã kiểm cục bộ | M12-169 · `567c604e1`, `366d7723a` và `349ae935f` | 28/28 combo. Tồn 1, bán 0 sau hạn. Hai màn tự cập nhật khi qua đêm | Chốt lúc mở QR và kiểm lại tem, máy in thật | Kiểm cục bộ 19/12, chờ rà độc lập |

**A → B → C → D.** Từ bằng chứng 18/12, sóng 1 kiểm mục 2, dựng bảng mẫu mục 3 và tách hồ sơ mục 6. Sóng 2 xử lý 1, nối 3 sau duyệt và kiểm 5. Sóng 3 đã kiểm 4 và ghép tại máy, còn thử chung trên thiết bị. Nhóm kho đi 2 → 1 → 4. Nhóm nhập ngoài cần 2 và 3 cùng đạt. Dành 6–10 giờ kiểm ghép trong ngày 25–29/12, tổng 53–86 giờ công với ba nhóm. Ngày 30–31/12 dành kiểm lại. Khi thiếu thời gian, ưu tiên hai lô của bốn mã nhập ngoài. Mức tối thiểu hiện tại là **thử nội bộ có kiểm soát**, chưa có ngày mở bán.

### Cổng G1–G8 cho bản có đủ sáu thay đổi

**Danh sách chờ kiểm độc lập ở cổng Nguy hiểm.** M12-219 phần cách ly, M12-203 phần BC10 và M12-169 phần ký, tồn, QR túi combo. Đối chiếu cùng hạn lô M12-159 và điều kiện Pilot M12-161. Ghim cùng bản khi kiểm quyền, nhật ký, dữ liệu trước và sau, thao tác trên máy xưởng và Admin. M12-220 hiện chỉ có số liệu thử.

| Cổng | Kết luận | Căn cứ cần bổ sung |
|---|---|---|
| G1 · Chức năng | Chưa | Sáu mục qua ca đối chứng và có phiếu xác nhận đúng phạm vi |
| G2 · Liên module | Chưa | Cặp M3 và M12 xác định được từng lô, đơn, quà và nhà phân phối. Có kết quả khi mất nguồn |
| G3 · Quyền | Chưa | Không tự duyệt, kiểm quyền mở tệp, tác động khách và nhật ký. Không lộ thông tin nội bộ qua QR |
| G4 · Dữ liệu | Chưa | Lô lịch sử, tệp chờ, hồ sơ đóng đúng nghiệp vụ, đối chiếu và phục hồi cả dữ liệu lẫn tệp |
| G5 · Triển khai | Chưa | Kiểm đúng bản ghép, ghi SHA, xác minh tương thích và cách lùi an toàn |
| G6 · Vận hành | Chưa | Phân công xử lý thiếu đơn, xung đột hạn hoặc tệp sai đích. Diễn tập chặn và mở lại đúng quyền |
| G7 · Kiểm thử | Chưa | CI đủ trên đúng bản, chạy lại ca lỗi, ghi rõ ca bỏ qua X01, UAT và thiết bị thật |
| G8 · Ngoài mã | Chưa | Chốt vai duyệt, luật liên hệ đơn và lô, ngoại lệ ngày, căn cứ nhiều cỡ và lịch Pilot |

**Việc ngoài mã.** Trước khi nối đơn, Nguyễn Quốc Toàn và Phúc đối chiếu nguồn M3, trình chú Dũng quy tắc xác định đơn và phạm vi lô ngoài. Trước khi chấp nhận nhả cách ly, chú xác nhận vai duyệt. Xưởng và KCS cung cấp tem và phiếu ký trước K08. Toàn kiểm M12, Nguyễn Phát Tài kiểm M3 và thử chéo phần Toàn viết. Các việc cũ về AMIS, trực vận hành, CI, thiết bị, 109 ca và E2E-01 vẫn theo sổ riêng.

---

**Lịch sử đến 16/12.** Các phần sau giữ theo ngày ghi để đối chiếu trạng thái cũ và các gói đang theo dõi. Dùng phần ngày 19/12 cho sáu vấn đề nêu trên.

## Ưu tiên ngày 16/12/2026 · Bằng chứng app xưởng và Admin

**16/12 · Đã sửa mã đồng bộ, chờ nghiệm thu.** [Kết quả theo 21 chức năng](ra-soat/2026-12-16-sua-bang-chung.md). Admin tải và đọc khớp 378/378 tệp ở 63 tổ hợp 1, 5 và 12 tệp. Trong đó 19 đường dựng dữ liệu và lưu tệp để kiểm đọc, T15/T16 tải qua HTTP. Bộ kiểm chọn lọc qua 42 tích hợp, 395 đơn vị máy chủ, 357 app xưởng và 163 Admin. Đã kiểm độc lập ba lỗi sau lượt sửa đầu. GitLab `main` có `c48360a19` lúc 15:26. Máy dùng chung còn `00156babd` lúc 15:27. Chưa chạy 63 ca từ thiết bị, phục hồi kho, CI cùng bản hoặc đầy đủ K08.

**Cần sửa sau rà soát D-m12-228, chưa nghiệm thu.** [Kế hoạch 5 mục, 21 đường nhận, 20 điểm mở rộng và phiếu kiểm](ke-hoach/2026-12-16-bang-chung-app-xuong-admin.md). Nguyễn Quốc Toàn yêu cầu ưu tiên 14 chức năng còn thiếu và kiểm lại 7 đường đã có. Mỗi tệp nhân viên gửi phải mở và dùng được trên đúng hồ sơ Admin mà không cần tải lại.

**Rà ngày 16/12 lúc 14 giờ** · [Kết quả 12 việc](ra-soat/2026-12-16-m12-bc00-bc12.md) · [Đối chiếu từng chức năng](ra-soat/2026-12-16-m12-bc00-bc12-doi-chieu.md). Chưa bàn giao. Ưu tiên sửa T05 duyệt chênh lệch, T06/T07 nối phiếu muộn, T15/T16 dọn ảnh sớm và quyền xem từng hồ sơ. Sau đó kiểm 63 ca và K02–K07. Bốn mục tiếp theo cần thống nhất điều kiện chênh lệch, sửa đích M03/M10/M18/M19, giới hạn kho theo vai và kiểm số liệu nhắc việc. Bảng bậc bên dưới ghi nền trước khi ghép mã.

**Mốc đối chiếu 16/12.** Bản thử `.99` lúc 10 giờ 16 có Admin, app và API cùng `00156babd`, [CI .66 lượt 133 đạt 14/14 trên bản nền](wp/M12-OPS-1512.md). Chưa có bằng chứng nghiệm thu nhiều tệp trên Android và Admin. Giữ bảng H1–H10 tổng trọng số 100, mức **53% là lần chấm toàn M12 ngày 09/12**. Lần này chỉ rà phần bằng chứng, không nâng bậc toàn module. Các số liệu và kế hoạch cũ bên dưới giữ theo ngày ghi.

| Phần được rà | Hạng mục liên quan | Bậc có căn cứ cho phần nền | Khoảng trống và gói xử lý |
|---|---|---|---|
| 1. Đồng bộ đủ mọi tệp | H2–H6 | 30 · Có tải từng tệp và nối một phần, còn chọn gói đầu ở `SyncMobileOperationalEventsHandler.Dispatch.cs:227–230,466–469` | BC00–BC08. Mười bốn đường cần nối đủ, bảy đường cần kiểm lại. Đạt khi 21/21 đúng tệp, quyền và đích. |
| 2. Cấu hình yêu cầu | H1–H3 | 30 · Có phiên bản và 18 loại việc tại `MobileOperationalConfigKeys.cs:14–45` | BC09. Thiếu số lượng, điều kiện và thời điểm áp dụng thống nhất hai giao diện. |
| 3. Thêm 20 điểm | H1–H6 | 0 cho phần mở rộng mới. Có các phiếu gốc tại `formCatalog.ts:27–68` | BC10. Kiểm từng M01–M20, tận dụng tệp và phiếu gốc, giữ luật vệ sinh chỉ ghi nhận. |
| 4. Kho nội bộ | H3, H5, H6, H9 | 20 · Có nguồn tệp, liên kết và quyền đọc tại `EvidenceFileAccess.cs:95–187` | BC11. Thiếu tra cứu xuyên hồ sơ, lọc theo quyền và đếm tệp không trùng. |
| 5. Theo dõi và nhắc | H2, H10 | 10 · Có chuông việc ở `WorkItemsBell.tsx:22–66` | BC12. Thiếu mẫu số gồm cả việc chưa gửi, nhắc có người xử lý và tự đóng. |

### Cổng của phần bằng chứng ngày 16/12

| Cổng | Đánh giá | Bằng chứng để chốt |
|---|---|---|
| G1 · Chức năng | Chưa | BC08 nghiệm thu 14 + 7 đường, BC09–BC12 nghiệm thu riêng cho đủ 5 mục. |
| G2 · Liên module | Không áp dụng cho thay đổi hợp đồng ngoài M12 | Giữ nguyên hợp đồng và QR công khai. Kiểm hồi quy quyền, không tự chia sẻ sang M3/M7. Liên thông app, API và Admin kiểm ở G1 và G7. |
| G3 · Quyền | Chưa | Kiểm cả danh sách, số lượng, mở tệp, lịch sử, giới hạn theo vai và hồ sơ đã ký. |
| G4 · Dữ liệu | Chưa | Thử hàng đợi cũ, nâng dữ liệu rỗng và đang dùng, đối soát lại, phục hồi cơ sở dữ liệu cùng kho tệp có thể giải mã. |
| G5 · Triển khai | Chưa | Cùng mã ứng viên đã kiểm, tương thích hai phiên bản, có phương án lùi không mất tệp. |
| G6 · Vận hành | Chưa | Có người nhận và xử lý cảnh báo, thống kê lỗi, tệp chờ nối, dung lượng, quy trình khôi phục. |
| G7 · Kiểm thử | Chưa | 63 ca cơ sở, các tình huống riêng, kiểm quyền và thử thiết bị thật trên bản mới. |
| G8 · Ngoài mã | Chưa | Xưởng, kho, KCS tham gia trước nghiệm thu. Chú Dũng duyệt các thay đổi nghiệp vụ trước khi áp dụng. |

### Gói và đường găng ngày 16/12

[Phạm vi và điều kiện nghiệm thu từng gói](ke-hoach/2026-12-16-bang-chung-app-xuong-admin.md#7-gói-triển-khai-người-phụ-trách-và-thứ-tự-ghép). Đã ghép 5 mục tại `4b538ffa4`, sửa tại `f1eb8b26e` và `890fe432b`. [Đối chiếu BC08](ra-soat/2026-12-16-bc08-doi-chieu-bang-chung.md) kiểm 21/21 đường đọc trên dữ liệu thử. M12-194 đến M12-205 đều Cần sửa và đã chuyển về Đang làm. GitLab có bản rà, máy thử lúc 14 giờ 02 vẫn ở `00156babd`. Chưa đủ căn cứ mở cổng sản xuất.

| Sóng | Mục tiêu và phụ thuộc | Điều kiện bàn giao | Mức |
|---|---|---|---|
| 1 · BC00–BC03 | Danh mục → biên nhận API → app và Admin. Kiểm đầu tiên T05 nhận chênh lệch và T06 sơ chế. | Nhận đủ, thử lại không trùng, có thể chờ phiếu hoặc chữ ký, không dọn nháp sớm. | BC00 thường, còn lại nguy hiểm |
| 2 · BC04–BC08 | Dùng nền sóng 1 nối 5 việc nguyên liệu, 3 việc sản xuất và ca, 6 việc tem, kho và truy xuất. Kiểm 7 việc còn lại, đối soát dữ liệu cũ. | BC08 có biên bản từng đường, 14/14 và 7/7 trên một bản. Bản tối thiểu bàn giao trước các mục sau. | Nguy hiểm |
| Mở rộng · BC09–BC12 | Sau BC08, cấu hình BC09 và kho BC11 tách phạm vi. BC10 sau BC09. Báo cáo BC12 sau BC09 và BC11. | Đủ M01–M20, kho và báo cáo khớp hồ sơ, kiểm lại đồng bộ. | BC09–BC11 nguy hiểm, BC12 thường, kiểm quyền |

Nguyễn Quốc Toàn điều phối từ bước A chốt yêu cầu. Nhóm M12 trên máy chú Dũng triển khai và kiểm khi được giao. B thử hai giao diện trên môi trường được phép với xưởng, kho và KCS. C nghiệm thu theo phiếu với Nguyễn Quốc Toàn hoặc chủ dự án. D vận hành khi có người trực và đã diễn tập phục hồi. Chưa có hạn mới cho phần này. Các mốc tháng 11 đã qua.

## Mốc chấm toàn module ngày 09/12 và sổ các gói trước

**09/12/2026 11:2x · 53% sẵn sàng (07/12: 53%, 01/12: 48%) · Chạy thật ĐỎ.** Mốc 15/11 và 30/11 đã qua. Từ 07/12 làm rất nhiều mã (96 commit, sóng QT 14 gói theo luật chú, dashboard mới, chip gợi ý, UX app xưởng, CI chuyển sang .66) nhưng **không hạng mục nào lên bậc**: chưa có người xưởng thao tác trên `.99`, cổng bán M12–M3 chưa chạy lại trên cặp mới, và 18 tệp luật còn chờ chú duyệt.

- **Bản đang chạy.** ops-core `main` = `origin` = `196453cd0`, `.99` chạy bản này từ 09/12 11:00 (pipeline .66 #77 rút gọn, 4 container khoẻ, 8 migration 08–09/12 đã áp, seed 01/02/18/20/21/25 đã chạy). Bộ đủ xanh gần nhất là .66 #46 tại `cf3c277ee` (08/12, 13/13 job); 48 commit sau đó chỉ có kiểm cục bộ (governance 1137, unit 11673/11675, integration cổng 426/426, vitest admin 7058, app xưởng 1670, public-trace 426/429).
- **M3 trên `.99`.** Sổ còn ghi `d8fdd64b3` (đọc 07/12 07:43), nhiều khả năng đã là `de1f7ae1d` (M3-025, theo nhật ký tuần Phúc và `lead/viec-giao.md` G-003); chưa đọc lại. Phúc tự chạy 07/12 đơn A1 giữ → huỷ trên `.99` (3.599 → 3.598 → 3.599), thiếu ID phân bổ và SHA M12, lại trước khi M12 đổi luật giữ hàng.
- **Rủi ro mới (09/12 11:00).** M12 nay từ chối `expires_at` quá 24 giờ (422, `ExternalAllocationHoldLimitPolicy.cs:89`), trong khi M3 `.99` đặt `EXTEND_HOLD=PT26H` từ 07/12. Suy từ mã, chưa đọc log `.99`. Hợp đồng `inventory.v1.yaml` vẫn ghi 26 giờ/7 ngày; D-m12-211 cho phiên m12 sửa, chưa làm.
- **Luật chưa duyệt đã lên `.99`.** Sóng QT (D-m12-203) lên `.99` qua D-m12-209/210 khi 18 tệp `docs/quy-tac/` còn CHỜ DUYỆT, trái điều kiện "chỉ vận hành `.99` khi có dòng Chú duyệt" (D-m12-203, `CLAUDE.md` §9). Môi trường là dev/test (D-lead-066) nên đây là rủi ro quy trình, không phải sự cố. Máy chú 09/12 đã ghi "chú chưa duyệt, cả đợt chưa lên .99".

## Hạng mục lõi

Thang: 30 có mã · 50 có kiểm tự động · 75 đã chạy thử trên máy chủ · 90 chủ dự án nghiệm thu theo phiếu · 100 chạy thật. [Thang chung](../../chung/CONG_PRODUCTION.md#1-thang-sẵn-sàng)

| Hạng mục | TL | Bậc | Bằng chứng mới từ 07/12 · điều kiện lên bậc |
|---|---:|---:|---|
| H1 Dữ liệu gốc, công thức, chốt chạy thử | 10 | 50 | Pilot theo máy sấy ±2%, số vận hành có phiên bản (`c0551bb40`, `fcb8c8d2a`, `ff0175ff3`), KQCT chọn máy + ảnh KCS (`4a64cfe4b`). Máy chú 09/12: công thức nền lệch mô tả 3 điểm (nước lọc, nước dừa, mì chính), cả hai chưa phải SOP đã duyệt. **75** khi xưởng chạy Pilot thật trên `.99`; **90** khi chú duyệt KQCT. |
| H2 Kế hoạch mẻ, MRP, lệnh, app xưởng | 15 | 50 | Đợt MRP + dự báo (`2041f2abd`, `38276facf`), app xưởng UX1 (`1bcf49431`), thiết bị ngoại tuyến (`067287b97`). Lên bậc khi ca M12-145 (Trưởng ngày ký FRM-01) và 5 ca Android chạy. |
| H3 QC, quyết toán, phát hành | 10 | 50 | KCS hai người mọi đường, trả dư theo mẻ (`16969cfd9`, `0d5ac1a7b`, `c8de4f916`); cổng V4 tại `08b399267` ĐẠT (integration 426/426, đột biến 10/10). Lên bậc khi người xưởng ký QTM/KCS trên `.99`. |
| H4 Đóng gói chuẩn, QR, bao bì | 10 | 75 | Lõi giữ 75 (26 mẻ đóng gói, 26/26 QR). Phần mới ở 50: NSX theo giờ hoàn tất, QR tự bật, QR thùng, túi combo vào tồn (`4a64cfe4b`, `e0814031d`, `ffe184a7a`). Cần xưởng + KCS đối chiếu tem thật, GTIN, quy cách sau Pilot. |
| H5 Kho, tồn bán được, TPCN | 10 | 75 | Quản lý kinh doanh đọc tồn + giá vốn (`b2cd157a4`, seed 02), hàng thu hồi về cách ly (`16969cfd9`). Cần Lan xác nhận chứng từ và đối chiếu 23/23 với M3 trên cặp mới. |
| H6 Truy xuất, thu hồi, QR công khai | 10 | 50 | Cảnh báo thu hồi đúng lô (`4a64cfe4b`, rà độc lập đạt), khoá SKU quyền riêng. Cần QR túi combo theo lô (TO-08), U08 đúng kiện giao, 5 ca Android. 3 vitest public-trace đỏ do tệp icon PWA đang dở. |
| H7 Cầu nối MISA | 5 | 30 | Hoãn D-m12-002, giữ trọng số để so lần chấm trước. |
| H8 Kết nối M3 | 10 | 50 | Phía M12 qua verifier `359346380`, đã ở `.99`; webhook tồn bật từ 03/12. Phúc chạy A1 giữ/huỷ 07/12 (tự báo, thiếu ID). **75** khi chạy lại A1 + 23 mã có ID trên cặp `196453cd0` × ứng viên M3. |
| H9 Cổng phát hành, bảo mật | 10 | 50 | CI .66: bộ đủ #46 `cf3c277ee` 13/13; deploy-99 qua .66 xanh 3 lần (#33, #75, #77). Thiếu bộ đủ trên `196453cd0`, lịch đêm .66, quét ảnh/SBOM/DAST (`.gitlab-ci.yml:477-519`, ghi NOT YET RUNNABLE), nợ G3. |
| H10 Vận hành, bàn giao xưởng | 10 | 40 | Giám sát 15 phút chạy đều (07/12 đến nay 207 lượt, 198 đạt, 9 lỗi 08/12 13:30–15:47 do tên miền công khai từ máy Lead, có mail). Thiếu Phúc nhận trực, diễn tập quay lui cả bản, tập huấn xưởng. |
| **Tổng** | **100** | **53** | Không hạng mục nào đổi bậc. |

Mở rộng: in tem tại xưởng và MISA thật hoãn; biểu tượng cài trang QR chờ logo thật (D-m12-166, D-m12-239, đã tách bản nháp); WAL/PITR xem lại khi có mẻ thật đều (D-m12-172); SVC-M7, M6, đối soát M9/AMIS theo phạm vi liên module riêng.

## Cổng G1–G8

| Cổng | Trạng thái | Còn thiếu |
|---|---|---|
| G1 Chức năng lõi | Chưa | Mọi hạng mục lõi ≥ 90; hiện cao nhất 75. Mẻ Pilot do người xưởng tự chạy: chưa có, chưa có lịch (D-m12-178). 18 tệp luật chờ chú duyệt + 12 câu. |
| G2 Liên module | Chưa | Giữ hàng nay 24 giờ/lượt, tổng 48 giờ (D-m12-207/208), hợp đồng và M3 còn 26 giờ/7 ngày. Cần ứng viên M3 trên `.99`, cấu hình M3 ≤ 24 giờ, hồ sơ đúng cặp: 23 mã, A1 giữ/nhả có ID, C9 bị chặn, U05/U06/U08/U10, webhook chạm trần, gửi lặp, xuất theo phân bổ. |
| G3 Bảo mật | Chưa | SEC-11 (M12-070 chưa bắt đầu), 3 nợ S3 (D-m12-145), cổng 80/HSTS (Anh Tuấn), quét ảnh/SBOM/DAST trên Linux, giới hạn tần suất tệp công khai, allowlist `/v1` từ /24 về /32 khi Phúc xác nhận IP. |
| G4 Dữ liệu | Chưa | Khôi phục thử 02/12 đạt (221/221 bảng, 6,3 s). Từ đó thêm 8 migration; cần khôi phục thử bản mới nhất. Sao lưu trước deploy có (07:41 55 MB; #77 qua `trien-khai.sh`). |
| G5 Triển khai | Chưa | Đường .66 → `.99` chạy được, có sao lưu và tự về bản trước khi kiểm sức khoẻ hỏng. Thiếu chốt ứng viên chính thức (bộ đủ đúng SHA), diễn tập quay lui, ngoại lệ hợp đồng triển khai với phiên lead. |
| G6 Vận hành | Chưa | Giám sát chạy nhưng lịch phụ thuộc phiên đăng nhập máy Toàn, mail cảnh báo tới 1 người. Phúc chưa nhận trực. |
| G7 Kiểm thử | Chưa | Bộ đủ trên ứng viên; WP-UAT-ME (số 07/12: 16 UI đạt, 1 lỗi, 7 API đạt, 19 một phần, 16 chặn, 50 chưa chạy; E2E-01 dừng ở FRM-20); 5 ca Android; thử tải nghiệp vụ. |
| G8 Ngoài code | Chưa | M12-010 0/11 dòng, 0/3 chữ ký (Khánh, Toàn, chú Dũng). KQCT, số Pilot theo máy sấy, giới hạn cấp đông, GTIN, tem thùng/túi combo, số máy sấy (mô tả 7, danh mục 5). |

## Gói việc đang mở

Không ghi số ngày ước tính (THOI_QUEN 08/12): mỗi gói ghi bắt đầu khi và xong khi.

| WP | Xong khi | Phạm vi ghi, tệp nóng | Mức | Bắt đầu khi | Trạng thái |
|---|---|---|---|---|---|
| [WP-L1-01](wp/WP-L1-01.md) | Chặn bổ sung bằng chứng sau xác minh cả ở màn và máy chủ | Nguồn gốc, kiểm thử | Thường | D-m12-223 | 14/12 · `1bf7d59fd` kiểm cục bộ đạt, chờ thử giao diện bản có sửa |
| [WP-L1-04](wp/WP-L1-04.md) | Gõ lọc được người nhận thiết bị, chỉ có nhân viên đang hoạt động | Bảo dưỡng, ô chọn, kiểm thử | Thường | D-m12-223 | 14/12 · `5d86abb9e` kiểm cục bộ đạt, chờ thử giao diện bản có sửa |
| WP-HD48 (D-m12-211) | `inventory.v1.yaml` và sự kiện trần tổng ghi 24/48 giờ, có `TOTAL_HOLD_CAP_REACHED`, `FINISHED_GOODS_COMBO_BAG`; commit theo đường dẫn; tin Phúc soạn sẵn (giữ ≤ 24 giờ, nhắc giờ 24, đỏ giờ 40). Sổ `WP-NKB.md`, `ra-soat/2026-12-04-m12-m3-nghiem-thu.md` sửa 26 giờ/7 ngày → 24/48. | `ginsengfood-contracts` (khoá `--repo contracts`), sổ m12 | Thường | Ngay (đã duyệt) | XONG code 09/12: contracts `8ca4e92`, ops-core `622622237` (trả `TOTAL_HOLD_CAP_REACHED`, ghim submodule). Tệp gửi Phúc `ra-soat/2026-12-09_giu-hang-24-48-gio_Phuc.md`. Chưa push contracts (chờ Toàn); ops-core chỉ push được sau contracts. |
| WP-YC6 | Sáu mục máy chú ghi "Sửa ngay" 09/12: YC-02 danh mục dược liệu thành ô chọn, YC-04 đơn vị m³ + kỳ ngày nước tưới, YC-07 nút lô trồng trong truy vết (migration), YC-38 cột "% theo gạo", YC-42 dashboard theo ngày/tuần/tháng/năm, YC-43 báo tờ trình đổi số trên Việc cần làm. Mỗi mục có test, ghi vào bảng đối chiếu của chú. | ops-core: Source/Cultivation, Trace, Recipes UI, dashboard `factory-overview`, Việc cần làm | Thường; YC-07 có migration | Ngay; luật mới (nếu có) viết `docs/quy-tac/` trước | XONG code 09/12: `7210473a6` (YC-38/42/43), `17edefa40` (YC-02/04/07, migration `20261209130000`, seed 01 đổi). Chưa lên `.99`, chưa xem bằng trình duyệt. Nguồn: `quan-ly-he-thong/work/doi-chieu-mo-ta-2026-12-09/m12-doi-chieu.md`. |
| WP-QD6 (D-m12-213/215) | QĐ-6: mốc hàng đã duyệt theo lệnh (ngày bán được, số hộp, lý do, lịch sử); màn "Mốc hàng cho bán hàng" có quyền + nhật ký; đường đọc `GET /v1/skus/{skuId}/production-availability` cho M3/M4; luật `docs/quy-tac/moc-lenh-moc-hang.md`; tệp gửi Phúc/Tài. | ops-core: Production, External V1, admin chi tiết lệnh, governance; `ginsengfood-contracts` | Thường; có migration | Sau Sóng 1 | XONG, lên `.99` 10/12: contracts `339af49`+`52a95e1`; ops-core `24a5a16aa`, `153a9c2ad` (migration `20261209150000`, seed 02 đổi), `94ee7bb7d`; pipeline .66 #79, deploy-99 xanh, migration đã áp, seed 02 hai lượt (985 → 988). Chưa xem bằng trình duyệt. |
| [WP-CI](wp/WP-CI.md) | Bộ đủ .66 xanh trên SHA đang chạy `.99`; lịch đêm 01:30 trên .66; quét ảnh/SBOM chạy được trên Linux. | `.gitlab-ci.yml`, GitLab .66 | Thường | Ngay; lịch đêm cần Toàn đồng ý | #46 xanh `cf3c277ee`; `196453cd0` chưa chạy bộ đủ. |
| [WP-UAT-ME](wp/WP-UAT-ME.md) | 109 ca + E2E-01 (A1 qua KQCT, phát hành, kho, truy xuất) chạy lại trên lab ở SHA đang chạy, ghi vai và kết quả. | catalog, sổ UAT, lab; `@bo-kiem-du` | Thường | Sau WP-YC6 hoặc song song nếu không chung khoá DB | Số 07/12 ở bảng G7; chưa chạy lại sau sóng QT. |
| WP-LUAT-CHU | Chú duyệt 18 tệp luật + trả 12 câu (m12.297); HO-SO thêm 5 luật 03–05/12; mục chú từ chối thì lùi bằng Down đã có rào. Báo xưởng chưa dùng các màn luật mới cho tới khi duyệt. | `docs/quy-tac/`, sổ m12; không ghi `quan-ly-he-thong` | Chờ người | Toàn gửi tệp `ra-soat/2026-12-08_luat-cho-duyet_chu-Dung.md` | Bản nháp tin Zalo có ở nhật ký 09/12; chưa thấy đã gửi. |
| [WP-NKB](wp/WP-NKB.md) | Hồ sơ hai sổ đúng cặp: 23/23 mã, A1 giữ → nhả có ID, C9 bị chặn, U05/U06/U08/U10, chạm trần, gửi lặp, xuất theo phân bổ, S13 trên DB thử. | Bằng chứng hai sổ; mã M3 do Phúc | Nguy hiểm ở cổng ghép | Phúc đưa ứng viên `dev` lên `.99` (G-003 trễ từ 05/12) và đổi giữ hàng ≤ 24 giờ | Phía M12 xong. |
| WP-ME2 + WP-NT2 | Xưởng tự chạy mẻ Pilot từ kế hoạch đến FRM-22; KQCT chú duyệt; tập huấn theo vai; M12-010 11/11 dòng, 3 chữ ký; 5 ca Android. | Dữ liệu thật trên `.99`, biên bản | Nguy hiểm | Chú duyệt luật (WP-LUAT-CHU) + xưởng có số liệu, người và máy | 0/11, 0/3. |
| WP-HYP2 / WP-DR | Phúc nhận trực và nhận mail cảnh báo; khôi phục thử bản `196453cd0`; diễn tập quay lui cả bản theo runbook, ghi RTO. | Lịch Windows, `tools/ops/giam-sat*`, lab DR | Nguy hiểm khi đụng DB dùng chung | Sau WP-CI (bản ứng viên chốt) | Khôi phục 02/12 đạt; quay lui chưa diễn tập. |
| WP-TO | Quy cách thùng, combo, tồn mục tiêu đúng quyền và dữ liệu xưởng. | Màn Cấu hình/Thương phẩm, QTM, FRM-29 | Nguy hiểm khi đổi quy cách đang dùng | Sau Pilot; Phúc/Tài cấp lịch sử bán cho TO-09/U12 | M12-146 Bị chặn. |

### Gói đã có bằng chứng (07–09/12)

- **Sóng QT, 14 gói** (D-m12-203/207/208): RAO, NHAP, GIAVON, HOI, QR, THIETBI, MRP, PHIENBAN, NGUON, BS1, BS2, TAILIEU, CHOT, CONG. Cổng Nguy hiểm V4 tại `08b399267` ĐẠT. Lên `.99` ở `196453cd0`. [Cổng](wp/WP-QT-CONG.md) · [Rà lại](ra-soat/2026-12-09-ra-lai-song-qt.md)
- **WP-DASH-A** (`da1924e8d`, `830fcb198`, verifier ĐẠT), **WP-UX123** (`1bcf49431`…`d27e7b997`), **chip gợi ý** 271 ô (`43c54cf5e`), **NSX/tem QR, cảnh báo thu hồi, KQCT Pilot** (D-m12-199–201): đã lên `.99`, chưa ai xem bằng tài khoản thật.
- **WP-CI66** (D-m12-197/198): CI/CD sang .66, #33 deploy xanh, #46 bộ đủ xanh. Còn 14/12 dọn chỗ cũ gitlab.com (khoá `m12-cd-99`, đăng nhập `registry.gitlab.com` trên `.99`, biến CI), mỗi việc đụng `.99` cần Toàn nói.
- Trước 07/12: WP-HDSD-ME, WP-UI-ME, WP-CFG2/TB2/CFG3, WP-48H (nay thay bằng 24/48 giờ), WP-P7T, khôi phục thử 02/12. [Nhật ký 02/12](nhat-ky/2026-12-02.md)

## Đường găng và hai sóng đề xuất

Đường găng không còn ở mã: **chú duyệt luật → xưởng chạy Pilot → ký M12-010**, và **Phúc lên M3 → ca ghép G2**. Mã chỉ cần giữ bản chạy sạch và đóng các mục chú yêu cầu.

1. **Sóng 1 (ngay, không cần người xưởng).** WP-HD48 (hợp đồng 24/48 + tin Phúc) · WP-YC6 (6 mục sửa ngay của chú) · WP-CI (bộ đủ trên `196453cd0`, lịch đêm .66). Song song phía người: Toàn gửi chú tệp luật (m12.297), trả m34.183, nhắn Phúc. Hai coder (WP-HD48 nhỏ do phiên chính làm, WP-YC6 chia backend/frontend), CI chạy trên .66 không giữ máy Lead.
2. **Sóng 2 (khi chú duyệt luật và Phúc lên M3).** WP-NKB ca ghép đúng cặp → WP-UAT-ME chạy lại → WP-ME2 + WP-NT2 buổi xưởng → WP-HYP2/WP-DR trước khi chốt ngày vận hành với chú.

Thao tác ghi trên `.99` đi từng lượt. Lab UAT, khôi phục thử và test có DB dùng `@bo-kiem-du` theo thứ tự.

## Việc ngoài code

| Việc | Ai gỡ | Bắt đầu khi | Trạng thái |
|---|---|---|---|
| Duyệt 18 tệp luật + 12 câu; KQCT; quyết YC-13/14/18/19/23/24/40 | Chú Dũng | Toàn gửi tệp (m12.297) | Chưa gửi (theo sổ). |
| Ứng viên M3 lên `.99`, giữ hàng ≤ 24 giờ, ghim hợp đồng mới, chạy ca ghép có ID | Phúc | Ngay (G-003 trễ 4 ngày) | Chờ. |
| Số Pilot theo máy sấy, giới hạn cấp đông, GTIN, tem thùng/túi combo, số máy sấy, quy trình chiết cao | Xưởng, R&D, Sang, Lan, Khánh | Trước buổi Pilot | Chờ. |
| FRM-01 `DEM-01012027-000001` cho ca M12-145 | Trưởng ngày | Trước buổi Pilot | Chờ ký. |
| Quyền R-BOD và khóa SKU cho tài khoản chú, m12.292 hotline và Zalo trang truy xuất | Nguyễn Quốc Toàn | Trước khi vận hành | Còn chờ. Mục m12.300 riêng đã cấp `DASHBOARD_VIEW` cho ba vai trên máy thử lúc 11h19 ngày [18/12](nhat-ky/2026-12-18.md). |
| Nhận trực + mail cảnh báo; IP ổn định cho allowlist | Phúc | Trước ngày vận hành | Chờ. |
| Cổng 80/HSTS, ngoại lệ hợp đồng triển khai, SEC-11 | Anh Tuấn, phiên lead, Toàn | Trước ngày vận hành | Chờ. |

## Bản tối thiểu

- **Xưởng:** mẻ Pilot do đúng vai thao tác tới nhập kho, theo luật chú đã duyệt; truy xuất đúng lô; biên bản ba chữ ký; người trực và đường phục hồi.
- **Bán qua M3:** thêm hồ sơ WP-NKB đúng cặp (dùng tồn M12, giữ/nhả đúng hai sổ, giữ ≤ 24 giờ). In tem tại xưởng và MISA theo quyết định hoãn.
