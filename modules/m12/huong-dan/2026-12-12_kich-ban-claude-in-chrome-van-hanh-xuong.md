# Kịch bản chạy thử app xưởng trên Chrome

Cập nhật 15/12/2026 · M12-190 · Đợt UAT-1212 · Môi trường thử .99

Mục tiêu là đi trọn một mẻ từ kế hoạch đến nhập kho và truy xuất. Khi thao tác trên điện thoại, mở song song trang quản trị để so cùng chứng từ, số liệu và người ghi. Nếu web làm thay một bước, ghi kết quả của web riêng và để bước trên app ở trạng thái chưa kiểm hoặc bị chặn.

- [Quản trị](https://ops.ginsengfood.vn) · [App xưởng](https://pwa.ginsengfood.vn) · [QR khách](https://trace.ginsengfood.vn)
- [Sổ kết quả](../ra-soat/uat-chrome-1212/so-ket-qua.md) · [Lệnh sản xuất B1 ngày 12/12](../nhat-ky/2026-12-12.md) · [Quyết định](../QUYET_DINH.md)
- Trong repo `ginsengfood-ops-core`, dùng `docs/runbooks/release/07-10-12-35-uat-toan-he-thong-a-z-scenario.md` để tra mã bước. Phần 9 gồm 178 ca PWA, phần 10 gồm 94 bước E2E, phần 11 gồm 65 ca phải chặn. Chi tiết từng màn có trong `docs/runbooks/release/01-12-so-tay-chuc-nang-va-kiem-thu-ui-toan-he-thong-runbook.md`, nhóm N01, N07, D01, D06, E07–08, F05, G03, H07, J04 và K03. Áp dụng các đính chính dưới đây khi tài liệu cũ khác quyết định hiện hành.

## 1. Trước khi bấm

1. Dùng tiện ích ChatGPT trên Chrome, kiểm hồ sơ và mục **Mở tài khoản** trong từng ứng dụng. Đợt này chỉ Nguyễn Quốc Toàn và Trương Công Phúc thử bằng tài khoản của mình. Không mượn hồ sơ người khác, không giao xưởng ký thật. Ghi rõ quyền thực tế. Hai tài khoản quản trị không chứng minh được phân quyền của công nhân.
2. Chủ tài khoản tự đăng nhập. Nếu máy đã ghép đúng người và còn hiệu lực thì dùng tiếp. Khi cần ghép mới, chủ tài khoản tự ghép trừ khi giao riêng cho lượt thử đó. Không thử ô mật khẩu trống trên hồ sơ Chrome tự điền. Không nhập mật khẩu, không chụp hay lưu mã ghép, QR ghép máy hoặc mã phiên vào bằng chứng. Không đổi mật khẩu hoặc quyền. Không xoá dữ liệu chưa gửi.
3. Ghi giờ Việt Nam và phiên bản từng ứng dụng trước lượt thử. Tách kết quả .99, kiểm thử tự động và bản sửa cục bộ. Đợt này không triển khai, không đổi cờ, không gọi MISA, máy in hay đối tác thật, không gửi tin. Giữ dữ liệu thử để đối soát.
4. Dùng tiền tố `UAT-1212` cho tên hoặc ghi chú và ghi mã hệ thống sinh ngay khi tạo. Chỉ sửa chứng từ thử của lượt này. Xem danh mục có sẵn để chọn đúng mã. Không cập nhật SKU, công thức, tài khoản, lệnh cũ, bốn mã TPCN, đơn 621 hoặc phiếu giữ hàng M3. Không đặt mốc bán, phát hành thông báo thật hay khoá toàn SKU. Bước có ảnh hưởng tới M3 chỉ làm trên mẻ thử khi Phúc đã phối hợp.
5. Dùng nút và ô nhập trên màn hình. Không gọi API thay nút thiếu, không lấy thông tin đăng nhập từ trình duyệt, không ghi trực tiếp vào CSDL. Đợi màn trả kết quả, tra chứng từ trước khi lặp thao tác. Bằng chứng thử ghi rõ UAT, không dùng dữ liệu khách. Ghi S1/S2 thì dừng luồng liên quan, giữ nguyên chứng cứ.
6. Đúng vai và đúng người. Khi cần hai người, người thứ hai phải đủ quyền và khác người lập/gửi theo luật của phiếu. Không dùng cùng tài khoản ký hai ô, không tự ký thay. Tách bước ở trạng thái chờ nếu thiếu người. Chỉ dùng tài khoản cổng NCC thử do Toàn tạo cho 2.6–2.7 và L13 (D-m12-224).

## 2. Điểm xuất phát

Ngày 15/12, bốn dịch vụ .99 vẫn ở `94ee7bb7d`. L0 đã mở 60 màn bằng tài khoản Toàn, L1 có 14 bản ghi thử ngày 12/12. Đã ghép `UAT-1212-TOAN` tới 11:37 ngày 16/12. Hàng đợi lúc 12:51 có 13 lệnh đã gửi, một lệnh lập phiếu vệ sinh bị từ chối lúc 11:43. **Không thử lại dòng này hoặc gửi tất cả** vì đã ghi phiếu đúng `VS-15122026-000001`. Chưa tìm thấy NCC thử theo tên UAT-1212.

**Nối lượt sau khi đổi bản lúc 03h30 ngày 16/12.** Bốn dịch vụ trên .99 đã lên `00156babd`. Đã kiểm trạng thái dịch vụ và dữ liệu, chưa thao tác sau đăng nhập trên bản mới. Khi nối lại tiện ích ChatGPT, mở đúng hồ sơ Chrome đã ghép máy, tải lại trang và đối chiếu hàng đợi trước khi nhập. Giữ dữ liệu ngoại tuyến và phiên ghép máy. Mở lại lệnh huỷ `PO-14122026-000003`, kiểm lối vào nháp từ danh sách lẫn màn cũ và xác nhận vẫn xem được phiếu 11 đã ký. Dùng lệnh hợp lệ để thử đổi trạng thái máy. Đối chiếu [từng ca 01–13](../wp/M12-OPS-1512.md) rồi tiếp tục B1 theo quyền. Không dùng thao tác gửi lại hàng loạt.

- **Nối lượt từ phiếu 11 `LSX-20261214-000001` đang chờ ký duyệt**. Lúc 13:46 ngày 14/12 đã gửi phiếu Ca sáng, kết luận Mở lệnh sản xuất. Lệnh `PO-14122026-000004` vẫn Đang mở, chưa duyệt, chưa có mốc bán. Mẻ 1/1 của `MRP-12122026-000001` đã có lệnh cho `B1/CS/RM/ĐX` (Rau má và Đậu xanh), G1, 2 kg gạo. Tra lệnh trước khi thao tác, không tạo trùng. Giữ nguyên lệnh thử kết nối M3 đã huỷ `PO-14122026-000003`.
- E2E-001…005. Tách tổng số SKU khỏi số công thức. Ngày 14/12 danh mục có 23 SKU, màn công thức có 19 kết quả. Kiểm trạng thái và mã sản phẩm đích. Mã vạch thương phẩm cho biết GTIN hộp và thùng. Muốn kết luận đủ ba cấp phải kiểm cả cấp gói. Không dùng số hiển thị trên .99 để chốt quy cách sản xuất đại trà.
- PRD-044…048. So **từng dòng** của tab Bản chụp công thức với phiếu, theo nhóm, tên, mã, lượng và đơn vị. Đừng gộp theo mã nguyên liệu. B1 có hai dòng cà rốt, 0,359 kg và 0,505 kg. Với bộ dữ liệu thử này, Ca đêm đang hoạt động, ca `SHIFT_UAT1212` đã ngưng. So với danh mục thực tế trước khi kết luận bộ lọc sai.
- Kiểm cả hai bảng trên phiếu 11. Phiếu tự sinh có thể hiện 6/7 khi chưa ký. Mục 7 trên .99 ghi chủ sở hữu / quản lý vận hành, trong khi ô ký yêu cầu Trưởng ngày. Chính sách lưu trên phiếu này chỉ yêu cầu một ô, cho phép người lập xác nhận. Tài khoản quản trị được ký bằng chính danh tính của mình. Khi duyệt, M3 đọc được trạng thái có lệnh dù chưa đặt mốc. Xác định phạm vi mở lệnh thử trước khi ký. Kiểm lại điều kiện tại thời điểm ký, lịch sử ký và trạng thái lệnh mới. Không áp dụng quy tắc một chữ ký này cho phiếu khác.
- Muốn kiểm lại L2 và L3 từ đầu thì dùng nhu cầu thử mới. Tái sử dụng hồ sơ cũ chỉ chứng minh các bước thực hiện lại. Rà tồn **khả dụng** theo từng nguyên liệu đúng mã và từng bao bì, hạn và vị trí. Chỉ bổ sung phần thiếu trong phạm vi thử. Phân biệt rong biển với kombu/wakame. Kiểm duyệt mẫu in nếu dùng bao bì in sẵn.
- Vào **Hệ thống → Thiết bị xưởng**. Đối chiếu đúng máy, người, hạn và lần kết nối. Mở **Việc của tôi** và **Hàng đợi** trên app. E2E-006 và 007 đã thực hiện cho tài khoản Toàn. Kiểm riêng vai xưởng khi có tài khoản thử đúng quyền.
- Trước E2E-033, đối chiếu mã lệnh và trạng thái ở quản trị. Phiếu kiểm thiết bị chờ kiểm duy nhất ngày 15/12 thuộc lệnh đã huỷ `PO-14122026-000003`. Không nhập 31 đánh giá vào phiếu này. Không chấm công hay ghi sản xuất cho 28 lệnh cũ còn hiện Đang xử lý nhưng mẻ đã xuất xưởng.
- Trước mỗi thao tác ghi, lưu số dư và số bút toán của đúng lô, đúng kho. Ghi nhận trên app, mở Hàng đợi, đối chiếu trang quản trị, sổ kho và nhật ký. Nếu đã gửi nhưng đang chờ chữ ký, giữ nguyên lệnh.

## 3. Kiểm lại hai lỗi L1 trên bản có sửa

| Ca | Thao tác | Điều kiện đạt |
|---|---|---|
| L1-01 · Nguồn gốc | Mở nguồn gốc thử còn được phép thêm, tải một ảnh thử có tên. Kiểm thư viện, danh sách và trang chi tiết sau xác minh. Thử cả trường hợp tab cũ còn mở từ trước xác minh. | Thêm hợp lệ trước xác minh. Sau xác minh đọc được ảnh cũ, không thêm được từ cả hai màn. Máy chủ từ chối lệnh mới qua hai đường tải tệp và thêm tham chiếu, số bằng chứng không tăng. Kiểm đường ghi bằng test riêng. |
| L1-04 · Phiếu bảo dưỡng | Chọn phiếu thử **Đã kiểm tra đạt, chờ bàn giao**. Mở **Bàn giao thiết bị → Người nhận lại thiết bị**. Gõ một phần tên, tên đăng nhập, chuỗi không khớp, xoá lọc rồi chọn đúng người. | Danh sách chỉ có nhân viên nội bộ đang hoạt động, lọc thật theo chữ gõ. Không có tài khoản cổng NCC. Không trúng thì danh sách rỗng. Khi đủ điều kiện bàn giao, mở lại và kiểm đúng người cùng lịch sử. |

Không dùng lại nguồn gốc đã ngưng hoặc phiếu đã bàn giao để chấm hai ca này. D-m12-222 còn chờ kết luận về tách người trong bảo dưỡng và xác minh nguồn gốc. Không suy rộng sang KCS. Mục gắn mẻ và công đoạn của phiếu vệ sinh có từ `d13a82eed`, tuỳ chọn, không thay phiếu kiểm thiết bị đầu lệnh.

### Kiểm quản trị bổ sung ngày 15/12

Trước khi lập hồ sơ mới, chạy [13 tình huống quản trị](../wp/M12-OPS-1512.md). Thử đổi nguồn nguyên liệu, đổi nhà cung cấp bao bì, đóng rồi mở lại phiếu, lọc theo ngày và đổi lô khi đang xuất truy xuất. Kiểm cả lệnh huỷ không có mẻ và chứng từ lịch sử đã ký. Không ghi hàng thử lên kho chung để ép lỗi.

Riêng ca 13, trên bản sao thử giữ sẵn đường dẫn nháp và mở nháp ở một thẻ khác trước khi huỷ lệnh. Sau khi huỷ, kiểm số đếm trong danh mục, tải lại danh sách rồi tìm số phiếu. Nháp phải biến mất khỏi danh sách và số đếm. Đường dẫn cũ chỉ cho xem và huỷ nháp theo quyền, giải thích vì sao không sửa, gửi hoặc ký. Thử lưu từ thẻ chưa tải lại, kiểm dữ liệu giữ nguyên. Nếu có phiếu đã ký thì xem được lịch sử, không thể lập phiếu tiếp theo. Trên .99 dùng lệnh đã huỷ sẵn.

Lượt tiếp từ 13h58 ngày 15/12 có chỉ đạo mới của Nguyễn Quốc Toàn. Kiểm cục bộ và kiểm đủ trước khi đưa bản lên máy thử .99. Mục 1.3 về việc giữ nguyên bản áp dụng cho các lượt trước đó. Giữ nguyên yêu cầu về người ký, máy in, dữ liệu và liên hệ bên ngoài.

## 4. Các ca PWA cần chạy đúng lúc

### Kiểm lại các tình huống ngày 15/12

| Màn | Cách thử | Điều kiện đạt |
|---|---|---|
| Thiết bị và Hàng đợi | Tạo một phiếu thử có ký hiệu riêng, ghi giờ thiết bị và máy chủ. Theo dõi lượt tự gửi. Nếu bị từ chối, mở lý do, đối chiếu lịch sử và số phiếu trước khi chọn Thử lại đúng một dòng. Không bấm Lưu lần hai để gửi lại. | Một lần lưu sinh một lệnh và tối đa một phiếu. Kiểm trường hợp thiết bị đi trước khoảng 2 giây bằng bộ thử tách biệt. Cần phân biệt lỗi thời gian với thiếu thông tin trên phiếu. |
| Bảo dưỡng | Đổi khu vực, kiểm máy cũ được bỏ chọn. Duyệt, bắt đầu, xử lý xong, yêu cầu làm lại, xử lý xong, kiểm đạt. Trước khi bàn giao thử L1-04 trên cả hai màn. | Người nhận đúng tài khoản nội bộ. Kiểm lại tám sự kiện từ lập đến bàn giao nếu có một vòng làm lại. Ghi riêng ai làm từng bước. |
| Kiểm tem QR | Dùng tem thử riêng. Đổi ô Mã vừa quét sau khi khớp. Với PWA-160 và 161, tách lần nhận diện khỏi ô Mã đã quét thứ hai. Thử khớp và lệch, kiểm lại kết quả đồng bộ. | Đổi mã nhận diện phải xoá kết quả cũ. Mã ghi nhận khác tem phải bị từ chối. Dòng báo khớp ở bước nhận diện chưa đủ để chấm bước ghi. |
| Truy xuất | So cùng mã ở Quét mã, Truy xuất và Lô nguyên liệu trên quản trị. Dùng một lô sẵn sàng đã hết việc, một lô thực sự bị giữ trong bộ thử. Kiểm lại trạng thái sau khi ghi quan sát. | Lô sẵn sàng không bị báo giữ hàng chỉ vì không còn việc. Lô bị giữ có đúng cảnh báo, không mất hạn chế sau truy xuất. Tồn và bút toán không đổi. |
| Việc của tôi | Thử mã đã hết việc và mã có đúng một việc. Tải hết trang, so thẻ với chi tiết. Mở lại nháp và tải lại app. | Không hướng dẫn bấm Tải thêm khi hết trang. Việc không còn hiệu lực nêu lý do chặn. Nháp không tự xác nhận. Lệnh bị từ chối không tự gửi lại. |
| Sửa chữa sự cố | Dùng phiếu UAT mới. Gửi đề nghị và thử từ chối với lý do chỉ có khoảng trắng, sau đó điền lý do hợp lệ. Lọc theo khu vực và trạng thái. | Chặn lý do trống, kết thúc ở Từ chối, không có nút lưu bước mới. So mã tài sản, cách ly khi báo, người ghi và lý do với web. |
| Hàng đợi | Chọn Mở việc để sửa trên một lệnh lập phiếu thiết bị bị từ chối. So số lần gửi trước và sau khi mở. | Về đúng nội dung cần sửa. Không phát lệnh khi chỉ mở xem. Kiểm riêng lỗi MOBILE_TASK_NOT_FOUND của lệnh chưa có số phiếu. |
| Truy xuất tại chỗ | Nhập ghi chú, ô Công đoạn / dòng phiếu và Tham chiếu bằng chứng. Thu gọn, mở ra, sau đó rời việc. Quay lại từ mã lô và bằng nút quay lại của trình duyệt. | Kiểm từng ô đã khôi phục, yêu cầu nhận diện và xác nhận lại. Khi gửi thành công kiểm số tham chiếu, số bút toán và nháp còn lại. |

### Nhập theo phiếu, D01-F15

1. Dùng nhà cung cấp và kho thử. Đánh giá Không đạt phải chặn nhập. Chọn Đạt, nhập mẫu GFDN1 của D01-F15-T01 có nhãn UAT. Đối chiếu đủ 9 ô từ phiếu giao, kiểm không có ô đơn giá hay thuế.
2. Thử số lượng 12.5 → 12,50 → 11,75. Với thay đổi thực, kiểm lý do trống, hai ký tự sau khi bỏ khoảng trắng và lý do hợp lệ. Sửa thêm mã lô phải cần lý do riêng. Sửa lượng lần nữa phải kiểm lại lý do đang hiện.
3. Từ phiếu A đã đọc đúng, nhập mã B sai định dạng rồi thử phiếu B có lượng 0. Cả hai trường hợp phải chặn xác nhận dữ liệu A khi đang đọc B. Thử đổi Không đạt → Đạt và đổi nhà cung cấp khi đã có số liệu. Đối chiếu lại nguồn, phiếu, lô và lượng trước khi xác nhận.
4. Trên bản .99 ngày 15/12, nếu mã mới lỗi mà nút Đồng ý nhập còn bật, dừng trước khi gửi và chọn **Làm phiếu mới**. Kiểm chỉ còn bước chọn nhà cung cấp, hàng đợi không tăng và không phát sinh phiếu trên web. Chạy nhánh xác nhận hợp lệ riêng với NCC thử và ảnh thử sẵn sàng.

### Đối chiếu bộ ca đầy đủ

PWA-020 cần phân biệt chưa có phiên với có phiên nhưng bộ lọc không khớp. Thử khi chưa có dữ liệu, xoá lọc, rồi lặp lại khi đã ghép máy. PWA-023 dùng sáu đầu vào sai gồm thiếu người, thiếu mã, mã `Xưởng 01` và thời hạn `0`, `181`, `2.5`. Xem lại giá trị ngay trước khi bấm. Huỷ, tải lại danh sách và kiểm số phiên không tăng.

| Mã đối chiếu | Thao tác trên máy | Phải thấy |
|---|---|---|
| PWA-001…019 | Kiểm hướng chuyển trang, hạn phiên và quyền vào app. Để chủ tài khoản tự thao tác đăng nhập. Các ca sai mật khẩu, khoá tạm, đổi mật khẩu hoặc vô hiệu hoá cần tài khoản thử riêng. | Không hiện dữ liệu người khác. Giữ nháp và việc chờ gửi của chủ máy. Nếu thiếu tài khoản phù hợp, ghi Bị chặn cho từng ca, không thử sai trên tài khoản đang dùng. |
| PWA-020…035, 039…041 | Kiểm đúng máy, đăng xuất và vào lại bằng cùng tài khoản khi chủ tài khoản sẵn sàng. Kiểm người thứ hai trên cùng máy. | PWA-034 đã đổi. Khi ghép còn hiệu lực, đúng người vẫn được nhớ qua đăng xuất. Người khác không dùng được liên kết và không thấy hàng đợi, ảnh của người trước. Chỉ kiểm thu hồi trên phiên thử riêng. |
| PWA-037…038, 042…043 | Trên máy thử đã ghép, xem trạng thái kết nối, số lệnh chờ, mở lại khi mất mạng. Kiểm thao tác chạm, đọc dưới ánh sáng xưởng và mở từ biểu tượng đã cài. | Số lệnh khớp hàng đợi, hiển thị đúng khi mất mạng. Ghi riêng máy, trình duyệt và chế độ đã thử. |
| PWA-036, 044…054 | So menu, thẻ việc và thao tác theo quyền thực có, thử một đường dẫn ngoài quyền với vai hạn chế. | Menu thay đổi theo vai, không yêu cầu đủ 15 mục. Ghi riêng khả năng thấy và khả năng làm. Không có vai hạn chế thì chưa chấm chặn vượt quyền. |
| PWA-055…076 | Mở chi tiết khi có mạng. Quét đúng, sai, sửa mã sau nhận diện. Thử từ chối camera, nhập tay, dừng quét. | Quét không tự xác nhận, sửa mã làm mất kết quả khớp, mã sai không làm đổi số dư. Không tính nhập tay là camera đạt. |
| PWA-077…092 | Trên máy thử mở sẵn một việc, kiểm mã trước khi ngắt mạng nếu việc cần nhận diện. Lưu, kiểm còn lệnh khi mất mạng, bật mạng lại. Thử nhấn hai lần hoặc hai thẻ cùng đồng bộ đúng yêu cầu đó. | PWA-082/083 đã đổi. Lưu khi đủ điều kiện sẽ tự gửi khi có mạng, kể cả lúc mở lại app. Lệnh nhập theo phiếu còn ảnh phải tiếp tục trong màn nhập. Không mất ảnh, không sinh phiếu trùng. Bị từ chối thì xem lý do. Khi xung đột, tải lại trước khi làm tiếp. |
| PWA-093…110, D01-F15 | Chọn NCC và kho, quét phiếu giao, đối chiếu dòng, sửa sai kèm lý do và chụp ảnh. Thử lô cũ chưa ký trên dữ liệu thử riêng. | Nhập hiện trường tạo phiếu cần xử lý, không thay KCS. Đưa lô cũ về chờ kiểm cần duyệt và áp dụng, không đổi tồn khi vừa đề nghị. |
| PWA-102, 134, 142 | Với nguyên liệu, sau sấy và thành phẩm, người thứ nhất gửi. Kiểm tự hoàn tất bị chặn. Người thứ hai đủ quyền ký hoặc trả lại có lý do. | Gửi xong vẫn chờ ký. Kết quả chỉ có hiệu lực sau khi hoàn tất. FRM-20 dùng đúng phiếu KCS thành phẩm đã gửi. Không tạo bản thứ hai để vượt bước. |
| PWA-176…178 | Đi từ xuất đến nhập kho trên cùng mẻ. Đối chiếu giờ, đơn vị, số đo, chữ ký, người thao tác và kênh ghi. | Từng lệnh đồng bộ đúng một lần, số khớp phiếu và sổ. Ghi rõ bước nào thực hiện trên web. |

Kiểm trên Android thật theo [năm ca thiết bị](../ra-soat/2026-11-27-chot-ca-uat-bi-chan.md#chuẩn-bị-5-ca-thiết-bị). N07-F02-T01 dùng QR nghiệp vụ xưởng. Bốn ca J03 dùng QR khách. Thử mất mạng trên thiết bị thử riêng, giữ mạng của máy đang điều khiển. Kiểm khôi phục nháp cùng người khi rời việc, quay lại, mất mạng hoặc mở camera. Phân biệt nháp chưa gửi với lệnh đã vào hàng đợi.

## 5. Thứ tự vận hành

Chạy L0, L1 rồi E2E-001…007 trước mẻ. Ghép các ca PWA và L14 vào **đúng lúc có chứng từ**. Không chờ mẻ nhập kho xong mới mở app. Khi dùng lại MRP như lượt 14/12, có thể kiểm các bước quản trị độc lập E2E-030…031 trong lúc chờ ghép máy. Ghi rõ các bước đã bỏ qua.

| Lượt | Mã và thao tác | Điểm kiểm |
|---|---|---|
| L0 · Theo vai | UAT 1.6, 1.19. Mở menu, vào thẳng URL và kiểm thao tác theo quyền. | Lưu kết quả từng hồ sơ, ghi cả nút bị khoá và lý do. |
| L1 · Danh mục | UAT phần 2. Kho, vị trí, đơn vị, lý do, cấu hình, min/max, NCC và danh sách được phép, vật tư, vùng, nguồn, thiết bị, ca, công thức, GTIN, điều kiện bán. Kiểm §3. | Chỉ tạo hoặc sửa dữ liệu UAT, ghi audit và các mục mới xem. Không sửa danh mục gốc. |
| Chuẩn bị | E2E-001…007. Kiểm SKU, công thức, kho, NCC, thương phẩm, cấp và ghép đúng máy. | Danh sách việc mở được, đúng người. |
| L2 · Kế hoạch | E2E-008…015. Nhu cầu → phiếu 01…07, nhánh thu hoạch và mua bao bì. | Đúng công thức và lịch mẻ. MRP không tạo đơn mua. Phiếu 08 ẩn khi chạy thử thì ghi chặn giao diện, không gọi API thay. |
| L3 · Tiếp nhận | E2E-016…029. Nhập theo phiếu trên app. Xác nhận hộ NCC cần bằng chứng. Chọn vị trí kho hợp lệ, KCS hai người, xử lý từng dòng, ký phiếu nhập. Kiểm GTIN, chốt nhận bao bì. | Lô sẵn sàng sau khi đủ bước. Phiếu kế toán không tăng tồn lần hai. |
| L4 · Mở lệnh và cấp phát | E2E-030…040, PWA-093…098. Kiểm lệnh mới và điều kiện hiện tại của phiếu 11, kiểm thiết bị, tạo việc, duyệt lô theo hạn gần nhất, thực hiện xuất, xưởng nhận. | Không lấy số điều kiện chụp lúc lập phiếu thay kết quả lúc xác nhận. Chỉ xuất làm giảm tồn nguyên liệu, xưởng nhận không trừ lần hai. |
| L5 · Làm mẻ | E2E-041…049, PWA-111…138. Vào ca, sơ chế và biên bản, chế biến, cấp đông, sấy, KCS sau sấy, ra ca. Thử ghi phiếu thiết bị khi phù hợp. | Đồng bộ vào ca trước ra ca. Kiểm FRM-15, 16, 28, 29, máy, giờ, nhiệt độ, số đo. Không mặc định KCS đạt. |
| L6 · Đóng gói | E2E-050…058, PWA-149…162. Gói → hộp → thùng theo quy cách được duyệt. Kiểm tiêu hao, FRM-18/19, tem và QR. | NSX theo lúc hoàn tất đóng gói cấp 1 thực tế giờ Việt Nam. Kiểm NSX và HSD trên đúng tem và QR. Gửi in không tăng tồn. Hàng đợi chưa in không tính đã in. Chế độ hoãn in chỉ được duyệt riêng trên lab. |
| L7 · Kiểm và phát hành | E2E-059…068, PWA-139…148. Kiểm thành phẩm, FRM-20, phiếu kết quả chạy thử, thử nhập trước phát hành, phát hành rồi nhập kho. | Trước phát hành phải chặn nhập. KCS và phát hành không làm tăng tồn. Nhập kho tăng đúng một lần. Phiếu thử lưu SKU, máy, công thức, kg gạo, thực dùng, gói đạt, hao hụt, cảm quan và KCS, ký Trưởng ngày và KCS theo vai. Không ký duyệt thật. |
| L8 · Truy xuất | E2E-069…073, PWA-163…167. Kiểm QR đã in và đã công bố, phả hệ xuôi/ngược, trang khách. | Không lộ NCC, nhân sự, giá vốn, lỗi KCS, hao hụt hoặc MISA. Quét nội bộ theo quyền. |
| L9 · Thu hồi | E2E-074…081, UAT 8.8…8.22, PWA-168…175. Sự cố, phạm vi, giữ lô, khoá bán, quyết định, xử lý, CAPA và đóng. | Giữ hoặc khoá bán đơn thuần hiện thông báo chung. Có quyết định thu hồi đang hiệu lực và thông báo được duyệt thì QR công khai đúng lô hiện tên hàng, mã lô, dặn ngừng sử dụng, giữ bao bì, liên hệ và liên kết. Lô khác cùng SKU không mang cảnh báo. QR combo cần lô thực cấp. |
| L10 · Điều chỉnh | E2E-082…088, UAT 7.9…7.15. Huỷ, duyệt, áp dụng, đảo trên chứng từ thử riêng, giữ hàng UAT, MISA chạy khô. | Chỉ áp dụng mới ghi giảm. Không làm thay đổi giữ hàng M3. |
| L11 · Đối soát | E2E-089…094, PWA-176…178. So tồn đầu, nhập, xuất, tiêu hao, điều chỉnh, tồn cuối và nhật ký. | Khớp từng kho, lô, đơn vị và chứng từ. Không đếm hai lần cùng thao tác trên hai màn. |
| L12 · Hệ thống | UAT phần 1. Kiểm thiết bị, vai, cảnh báo, phê duyệt, nhật ký, hàng đợi sự kiện và tài khoản dịch vụ. | Chỉ đọc cấu hình đang dùng, không tạo khoá hay phát lại sự kiện thật. |
| L13 · Cổng NCC | UAT 4.17…4.20. Xác nhận, tự khai báo, từ chối, cách ly dữ liệu giữa NCC trên hồ sơ thử. | Chỉ thấy đúng phiếu được cấp quyền. Không có hồ sơ đối chứng thì để chặn phần cách ly. Đối soát các ca PWA §4 còn thiếu. |
| L14 · Thử chặn | NEG-001…065. Lồng vào L2…L11, kiểm thiếu nguyên liệu, sai vai, sai mã, thiếu ký, lặp lệnh, nhập kho sớm. | Phải bị chặn và dữ liệu giữ nguyên. Nếu thao tác lọt qua, dừng và ghi S1. |
| L15 · Hiển thị | UAT phần 12. Điện thoại, máy tính bảng, xoay ngang, bàn phím, ánh sáng xưởng, bản in, mạng chậm, hết phiên. | Không che nút hoặc mất dữ liệu. Mô phỏng khung hẹp và máy thật ghi riêng. |

## 6. Ghi và nối lượt

Khi có bản sửa trên môi trường thử, chạy [phiếu kiểm lại 18 lỗi và các tình huống bổ sung](../wp/M12-UATFIX-1512.md) trước khi nối E2E. Ưu tiên đổi QR, đổi nhà cung cấp, thử lưu chậm và kiểm phiếu của lệnh bị huỷ. Đối chiếu số lệnh trên máy và số bản ghi máy chủ, tránh gửi lại dòng vệ sinh thừa lúc 11:43. Ghi riêng bằng chứng trên Chrome của từng lỗi.

Mở sổ kết quả trước lượt mới. Ghi mỗi ca một dòng theo mẫu dưới đây, ghi ngay sau thao tác. Nếu phải dừng, nêu đúng chứng từ, bước cuối đã xác nhận và bước còn chờ. Chỉ ghi Đạt khi đủ toàn bộ điều kiện của mã đó.

| Giờ VN · bản | Mã · vai · màn | Chứng từ | Kết quả | Quan sát, trước → sau, bước kế |
|---|---|---|---|---|
| | | | Chưa chạy / Đạt / Lỗi S1–S4 / Bị chặn | |

Chốt bộ theo UAT 0.8 khi 94 bước xuyên suốt và 65 ca phải chặn có bằng chứng đạt theo phạm vi, không còn S1/S2 mở. Ghi riêng ngoại lệ máy in và MISA, không cộng vào số đạt. Không quy đổi kiểm cục bộ hoặc lượt thử của quản trị thành nghiệm thu của xưởng.
