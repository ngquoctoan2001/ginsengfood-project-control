# Sẵn sàng — M7 Video Giờ Vàng

**18/12/2026 · 53,8/100 ước tính · Đỏ cho phát hành.** Bản .63 đủ để người biên tập kiểm nháp có giám sát. Chưa giao tự dựng, tự đăng hay chạy quảng cáo. Mốc gần nhất 25/12 là lịch đề xuất sự kiện của M3 nếu giữ cấu hình 7 ngày. Các mốc 15/11 và 30/11 đã qua.

[Đánh giá sản phẩm M7-271](ra-soat/2026-12-18-san-pham-m7.md) · [Kết quả Chrome, API, kiểm tại máy và CI](ra-soat/2026-12-18-san-pham-m7-kiem.md) · [Thang của dự án](../../chung/CONG_PRODUCTION.md) · [Trạng thái vận hành](TRANG_THAI.md)

## Hạng mục lõi

Bậc theo bằng chứng. 10–40 là đang làm, 50 có mã và kiểm tự động, 75 đã thao tác đạt trên máy thử, 90 có phiếu người nghiệm thu, 100 vận hành thật. Một lần đăng thật dùng video đã có chỉ chứng minh đường gửi riêng. Bậc của từng phần dưới đây không chứng nhận toàn bộ sản phẩm.

| Hạng mục | Trọng số | Bậc | Cơ sở và giới hạn |
|---|---:|---:|---|
| H1 Nền hệ thống, quyền và nhật ký | 11 | 50 | CI #263, API cần phiên trả 401, đã thử người vận hành trên .63. Còn xác nhận các vai và cổng độc lập trên bản chốt. |
| H2 Viết kịch bản và kiểm nội dung | 11 | 75 | Giữ bằng chứng sinh kịch bản trên dev từ 10/12. Có kịch bản thành công trong yêu cầu ngày 18/12. Mẫu giá Tết được chấm riêng ở H10. |
| H3 Duyệt và nhãn video ngắn | 3 | 75 | Giữ bậc theo lần thử 17/11 có nhãn AI và bản đã duyệt được dùng lại ngày 18/12. Chưa có phiếu cho clip mới. |
| H4 Studio tạo video ngắn | 20 | 50 | Mã có làm cảnh, kiểm lời, chuyển động và phụ đề. Còn thiếu lượt sạch trên bản hiện hành, thử sửa đúng một cảnh và xem toàn bộ clip. |
| H5 Gói xuất video ngắn | 10 | 75 | Đã xuất READY trên dev 17 và 25/11. Có video cũ qua M5 theo D-m7-270. Chờ người dùng đối chiếu gói mới, bản duyệt và mã băm. |
| H6 Xu hướng nhập tay | 6 | 50 | Kiểm web đạt. Chrome .63 chưa có nguồn bật hoặc tệp nhập. Chưa chạy trọn từ tệp đến báo cáo và SKU. |
| H8 Lịch phát và tín hiệu M6 | 16 | 50 | Kiểm API lịch và M6 đạt tại máy. D-m7-276 bật lịch trên .63 nhưng chưa có lần phát. Cần chứng cứ M6 đọc và kiểm hai mốc. |
| H9 Liên module và vận hành | 7 | 40 | Đã chứng minh hai đoạn đọc M3 và gửi M5. M2 và thương mại thường còn mô phỏng trên báo cáo .63, chưa thử máy đích. |
| H10a Nhận bản phát hành và lập việc từng SKU | 6 | 75 | Đối chiếu ngày 17–18/12 có 352 việc riêng, 22 SKU và 66 bản soạn. Chỉ chấm bước nhận, phân việc và đọc nháp trên máy thử. |
| H10b Tự làm nội dung theo dịp, duyệt và đăng | 10 | 20 | Trong năm bước, đã thấy nháp và chuông. Còn thiếu dựng thành phẩm tự động, duyệt bản xem và sửa theo phần, nhắc Zalo, nhận đủ kết quả năm kênh. Có bộ dựng ảnh và video cục bộ. |
| **Tổng** | **100** | **53,8** | **Chưa đủ điều kiện nghiệm thu theo luồng.** |

**Cách tính đề xuất trong lần rà này** · Giữ tám trọng số cũ cộng 84 và các bậc ngày 10/12 cho phạm vi cũ. H7 chương trình dài vẫn hoãn theo D-lead-104, D-m7-231. Chuyển 16 điểm cho H10 vì M7-QT-007–009 yêu cầu nội dung sự kiện trước vận hành. Dành 6 điểm cho phần nhận và lập việc, 10 cho phần từ sản xuất đến đăng. Đây là giả định đánh giá, chưa chốt trọng số kỳ báo cáo. Công thức là (4.730 + 6 × 75 + 10 × 20) / 100 = 53,8. Riêng tám mục cũ vẫn là 4.730 / 84 = 56,3. Hai số khác phạm vi. Lịch sử ở Git `9be3a7f:modules/m7/SAN_SANG.md`.

**Phạm vi mở rộng** · Giữ khung 25 + 45 phút và trần SKU đã có mã M7-T01. Chưa nối lại kế hoạch sản xuất dài. Tư liệu Drive theo từng sản phẩm, ảnh web không chữ, thay nền theo dịp thuộc phần cần đối chiếu với chủ sản phẩm. Phần tiếng Anh theo GY-M7-011/012 để theo dõi riêng.

## Cổng G1–G8

| Cổng | Kết luận | Cần đối chiếu trước khi cho chạy |
|---|---|---|
| G1 Chức năng | Chưa đạt | Còn phần dưới 50. Chưa hạng mục trọn vẹn nào đạt 90. |
| G2 Liên module | Chưa đạt | M3 phát hành → M7 duyệt → thành phẩm → M5 năm đích, trả kết quả và Zalo. M6 chưa có bằng chứng kéo trên máy thử. |
| G3 Phân quyền và an toàn | Chưa đủ bằng chứng | Có kiểm quyền, mã băm và chống gửi trùng. Sổ 105 dòng gồm 34 đạt, 65 chờ, 6 cần sửa theo lần chấm cũ. Đối chiếu lại phạm vi trên bản chốt. |
| G4 Dữ liệu | Chưa đủ bằng chứng | Xác nhận nâng cấp từ bản đang chạy và khởi tạo mới trên bản giao. Kiểm đổi giá, hạn cuối, cô lập nội dung thử và dữ liệu bán thật. |
| G5 Triển khai | Chưa đủ bằng chứng | .63 đã chạy, hai phép kiểm sức khỏe đạt. Phụ lục triển khai, máy đích và quay lui cần thử trên bản giao. |
| G6 Vận hành | Chưa đạt | Có cờ dừng và log. Danh sách sai trạng thái 11 yêu cầu lỗi, thiếu bằng chứng cảnh báo và khôi phục khi mất phản hồi. |
| G7 Kiểm thử | Chưa đạt | #263 đầy đủ trên bản trước, #268 chỉ triển khai. 1.367 ca lọc đạt. Còn CI đầy đủ trên bản ứng viên, kiểm tải và phiếu người dùng. |
| G8 Ngoài mã | Chưa đủ bằng chứng | Đúng tư liệu, quyền sử dụng, nội dung, tài khoản và kênh trên máy đích. Cần chốt từng điều kiện với người phụ trách. |

## Hai đợt kiểm đề nghị

**Đợt 1 chờ sửa và kiểm chéo · 19/12** · [WP60, WP62 và WP63 trên .63](ra-soat/2026-12-18-dot-1-bon-san-pham.md) ở `5f7d4936`. Giá theo M3 V1 đã được Nguyễn Quốc Toàn chốt. Đã soạn lại 44 nháp, gồm đủ banner và kịch bản cho BeautySAM, BojoSAM, NeuroSAM và PowerSAM. 22 bài còn số thử, khóa duyệt. Nguyễn Quốc Toàn giao phiên M7 tiếp nhận [!14](ra-soat/2026-12-19-mr14.md) theo D-m7-281. Còn hai lỗi ở lý do đổi hotline và giữ góp ý khi Tải lại gặp lỗi mạng. Chờ đưa bản sửa vào yêu cầu gộp, chạy lại ba vòng trên cùng mã và có kết quả thử chéo. Sau khi gộp, dựng .63, lưu số công ty qua EP-177 và soạn lại 22 bài theo M3. Giữ điểm cũ tới khi kiểm đủ luồng. Flow vẫn chờ.

| Phạm vi | Tiêu chí đạt | Phần cần sửa hoặc kiểm | Phụ thuộc và tình trạng |
|---|---|---|---|
| Đợt 1 · [WP63](wp/M7-WP63.md), H2, H10a | Tự đề xuất không trùng, nhận bản mới đúng hạn, bốn SKU đúng giá, giọng và chân bài | EventProgram, EventFactLines, EventPreparationScreen | Phúc kiểm lịch M3 trước 25/12. Giá đã chốt theo M3. Kiểm chân bài với số chính thức, trình cách đọc khi chênh lệch bằng 0 trước phát hành. |
| Đợt 1 · [WP60](wp/M7-WP60.md), [WP62](wp/M7-WP62.md), H1, H9 | 11 yêu cầu lỗi hiện đúng, nhắc đúng người, ghi chú không mất, không trộn dữ liệu thử | SentenceVideo, ApprovalNotices, màn duyệt | Nhóm mã M7 và Tài kiểm chéo M5. Kênh và giờ phải xác định trước khi đăng. |
| Đợt 2 · [WP61](wp/M7-WP61.md), WP41–42, WP51–52, [WP56–59](wp/), H3–5, H10b | Một clip chuyển động có nguồn và giấy phép, khớp tiếng, kiểm từng cảnh, gói duyệt đúng bản | Studio, event-media, cổng chất lượng | Nguyễn Quốc Toàn xác nhận tài khoản trước khi thử Flow. Kiểm hạn nhạc 20/12. Chưa có lượt mới. |
| Đợt 2 · WP60–63, H9–10 | Năm biên nhận theo kênh, không chi ngoài lựa chọn, chỉ gửi lại kênh thiếu, người nhận xác nhận Zalo | Cổng M5, trạm M3 và lịch gửi | Kiểm sau khi có bản duyệt và kênh cô lập. Phần dùng chung với đợt 1 chạy nối tiếp. |
| Trước giao · WP43, WP45–48, WP50, H1, H6, H8–9 | Thử tệp xu hướng, hợp đồng, lịch, quyền, CI, cảnh báo và máy đích | Kiểm độc lập trên bản chốt | Anh Tuấn và nhóm vận hành xác nhận máy đích. Tài đối chiếu M6. Chú Dũng và Nguyễn Quốc Toàn nghiệm thu theo phiếu. |

**Thứ tự và giới hạn** · A hoàn chỉnh chức năng → B kiểm liên module → C người dùng nghiệm thu → D lên máy đích và kiểm quay lui. Ưu tiên đợt 1 trong bảy ngày trước 25/12. Chưa có ước lượng được bên thực hiện xác nhận cho chuỗi dựng và năm kênh, chưa đủ cơ sở hẹn hoàn tất cả hai đợt trước mốc này. Bảng là đề xuất kiểm, không cấp quyền sửa, đăng bài, mở cờ hoặc chạy dịch vụ.
