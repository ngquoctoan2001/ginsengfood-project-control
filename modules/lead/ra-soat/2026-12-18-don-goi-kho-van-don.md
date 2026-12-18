# Nghiệm thu tại máy từ tạo đơn đến vận đơn cho bốn sản phẩm

18/12/2026 · Nguyễn Quốc Toàn · [WP11](../wp/LEAD-WP11.md) · [Kế hoạch](../ke-hoach/2026-12-17-van-hanh-toan.md) · [Sửa vận đơn nhập ngoài ở WP10](2026-12-18-van-don-nhap-ngoai.md)

**Đạt 4/4 sản phẩm trong hai lượt độc lập tại máy** với đơn COD 24/7, lô nhập ngoài có mã lô và không có mã mẻ. Mỗi lượt có 5 đơn tạo được vận đơn giả lập và 1 đơn hủy đã nhả đủ hàng. Chưa có cuộc gọi hoặc vận đơn thật. Chưa mở bán.

## Số liệu đối chiếu theo đơn

Mỗi lượt khởi tạo lại kho và chạy lại cùng sáu tình huống. Đổi chéo hai hãng để kiểm từng mã trên cả hai tuyến. Các con số trong mỗi dòng áp dụng cho **một lượt**. Tiền thu hộ tính theo giá thử 150.000 đồng mỗi hộp và phí vận chuyển 31.000 đồng mỗi đơn.

| Đơn thử | Hàng | Phím | Đã giữ | Đã xuất | Đã nhả | Hãng lượt A6 | Hãng lượt A7 | Thu hộ mô phỏng |
| --- | --- | --- | ---: | ---: | ---: | --- | --- | ---: |
| 1 | BeautySAM | 1 | 1 | 1 | 0 | GHN | SPX | 181.000 đ |
| 2 | BojoSAM | 1 | 1 | 1 | 0 | GHN | SPX | 181.000 đ |
| 3 | NeuroSAM | 1 | 1 | 1 | 0 | GHN | SPX | 181.000 đ |
| 4 | PowerSAM | 1 | 1 | 1 | 0 | GHN | SPX | 181.000 đ |
| 5 | Bốn mã, mỗi mã một hộp | 1 | 4 | 4 | 0 | SPX | GHN | 631.000 đ |
| 6 | Bốn mã, mỗi mã một hộp | 0 | 4 | 0 | 4 | Không gửi | Không gửi | 0 đ |
| **Tổng mỗi lượt** | | | **12** | **8** | **4** | **5 vận đơn** | **5 vận đơn** | **1.355.000 đ** |

## Trình tự đã kiểm

1. M12 nhập và duyệt 20 hộp mỗi mã. M3 tạo đơn qua dịch vụ đặt hàng và lưu vào PostgreSQL. **Kho giữ hàng ngay khi đặt đơn**, trước khi tổng đài có kết quả. Mỗi dòng đơn liên kết với một phiếu giữ M12 riêng.
2. M3 ghi yêu cầu xác nhận. M8 nhận đúng nội dung đó, tính lịch và lập tác vụ. Phím 1 xác nhận đơn, phím 0 hủy đơn. M3 kiểm lại điều kiện của đơn khi nhận kết quả. Gửi mỗi yêu cầu và mỗi kết quả lần thứ hai vẫn chỉ có một tác vụ và một kết quả được ghi nhận cho từng đơn.
3. Với đơn đồng ý, M12 xác nhận phần giữ rồi lập, duyệt và áp dụng phiếu xuất. M3 đọc trạng thái sau từng bước. Tám dòng đã xuất khớp đúng tám chứng từ và tám bút toán riêng theo mã hàng, nguồn đơn, phiếu giữ và số lượng. Đơn hủy trả đủ bốn hộp, không có phiếu xuất.
4. M3 từ chối 6 lần tạo vận đơn trước khi có kết quả và 5 lần sau khi khách đồng ý nhưng kho chưa xác nhận. Đơn hủy cũng bị chặn trước khi gọi hãng. Luồng thành công lần này tạo vận đơn sau xuất kho. Trạng thái giữ đã xác nhận trước khi xuất được kiểm riêng ở WP10.
5. Đối chiếu dữ liệu gửi hãng, mã vận đơn, số tiền, trạng thái và số lượng từng dòng trong cơ sở dữ liệu. Năm đơn ở trạng thái đã đóng gói (`PACKED`), mỗi đơn đúng một vận đơn. Gửi lại cả năm lệnh tạo đều bị từ chối trước khi phát sinh lần gọi hãng thứ hai. Đơn thứ sáu ở trạng thái đã hủy (`CANCELLED`), không có vận đơn.
6. Mỗi mã còn **18/20 hộp**. Tổng tồn thực và khả dụng đều **72/80 hộp**. Số đang giữ và tạm khóa đều bằng 0. Số tiền ở bảng là yêu cầu thu hộ thử khi tạo vận đơn. Chưa có bàn giao, giao thành công hay đối soát thu tiền.

## Những gì đã sửa khi chạy thử

| Lỗi phát hiện trong bộ kiểm | Cách xử lý và kiểm lại |
| --- | --- |
| Thiếu liên kết địa chỉ và dùng sai loại giao dịch khi tạo đơn | Bổ sung dữ liệu địa chỉ thử. Dùng giao dịch JPA cho dịch vụ tạo đơn và đọc lại các bản ghi từ PostgreSQL. |
| Mẫu cũ gửi `mock-lab-v4` trong khi bộ nhận thử chưa nạp chính sách đó | M8 giữ tác vụ với lý do thiếu chính sách. Đặt hai đầu theo chế độ `M8_RULES` và luật 24/7 V4 trong bộ kiểm. Không thay cờ máy dùng chung. Kết quả chỉ áp dụng với cấu hình đã kiểm. |
| M12 đã nhả kho nhưng bộ kiểm không ghi nhận đủ trạng thái phía M3 | Tác vụ nhả bị chạy ngay trên luồng giao dịch cũ. Chạy sau khi giao dịch hoàn tất trên luồng riêng, đợi tối đa 15 giây rồi kiểm cả hai phía. Cả hai lượt đều có đủ bốn dòng `RELEASED`. |

Hai lượt chốt dùng bộ kiểm lại điều kiện đơn của M3 và có đủ ca chặn sớm. Các lượt dò lỗi trước đó không tính vào kết quả. Không phát hiện lỗi ứng dụng cần sửa thêm trong phạm vi này.

## Bản đã kiểm và giới hạn

| Thành phần | Bằng chứng trên máy | Phần thay thế hoặc chưa đi qua |
| --- | --- | --- |
| M3 | `toandeptrai` tại `496fe72e7` cùng phần sửa WP10 ở máy. PostgreSQL 17 riêng đến V531. Dùng dịch vụ tạo đơn, giữ hàng, ghi yêu cầu, nhận kết quả, đối chiếu kho và tạo vận đơn. | Dữ liệu danh mục, giá, địa chỉ, điều kiện mua và một số dịch vụ phụ được dựng sẵn. Không chạy giao diện hoặc toàn bộ tiến trình nền. |
| M8 | Mã tại `02e1aa6b`. Dùng bộ tiếp nhận, tính lịch, chuẩn hóa kết quả và tạo nội dung phản hồi. | Dùng kho tác vụ trong bộ nhớ, đồng hồ và phím mô phỏng. Chuyển nội dung giữa tiến trình tại máy, chưa kiểm đường truyền, chữ ký, thiết bị và cước. |
| M12 | Bản thư viện WP10 tại `edaae38e7` cùng thay đổi tại máy. TestServer với PostgreSQL riêng, tài khoản kiểm thử có quyền đọc tồn và xử lý phiếu, bật tự nhả trong bộ kiểm. | Gọi HTTP qua bộ chuyển tại máy. Mỗi lượt có 90 yêu cầu thành công, gồm 55 đường dẫn bắt đầu bằng `/v1/` và 35 yêu cầu điều khiển hoặc đối chiếu. Chưa xác nhận quyền triển khai thực tế. |
| GHN và SPX | Ghi nhận dữ liệu yêu cầu và tạo mã vận đơn mô phỏng, rồi kiểm các dòng hàng lưu ở M3. | Chưa gọi hệ thống hãng hoặc in nhãn thật. |

Kết quả gắn với các bản đã nêu. Nhánh M8 và M12 đã có thêm thay đổi trong lúc chạy. Khi được phép kiểm bản chung, cần ghim phiên bản, so cấu hình luật gọi, quyền theo lô và tự nhả, rồi kiểm gửi lại qua đường truyền của từng hệ thống.

## Bằng chứng và bàn giao

- Thư mục riêng tại máy nằm ở `modules/lead/ra-soat/2026-12-18-du-lieu/wp11`. Mở `evidence/nghiem-thu-4-san-pham.csv` để xem từng đơn. Chạy `python verify.py` từ thư mục này để đối chiếu lại bản ghi đã lưu mà không gọi dịch vụ.
- A6 dùng `a6-postgres.csv`, `accept-175.json`, `journey-175.txt` và phản hồi kho 0176–0265. A7 dùng `a7-postgres.csv`, `accept-265.json`, `journey-265.txt` và phản hồi 0266–0355. Mã kiểm tra tệp nằm trong `evidence/wp11.sha256`.
- Đã đóng cơ sở dữ liệu thử và bộ nhận M12. Đã ghi và đọc lại M3-023, M12-212 và M8-103 ở trạng thái chờ rà soát. Chỉ lưu tài liệu vào lịch sử Project Control tại máy. Không đẩy mã, không triển khai.
