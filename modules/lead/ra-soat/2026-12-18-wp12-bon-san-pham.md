# WP12 · Kiểm đơn hàng có quà, thiếu tồn, mất kết nối, hủy và thu hồi

18/12/2026 · Nguyễn Quốc Toàn · [Phiếu WP12](../wp/LEAD-WP12.md) · [Kết quả trước đó](2026-12-18-don-goi-kho-van-don.md) · [Kế hoạch](../ke-hoach/2026-12-17-van-hanh-toan.md)

**Đạt 9/9 mục tại máy, 4/4 sản phẩm.** Bốn mã BeautySAM, BojoSAM, NeuroSAM và PowerSAM dùng lô nhập ngoài có mã lô, không có mã mẻ.

## Kết quả từng phần

| Mục | Nghiệm thu tại máy | Kết quả quan sát |
| --- | --- | --- |
| 1. Chạy lại WP11 | Đạt 4/4 mã | Hai lượt đổi chéo GHN và SPX. Mỗi lượt có 4 đơn lẻ và 1 đơn gộp đóng gói, 1 đơn gộp hủy. Xuất 8 hộp, nhả 4 hộp, còn 72 hộp. Thu hộ trên vận đơn là 1.355.000 đồng mỗi lượt. |
| 2. Quà tặng cùng mã | Đạt 4/4 mã | Mỗi đơn lẻ mua 2 tặng 1, kho giữ và xuất 3 hộp theo một phiếu, đóng đủ hai dòng, thu hộ 331.000 đồng. Cả lượt có thêm hai đơn gộp như mục 1. Xuất 16 hộp, nhả 4 hộp, còn 64 hộp. Thu hộ 1.955.000 đồng mỗi lượt. |
| 3. Tranh hộp cuối | Đạt 4/4 mã | Mỗi mã thử ở kho riêng với 1 hộp. Ba yêu cầu giữ đồng thời qua HTTP của M12, chỉ một yêu cầu thành công. Gửi lại giữ nguyên phiếu, xuất một lần, tồn khả dụng về 0. |
| 4. Gửi lại khi mất kết quả | Đạt 4/4 mã | Giả lập mất phản hồi sau khi ghi kho ở 12 đơn. Gửi lại một lần cùng khóa và nội dung. Cả 10 đơn đã xuất đều được báo đúng lý do khi gửi lại. Một bài riêng xoay 4 trạng thái qua từng mã, khớp cả 16 dòng sau lỗi 504 rồi 409. |
| 5. Hủy | Đạt 4/4 mã | Hủy bằng phím 0 khi gọi lại, hủy sau khi khách xác nhận, hủy khi kho đã xác nhận, hủy sau xuất và nhập trả. Gọi hủy lần hai không gây thêm biến động. Sau khi đã đóng gói, cả 38 yêu cầu hủy trực tiếp đều bị từ chối. |
| 6. Cách ly và thu hồi | Đạt 4/4 mã | Chặn cả 10 lần giao từ lô cách ly, gỡ cách ly mới tiếp tục. Bốn đơn bị thu hồi sau khi xuất đều dừng trước khi gọi hãng. |
| 7. Không nghe, gọi lại, hết giờ | Đạt 4/4 mã | Bấm 1 ở lần gọi lại thì xác nhận, bấm 0 thì hủy. Tám đơn không nghe hoặc hết cửa gọi chờ nhân viên, mỗi đơn một kết quả, không tự giao. Kiểm hạn trước và sau trên cùng phiếu kho. |
| 8. Lỗi hãng | Đạt 4/4 mã | 10 lần mất phản hồi tạo vận đơn được khôi phục bằng sự kiện khớp đơn. Bỏ qua sự kiện sai đơn và sự kiện lặp. 8 đơn bị từ chối vẫn chưa có vận đơn. 8 đơn thử lại sau khi bỏ lỗi mô phỏng chỉ sinh một vận đơn mỗi đơn. |
| 9. Đối chiếu | Đạt 4/4 mã | Đối chiếu 17 lượt độc lập, 80 đơn và 124 dòng hàng. Đọc bản ghi PostgreSQL của M3 và so với từng nguồn giữ, số lượng, phiếu xuất, bút toán, tồn, hàng trả của M12 và số thu hộ trên từng vận đơn. |

Trên cả 17 lượt, hệ thống chặn đủ 150 lần thử tạo vận đơn quá sớm. Mỗi mã có 17 đơn lẻ, gồm 8 đơn có vận đơn, 4 đơn hủy, 2 đơn chờ nhân viên và 3 đơn đã xuất đang dừng giao. Bốn mã cùng xuất hiện trên 12 đơn gộp. Chỉ tính mỗi đơn gộp một lần, gồm 6 đơn có vận đơn và 6 đơn hủy. Các lượt tranh hộp cuối và 16 dòng xoay trạng thái được báo riêng, không tính vào 80 đơn.

| Trạng thái cuối của đơn thử | Số đơn | Cách xử lý |
| --- | ---: | --- |
| Đã đóng gói và có vận đơn | 38 | GHN 19, SPX 19. Chưa giao cho khách hay thu tiền. |
| Đã hủy | 22 | 18 đơn chưa xuất, 4 đơn đã có phiếu nhập trả sau xuất. |
| Chờ nhân viên | 8 | Giữ hàng, chưa được giao. |
| Đã xuất, chưa có vận đơn | 12 | 8 đơn hãng từ chối, 4 đơn bị thu hồi. Hàng vẫn ở ngoài tồn khả dụng. Nếu nhận lại hàng, kho phải lập chứng từ nhập trả. |

## Bốn lỗi đã sửa và kiểm lại

| Trường hợp | Nguyên nhân | Thay đổi |
| --- | --- | --- |
| Giữ cả đơn sau khi kho xuất | M12 chỉ biết cả danh sách còn giữ hay không. Gặp dòng đã nhả trước thì bỏ qua dòng đã xuất ở phía sau. | Đọc từng nguồn của đúng chủ phiếu, trả 409 và chỉ ra đúng dòng `ALLOCATION_ALREADY_ISSUED`. Dòng đã xuất không được giữ lại với khóa khác. |
| Giữ đã hết hạn | M12 vẫn trả kết quả cũ nếu tác vụ thu dọn chưa chạy. | Khi phát lại, kiểm thời điểm hết hạn hiện tại của phần đang giữ. Không loại nhầm phần đã gia hạn hoặc đã xác nhận. Giữ nguyên kết quả tra cứu lịch sử. |
| Mất phản hồi rồi nhận 409 | M3 làm mất dấu hiệu lần gửi trước có thể đã thành công. Dòng vắng tên trong phản hồi có thể bị ghi là đã nhả. | Giữ thông tin lần gửi trước. Đọc lại đúng nguồn khi có xung đột. Tôn trọng phiếu đã xuất và phiếu kho đã xác nhận. Dòng còn giữ hoặc chưa đủ chứng cứ đi qua bước nhả và đối chiếu. |
| Hàng nhập trả | M12 chỉ đối chiếu phiếu xuất ban đầu và chưa xét bút toán đảo. | Kiểm đúng bút toán gốc. Chặn dùng lại bằng chứng giao của phiếu đã có giao dịch đảo được áp dụng, kể cả khi chỉ trả một phần. |

## Cách đọc số liệu

- Mỗi lượt kiểm đơn bắt đầu với 20 hộp mỗi mã. Đọc số đơn và mã vận đơn giả trong phạm vi từng lượt vì cơ sở dữ liệu được tạo lại. Dùng mã đơn và phiếu thử. Không cộng tồn hoặc thu hộ của các lượt độc lập thành doanh số.
- Tồn cuối bằng tồn đầu trừ lượng đã xuất cộng lượng kho đã nhập trả. Tồn khả dụng còn phải trừ phần đang giữ và tạm khóa. Kho đã xuất vẫn giữ lịch sử xuất kể cả sau khi nhận trả.
- Ngày thử dùng giá 150.000 đồng mỗi hộp, phí giao 31.000 đồng mỗi đơn. Chỉ cộng tiền thu hộ cho vận đơn tạo thành công, mỗi đơn một lần. Đơn có quà giữ cả hộp tặng, không thu tiền hộp đó.
- Hủy trước khi kho xác nhận thì M3 tự nhả. Sau khi kho xác nhận, chính kho nhả phần chưa xuất. Khi kho chủ động nhả, M12 ghi `RELEASED` và M3 ghi `EXPIRED` khi đối chiếu phiếu đã kết thúc. Sau khi xuất, kho cần chứng từ trả hàng. [Quy tắc xử lý đơn hủy](../../m12/wp/WP-NKB.md).
- Hết thời gian gọi M8 và hết hạn giữ hàng là hai mốc khác nhau. Theo luật 24/7 đang kiểm, M3 chuyển đơn chưa có quyết định sang chờ nhân viên. Số lần gọi còn phụ thuộc thời gian cho phép. Với cấu hình đã kiểm, đơn đặt lúc 21 giờ 07 phút 59 giây kịp một cuộc, đơn đặt lúc 21 giờ 08 phút được xếp gọi lúc 8 giờ sáng hôm sau.

## Kiểm lại sau sửa

| Hệ thống | Kết quả tại máy |
| --- | --- |
| M3 | 362/362 ca chọn lọc và 66/66 ca PostgreSQL. Bốn ca tái hiện sai lệch sau mất phản hồi đều đạt sau sửa. |
| M12 | 354/354 ca đơn vị và 34/34 ca tích hợp có PostgreSQL trên các thư viện cuối. Bộ tích hợp có ca trả một phần, gửi lại khi đã xuất, hết hạn và tranh hộp cuối. |
| M8 | 32/32 ca ngày và đêm, 16/16 ca biên giờ, 11/11 ca tương thích, 5/5 ca PostgreSQL. Không sửa mã ứng dụng M8. |

M3-023, M12-219 và M8-106 đã ghi kết quả và đọc lại ở trạng thái chờ rà soát. Hai phần sửa M3 và M12 còn ở máy. Chưa đẩy mã, gộp nhánh hoặc triển khai WP12.

## Phạm vi kiểm

M3 `dd1dbbdeb` và M12 `398df8a13` cùng thay đổi WP12 tại máy. Hợp đồng `36d42b6`. M8 `785fefb8`. Phần kiểm xuyên suốt dùng dịch vụ tạo đơn M3 và PostgreSQL 17, luật gọi 24/7 V4 của M8, M12 qua HTTP trong TestServer với PostgreSQL riêng. Máy chuyển nội dung yêu cầu và kết quả giữa các tiến trình thử. Dữ liệu khách, giá, điều kiện tặng quà, nhà mạng, phím bấm và hai hãng vận chuyển đều mô phỏng. Bộ kiểm lịch M8 có lượt riêng trên PostgreSQL 16.

Chưa kiểm giao diện trọn luồng, đường truyền và xác thực giữa máy chủ, điều kiện kinh doanh đang bật, cuộc gọi, bàn giao bưu kiện hoặc thu tiền thật. Không dùng kết quả này để kết luận đã sẵn sàng mở bán.

## Bằng chứng tại máy

Trong `modules/lead/ra-soat/2026-12-18-du-lieu/wp12`, dữ liệu các lần thử chuẩn bị nằm riêng trong `pilot` và không tính vào nghiệm thu.

- `evidence/wp12-don.csv` liệt kê từng đơn. `evidence/wp12-doi-chieu.csv` tách số hộp xuất, nhả, còn giữ, nhập trả, tồn cuối, hàng đã xuất chưa giao và tiền thu hộ từng lượt. `evidence/wp12-san-pham.csv` tách đơn lẻ từng mã khỏi đơn gộp chung.
- `orders.sql`, `verify.py`, `mixed.py` và `audit.py` là truy vấn và các bước đối chiếu. Danh sách lượt được tính nằm trong `final.txt`. Lượt xoay 16 dòng ở `a07`. Hai danh mục tệp và mã kiểm tra SHA-256 nằm trong `evidence/wp12.sha256` và `evidence/wp12-audit.sha256`.
- `evidence/suite-unit.txt`, `evidence/suite-pg.txt` và `evidence/m3-source.sha256` ghi bộ kiểm M3 và bản mã. Trong `kho` có kết quả kiểm M12, mã kiểm tra của 9 tệp nguồn và các thư viện đã dùng. Trong `goi` có bảng 32 tình huống, các mốc giờ và kết quả PostgreSQL của M8.
- Lượt `a02` có lỗi đọc tệp của công cụ thử. Đã tái hiện khóa tệp 250 mili giây, sửa để chỉ thử đọc lại trước khi chuyển lệnh và kiểm lại bằng lượt `b02`. Không lặp lệnh ghi kho. Dấu vết ở `evidence/bridge-probe.txt`.
- Hai lượt `a11` và `a12` đặt riêng đồng hồ đơn hàng chạy trước 25 giờ. Kho từ chối cả 8 yêu cầu vượt hạn với mã `EXPIRES_AT_LIMIT_EXCEEDED`. M3 không giao. Hai lượt này bị loại khỏi 80 đơn. Lượt thay thế `b11` và `b12` bắt đầu đồng hồ đơn và tổng đài sớm 20 phút, sau đó kiểm gia hạn khi đồng hồ đơn và đồng hồ kho cùng giờ. Chưa kiểm việc gia hạn qua 25 giờ theo thời gian thực.
