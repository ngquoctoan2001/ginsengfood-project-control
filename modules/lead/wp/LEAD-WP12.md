# LEAD-WP12 · Kiểm tình huống bất thường cho bốn sản phẩm

18/12/2026 · Nguyễn Quốc Toàn · [WP11](LEAD-WP11.md) · [Kế hoạch](../ke-hoach/2026-12-17-van-hanh-toan.md)

**Đạt 9/9 mục tại máy cho 4/4 mã.** [Biên bản và bằng chứng](../ra-soat/2026-12-18-wp12-bon-san-pham.md). M3-023, M12-219 và M8-106. Không gộp nhánh, không đẩy, không triển khai hoặc gọi khách và hãng thật.

## Phạm vi và tiêu chí

Bốn mã BeautySAM, BojoSAM, NeuroSAM và PowerSAM. M3 `toandeptrai` tại `dd1dbbdeb`, M12 `main` tại `398df8a13`, hợp đồng `36d42b6`, M8 `main` tại `785fefb8`. Dữ liệu thử riêng. Dùng dịch vụ nghiệp vụ, kiểm theo yêu cầu gửi đi, bản ghi đơn và biến động tồn.

| Mục | Nội dung | Điều kiện cần kiểm |
| --- | --- | --- |
| 1 | Chạy lại WP11 | Đơn lẻ, đơn gộp và hủy đi qua các bản hiện tại |
| 2 | Quà tặng, nhiều dòng cùng mã | Tổng giữ và xuất đúng cả quà, không thu tiền quà |
| 3 | Nhiều người mua hộp cuối | Một người giữ được, tồn không âm |
| 4 | Mất phản hồi và gửi lại | Không giữ hoặc xuất hai lần. Phản hồi sau xuất không khuyên giữ lại |
| 5 | Hủy theo trạng thái | Nhả phần được nhả, giữ đúng sổ với phần đã xuất |
| 6 | Cách ly, thu hồi | Không giao hàng từ lô bị chặn |
| 7 | Tổng đài không bắt máy | Đúng lịch gọi lại, kết quả và hạn, không tự giao |
| 8 | Hãng lỗi, mất phản hồi | Phân biệt từ chối với chưa rõ kết quả, chặn gửi trùng |
| 9 | Đối chiếu cuối ngày | Cộng đơn, dòng hàng, giữ, xuất, nhả, thu hộ và vận đơn từ nguồn độc lập |

## Phân công và kiểm lại

Kho xử lý xung đột giữ cả đơn, tranh tồn và kiểm sau xuất. Tổng đài kiểm lịch trên bộ nhận M8. Phiên chính ghép M3, thử vận đơn và đối chiếu số liệu. Ưu tiên tái hiện lỗi bằng ca kiểm trước khi sửa. Phạm vi mã M12 gồm đầu nhận và bộ xử lý giữ cả đơn, cùng bài kiểm liên quan. Bộ thử và dữ liệu nằm riêng ở `modules/lead/ra-soat/2026-12-18-du-lieu/wp12`, ngoài Git.

## Diễn biến

- Ghim bản ban đầu, khai khóa tệp và chuẩn bị bộ kiểm độc lập. Khóa đồng bộ M12 đang có chủ khác, chờ trước khi chạy kiểm tích hợp M12.
- M8 đã kiểm 32/32 ca ngày và đêm, 16/16 ca biên giờ, 11/11 ca tương thích và 5/5 ca dùng PostgreSQL tách riêng. M3 đạt 358/358 ca lọc không cần cơ sở dữ liệu. M12 tái hiện hai trường hợp trả sai hướng dẫn khi đã xuất, đạt 7/7 sau sửa và 27/27 ca đơn vị. Tích hợp kho còn chờ khóa.
- M3 đã tái hiện 4 lỗi kiểm sau mất phản hồi, sửa cách đọc từng nguồn rồi chạy lại 181/181 ca liên quan và 362/362 ca lọc. M12 đã chặn phát lại phiếu hết hạn cả khi tiến trình nhả chưa chạy. Phát hiện thêm phiếu xuất vẫn cho giao sau khi kho nhập trả, đang kiểm theo đúng bút toán gốc.
- Kiểm tích hợp M12 ban đầu đạt 33/33. M3 đạt thêm 66/66 ca PostgreSQL. Hai lượt quà trùng mã khớp tồn, số lượng đóng và thu hộ. Bốn lượt xoay trạng thái sau khi mất phản hồi rồi nhận 409 khớp 16 nguồn. Cả bốn mã chặn được phiếu đã nhập trả. Đang chạy lại ca có lỗi đọc tệp thử và hai ca có giờ kho lệch giờ mô phỏng của đơn.
- Đã khắc phục lỗi đọc tệp thử và kiểm gia hạn khi M3 và M12 cùng giờ. Tám phiếu được gia hạn đúng nguồn. Cả 17 lượt đóng sổ khớp 80 đơn, 124 dòng và 38 vận đơn mô phỏng. Bốn lỗi nghiệp vụ đã sửa, gồm ba ở M12 và một ở M3.
- M12 bản cuối đạt 354/354 ca đơn vị, 34/34 ca tích hợp. M3-023, M12-219 và M8-106 đã đọc lại ở trạng thái chờ rà soát. Đã dừng máy chủ và cơ sở dữ liệu thử riêng. Chưa kiểm cuộc gọi, vận chuyển hoặc thu tiền thực tế.
