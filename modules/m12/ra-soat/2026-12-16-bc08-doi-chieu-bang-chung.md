# M12 · Kiểm đồng bộ bằng chứng app xưởng và Admin

Ngày 16/12/2026 · Nguyễn Quốc Toàn · D-m12-228 · BC00 là tài liệu, BC01–BC12 là M12-194 đến M12-205

**Cập nhật sau rà ngày 16/12** · [12 việc cần sửa](2026-12-16-m12-bc00-bc12.md). Nhóm thử dưới đây kiểm đường đọc và một số ca gửi tệp. Chưa đạt 21/21 từ app đến Admin. GitLab đã chứa bản rà, .99 vẫn ở bản cũ lúc 14 giờ 02.

[Phạm vi từng chức năng và tiêu chí tại xưởng](../ke-hoach/2026-12-16-bang-chung-app-xuong-admin.md)

## Kết luận ngày 16/12

Đã triển khai cục bộ cả 5 mục. Bản cuối ở `890fe432b`. Cả 21 đường đọc Admin trả đủ tập mã với dữ liệu thử. Lượt kiểm cuối qua **114/114 ca đơn vị** và **19/19 ca tích hợp**, không bỏ qua ca nào. Trong ca HTTP hỗn hợp, bài kiểm mô phỏng lệnh của app có tham chiếu gõ tay cùng ảnh, video MP4 và PDF. Mã tệp trên Admin khớp, tải lại đúng từng byte và gửi lại không tạo bản trùng. Đã so mã băm của thư viện ứng dụng dùng bởi hai bộ kiểm với bản biên dịch cuối. Kiểm cục bộ chạy trong checkout dùng chung, chưa có CI trên bản sạch hoặc nghiệm thu 21 nghiệp vụ trên hai thiết bị.

Tại thời điểm kết thúc lượt kiểm ban đầu, mã chờ rà và chưa đẩy. Chưa triển khai .99 hoặc thay cờ hay quy tắc bắt buộc thật. Không dùng bản kiểm tự động này làm biên bản ký nhận sản xuất.

## Cách đọc kết quả

Một tệp được đối chiếu theo mã tệp máy chủ và nơi lưu, không theo tên ảnh. Hai ảnh có cùng tên hoặc cùng nội dung nhưng khác mã vẫn là hai tệp. Gửi lại đúng lượt dùng lại mã cũ. Tổng hợp khử trùng khi cùng tệp được tham chiếu nhiều lần. Đủ tệp, đã duyệt và đã ký là ba trạng thái riêng.

## Cách dùng sau khi phát hành

1. Trên app, vào việc, thêm ảnh hoặc tệp rồi gửi. Khi mất mạng, giữ dữ liệu của app và xem mục Hàng đợi. Trạng thái còn chờ cần được xử lý trên đúng thiết bị và người gửi.
2. Trên Admin, vào hồ sơ tương ứng hoặc mở **Kho bằng chứng** tại `/admin/workshop-evidence`. Lọc theo việc, công đoạn, ngày Việt Nam và trạng thái. So số nhận với số dự kiến rồi mở tệp. Nếu có nhiều gói, chọn đúng gói khi duyệt.
3. Với điểm bổ sung, dùng **Gắn bằng chứng vào hồ sơ** từ danh sách việc trên app. Chọn đúng hồ sơ có sẵn và thời điểm trước, trong hoặc sau. Thao tác chỉ bổ sung bằng chứng. Việc chuyển kho, kiểm kê, tiêu hủy, bàn giao, xử lý thu hồi vẫn phải theo nghiệp vụ gốc.
4. Quản lý quy tắc tại cấu hình vận hành, khóa `mobile.evidence_rules`. Các thay đổi đi theo quy trình có hiệu lực và duyệt của cấu hình. Không mặc định bắt mọi hồ sơ phải có ảnh, không chặn xử lý khẩn cấp. Chưa có thay đổi quy định thật.
5. Xem mục nhắc trên chuông và các chỉ số ở kho. Một hồ sơ chưa có danh sách tệp được tách khỏi mẫu số lượt truyền. Chỉ số đủ và duyệt có phạm vi các phiếu vận hành bắt buộc đã đến bước cần kiểm, không đại diện cho toàn bộ việc ngoại tuyến.

## Kiểm cục bộ

- App xưởng qua 482/482 ca trên 43 tệp Vitest. Sau thay đổi cuối về camera và chọn nhiều ảnh, nhóm bị tác động qua 70/70 trên 6 tệp. Không cộng hai lượt. Có kiểm thử gián đoạn, tệp cùng tên, ảnh cùng nội dung nhưng khác mã, hàng đợi và các điểm M01–M20.
- Admin qua 293/293 ca Vitest trên 16 tệp. TypeScript Admin và app đạt. Ba máy khách khớp OpenAPI, kể cả ứng dụng truy xuất công khai.
- API qua 113/113 ca đơn vị chọn lọc. Có ma trận trình bày 21 loại việc với 1, 5 và 12 tệp. Đây là kiểm logic đọc và lọc.
- Kiểm tích hợp qua HTTP với PostgreSQL, Redis và thư mục tệp dùng riêng. T13 dùng đối tượng quét mẫu, đường tải tệp, xử lý lệnh, gửi lại, đọc Admin và tải xuống dùng mã thực. Đã so từng byte và SHA-256 ở các bộ 1, 5, 12 ảnh một gói và 12 ảnh trong 12 gói. Đã thử đọc khi mới có ảnh đầu và từ tài khoản thiếu quyền. Lượt đầu phát hiện lỗi không đọc khóa `mobile_upload` do quy ước đặt tên trong cơ sở dữ liệu. Đã sửa và nhóm tích hợp 11/11 đạt, không bỏ qua ca nào.
- Có kiểm bốn công đoạn T06, liên kết phiếu tạo muộn, 12 gói trên hai trang 10 + 2, chống nối sai người, sai việc và giữ kết quả khi duyệt khác thứ tự. Đã truy vấn danh sách đích cho 20 mã M01–M20, cả có và không có từ khóa. Truy vấn hợp lệ chưa chứng minh có sẵn đối tượng phù hợp ở từng xưởng.

## Kết quả đọc 21 chức năng

Đã chạy bộ tích hợp mở rộng với 17/17 ca đạt, không bỏ qua ca nào. Bảng dưới phân biệt ba cách kiểm.

| Nhóm | Dữ liệu kiểm | Kết quả |
| --- | --- | --- |
| T01–T14 và T17–T21 | Tạo bản ghi lệnh, gói và danh sách tệp thử trong PostgreSQL. Gọi API Admin bằng mã quyền tương ứng, đọc hai trang 10 + 9 và so tập mã từng việc. | Cả 19 loại trả đủ 1, 5, 12 tệp. Tổng từng lượt là 19, 95 và 228 tệp. Chưa chạy toàn bộ 19 lệnh nghiệp vụ bằng tay. |
| T15 và T16 | Nhận lô trên phiếu thử, đặt hai bộ ảnh trên cùng dòng và lập đề nghị đưa lô về chờ kiểm qua API. Truy vấn lại theo phiếu, lô và đề nghị. | Mỗi việc nhận đúng 1, 5, 12 ảnh. Phiếu chung trả 2, 10 và 24 ảnh. Tập mã theo lô hoặc đề nghị chỉ chứa ảnh kiểm lại. |
| T13 trong nhóm 19 | Tải và đọc tệp thật qua HTTP, kiểm lớp lưu trữ và đối chiếu biên nhận khi gửi lại. | Không có ảnh trùng hoặc khác nội dung trong các bộ ảnh đã thử. |

Như vậy **21/21 đường đọc của Admin đã được kiểm bằng dữ liệu thử**, gồm tổng 21, 105 và 252 tệp ở ba mức. Không cộng T13 lần hai. Kết quả này không có nghĩa đã hoàn thành 21 ca nghiệp vụ xuyên suốt trên thiết bị thật.

## Vòng sửa sau rà độc lập

Bản `4b538ffa4` thêm năm nhóm thay đổi. Bản `f1eb8b26e` xử lý bốn phát hiện từ vòng rà đầu.

- T15 ghi tổng ảnh và mã đợt vào bộ nhớ bền vững trước khi gửi. Mỗi đợt bổ sung có mã riêng. Máy chủ kiểm nội dung và trả lại mã phiếu, mã đợt, số tệp, số byte và mã băm. App đối chiếu từng tệp trước khi dọn ảnh.
- Khi cùng lệnh có cả tệp mới và tham chiếu cũ, chỉ đối chiếu tệp cục bộ với biên nhận mang mã cục bộ. Biên nhận của tệp tham chiếu không bù cho ảnh thiếu.
- Mở trực tiếp tệp từ app qua đường dẫn Admin phải có quyền xem bằng chứng và quyền nghiệp vụ tương ứng. Tệp Admin và dữ liệu lịch sử chưa có thông tin tác vụ tiếp tục theo quyền của tuyến sẵn có.
- Ghi kết quả đối chiếu kho tách khỏi kết quả lệnh. Nếu tệp chưa đọc được hoặc khác nội dung, lần đối chiếu giữ trạng thái chờ. Sau khi khôi phục tệp, gửi lại cùng lệnh sẽ kiểm lại mà không thực hiện lại công việc đã xong. Đây là kết quả của lượt đối chiếu, không phải công cụ quét sức khỏe kho liên tục.
- Nhóm kiểm app sau sửa qua 213/213 trên 9 tệp. TypeScript Admin và app chạy lại với hợp đồng mới đều đạt. Kiểm tra đồng bộ OpenAPI cả 3 ứng dụng đạt. Bộ kiểm của Git không phát hiện bí mật ở các tệp được chọn. Máy không có bản Gitleaks ghim để chạy bước bổ sung của hook.

- Bộ kiểm tích hợp mở rộng đến 19 ca ở `f1eb8b26e` đạt 19/19. Có bộ gửi lẫn ảnh, PDF và MP4, thử gián đoạn ở ảnh 2/5 và gửi lại ảnh số 2. Kiểm tải thẳng bằng tài khoản chỉ có quyền bằng chứng, tạm tách thư mục tệp thử rồi nối lại để xác nhận trạng thái chuyển từ chờ sang đủ.
- Vòng rà lại xác nhận phần quyền, bộ ảnh nhập và trạng thái đối soát kho. Phần tham chiếu gõ tay đã xử lý ở app nhưng còn vướng kiểm tra tệp ở máy chủ. Tại `890fe432b`, máy chủ giữ nguyên tham chiếu trong dữ liệu lệnh và tách nó khỏi số tệp, không cho thay ảnh bắt buộc. Ca kiểm mới dùng cấu trúc tham chiếu giống app, không có mã tệp và mã gói. Đã kiểm lại 114/114 ca đơn vị. Chưa có lượt xác nhận độc lập sau thay đổi cuối.

## Phiếu kiểm cho xưởng

Khi thử thực tế, ghi mã phiên bản, vai, mã hồ sơ và kết quả đối chiếu ba bộ tệp vào biên bản nội bộ. Không đưa ảnh hoặc dữ liệu khách lên sổ công khai. Cột cuối dành cho đánh giá thực tế của người sử dụng.

| Mã | Công việc | Kiểm thêm khi đã so đủ tệp | Tại xưởng |
| --- | --- | --- | --- |
| T01 | Nhận trên phiếu có sẵn | Hai lần giao, tách ảnh chung với từng dòng. | Chưa ký |
| T02 | KCS lô nguyên liệu | Đúng lượt kiểm và lượt kiểm lại. | Chưa ký |
| T03 | Xác nhận lô sẵn sàng | Đúng người và lần duyệt. | Chưa ký |
| T04 | Xuất nguyên liệu | Tách hai lần cấp cho cùng lệnh. | Chưa ký |
| T05 | Xưởng nhận nguyên liệu | Nhận từng phần, tách chênh lệch theo dòng. | Chưa ký |
| T06 | Ghi công đoạn sản xuất | Sơ chế, nấu, cấp đông và sấy. Kiểm cả làm lại. | Chưa ký |
| T07 | Biên bản sơ chế | Ảnh dùng chung với T06 chỉ tính một lần. | Chưa ký |
| T08 | Vào ca, ra ca | Đúng người, hai chiều và ca qua nửa đêm. | Chưa ký |
| T09 | Báo lỗi in tem | Đúng lệnh in và lượt in lỗi. | Chưa ký |
| T10 | Xin in lại tem | Không tạo yêu cầu trùng khi gửi lại. | Chưa ký |
| T11 | Kiểm tem QR | Hai lần quét cùng mã phải tách riêng. | Chưa ký |
| T12 | Nhập kho thành phẩm | Ảnh thực nhận không thay đổi FRM-22 đã ký. | Chưa ký |
| T13 | Truy xuất tại xưởng | So từng byte, thử tài khoản thiếu quyền. | Chưa ký |
| T14 | Xác nhận khóa bán | Ảnh không làm thay đổi trạng thái khóa. | Chưa ký |
| T15 | Nhập theo phiếu vừa tạo | Ngắt sau 2/5, mở lại, gửi tiếp và bổ sung đợt mới. | Chưa ký |
| T16 | Lô cũ chờ kiểm | Đúng đề nghị, lô, dòng nhận và vị trí. | Chưa ký |
| T17 | KCS sau sấy | Đúng phần kiểm của lượt sấy trên FRM-29. | Chưa ký |
| T18 | Đóng gói cấp 1 | Hai việc cùng mẻ không lẫn nội dung. | Chưa ký |
| T19 | Đóng gói cấp 2 | Tách ảnh thao tác khỏi ảnh tem lỗi. | Chưa ký |
| T20 | KCS thành phẩm | Không tự chấp nhận ảnh hoặc mở bán. | Chưa ký |
| T21 | Bằng chứng xử lý thu hồi | Đúng hồ sơ khắc phục, không tự đóng vụ việc. | Chưa ký |

## Giới hạn và nghiệm thu

- Kiểm cục bộ không thay thế kiểm cùng phiên bản app trên Android và Admin trên máy tính. Chưa triển khai lên .99, chưa đổi cờ hoặc dùng cơ sở dữ liệu chung, chưa có ký nhận.
- Lượt cũ chỉ có tổng số hoặc không có biên nhận thì giữ để đối soát. Không tự suy luận mã tệp theo tên hoặc theo mẻ gần nhất. Phiên đăng nhập khác, phiếu chưa có hoặc có nhiều đích khả dĩ cần kiểm riêng. Không dọn dữ liệu còn chờ. Phiếu đã ký không bị sửa.
- Với từng T01–T21, dùng 1, 5, 12 tệp hợp lệ tùy loại việc. Thử mất mạng, mở lại, gửi lặp, người khác ca, quá 10 gói, tệp bổ sung từ Admin và hồ sơ đã ký. Ghi số dự kiến, số thực nhận, mã việc, mã tệp, kích thước, kết quả mở, trạng thái duyệt và người xác nhận. Dừng mở rộng nếu mất tệp, trùng nghiệp vụ hoặc lộ sai quyền.
- Cần kiểm quyền theo vai thực, dữ liệu lịch sử thiếu mã tệp, hiệu năng trên lượng dữ liệu thật, đủ 20 hồ sơ đích, vòng trình duyệt cấu hình và điều kiện nhắc việc. Giữ cổng Nguy hiểm đến khi có kết quả độc lập, CI và kiểm đúng bản.
