# Nghiệm thu tạo vận đơn hàng nhập ngoài không có mã mẻ

18/12/2026 · Nguyễn Quốc Toàn · [WP10](../wp/LEAD-WP10.md) · [Kế hoạch](../ke-hoach/2026-12-17-van-hanh-toan.md) · [Ca bị chặn ngày 17/12](2026-12-17-kiem-tai-may-2-1-3-4.md)

**Đạt 4/4 sản phẩm ở phạm vi tạo vận đơn tại máy.** Lô đã được xác nhận giữ hoặc đã xuất bán vẫn giao được khi không còn hộp bán tự do. M3 từ chối nếu thiếu bằng chứng đúng lô hoặc lô bị chặn, kể cả khi một lô khác của cùng mã còn bán được. Chưa mở bán.

## Kết quả theo sản phẩm

Mỗi cột kênh kiểm hai trạng thái của M12. Mỗi trạng thái là một kịch bản riêng. NPP là nhà phân phối. Hai hãng đều được giả lập.

| Sản phẩm | NPP qua GHN | Bán lẻ qua GHN | Bán lẻ qua SPX | Tạo thành công | Chặn trước gửi | Chặn khi thử lại sau mất phản hồi | Chặn lặp |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BeautySAM | 2/2 | 2/2 | 2/2 | 6/6 | 72 | 1 | 6 |
| BojoSAM | 2/2 | 2/2 | 2/2 | 6/6 | 72 | 1 | 6 |
| NeuroSAM | 2/2 | 2/2 | 2/2 | 6/6 | 72 | 1 | 6 |
| PowerSAM | 2/2 | 2/2 | 2/2 | 6/6 | 72 | 1 | 6 |
| **Cộng** | **8/8** | **8/8** | **8/8** | **24/24** | **288** | **4** | **24** |

- 8 ca NPP dùng dịch vụ tạo vận đơn, giao dịch và kho dữ liệu PostgreSQL của M3. Hai bộ dữ liệu riêng đều có bốn vận đơn ở trạng thái `CREATED`, mỗi đơn đúng một lần tạo trên sổ. Với bốn ca đã xuất, hãng giả nhận lần đầu nhưng trả kết quả chưa rõ. Khi bị khóa, thao tác gửi lại không chạm hãng. Khi đủ điều kiện, M3 gửi cùng mã đơn ban đầu. Do đó có 28 lần gọi hãng giả cho 24 ca thành công.
- 16 ca bán lẻ dùng dịch vụ tạo vận đơn và đóng gói của M3. Sổ phân bổ đọc từ PostgreSQL, đơn và vận đơn lưu trong bộ nhớ khi kiểm thử. Kiểm đúng kho và dòng hàng, chuyển đơn sang `PACKED`, có mã theo dõi và không tạo thêm bản ghi khi bấm lại.
- 288 lượt từ chối trước gửi gồm 8 × 20 ở NPP và 16 × 8 ở bán lẻ. Hai kênh cùng kiểm lô bị khóa, hết hạn, lô không hoạt động khi lô khác còn bán được, ba đầu đọc trả 403, thiếu chứng cứ và bị từ chối giao. NPP kiểm thêm việc thay riêng phản hồi phân bổ, đổi mã hàng, số dư, hạn, kiểu dữ liệu, nguồn, trạng thái, số phiếu và số lượng. Các lượt chặn không phát sinh yêu cầu đến hãng.

## Nguyên nhân và cách sửa

1. M12 quản lý hàng nhập ngoài bằng lô nhà sản xuất. M3 trước đây cần mã mẻ sản xuất để tra khóa. Thiếu mã này làm lô hợp lệ cũng bị từ chối. Khi toàn bộ lô đã giữ, số lượng bị khóa có thể bằng 0 cả lúc kho đang cấm bán.
2. M12 trả thêm `external_lot_delivery` trên dòng phân bổ hàng ngoài khi chính chủ tra theo `sourceObjectId`. M12 đối chiếu kho, vị trí, lô, hạn, trạng thái hàng, khóa bán, giữ chất lượng và lượng đã giữ. Với hàng đã xuất, cần chứng từ xuất bán đã áp dụng cùng bút toán đúng phiếu, đúng lô và lượng. Lô đã xuất hộp cuối được phép hết tồn nếu các kiểm tra còn lại đều đạt.
3. M3 so thông tin đó với sổ giữ của đúng kênh và dòng tồn theo `stock_balance_id`. Mã lô đơn lẻ không đủ để cho giao. Hết hạn tính theo ngày Việt Nam. M3 dừng yêu cầu nếu một dòng hàng thiếu căn cứ, dữ liệu mâu thuẫn, quyền bị từ chối hoặc lô bị khóa.
4. Hai API cùng dùng tên `available_quantity` với nghĩa khác nhau. Khi giữ hộp cuối, kiểm theo SKU trả 1 hộp vật lý, số bán được bằng 0. Trang tồn theo lô trả 0 hộp tự do và 1 hộp giữ. Đã tái hiện và sửa cả lỗi hiểu hai số này giống nhau và lỗi lọt trường hợp tồn 8 nhưng chỉ giải thích được 7. M3 chỉ xem xét giao phần đã giữ khi có đầy đủ xác nhận. Không thay kết luận bán cho đơn mới, không gán mẻ giả, không mở ngoại lệ theo tên sản phẩm. Hàng sản xuất vẫn phải kiểm mẻ.

## Bằng chứng và giới hạn

- Đối chiếu mã, định danh và đơn vị hộp với bốn hồ sơ `TPCN/*SAM` trên M3. M12 chạy API trong tiến trình kiểm thử với PostgreSQL riêng và tài khoản thử. Mỗi kênh có bốn mã, mỗi mã năm trạng thái và ba phản hồi gồm phân bổ, tồn theo lô, kiểm khả năng bán. Tổng cộng 120 phản hồi. Cả 40 dòng phân bổ đúng lược đồ, khớp định danh nguồn, số dư và mã kiểm toàn vẹn SHA-256 của M12.
- Khi chạy lần đầu, bộ dữ liệu kiểm thiếu lý do chuyển cách ly nên lần nhập lô thứ hai sau thu hồi trả 500. Đã bổ sung hai mã chuẩn `QUARANTINE_MOVE` và `QUARANTINE_RELEASE` vào riêng DB thử. Cả hai lô đều nhập qua API. Lô đối chứng vào cách ly, được yêu cầu nhả, người khác duyệt và áp dụng. Khi lô đối chứng bán được, M12 vẫn từ chối giao lô đã phân bổ bị ngừng. Ca hết hạn, đóng hồ sơ thử và ngừng lô dùng dữ liệu dựng trong DB riêng.
- M3 đọc lại các phản hồi HTTP qua lớp giao tiếp thật với đường truyền giả lập. Dữ liệu đơn và sổ phân bổ M3 được dựng theo định danh M12. Kiểm từ bước tạo vận đơn. Chưa kiểm cả hành trình tạo đơn, tổng đài, đồng bộ giữ kho và gọi hãng qua mạng trong một lượt trên cùng bản triển khai.
- 326/326 ca JUnit M3 trên Java 21 đạt, gồm 58 ca hồi quy WP09. Hai ca tích hợp M12 ở mã nguồn và tám ca ghép dữ liệu bốn sản phẩm đạt. M12 kiểm thêm 19/19 ca hồi quy đều đạt. Ca SQL báo cáo tồn giữ cần chạy lại với tệp dự án và SQL gốc trong thư mục tạm. Tổng cộng 29 ca M12 riêng biệt. Cả 10 bộ hợp đồng x03b đạt. Các số này tách riêng với 24 kịch bản vận đơn.
- M3 `toandeptrai` nền `a7ed79dc5`, DB thử đến V530. M12 `main` ghi nhận `9862bd6ed` khi đối chiếu. Hợp đồng `main` nền `1a68cf71c`. Các thay đổi WP10 nằm ở tệp cục bộ ngoài những mốc này. Đã lưu mã kiểm của 18 tệp M3, 4 tệp M12 và 5 tệp hợp đồng. Không gộp thêm nhánh, không đổi liên kết phiên bản hợp đồng, không đẩy mã, không triển khai.
- Bằng chứng giữ tại máy dưới `2026-12-18-du-lieu/wp10/`. Dùng `python build.py` để biên dịch lớp Java vào thư mục tạm, rồi chạy `node check.mjs`, `python snapshot.py`, `python regression.py`, `python run.py` và `python accept.py` với lớp Java thử đã biên dịch và bộ phản hồi đồng nhất. Xem `evidence/nghiem-thu-4-san-pham.csv`, `bridge.txt`, `m3-tests.txt`, `manifest.txt` và `code.sha256`. Không đưa dữ liệu thử, thông tin người nhận hoặc nội dung trao đổi nội bộ vào Git.

Hai lượt đều cho cùng 24 dòng kết quả, dù bộ cuối đã thay toàn bộ 120 phản hồi. Để đối chiếu lại tại máy, dùng 16 ký tự đầu của SHA-256 theo bảng sau.

| Tệp | Dấu kiểm |
| --- | --- |
| `code.sha256` | `359D8C7C5820DB34` |
| `manifest.txt` | `52F4AACF6A50774F` |
| `m3-tests.txt` | `ACAF970182AB1E06` |
| `bridge.txt` | `47991C7BD1004671` |
| `nghiem-thu-4-san-pham.csv` | `D49ADC7AD85AE46D` |

## Trước khi vận hành

M3-353 và M12-211 đang chờ rà soát. Cần ghim cùng bản hợp đồng có trường mới, kiểm đúng tài khoản tích hợp và quyền xem phân bổ, xem số dư, kiểm bán tại kho đích. Xác nhận cờ giữ kho, cổng giao hàng và đọc tồn theo lô. Khi được phép, kiểm trên bản chung với hãng thử, gồm khóa sau khi giữ, gửi lại sau mất phản hồi và chặn tạo trùng. Phiên này không gọi hãng thật hoặc truy cập máy thử.
