# Rà lại M12 sau ba sóng ngày 19/12/2026

**M12 chưa đủ điều kiện phát hành.** Đã sửa thêm bảy nhóm trên máy. Đối chiếu 51 tệp của tám commit đến `30a4a85d7`, sổ tuần `f9ad49f04`. Đã đọc lại [M12-222](../wp/WP-M12-RA-1912.md) trên Sheet ở trạng thái Chờ review. Chưa đưa các commit này lên GitLab, chưa chạy CI tại các commit mới và chưa thay bản đang phục vụ. Kết quả dưới đây không thay chữ ký của xưởng, KCS hay chú Dũng.

## Phần đã sửa

| Luồng | Điều sai đã tái hiện | Kết quả cần giữ | Commit trên main của ops-core |
|---|---|---|---|
| Ảnh xưởng | Ảnh 11 MiB nén không thành vẫn đi đến lượt gửi. Một tệp lỗi có thể làm kẹt cả gói | Chọn tệp tối đa 25 MiB. Kiểm ảnh tối đa 10 MiB sau nén. Báo tên tệp lỗi. Giữ tệp hợp lệ và gói có biên nhận, chỉ cho sửa gói cũ khi chắc chắn chưa nhận tệp nào | `d4081d9a8` |
| Xác nhận hàng nhập ngoài | Phiếu giữ trước đó vẫn xác nhận được sau hạn vì loại hàng này miễn QR | Đúng ngày cuối còn được xác nhận. Qua ngày trả 409, giữ nguyên số lượng đặt trước để có thể nhả. Thử cả giữ 1/1 và 1/5 | `68430a601` |
| Xuất tặng và kênh khác | Lô hết hạn hoặc mất điều kiện sau duyệt vẫn được xuất | Kiểm lại đúng dòng trước khi ghi sổ, giữ chặn thu hồi và cho phép ca đối chứng đủ điều kiện | `5ef84636e` |
| Kế hoạch và quyết toán | Một lệnh dùng chuẩn máy A 195 kg nhưng tính nguyên liệu hoặc quyết toán theo bản 200 kg | Lập mới, dùng lại phiếu, MRP và lập lệnh phải khớp máy, phiên bản, cỡ và nhu cầu. Lệnh cũ giữ chuẩn 195 kg. Nếu cả hai mã máy đều có và khác nhau, báo để kiểm hồ sơ | `48c3fa372` |
| Nhận trả | Có thể chọn bút toán nhập để lập phiếu trả, làm giảm tồn thêm. Lý do tùy chọn có thể làm sai cách xử lý hàng thu hồi | Kiểm chiều nguồn khi lập và áp dụng. Giữ đường đảo sửa đúng nghiệp vụ. Nhận trả thuộc hồ sơ thu hồi vào cách ly, kể cả sau khi đóng hồ sơ | `f58bdc47a` |
| Bật QR túi bằng tay | Người in lần hai tự bật được. Người khác vẫn bật được khi lô bị giữ chất lượng hoặc khóa theo chuỗi | Kiểm cả lịch sử in của đúng túi, người ký, trạng thái phát hành và chặn hiện thời của từng lô. Giữ người in đầu trên phiếu. Không thay chính sách tự bật | `de08b514b` |
| Bằng chứng kiểm kê M10 | Hai vị trí cùng mã lô làm đường dẫn mất dòng đích sau phân trang | Tra theo ID dòng tồn trước phân trang, giữ quyền xem. Không hiện dữ liệu cũ khi đổi dòng. Báo rỗng khi mất dòng. Chỉ bỏ lọc khi người dùng chọn | `30a4a85d7` |

### Cách đối chứng

- Nền `e396ca1ba`, sau [sóng 1](2026-12-19-song-1-truoc-phat-hanh.md), [sóng 2](2026-12-19-song-2-han-lo-va-pilot.md), [sóng 3 và giao diện QR](2026-12-19-song-3-combo-va-kiem-ghep.md). GitLab .66 lúc lấy mốc là `398df8a13`. Không kéo đè 21 tệp dở ban đầu.
- Dựng riêng bằng MSBuild từ checkout chính. Với C# ngoài gói, đọc bản nền từ Git và loại tệp chưa theo dõi của phiên khác. Kiểm mã băm 36 tệp C# liên quan, gồm 35 tệp sửa và một tệp giữ nguyên. Đối chiếu nội dung từng tệp đã kiểm với Git, sau khi chuẩn hóa xuống dòng. Các kiểm tra đọc trực tiếp mã giao diện và tệp quy tắc dùng cây đang chia sẻ.
- PostgreSQL trước sửa có 20 ca lệch, 4 ca hợp lệ. Lượt bổ sung tái hiện sai vị trí M10 và hai trường hợp quyết toán. Hai lượt có ca trùng nhau. Mỗi biến thể thử không phải một lỗi độc lập.
- Gói trả có mã đảo thông thường sau khi đóng hồ sơ vẫn vào cách ly đúng ngay trên bản cũ. Lỗi khi hồ sơ mở là chặn cả nhận trả. Tình huống 2 hộp tăng vào tồn bán sau khi đóng dùng phiếu cũ giả lập mang nhãn xuất bán. Màn lập mới đã từ chối tổ hợp mã này.
- Kế hoạch mới chỉ lấy bản chính thức đang vận hành theo PIL-18 và D-m12-202. Chưa tự duyệt cỡ gạo khác, thay đổi lịch sử lô hoặc sửa lệnh cũ thiếu thông tin máy.

## Kiểm lại

Tổng 14.115 ca đạt theo phạm vi đã chọn, gồm 8.673 ca .NET và 5.442 ca giao diện. Mỗi tệp giao diện chỉ lấy lần chạy cuối. Không cộng lượt đối chứng, lượt dựng dữ liệu hay những lần chạy lặp.

| Phạm vi | Kết quả tại máy | Căn cứ |
|---|---|---|
| Kiểm đơn vị .NET | 8.285/8.285 | MRP, sản xuất, KCS, kho, thu hồi, QR, nhà cung cấp, MISA, phê duyệt, app xưởng và các phần liên quan |
| Kiến trúc và quy tắc | 159/159 | Lần đầu 158/159 vì kho đọc thẳng bảng nhật ký. Đã dùng cổng lịch sử, phân trang ổn định khi trùng thời điểm. Kiểm người in trên trang sau |
| Ghép HTTP và PostgreSQL | 163/163, gồm đủ 26 ca hồi quy | Đối chiếu nhãn, mẻ, MRP, khóa, nhả, trả, hạn dùng, tồn túi, công khai QR và kho bằng chứng. Ca M10 ban đầu dùng trùng mã đơn vị đóng gói, đã sửa đúng hai đơn vị riêng |
| Hợp đồng API | 65/65 | Tra tồn, tham chiếu phân bổ, thu hồi và vị trí kho |
| X01 thu hồi và khóa bán | 1/1, cùng đạt ở nền lẫn bản cuối | Dựng lược đồ tại mốc lịch sử trên PostgreSQL 18 tạm. Nạp 27 tệp khởi tạo, CSV và 6 bộ mẫu từ `82e4bf214`. Chạy nguyên bài kiểm với hợp đồng `7d452526c` qua bước nâng lược đồ rồi dọn bộ tạm |
| Quản trị | 3.067/3.067 trong 344 tệp | Ba lượt 780, 407 và 2.119 ca. Tệp chạy lặp chỉ tính lần cuối. Không tính tệp giao diện truy xuất M1-T01 đang sửa ở phiên khác |
| Xưởng và QR công khai | 1.941/1.941 và 434/434 | Vitest, kiểm kiểu cả ba ứng dụng và ESLint trên sáu tệp mã giao diện đã sửa. Phần ảnh có kiểm gói đã nhận một phần và hai ảnh trùng tên |
| Đặc tả | Khớp ba ứng dụng và 699 thao tác, 4 ngoại lệ đã ghi | Chỉ thay GET `/api/v1/admin/inventory/balances`, không đổi API công khai. Kiểm cả xung đột bộ lọc 422 và người thiếu quyền 403 |

Đã bỏ khai báo lặp và kiểm danh sách lỗi KCS trước khi đọc trong hai tệp test ở `29c8ca3ad`. Dựng lại bộ kiểm đơn vị không còn cảnh báo. Chạy theo phạm vi, không thay bộ CI đầy đủ. Kết quả chi tiết tại máy trong `modules/m12/ra-soat/evidence/2026-12-19-sau-ba-song`. Không đưa tập phản hồi thật hay dữ liệu liên hệ vào kho điều phối. Graphify cập nhật AST, thiếu bộ phân tích SQL nên không dựa vào đồ thị để xác nhận ràng buộc dữ liệu. Hook kiểm bí mật có chạy, máy thiếu bản Gitleaks ghim. Trong khoảng này, `cc73d0cbb` thuộc phiên M1-T01 và không thay 51 tệp của M12-222.

## Điều kiện còn mở

Đối chiếu đầu lượt có 222 dòng M12 trên Sheet. 110 hoàn thành, 51 chờ rà, 37 đang làm, 12 chưa bắt đầu, 7 bị chặn, 5 hủy. Trường kết quả rà có 27 dòng “Cần sửa”, không tương đương 27 lỗi phần mềm đang tái hiện. Trong danh sách 142 dòng đủ điều kiện rà theo công cụ, 13 dòng mang kết quả đó. Không chấm lại lịch sử thay người duyệt.

- Đọc mốc ở cột commit. 145 dòng khớp lịch sử ứng dụng trên main .66. 4 dòng M12-082, 083, 095 và 211 khớp thêm kho hợp đồng ghim tại `36d42b6`. 8 dòng có mốc riêng tại máy. 38 dòng trống và 27 dòng chưa ghim mã thực hiện. Một mã có trong lịch sử chỉ xác nhận nguồn, chưa xác nhận đã nghiệm thu.
- M12-011 và 012 hoãn in tem thật và MISA theo D-m12-002. M12-145 cần phiếu nhu cầu đủ điều kiện để thử MRP. M12-146 chờ quy cách và hồ sơ xưởng. M12-160 thiếu QR gắn lô đã phát hành. M12-190 thiếu chữ ký và hồ sơ thiết bị hợp lệ. M12-191 chờ kiểm chéo luồng nhắc duyệt. Đây là các vướng ghi trên sổ, không dùng dòng ghi cũ để suy ra bản đang chạy.
- Tám mục bằng chứng trong danh sách cần rà là M12-194 đến 198, 200, 202 và 204. Đối chiếu [21 đường bằng chứng](2026-12-16-sua-bang-chung.md) và phần sửa trong lượt này. Chưa đủ căn cứ đóng cả nhóm ở thiết bị thật. Chưa tính năm nhận xét cũ thành lỗi mới. Ví dụ, M12-080 còn ghi “Cần sửa” nhưng [nhật ký 30/11](../nhat-ky/2026-11-30.md) đã đóng ngoại lệ JWT qua pipeline 3130146732. M12-053 có [25/25 ca tại máy](../nhat-ky/2026-11-25.md), chưa thay kiểm hai đầu với M3.
- Quyền Tổng quan m12.300 đã cấp thêm ba vai trên máy thử theo [nhật ký 18/12](../nhat-ky/2026-12-18.md). Đã tách khỏi dòng chờ trong kế hoạch. Không thay quyền trong lượt rà.

### Phần dành cho chú Dũng

Giữ [bốn phiếu đã lập và một việc do nhóm đối soát theo dõi](2026-12-19-song-3-combo-va-kiem-ghep.md). Đã đối chiếu tên tệp trong thư mục của chú lúc 11h06. Cả năm ghi “Chưa trả lời”. Không lập thêm bản trùng, không tự điền lựa chọn.

| Việc | Cần xác nhận |
|---|---|
| M12-159 | Cách xử lý lô lịch sử thiếu hoặc lệch ngày trên chứng từ |
| M12-161 | Có được suy rộng một cỡ gạo chạy thử sang một khoảng hay phải thử từng cỡ |
| M12-169 | Mốc cho phép tự mở QR, nhất là khi mới tải tệp in hoặc máy in lỗi |
| M12-219 | Vai được phép nhả cách ly theo từng lý do |
| M2-T03 và M12-220 | Phạm vi lô nhập ngoài và cách đối chiếu đơn ảnh hưởng với M3 |

Các mốc sản phẩm thật vẫn cần quy cách thùng, combo, GTIN, mẫu tem và phiếu chạy thử có chữ ký đúng vai. Trước phát hành cần kiểm độc lập phần quyền, CI đúng bản, thử lại thiết bị, đối soát M3 và kiểm khôi phục. Chưa ký thay bất kỳ vai nào.
