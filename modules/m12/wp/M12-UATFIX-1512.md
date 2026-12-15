# M12-190 · Sửa lỗi từ đợt vận hành trên Chrome 12–15/12/2026

Nguyễn Quốc Toàn giao sửa ngay từng lỗi rồi thử lại, không triển khai. Đối chiếu nhật ký Chrome, mã nguồn M12 trên main và các ca kiểm cục bộ. Đầu lượt sửa ở `8e8d3e48f`. Lượt thao tác trực tiếp gần nhất trên .99 ở `94ee7bb7d`. Chưa ghi nhận đạt UAT cho bản sửa.

## Cách đếm

Có **18 lỗi chính** theo đợt phát hiện, gồm 6 ngày 12/12, 2 ngày 14/12 và 10 ngày 15/12. Hai lỗi L1-01 và L1-04 đã có bản sửa trước lượt này. Một nguyên nhân xuất hiện lại khi gửi nhiều lệnh, ở nhiều loại việc hoặc với nhiều mã thử chỉ tính một lần. Không cộng chín lỗi CI trước đây vào số lỗi thao tác xưởng.

Bổ sung việc dễ gây nhầm ở giao diện và các trường hợp biên khi kiểm mã vào nhóm tương ứng bên dưới. L1-08 là câu hỏi phân vai. L1-09 là điều kiện có tài khoản thử. Không đổi quyền hoặc tạo tài khoản để đóng hai dòng này.

## Phiếu kiểm lại

Mỗi hàng là một điểm cần kiểm lại trên Chrome khi .99 có đúng bản sửa. Chỉ dùng dữ liệu thử. Ghi phiên bản, vai, giờ và kết quả thực tế từng hàng vào sổ tại máy. Dừng trước hành động tạo đơn thật, ký duyệt, in thật hoặc gửi cho đối tác.

| Mốc | Thao tác thử | Kết quả phải thấy |
|---|---|---|
| L1-01 | Mở chi tiết nguồn gốc đã xác minh và kiểm danh sách | Cả hai nơi khoá thêm tệp. Máy chủ từ chối bằng chứng mới và xử lý đúng yêu cầu gửi lại. Bản sửa trước `1bf7d59fd`. |
| L1-02 | Sửa vùng, nhập hạn mức 300, để trống đơn vị | Nêu rõ trường đơn vị. Điền đủ cặp số và đơn vị thì bỏ nhắc. |
| L1-03 | Gõ Lam Dong và Lâm Đồng trong danh mục | Đều thấy Lâm Đồng. Kiểm thêm tìm tên nhà cung cấp có dấu, không dấu, tên viết hoa và mã khi có mạng. |
| L1-04 | Tìm người nhận lại thiết bị ở bước bàn giao | Lọc theo người gõ, chỉ hiện nhân sự hợp lệ, loại tài khoản cổng nhà cung cấp. Bản sửa trước `5d86abb9e`. |
| L1-05 | Mở nhật ký báo hỏng tới bàn giao và dòng tạo đơn vị tính | Trạng thái có tiếng Việt. Hiện mã danh mục nếu đối chiếu đúng định danh. Giữ mã hệ thống, không đưa nội dung cấu hình hoặc bản chụp dữ liệu lên giao diện. |
| L1-06 | Xem ảnh ngang 480 × 120 và rê chuột | Đọc đủ chữ, không cắt mép. |
| PWA-020 | Lọc khi chưa có phiên thiết bị, sau đó khi đã có máy nhưng không khớp | Phân biệt chưa có máy với lọc không ra kết quả. |
| FRM-11 | Xem điều kiện 7 và bảng ký của phiếu mở lệnh | Cùng ghi Trưởng ngày, giữ quy tắc ký hiện hành. Không ký để thử nhãn. |
| Đồng bộ | Gửi mới khi máy đi trước giờ máy chủ khoảng 2,185 giây | Dùng mốc giờ máy chủ của phiên đã kết nối. Giữ nguyên thời điểm nhập tay và mã băm khi gửi lại. Không nới cửa sổ chấp nhận của API. |
| Truy xuất | Quét lô nguyên liệu sẵn sàng rồi đối chiếu lô có hạn chế | Hết bước QC không thành thông báo thu hồi. Chặn thật vẫn có cảnh báo. Truy xuất không gỡ hạn chế. |
| PWA-049/050/052/054 | So Vào/ra ca, Công đoạn và Sơ chế với trạng thái mẻ | Không còn việc đang xử lý cho mẻ đã xong sản xuất. Tổng và trang danh sách nhất quán. |
| E2E-033 | Xem phiếu kiểm thiết bị của lệnh huỷ và thử nháp đã mở trước khi huỷ trên dữ liệu cách ly | Bỏ nháp khỏi danh sách chờ, từ chối lưu và gửi từ màn cũ. Phiếu đã ký vẫn tra được. |
| PWA-069 | Tìm mã không có việc liên quan, tải đến trang cuối | Chỉ hướng dẫn Tải thêm khi còn trang. |
| D01-F15-T05 | Đọc phiếu hợp lệ rồi quét mã sai, lượng 0, đổi mã hoặc chuyển Không đạt rồi Đạt | Không giữ bước xác nhận cũ, không thể gửi phiếu trước. Đọc lại mã đúng mới tiếp tục. |
| D01-F15 · nhà cung cấp | Chọn hoặc tạo nhà cung cấp khác giữa phiếu | Xoá kết quả kiểm, ghi chú và dữ liệu phụ thuộc. Đánh giá lại trước khi nhập. |
| D01-F15-T02/03 | Sửa 11,75 → 12,50 → 14,5 và điền lại trường thiếu | Không mang lý do của lần sửa khác sang. Cảnh báo đúng với dữ liệu hiện tại. |
| Nháp truy xuất | Chỉ nhập Công đoạn / dòng phiếu và Tham chiếu bằng chứng, rời rồi mở lại | Khôi phục hai ô cùng loại bằng chứng và ghi chú, đúng người, việc và phiên bản. Không phục hồi thao tác xác nhận. |
| Hàng đợi thiết bị | Mở một lệnh vệ sinh bị từ chối, thêm tình huống cùng biểu mẫu đã gửi | Mở đúng trang Thiết bị. Nếu đã gửi thì xem phiếu cũ, không phát lệnh mới. Khi được sửa phải có quyền, đúng máy và xác nhận lại. Lệnh chuyển bước chỉ mở xem. |

## Kiểm bổ sung

- L1-07. Gợi ý trường thiếu khi tạo vị trí, lý do, nhà cung cấp, gửi đề nghị và thêm bằng chứng.
- Hàng đợi. Phân biệt tổng lần gửi với số lần tự thử của đợt hiện tại. Máy không thể phục dựng lượt cũ nếu số đếm đã bị đặt lại trước khi cài bản sửa.
- Chi tiết thiết bị. Xem mã tài sản và trạng thái cách ly trên app, đối chiếu với quản trị.
- Kiểm lưu chậm. Trong khi thiết bị ghi phiếu vào hàng đợi ngoại tuyến, không cho thay mã hoặc đổi nhà cung cấp. Kiểm riêng trường hợp lưu thất bại.
- Thử các lệnh vệ sinh bằng dữ liệu cách ly. Giữ dòng bị từ chối 11:43 trên .99 để đối soát, không gửi lại dòng thừa.

## Bốn lỗi ở tình huống biên phát hiện khi rà bản sửa

1. Ghi ngoại tuyến chậm làm phiếu cũ khoá nhầm phiếu mới. Khoá biểu mẫu ngay từ lúc bắt đầu ghi, kể cả khi kết quả đồng bộ về sớm.
2. Máy đã ghép lại có thể sửa lệnh bị từ chối của phiên cũ. Đối chiếu phiên ở lúc mở và trước khi ghi.
3. Cùng người dùng trên một hồ sơ có thể thấy nháp của máy ghép khác. Nháp mới phân biệt người, thiết bị, việc và phiên bản. Vẫn đọc nháp định dạng cũ vốn chưa có mã thiết bị.
4. Hai lệnh sát thời điểm hiệu chỉnh giờ có thể bị đảo thứ tự. Tách mốc xếp hàng tại máy khỏi thời điểm sự kiện dùng cho máy chủ.

Đây là các ca tái hiện bằng kiểm thử cục bộ, có cả tình huống chỉ phát sinh trong lúc sửa. Không gán bốn lỗi này cho bản .99. Ba cải tiến về gợi ý nhập liệu, bộ đếm và chi tiết thiết bị ghi riêng.

## Chứng cứ

Chiều 15/12 kiểm lại ba màn trên Chrome. Cả ba còn tái hiện trên bản đang chạy. Mở sửa phiếu báo `MOBILE_TASK_NOT_FOUND`, Vào/ra ca còn 28/28 việc Đang xử lý, phiếu chờ kiểm còn 31 thiết bị. Số lệnh đã gửi và cần xem lại giữ nguyên 13 và 1. [Sổ thao tác tại máy](../ra-soat/uat-chrome-1212/so-ket-qua.md).

Lệch giờ nhỏ được bù khi phiên có mốc giờ hợp lệ do máy chủ trả về, trong khoảng tối đa 30 giây. Không sửa đồng hồ máy, không đổi hạn hợp lệ ở API. Máy khởi động khi mất mạng và lệnh đã nằm trong hàng đợi từ phiên trước vẫn cần đối chiếu theo giờ gốc.

### Bản sửa cục bộ ngày 15/12

| Commit M12 | Nội dung |
|---|---|
| `c5d1ac676` | Quản trị, tra cứu không dấu, hướng dẫn trường thiếu, nhãn Trưởng ngày và mã danh mục trên nhật ký. Trường `objectCode` là tuỳ chọn ở API nhật ký nội bộ, chỉ điền khi mã khớp định danh. |
| `776f9c511` | Đọc phiếu, chọn nhà cung cấp, lưu nháp, hàng đợi, đồng hồ sự kiện, sửa lệnh thiết bị. |
| `317bd6ffc` | Lọc việc theo mẻ và phiếu theo lệnh còn hiệu lực, phân biệt lô sẵn sàng, bị giữ và cách ly. |

### Kết quả trên mã đã sửa

| Phạm vi | Kết quả kiểm lại |
|---|---|
| App xưởng | Vitest đủ 1.720/1.720 trên 152 tệp. Đã cập nhật bài kiểm danh sách theo cả người và thiết bị rồi chạy lại toàn bộ. Có mô phỏng camera và kho ngoại tuyến. |
| Quản trị và giao diện dùng chung | 241/241 ca quản trị liên quan trên 27 tệp. Gói giao diện 113/113 ca trên 8 tệp. |
| Máy chủ | 218/218 ca đơn vị, 28/28 ca tích hợp PostgreSQL và 10/10 ca hợp đồng API đã chọn, 0 bỏ qua. Tách dữ liệu bằng Testcontainers. Có kiểm nguồn gốc đã xác minh, lô sẵn sàng, giữ, cách ly, nháp theo lệnh huỷ, lịch sử ký và giới hạn thời gian sự kiện. |
| Kiểu dữ liệu và đóng gói | Đồng bộ OpenAPI và danh mục 695 thao tác. Kiểu dữ liệu các ứng dụng và bộ kiểm quản trị đạt. Hai ứng dụng đóng gói cục bộ với địa chỉ `.invalid` của bộ kiểm biên dịch. Không dùng kết quả đóng gói này để triển khai. |

Lần đầu kiểm kiểu báo mã ghép có thể rỗng. Đã xử lý và chạy lại đạt. ESLint tệp TypeScript liên quan còn ba cảnh báo cũ về cập nhật trạng thái trong React. Trình biên dịch .NET báo hai cảnh báo giá trị có thể rỗng ở tệp thử khác. Không tắt cảnh báo. Móc Git quét cục bộ qua, không chạy Gitleaks riêng vì máy chưa có bản ghim. Không chạy CI, đẩy mã, đổi cấu hình môi trường hoặc triển khai.

### Điều còn chờ

M12-190 còn chặn ở bước nghiệm thu. Cần đúng bản có thay đổi để kiểm lại từng dòng trên Chrome. Lệnh B1 vẫn ở mốc E2E-032. Không ký thay hoặc mở lệnh vì lượt này có thể đổi trạng thái bên bán hàng. [Kịch bản chạy tiếp](../huong-dan/2026-12-12_kich-ban-claude-in-chrome-van-hanh-xuong.md).
