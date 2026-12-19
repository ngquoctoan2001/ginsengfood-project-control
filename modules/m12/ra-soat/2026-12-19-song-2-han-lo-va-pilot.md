# Sóng 2 · Hạn lô cháo và căn cứ duyệt Pilot

Ngày 19/12/2026 · Nguyễn Quốc Toàn · [Kế hoạch sáu vấn đề](../ke-hoach/2026-12-19-sau-van-de-truoc-phat-hanh.md) · [Sóng 1](2026-12-19-song-1-truoc-phat-hanh.md)

## Kết quả và giới hạn

**964/964 ca chọn lọc đạt tại máy.** Đã sửa cách dùng hạn trên tem ở `5be4ee554` và đối chiếu Pilot ở `54e3f019c`, `4ffffb830`. Còn nghiệm thu vận hành và các quyết định cuối báo cáo.

Phạm vi gồm [M12-159](../wp/WP-NSX-TEM-QR.md) và [M12-161](../wp/WP-KQCT-PILOT.md). Dùng checkout chính `main`, nền `9bc47ed7d`. Bản biên dịch kiểm riêng dùng đúng phiên bản nền cho các tệp C# đang sửa dở ngoài gói. Không tác động cơ sở dữ liệu dùng chung, không thay cờ, không đẩy mã, không chạy CI hay triển khai.

## Đối chứng ngày 19/12

Trên nền trước sửa, 6 trong 11 tình huống sai. Ngày trong bảng dịch một ngày so với [lần kiểm ngày 18/12](2026-12-18-audit-m12-kiem-tra-lai.md) vì tình huống dùng mốc tương đối. Mỗi mẻ có 5 đơn vị khả dụng, thử giữ 1.

| Ca | Hạn trên tem | Cấu hình sau in | Hạn kho trả trước sửa | Kết quả giữ trước sửa |
| --- | --- | --- | --- | --- |
| H1 | 19/12 | 10 ngày | 19/12 | 201 |
| H2 | 19/12 | 10 ngày | 18/12 | 409, chặn sớm |
| H3 | 18/12 | 10 ngày | 17/12 | 409, ngày gửi sai |
| H4 | 18/12 | 20 ngày | 27/12 | 201, lọt lô quá hạn |
| H5 | 22/12 | 5 ngày | 16/12 | 409, chặn sớm |
| H6 | 18/12 | 10 ngày | 18/12 | 409 |

Với Pilot, đối chứng cũ giả lập nguồn phiếu. Cả đề nghị 194–196 kg từ một cỡ 195 và đề nghị 195 kg từ lệnh 196 đều tạo được yêu cầu và đưa công thức lên chính thức trong cơ sở dữ liệu thử. Bộ mới dùng lệnh, mẻ, phiếu và xác nhận theo vai trong PostgreSQL để kiểm lại qua HTTP. Các dữ liệu dựng phục vụ kiểm thử, chưa có chữ ký xưởng trên mẻ thật.

## M12-159 · Hạn dùng của lô cháo

Kho đọc theo nhóm lô, ưu tiên chứng từ in theo thứ tự đã dùng khi in lại. Nếu chưa có bản in, xét lệnh in đã ghi nguồn ngày và cặp ngày hợp lệ trên FRM-18/19 đã xác nhận. Phiếu nháp không làm căn cứ. Phần in lại tiếp tục đối chiếu ngày hoàn tất khi có mốc thực tế. Không thêm cột hoặc viết lại hồ sơ. Giữ riêng luật hạn của thành phẩm nhập ngoài.

- H1, H2 và H5 giữ 1 thành công với HTTP 201. H3, H4 và H6 nhận HTTP 409, còn nguyên 5 khả dụng và 0 giữ. Cả 6 ca khớp ngày QR với hạn trong dữ liệu kho trả web. Trạng thái theo mẻ, tổng sản phẩm và kết quả giữ khớp điều kiện còn hạn.
- Giữ 1/5 hoặc 5/5 lúc 23 giờ 59 phút 59 giây Việt Nam. Từ 0h hôm sau, xác nhận hoặc xuất theo phiếu đã xác nhận đều bị chặn dù phiếu giữ còn hiệu lực. Nhả trả đúng lượng. In lại qua API giữ nguyên ngày khi cấu hình giảm từ 10 xuống 5. Máy in mô phỏng, xác nhận in thủ công trong bài kiểm.
- Thẻ truy xuất xưởng trả cặp ngày trên tem. Tổng quan tính lô cận hạn ở 30 ngày và không tính khi còn 31 ngày. Đo trực tiếp bằng bộ đếm câu lệnh của EF Core, 1 truy vấn cho lô có tem và 2 cho nhóm 100 mã gồm 1 lô có tem và 99 mã không có dữ liệu. Đây là kiểm số truy vấn, chưa đo tải diện rộng.
- Trước khi in, FRM-18 nháp chưa cố định ngày. Phiếu đã xác nhận giữ NSX 08/07/2026, HSD 08/01/2028 theo cấu hình thử 18 tháng.
- API giữ hàng V1 chấp nhận cả từng dòng và cả đơn trong ngày cuối. Sang ngày sau, cả hai trả 409, không ghi phân bổ, nhật ký giữ hay sự kiện mới. Đối chiếu số dư đạt.

## M12-161 · Từ phiếu chạy thử tới duyệt

Admin `54e3f019c` chỉ gợi cỡ hợp lệ, hiển thị lý do chưa đủ căn cứ và chặn gửi dải vượt cỡ đã thử. Máy chủ `4ffffb830` đối chiếu từ lúc trình, lúc lưu dưới khóa và trước khi ghi chính thức. Cỡ mẻ lấy theo kg gạo trên lệnh và nội dung đã ký. Lượng nguyên liệu thực dùng vẫn là số liệu riêng theo phiếu.

| Ca | Căn cứ và đề nghị | Kết quả sau sửa |
| --- | --- | --- |
| P1 | Đủ hai vai, đúng bản, 195 → 195–195 | HTTP 201 khi trình, 200 khi duyệt, chính thức 195–195. Duyệt lại trả 409, chỉ ghi một lần |
| P2 | Phiếu chưa ký | HTTP 422, không tạo yêu cầu |
| P3 | Lệnh và phiếu sai bản sửa | HTTP 422, không tạo yêu cầu |
| P4 | 195 → 194–196 | HTTP 422, không tạo yêu cầu |
| P5 | 196 → 195–195 | HTTP 422, không tạo yêu cầu |

- 51/51 ca PostgreSQL đạt. Trong số đó có 10 tình huống tạo yêu cầu, 9 trường hợp đổi căn cứ sau khi trình, và một lượt ký, trình, duyệt qua HTTP trên dữ liệu thử.
- Thay đổi sau trình gồm hủy phiếu, thay mốc xác nhận, đổi đơn vị, mất hoặc đổi kg, đổi máy, mất chữ ký, KCS trả lại và đổi kết luận. Duyệt bị từ chối với HTTP 409, yêu cầu vẫn chờ và không ghi chính thức. Bài kiểm đơn vị còn đối chiếu hồ sơ cũ trước khi thay phiên bản đang dùng.
- 89/89 ca Admin trên 5 tệp đạt, TypeScript đạt. Các bài kiểm giao diện tự động dùng API mô phỏng. Chưa thao tác trên thiết bị xưởng.

## Bằng chứng kiểm tại máy

| Lớp kiểm | Đạt | Phạm vi |
| --- | ---: | --- |
| Tích hợp PostgreSQL 18, Redis tạm | 72 | 21 hạn lô và API kho, 51 Pilot |
| Đơn vị máy chủ | 735 | Bán được, giữ và xuất, trọng lượng, phiếu, quyền xem và báo cáo |
| Kiểm quy tắc mã | 68 | Kiến trúc, thời gian, bán hàng, đóng gói và vòng đời công thức |
| Giao diện Admin | 89 | Đề nghị, phiên bản và duyệt Pilot |
| **Tổng** | **964** | Chỉ tính kết quả cuối của mỗi ca, không cộng lần chạy lại |

Đã khớp nội dung 38 tệp ứng dụng và kiểm thử trong `9bc47ed7d..5be4ee554` với bản kiểm. Bài kiểm quyền cũ thiếu `DASHBOARD_VIEW` đã được cập nhật ở `0e0291bb3` theo [D-lead-178](../../lead/QUYET_DINH.md#L191) và mã nền `9862bd6ed`. Giữ nguyên seed và quyền. Sổ tuần `c1287b678` chỉ thêm 44 dòng. Đã đọc lại hai dòng Sheet, khớp mã, bằng chứng và ghi chú, cùng ở trạng thái Chờ review.

Bản tích hợp và kiểm quy tắc biên dịch không lỗi hay cảnh báo. Bộ đơn vị có hai cảnh báo ở `OperationalConfigP1bTests.cs` và `QcCriterionP8aTests.cs` ngoài phần sửa. Kiểm kiểu Admin và khoảng trắng đạt. Hook kiểm nội dung staged đạt, máy thiếu bản Gitleaks ghim. Đồ thị mã đã cập nhật, thiếu bộ đọc SQL nên đối chiếu seed trực tiếp.

Trên máy có danh sách từng ca và mã băm ở `modules/m12/ra-soat/evidence/2026-12-19-song-2/` trong Project Control. Giữ tệp kết quả trong `.artifacts/m12-s21912/` của ops-core. Không đưa nhật ký thô lên kho công khai.

- `control` là đối chứng. `full1` đạt 66/67, còn ca FRM-18 có giờ hoàn tất sớm hơn giờ tạo mẻ trong dữ liệu thử. Sau chỉnh dữ liệu và bổ sung kiểm API, `han2` đạt 21/21 với cùng thư viện ứng dụng. Có 16 ca kiểm lại, tính tổng 72 ca tích hợp khác nhau.
- `unit2`, `gov1`, `ui.log` và `ui-types.log` là các lượt kiểm còn lại. API kho được gọi trong môi trường thử. Chưa thử đồng bộ trên bản web đang chạy hoặc in vật lý.

## Ranh giới quyết định

- Lô lịch sử thiếu căn cứ hoặc có hai hạn khác nhau cần xưởng và KCS đối chiếu. Giữ thứ tự đọc chứng từ tem hiện hữu. Khi không có cặp ngày hợp lệ, kho vẫn dùng cách tính cũ. Chưa thực hiện cấm bán toàn bộ trường hợp này, tự sửa chứng từ hoặc thay lịch sử QR. Chờ chú Dũng duyệt cách xử lý ngoại lệ.
- Chỉ áp quy tắc cho một cỡ gạo có căn cứ. Không dùng dung sai sản lượng để mở rộng kg. Việc suy ra dải từ nhiều cỡ và cho phép sản xuất đại trà thuộc chú Dũng.
- Mục 3 còn chờ chốt nguồn liên kết đơn, lô và vai xử lý. Chưa ghép dữ liệu M3. Hạn túi combo thuộc sóng 3. Cần kiểm chéo trên bản ghép, máy in thật, tem và QR ngoài xưởng trước nghiệm thu.
