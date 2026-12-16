# M12 · Kế hoạch đồng bộ bằng chứng giữa app xưởng và Admin

**Ngày 16/12/2026 · Nguyễn Quốc Toàn điều phối · Trạng thái lập kế hoạch.** Mục tiêu đầu tiên là nhân viên chỉ chọn tệp một lần tại xưởng. Người có quyền mở đúng hồ sơ trên Admin phải xem được đầy đủ từng ảnh, video và tài liệu đã gửi. Cả tệp bắt buộc và tệp gửi thêm đều được bảo toàn.

## 1. Thứ tự bàn giao

| Ưu tiên | Kết quả bàn giao | Điều kiện kết thúc |
|---|---|---|
| **1 · Đồng bộ** | Nối đủ **14 chức năng** ở bảng 3A, sửa và kiểm lại **7 chức năng** ở bảng 3B. Có biên nhận từng tệp trên app và danh sách đầy đủ ngay trên Admin. | Đạt 14/14 và 7/7 theo mục 8. Không thiếu, trùng do gửi lại, nhầm hồ sơ, tự ký hoặc yêu cầu chọn lại tệp đã nhận. |
| 2 · Cấu hình | Một nơi quản lý yêu cầu bằng chứng theo thao tác, công đoạn và thời điểm. | Hai giao diện cùng báo cần gì, còn thiếu gì. Máy chủ kiểm cùng phiên bản quy định, có lịch sử và người duyệt. |
| 3 · Mở rộng | Phủ 20 điểm ở mục 5, tận dụng phiếu và tệp đã có. | Mỗi điểm có nơi ghi, nơi xem, người phụ trách, điều kiện áp dụng và ca kiểm. Không đếm lại ảnh của cùng một lần ghi. |
| 4 · Kho bằng chứng | Tìm từ lô, mẻ, lệnh, công đoạn hoặc phiếu, quay lại được đúng nơi phát sinh. | Cùng quyền, cùng bộ lọc cho kết quả khớp với hồ sơ gốc, kể cả khi có nhiều trang. |
| 5 · Theo dõi và cảnh báo | Người phụ trách biết việc nào đang thiếu, đang gửi, chờ duyệt hoặc cần xử lý. | Số liệu truy ngược được đến từng việc. Nhắc đúng người, tự hết khi xử lý xong, không báo nhầm lúc ngoại tuyến. |

**Bản bàn giao đầu tiên gồm trọn mục 1.** Đưa bộ đếm, biên nhận, xử lý lỗi và nơi xem trên phiếu vào bản này. Kho tra cứu và báo cáo tổng hợp có thể làm sau. Có thể chuẩn bị danh mục quy định và mẫu kiểm song song mà không trì hoãn 14 đường nối.

### Ba rủi ro cần xử lý trước khi bàn giao

1. **App báo xong quá sớm.** Nếu lệnh thành công nhưng chỉ một phần ảnh đã gắn vào phiếu, dọn bộ nhớ có thể làm mất phần còn chờ. BC01 và BC02 phải có biên nhận theo từng tệp và chặn dọn sớm.
2. **Admin đọc thiếu hoặc nhận nhầm.** Đọc gói đầu, gói mới nhất hoặc chọn theo mã mẻ có thể bỏ sót tệp hay gắn sai lượt. BC03–BC07 phải đọc hết và đối chiếu đúng lần ghi, đúng dòng, đúng đích.
3. **Nhầm nhận đủ với đã duyệt.** Chấp nhận một ảnh không có nghĩa cả phiếu đã đạt. BC08 phải kiểm cả thứ tự duyệt, thiếu video, phiếu đã ký và việc thử lại không làm thay đổi tồn kho.

### Ví dụ nghiệm thu tại xưởng

Nhân viên chọn **3 ảnh, 1 video và 1 PDF** cho một lần sơ chế cho phép các loại tệp đó. Máy chủ nhận được hai tệp thì mất mạng. App giữ nguyên năm tệp và báo **Đã gửi 2/5**. Nếu máy chủ đã nhận danh sách, Admin thấy **2/5, đang đồng bộ**. Khi có mạng, app kiểm biên nhận và chỉ gửi tiếp ba tệp còn thiếu. Trên FRM-16, người có quyền mở được cả năm tệp, xem người gửi và thời gian, kể cả khi hai ảnh trùng tên. Bấm lại hoặc mở trên máy khác vẫn là năm. Phiếu vẫn chờ duyệt và ký theo quy định.

## 2. Căn cứ và phạm vi

Đối chiếu mã của bản thử `00156babd2b0214ebfc318ac01f2f28ec6c56827`. Lúc 10 giờ 16 ngày 16/12, Admin, app xưởng và API trên `.99` cùng bản. GitLab .66 có lượt #133 đạt 14/14 cho bản nền theo [sổ vận hành](../wp/M12-OPS-1512.md). Bản kế hoạch chưa có mã triển khai hoặc kết quả nghiệm thu mới.

- **Đơn vị đếm** là thao tác trên app. Có 19 loại việc dùng màn chung và hai màn ảnh riêng. Một loại việc có thể đi tới nhiều mẫu theo ngữ cảnh. Bốn công đoạn ở T06 tính một chức năng và phải kiểm riêng cả bốn. Con số 14 ở đây là số chức năng còn thiếu đường xem đầy đủ trên Admin. Các mẫu Admin bắt buộc bằng chứng được thống kê riêng.
- **Bảy đường đã có** mới cho thấy có cách chuyển hoặc tham chiếu ít nhất một phần. Kết quả kiểm tích hợp lưu ở bản `21cc5820a` có bốn ca gắn bằng chứng KCS sau sấy, đóng gói cấp 1, cấp 2 và KCS thành phẩm. Chưa chứng minh một lượt nhiều tệp trên Android đến đúng màn Admin.
- **Dữ liệu thử** đọc ngày 16/12 chưa có liên kết `MOBILE_WORKFLOW` hoặc bản ghi tải chung `mobile_operational_evidence_upload` để đối chiếu trọn luồng. Ảnh phiếu nhập sẵn có chưa xác định được nguồn app. Không suy ra dữ liệu sản xuất đã mất hay đã đồng bộ đủ từ các số này.
- **Ranh giới** là bằng chứng nội bộ M12. Không đổi điều kiện nhập, xuất, phát hành, ký KCS, đóng phiếu, nhả hàng, quyền nhà cung cấp hay trang QR công khai. Bằng chứng do chính Admin tải lên vẫn hiển thị và giữ lịch sử riêng.
- **Căn cứ nghiệp vụ** gồm M12-QT-010, M12-QT-024 và M12-QT-027, [D-m12-177, 202, 222, 223](../QUYET_DINH.md), danh mục biểu mẫu và luật trong `docs/quy-tac/`. Các ngưỡng, mốc chụp và trách nhiệm mới bên dưới là đề xuất trình chú Dũng. Chốt quy tắc thay đổi trước khi áp dụng.

## 3. Bảng đối chiếu app xưởng → Admin

**Quy ước chung.** Mỗi dòng có một nơi nhận gốc và có thể có thêm đường dẫn xem cùng tệp trên phiếu liên quan. Khi nghiệp vụ sinh phiếu sau, máy chủ giữ tệp theo lần thao tác, tự nối khi xác định được đúng phiếu. Không có hoặc có nhiều phiếu phù hợp thì hiện chờ xác định kèm lý do. Không lấy phiếu mới nhất cùng mẻ. Với bản đã ký, chỉ hiển thị liên kết đến chứng cứ phát sinh riêng, giữ nguyên dữ liệu và chữ ký gốc.

### 3A. Nối mới hoặc hoàn thiện đường xem cho 14 chức năng

| Mã | Nhân viên làm trên app | Admin nhận ở đâu | Điều kiện riêng phải kiểm |
|---|---|---|---|
| T01 | Tiếp nhận hàng giao trên phiếu đã có · `RAW_INTAKE_CAPTURE` | Chi tiết phiếu nhập nguyên liệu và FRM-09 theo lần nhận | Phân biệt ảnh chung, dòng hàng và lô. Hai lần giao cùng phiếu không lẫn ảnh. Phân biệt với T15. |
| T02 | KCS lô nguyên liệu · `RAW_LOT_QC` | Lần kiểm trên lô, dòng nhận tương ứng và phần KCS của FRM-09 | Ảnh mẫu, kết quả đo gắn đúng lượt kiểm, không thay kết luận và các chữ ký KCS. Kiểm cả lô kiểm lại. |
| T03 | Duyệt lô sẵn sàng · `RAW_LOT_READINESS` | Hồ sơ lô và lịch sử xác nhận sẵn sàng | Giữ từng lần duyệt, người duyệt và lý do. Gắn ảnh không tự chuyển lô hoặc cộng tồn. |
| T04 | Xuất nguyên liệu · `MATERIAL_ISSUE_EXECUTION` | Giao dịch xuất, dòng cấp theo lô và FRM-14 khi có đúng phiếu kế toán xuất | Phân biệt các lần cấp cho cùng lệnh. Không ghi ngược vào FRM-13 đã duyệt. |
| T05 | Xưởng nhận nguyên liệu · `MATERIAL_RECEIPT_CONFIRMATION` | Phiếu xưởng thực nhận, từng dòng chênh lệch và đường xem từ phiếu xuất | Từ `MATERIAL_ISSUE` tìm đúng lần nhận `OP_MATERIAL_RECEIPT`. Kiểm nhận từng phần, thiếu, thừa, sai lô, sai nguyên liệu, hư hỏng. Giữ điều kiện duyệt bằng chứng chênh lệch. |
| T06 | Ghi công đoạn · `PRODUCTION_STAGE_EXECUTION` | Sơ chế → FRM-16. Chế biến/nấu → `COOKING_LOG`. Cấp đông → FRM-28. Sấy thăng hoa → FRM-29. | Đúng lệnh, mẻ, công đoạn và lần ghi. Kiểm tạm dừng, làm tiếp, làm lại, tạo phiếu muộn. Ảnh vận hành sấy tách phần KCS sau sấy T17. |
| T07 | Gửi biên bản sơ chế · `PREPROCESSING_RECORD` | Biên bản sơ chế và FRM-16 của đúng lần ghi | T06 và T07 cùng tham chiếu một tệp thì chỉ hiện một lần trong tổng. Hai biên bản khác nhau phải còn riêng. |
| T08 | Vào ca, ra ca · `WORKFORCE_CHECK` | Chấm công FRM-15 theo nhân sự, lệnh, ca và chiều vào/ra | Tách lần vào và ra, kể cả qua ngày. Giới hạn người xem theo vai. Không mặc định yêu cầu chụp mặt hoặc giấy tờ cá nhân. |
| T09 | Báo tem in lỗi · `PACKAGING_PRINT_EXCEPTION` | Sự cố in và lệnh in gốc, liên kết FRM-19 nếu thuộc đóng gói cấp 2 | Giữ lý do, ảnh tem lỗi và đúng lượt in. Không tự tạo yêu cầu in lại. |
| T10 | Xin in lại tem · `PACKAGING_REPRINT_REQUEST` | Yêu cầu in lại, lịch sử duyệt, lệnh in gốc và FRM-19 nếu liên quan | Cho tham chiếu ảnh T09 của đúng sự cố. Hai yêu cầu cùng tem vẫn có lịch sử riêng. Không tự duyệt hay tự in. |
| T11 | Kiểm tem QR · `QR_CODE_VERIFY` | Kết quả kiểm của từng lần quét, mã QR và đơn vị đóng gói liên quan | Hai lần quét cùng mã phân biệt được. Kiểm mã không khớp, không đưa ảnh nội bộ ra QR khách. |
| T12 | Xác nhận nhập kho thành phẩm · `WAREHOUSE_FG_RECEIPT` | Mục **Ảnh thực nhận** của lần nhập kho, mở được từ FRM-22 | FRM-22 phải đủ bằng chứng được chấp nhận và ký trước bước xác nhận. Ảnh khi thực nhận là sự kiện sau ký. Không yêu cầu đăng lại ảnh cũ, không sửa nội dung đã ký, không nhập tồn lần hai. |
| T13 | Truy xuất tại hiện trường · `TRACE_FIELD_SCAN` | Nhật ký truy xuất nội bộ theo lần quét và đối tượng tìm được | Lưu bằng chứng của thao tác ghi nhận sau quét. Phân biệt với T11. Nếu chưa nhận diện được đối tượng thì giữ theo sự kiện, không gắn đoán vào lô. |
| T14 | Xác nhận khóa bán tại xưởng · `SALE_LOCK_FIELD_ACK` | Lịch sử xác nhận của quyết định khóa, đúng nơi, đối tượng và lượt xử lý | Xem ảnh dán thông báo hoặc tách hàng. Việc gửi, thiếu hay duyệt ảnh không tự khóa thêm, mở bán hoặc nhả hàng. |

### 3B. Bảo toàn đủ tệp ở 7 chức năng đã có đường nhận

| Mã | Việc trên app | Nơi nhận và cách hoàn thiện | Ca kiểm đặc thù |
|---|---|---|---|
| T15 | Nhập theo phiếu, ảnh sau tạo phiếu · `RAW_INTAKE_FIELD_CAPTURE` | Mục ảnh của phiếu vừa tạo và liên kết FRM-09. Lưu ảnh bền vững từ trước khi gọi máy chủ, nối mã tạm sang mã phiếu thật. | Đóng app, mở lại hoặc rời màn sau khi đã có số phiếu. Gửi tiếp từ hàng đợi. Ảnh chung không thay ảnh bắt buộc của từng dòng. |
| T16 | Lô cũ chờ kiểm | Đúng dòng phiếu nhập, lô, dòng tồn và đề nghị kiểm lại. Mở rộng từ tham chiếu ảnh đơn sang danh sách. | Đổi lô giữa chừng, mất phản hồi sau tải, tạo đề nghị lại. Mở đúng nháp, không tạo hai đề nghị, không sửa phiếu nhập đã khóa. |
| T17 | KCS sau sấy · `QC_AFTER_DRYING` | Phần KCS trên FRM-29 của đúng mẻ và lượt sấy. Không lập FRM-17 đã ngừng. | Gửi nhiều ảnh đo ẩm. Khi có hai phiếu có thể nhận, giữ chờ đối soát đến khi rõ phiếu. Không ép thêm video theo luật của ba bước trước. |
| T18 | Đóng gói cấp 1 · `PACKAGING_L1_EXECUTION` | FRM-18 theo đúng việc đóng gói `PACKAGING_JOB`, đủ các tệp của lần làm | Hai việc đóng gói cùng mẻ, chờ duyệt rồi gửi lại cùng lệnh. Không mất tệp thứ hai trở đi. |
| T19 | Đóng gói cấp 2 · `PACKAGING_L2_EXECUTION` | FRM-19 theo đúng việc đóng gói, tách ảnh thao tác với ảnh báo lỗi và xin in lại | Kiểm nhiều lượt, chờ chữ ký, lịch sử T09/T10 và đổi thứ tự duyệt. Không đếm chồng. |
| T20 | KCS thành phẩm · `FINISHED_GOODS_QC` | FRM-20 theo mẻ và lần kiểm, giữ thứ tự xác nhận đóng thùng nếu áp dụng | Hiện đủ ảnh, video, tệp kết quả khi phù hợp. Giữ KCS độc lập, không tự phát hành FRM-21. |
| T21 | Bằng chứng thu hồi · `RECALL_FIELD_EVIDENCE` | Hồ sơ vụ thu hồi, đúng hành động khắc phục (CAPA) và lịch sử hành động | Nhận mọi tệp của từng lượt, kể cả lượt bổ sung. Hai hành động cùng vụ không lẫn ảnh, không tự đóng vụ. |

## 4. Cách bảo đảm app gửi bao nhiêu, Admin nhận đủ bấy nhiêu

### 4.1. Một danh sách cho mỗi lần gửi

1. **Chọn và lưu.** Mỗi lần ghi có mã riêng. Mỗi tệp có mã ổn định từ lúc chọn, số thứ tự, loại bằng chứng, tên gốc, kiểu tệp, số byte và SHA-256 của bản thực gửi sau xử lý trên máy. Lưu nháp cùng người, thiết bị, nhiệm vụ, dòng hàng, công đoạn và thời điểm. Chờ xử lý xong mọi tệp trước khi chốt danh sách. Nếu thiếu chỗ hoặc có tệp không hợp lệ, chỉ rõ tệp đó, giữ phần đã lưu và cho sửa trước khi gửi. Không âm thầm bỏ tệp.
2. **Khai số lượng.** Ngay khi kết nối được, app gửi danh sách dự kiến gồm mã lần gửi, phiên bản và mã của từng tệp trước khi truyền nội dung. Máy chủ xác thực vai trò, nhiệm vụ và đích. Mất mạng từ trước bước này thì Admin chỉ biết chưa nhận danh sách. Không hiển thị 0/0 là đã đủ. Gửi bổ sung tạo lượt liên quan mới, giữ nguyên lịch sử lượt cũ.
3. **Nhận từng tệp.** Dùng lại khóa gửi của từng tệp khi thử lại. Máy chủ trả biên nhận gồm mã tệp app, mã tệp máy chủ, mã gói, mã hồ sơ, dung lượng, mã băm và trạng thái. Mất phản hồi thì tra biên nhận trước. Cùng mã và nội dung chỉ ghi một lần. Cùng mã khác nội dung phải báo xung đột. Khác mã thì giữ đủ, kể cả trùng tên hoặc trùng nội dung. Không dùng tên hay băm làm khóa duy nhất.
4. **Nối đúng hồ sơ.** Tra theo kết quả nghiệp vụ có thẩm quyền và quan hệ giữa các mã, kiểm lại người gửi, quyền, lệnh, mẻ, lần ghi, dòng và đích. Chỉ ghi một liên kết cho mỗi cặp tệp và nơi nhận hợp lệ. Mỗi nơi xem dùng lại tệp gốc. Tệp tải trước khi có phiếu được giữ theo nhiệm vụ, hiện ở danh sách chờ nối. Tự thử nối lại khi phiếu được tạo. Nếu có nhiều ứng viên, người có quyền xử lý phải chọn đúng nơi, ghi lý do và để lại nhật ký.
5. **Duyệt.** Đề xuất tạo một gói cho cùng lần gửi, đích và mục đích duyệt. Danh sách gói có đủ mọi tệp trước khi trình. Nếu bổ sung vào gói chưa trình, lưu phiên bản danh sách và dùng lại tệp đã nhận. Với gói đã duyệt hoặc bị trả, tạo lượt kế tiếp tham chiếu bản hợp lệ theo luật, giữ nguyên dấu vết cũ. Không cộng ảnh của một bước và video của bước khác cho đủ điều kiện. Không phụ thuộc gói nào được duyệt cuối.
6. **Hiện trên Admin.** Trả đủ các gói, từng tệp và trạng thái của đúng hồ sơ, cả tệp cũ và tệp mới từ app, Admin. Phân trang ổn định, có tổng số, xem trước hoặc tải đúng tệp theo quyền. Tách nguồn gửi, lần gửi, mục đích và lý do bị trả. Cập nhật sau khi máy chủ ghi nhận, tự làm mới khi màn đang mở hoặc khi mở lại. Không cần người dùng sao chép tệp giữa hai màn.
7. **Xác nhận và dọn.** Chỉ báo đã đồng bộ đủ khi có biên nhận xác minh tệp đã nằm trong kho, đọc được, đúng nội dung, đúng đích và có mặt trên đường đọc của Admin. Kiểm tra cả trường hợp cơ sở dữ liệu ghi trước khi tệp chuyển xong. Chỉ dọn bản tạm trên thiết bị khi cả lượt đã đối soát đủ. Không suy từ trạng thái thành công của lệnh, không xóa nháp chưa rõ nguồn khi dọn bộ nhớ.

**Cách giữ lịch sử.** Máy chủ tự tính mã băm và số byte của tệp thật để so với danh sách app. Giữ các gói đã ghi theo cơ chế chỉ thêm mới. Với mỗi gói có một phiếu đích chính theo ràng buộc hiện hành, các màn liên quan chỉ dẫn sang đúng bằng chứng được quyền xem. Không gỡ ràng buộc để gắn một gói vào nhiều phiếu khác nhau. Tách biên nhận và quan hệ nối thêm khỏi nội dung gói đã lưu.

### 4.2. Ba trạng thái cần nhìn riêng trên cả hai màn

| Câu hỏi của người dùng | Ví dụ hiển thị | Cách tính và việc tiếp theo |
|---|---|---|
| Tệp đến chưa? | Đã gửi 5/5 · Đã gắn vào phiếu 4/5 | So khớp từng mã theo lượt, số byte, mã băm và hồ sơ. Tệp còn lại chờ nối, không yêu cầu tải lại. |
| Đã đủ theo quy định chưa? | Đã nhận 5/5 · Còn thiếu 1 video | Chỉ tính tệp đúng loại, đúng lần ghi, đúng mục đích, trạng thái hợp lệ. Chỉ bổ sung phần thật sự thiếu. |
| Hồ sơ đã được duyệt chưa? | Đủ ảnh và video · Chờ KCS ký | Duyệt bằng chứng, ký phiếu và thực hiện nghiệp vụ có trạng thái riêng. Nêu rõ người tiếp nhận và lý do nếu bị trả. |

**Đối chiếu cuối lượt.** Tập mã tệp đã chốt trên app phải bằng tập mã tệp đã lưu, đọc được và hiển thị cho đúng người trên Admin sau khi quy về cùng mã gốc. So theo từng đích được phân cho tệp. Tổng hợp cả hồ sơ chỉ đếm một lần mỗi tệp, dù có nhiều liên kết. Một tệp thiếu và một tệp thừa vẫn là lỗi dù hai bên cùng ghi 5/5. Số tệp app là mẫu số chuyển tệp, không phải số tệp tối thiểu theo quy định.

### 4.3. Ngoại tuyến, dữ liệu cũ và trường hợp lỗi

- **Mất mạng hoặc đóng app.** Lưu bền danh sách, tệp, khóa gửi, biên nhận và lệnh chờ. Cho khôi phục sau khi mở lại, cả hai màn ảnh riêng. Chạy tiếp khi app có thể kết nối, kể cả từ Hàng đợi. Không bắt người dùng về đúng màn cũ. Lệnh đã ghi phải tiếp tục bước nối hoặc chờ ký mà không nhân đôi nhập, xuất, duyệt, sự cố, in tem hay hành động thu hồi.
- **Đổi ca, thiết bị, người dùng hoặc quyền.** Chỉ người có quyền được xem, gửi tiếp hoặc xử lý. Không tự chuyển nháp sang tài khoản, lô hoặc thiết bị khác. Giữ nháp khi hết phiên. Hai tab gửi đồng thời chỉ sinh một kết quả. Tệp bị từ chối vì quyền hoặc sai đích phải hiện lý do, tránh vòng lặp gửi vô hạn.
- **Giới hạn tệp.** Dùng một nguồn quy định cho app, API và máy chủ trung gian, kiểm cả dung lượng sau nén. Bản nền kiểm 25 MiB chung trên app, mặc định API là 10 MiB cho ảnh, 25 MiB cho PDF, 100 MiB cho video. Đối chiếu cấu hình thực trước khi công bố. Giữ từng màn đúng loại hỗ trợ, hai màn riêng bắt đầu bằng nhiều ảnh. Không tự mở thêm định dạng hoặc giảm chất lượng chứng cứ.
- **Dữ liệu đang chờ trên máy.** Nâng phiên bản hàng đợi, kho tệp ngoại tuyến và kho ảnh phiếu bằng cách giữ nguyên mã, thứ tự, chủ sở hữu và nội dung. Với bản cũ ghi đã gắn mà thiếu biên nhận thì tra lại máy chủ. Hoãn làm mới ứng dụng khi đang lưu dở. Kiểm cả lúc trở về bản cũ, ngăn bản cũ xóa phần chưa đối soát.
- **Lịch sử trên máy chủ.** Chạy thống kê chỉ đọc trước. Tách nhóm đủ liên kết, còn tệp nhưng thiếu liên kết, có nhiều nơi nhận, mất nội dung, sai băm, thiếu danh sách gốc. Chỉ nối thêm khi có căn cứ duy nhất và được phép, không sửa bản đã ký. Đối chiếu trước và sau, chạy lần hai phải phát sinh 0 liên kết mới. Nếu không còn nội dung ở thiết bị, máy chủ hay bản sao lưu thì lập danh sách ngoại lệ. Không cam kết khôi phục tệp đã mất hoặc chứng nhận đủ khi không biết số gốc.

## 5. Cấu hình và mở thêm 20 điểm bằng chứng

### 5.1. Mục 2 · Cấu hình vận hành trên Admin

Mở rộng mục **Cấu hình vận hành → Bằng chứng**. Khóa `mobile.extra_required_evidence` đang bổ sung yêu cầu theo 18 loại việc, chưa mô tả đủ số lượng, thời điểm hay từng hành động. Kế thừa cấu hình và phiên bản hiện tại. Không cần sửa mã mỗi lần đổi một yêu cầu nghiệp vụ.

| Nhóm cấu hình | Cách sử dụng |
|---|---|
| Áp dụng ở đâu | Nghiệp vụ, thao tác, mẫu phiếu, loại đối tượng, dòng, công đoạn, thời điểm trước/trong/sau, ngoại lệ và vai thực hiện. Phân biệt phiếu nhập sẵn với tạo phiếu tại xưởng. |
| Cần bằng chứng gì | Cho đính kèm, nhắc, bắt buộc hoặc bắt buộc khi có điều kiện. Chọn loại bằng chứng, số tối thiểu từng loại, quy định theo lần hay theo dòng, mốc kiểm, người duyệt, thời hạn bổ sung. |
| Lấy tệp từ đâu | Tự nhận tệp xưởng hoặc tệp đã có trên cùng hồ sơ nếu đúng mục đích và quyền. Xem rõ tệp nào đã đáp ứng điều kiện. Không bắt tải ở cả hai giao diện. Ảnh trước và sau có mục đích khác nhau. |
| Ai có quyền thay đổi | Người lập đề xuất khác người duyệt theo `OPERATIONAL_CONFIG_APPROVE`. Có lý do, so sánh trước/sau, xem thử số hồ sơ bị ảnh hưởng, giờ hiệu lực, lịch sử và cách quay về quy định trước bằng phiên bản mới. |
| Hiệu lực và ngoại tuyến | Lưu phiên bản áp dụng cùng lần ghi. Máy chủ kiểm lại trên cả hai đường gửi. Đổi quy định trong lúc mất mạng phải giải thích chênh lệch, giữ tệp đã nhận và bảo toàn hồ sơ đang xử lý. Không hồi tố phiếu đã ký. |

**Giữ các quy tắc đã chốt.** Sơ chế, chế biến và cấp đông cần ít nhất một ảnh và một video trong cùng gói được duyệt cho từng bước. Giữ duyệt cả gói, vai độc lập và điều kiện ký của từng phiếu. Sấy thăng hoa, ảnh đo ẩm và kiểm sau sấy có quy định riêng. Không cho cấu hình mới hạ điều kiện đã có. Hồ sơ nguồn gốc đã xác minh vẫn khóa. Vệ sinh thiết bị chỉ ghi nhận. Không tự thay quyền lập, duyệt và bàn giao đang chờ quyết định D-m12-222.

### 5.2. Mục 3 · Danh sách 20 điểm cần bổ sung hoặc mở rộng

Đề xuất cho phép đính kèm ở cả 20 điểm. Cột cuối là cách áp dụng đề nghị, chưa phải quy định mới. Tận dụng đường nhận T01–T21 trước. Chỉ thêm màn hoặc loại sự kiện khi thiếu nơi ghi. Phân công dưới đây là vai thao tác dự kiến, cần đối chiếu quyền khi thực hiện.

| Mã | Nơi làm và người ghi | Tệp cần lưu, nơi Admin xem | Đề xuất áp dụng |
|---|---|---|---|
| M01 | Kiểm tra thiết bị đầu lệnh · Người kiểm | Ảnh tình trạng và thông số từng máy trên phiếu kiểm tra thiết bị theo lệnh | Nhắc khi bình thường, cần ảnh khi có bất thường. Giữ điều kiện đầu lệnh ký đạt hoặc đạt có phương án. Tách kiểm đầu ca. |
| M02 | Vệ sinh thiết bị · Người vệ sinh | Ảnh trước, sau trên phiếu vệ sinh theo máy, có thể gắn mẻ và bước | Chỉ ghi nhận theo M12-QT-027, không chặn bắt đầu hay chuyển công đoạn. |
| M03 | Vệ sinh khu vực · Tổ phụ trách | Ảnh trước, sau tại khu vực và ca, thêm bản ghi khu vực riêng nếu chưa có | Nhắc cuối ca hoặc khi chưa đạt. Không lập máy giả để chứa ảnh. |
| M04 | Báo sự cố máy · Người vận hành | Ảnh hoặc video hiện trạng, vị trí lỗi, thời điểm trên sự cố của máy | Cho báo ngay, bổ sung khi an toàn, nhắc trước khi đóng sự cố. |
| M05 | Bảo dưỡng, sửa chữa · Kỹ thuật | Ảnh trước, sau và biên bản phụ tùng theo lần xử lý trên phiếu | Đề xuất cần kết quả sau sửa khi kết thúc. Giữ quan hệ từ mã phiếu tạm sang mã thật. |
| M06 | Kiểm tra và bàn giao lại máy · Người kiểm, người nhận | Kết quả chạy thử, ảnh hoặc biên bản bàn giao đúng bước của phiếu | Tách bước kiểm và nhận lại. Giữ quyền hiện tại trong lúc chờ chốt phân vai. |
| M07 | Thu hoạch sâm · Tổ thu hoạch | Ảnh vùng trồng, lần thu, cân, mã lô và biên bản thu thực tế, dẫn về FRM-07 | Đề xuất cần ảnh theo lần thu. FRM-07 là yêu cầu. Bổ sung sự kiện thu thực tế nếu thiếu. |
| M08 | Cân nguyên liệu trước sản xuất · Kho và xưởng | Ảnh mặt cân, nhãn lô cho từng dòng và lần cân khi cấp hoặc nhận | Dùng lại ảnh T04/T05 đúng dòng. Cần ảnh khi cân lại hoặc lệch định mức. |
| M09 | Chuyển vị trí hoặc chuyển kho · Kho giao, kho nhận | Ảnh kiện, vị trí đi và đến theo từng lượt giao, nhận | Tách hai đầu. Hiện có chuyển vị trí trong kho. Nếu chưa có nghiệp vụ liên kho, tách phần tạo chứng từ liên kho để phê duyệt riêng. |
| M10 | Kiểm kê · Tổ kiểm kê | Ảnh số đếm, nhãn, biên bản theo kho, vị trí, lô và lần đếm | Cần ảnh khi chênh lệch. Nếu mới có điều chỉnh thì bổ sung phiên kiểm kê riêng, không tự điều chỉnh tồn. |
| M11 | Trả nguyên liệu dư · Xưởng và kho | Ảnh cân trả, nhãn lô, tình trạng theo dòng đã cấp, phiếu trả và lần nhận | Nhắc khi trả, cần ảnh khi lệch hoặc hư hỏng. Giữ xác nhận kho. |
| M12 | Cách ly nguyên liệu không đạt · KCS và kho | Ảnh nhãn cách ly, vị trí, tình trạng theo lô và lần xử lý | Cách ly trước, bổ sung sau khi an toàn. Không tự gỡ cách ly. |
| M13 | Đo nhiệt độ nấu · Người vận hành | Ảnh đồng hồ hoặc bản ghi thiết bị theo lần đo trên `COOKING_LOG` | Dùng lại ảnh T06 đúng mốc. Đề xuất yêu cầu khi vượt ngưỡng, giữ video công đoạn. |
| M14 | Đo nhiệt độ cấp đông · Người vận hành | Ảnh nhiệt độ, thời gian theo máy và lần đo trên FRM-28 | Theo mốc được duyệt, nhắc khi có sai lệch. Không đặt cứng nhiệt độ trong mã. |
| M15 | Theo dõi sấy thăng hoa · Người vận hành | Ảnh bảng thông số đầu, giữa, cuối hoặc tệp nhật ký máy trên FRM-29 | Tách mốc vận hành và KCS đo ẩm T17. Không tự áp điều kiện video của bước trước. |
| M16 | Đóng thùng cấp 3 · Tổ đóng gói | Thêm thao tác trên app, ảnh thùng, tem, niêm phong theo lượt và FRM-30 | Chỉ áp dụng nếu có đóng thùng. Trường hợp được phép bỏ qua phải giữ nguyên. |
| M17 | Kiểm mẫu tem trước in · Người in và người kiểm | Ảnh mẫu, tệp in theo phiên bản và lệnh in | Ưu tiên lần in đầu, đổi mẫu hoặc in lại. Tách mẫu in xưởng với mẫu bao bì nhà cung cấp. |
| M18 | Hao hụt bất thường · Tổ trưởng và KCS | Ảnh cân, hiện trạng, giải trình theo dòng, bước và quyết toán mẻ | Cần khi vượt ngưỡng cấu hình. Tái dùng ảnh đúng dòng khi đối chiếu cuối mẻ. |
| M19 | Tiêu hủy thực tế · Kho và người chứng kiến | Ảnh trước, trong, sau cùng biên bản của lần tiêu hủy. Xem từ yêu cầu FRM-23 và ghi giảm FRM-24 | Phân biệt phê duyệt yêu cầu, thực hiện và ghi giảm. Không tự trừ tồn khi có ảnh. |
| M20 | Nhận hàng trả về, đưa vào cách ly · Kho nhận | Ảnh kiện, mã lô, tình trạng và vị trí cách ly theo lần trả, liên kết vụ thu hồi nếu có | Ưu tiên ghi nhận ngay khi trả. Không cản cách ly khẩn, không dùng ảnh thay xử lý CAPA hay xác nhận khóa bán. |

## 6. Nơi tra cứu và theo dõi

### 6.1. Mục 4 · Kho bằng chứng nội bộ

- **Tra cứu hai chiều.** Từ phiếu chọn “Xem tất cả bằng chứng”. Từ kho mở đúng phiếu, dòng và lần ghi. Tìm theo lệnh sản xuất, mẻ, lô nguyên liệu hoặc thành phẩm, công đoạn, ca, máy, phiếu, việc đóng gói, vụ thu hồi, khoảng thời gian, người gửi, nguồn và trạng thái.
- **Hiển thị.** Xem theo trình tự thao tác hoặc danh sách tệp. Mỗi dòng có ảnh thu nhỏ khi phù hợp, loại, dung lượng, nguồn, thời gian chụp nếu có, thời gian máy chủ nhận, người ghi, các nơi đang liên kết và lịch sử duyệt. Tách tệp chưa xác định hồ sơ vào hàng chờ có người xử lý.
- **Nguồn dữ liệu.** Dùng chỉ mục trên các nguồn gốc, không tạo kho bản sao. Một mã nguồn chuẩn và mã tệp chỉ tính một lần. Hai đường đọc ảnh nhập của nhân viên và nhà cung cấp có thể dẫn đến cùng bản ghi. Giữ cả liên kết biểu mẫu cũ lẫn liên kết thêm sau. Lọc và phân trang từ máy chủ theo thứ tự ổn định, kiểm cả trang sau khi có thêm tệp.
- **Quyền.** Kiểm quyền tại từng hồ sơ trước khi hiện số lượng, kết quả tìm, hình xem trước, tải hoặc xuất danh sách. Người xem phiếu chỉ thấy liên kết được phép. Ghi lịch sử truy cập và điều chỉnh. Không cấp quyền đọc rộng chỉ vì cùng mẻ. Không chuyển bằng chứng nội bộ sang thư viện công khai, QR khách, M3 hoặc M7.
- **Vận hành.** Theo dõi tổng dung lượng, lượng tăng theo loại và lượt, tệp không đọc được và tồn đọng chưa nối. Dự trù bằng số lượt thực tế nhân dung lượng bình quân và thời hạn lưu đã duyệt, tính cả sao lưu. Chưa có quy định mới thì giữ nguyên thời hạn và cách lưu hiện hành.

### 6.2. Mục 5 · Báo cáo và cảnh báo

| Chỉ số | Công thức và cách đọc |
|---|---|
| Tệp đã đồng bộ | Số mã tệp kiểm khớp hoàn toàn / số mã tệp trong các danh sách đã nhận, kể cả tệp tự nguyện. Hiển thị số lượt chưa có danh sách riêng. |
| Lượt đã đồng bộ đủ | Số lượt khớp toàn bộ tệp và đích / số lượt có gửi tệp và có danh sách. Một lượt 4/5 vẫn là một lượt chưa đủ. |
| Việc đủ bằng chứng | Số việc đáp ứng đúng yêu cầu / số việc đến hạn áp dụng quy định bắt buộc. Mẫu số lấy từ danh sách việc, gồm cả việc chưa gửi tệp nào. Loại việc hủy hợp lệ, được miễn hoặc không áp dụng phải có lý do. |
| Việc đã được duyệt | Số việc đạt điều kiện duyệt / số việc thuộc diện cần duyệt đã đến hạn. Hiện riêng đủ tệp chờ duyệt, bị trả, quá hạn. Ký phiếu là bước tiếp theo. |

Không có mẫu số thì ghi **Không có việc áp dụng**. Báo cáo theo ca, ngày, mẻ và bộ phận. Bấm vào từng số phải ra đúng danh sách theo cùng quyền, mốc thời gian và phiên bản quy định. Ví dụ 10 việc đến hạn, 2 miễn có lý do, 6 đủ thì tỷ lệ đủ là 6/8 = 75% kể cả khi 2 việc còn lại chưa từng gửi.

| Tình trạng | Người nhận đề xuất | Nút xử lý |
|---|---|---|
| Chưa có danh sách, đang gửi dở, mất mạng | Người ghi và tổ trưởng khi đến hạn | Mở Hàng đợi, xem tệp đang chờ. Chưa có dữ liệu từ máy thì không kết luận mất tệp. |
| Đã tải nhưng chưa có phiếu, có nhiều đích, tệp không mở được | Phụ trách hồ sơ hoặc vận hành kỹ thuật theo lỗi | Xem lý do, tra biên nhận, nối lại, khôi phục tệp gốc hoặc xử lý ngoại lệ có nhật ký. |
| Thiếu ảnh, video, tài liệu đúng loại hoặc bị trả | Người làm và người phụ trách công đoạn | Mở đúng lần ghi, chỉ rõ loại thiếu, lý do bị trả và phần có thể dùng lại. |
| Đủ nhưng còn chờ duyệt hoặc ký | Người có quyền duyệt hoặc ký ở bước đó | Mở hồ sơ và toàn bộ tệp, xử lý theo quyền. |

Ưu tiên **Việc cần làm** và chuông Admin, app hiển thị trạng thái của việc được giao. Một cảnh báo đang mở cho mỗi việc, nguyên nhân và phiên quy định. Đồng bộ lại chỉ cập nhật cảnh báo hiện có. Đóng khi hết lý do, ghi lại khi tái phát. Thời hạn nhắc và chuyển cấp đặt trong cấu hình. Chưa kích hoạt gửi Zalo, thư điện tử hay kênh ngoài.

### 6.3. Ba nội dung trình chú Dũng khi mở rộng

1. **Điểm nào bắt buộc và bắt buộc lúc nào?** Đề xuất mở chỗ đính kèm ở 20 điểm, giữ các quy tắc hiện hành, ưu tiên yêu cầu tại chênh lệch, bất thường và tiêu hủy. Cho bổ sung sau xử lý khẩn.
2. **Ai được xem, duyệt và nhận nhắc?** Đề xuất theo quyền hồ sơ gốc, hạn chế riêng dữ liệu nhân sự, chuyển cho người phụ trách khi quá hạn. Giữ nguyên phân vai đang dùng tới khi có quyết định.
3. **Mốc bổ sung và thời hạn lưu theo loại hồ sơ là bao lâu?** Đề xuất xác định theo ca, hạn công việc và loại chứng từ sau khi đo dung lượng thử. Chưa tự đặt ngày xóa hay chặn mới.

Các nội dung trên không làm chậm phần chuyển đủ tệp đã được phép gửi trong 14 chức năng.

## 7. Gói triển khai, người phụ trách và thứ tự ghép

**Phân công dự kiến.** Nguyễn Quốc Toàn điều phối, đối chiếu yêu cầu, rà kết quả và tổ chức nghiệm thu. Nhóm triển khai M12 trên máy chú Dũng viết mã, kiểm thử và cung cấp kết quả CI theo phân công hiện hành. Người kiểm độc lập rà các thay đổi liên quan quyền, trạng thái, chữ ký, dữ liệu và tồn kho. Xưởng, KCS, kho và người duyệt thao tác theo vai. Chú Dũng duyệt thay đổi nghiệp vụ. Chưa giao triển khai trong lượt lập kế hoạch này.

Dùng checkout chính `ginsengfood-ops-core`, nhánh `main`. Trước mỗi gói, đối chiếu lại bản đang chạy, mã mới, khóa tệp, thay đổi giao diện đang dở và luật đã duyệt. Tách quy định nghiệp vụ cần sửa vào `docs/quy-tac/` trước khi viết phần phụ thuộc. Phạm vi dưới đây gồm kiểm thử tương ứng. Bảng ghi **điều kiện bắt đầu và kết thúc**, chưa có ngày triển khai do Nguyễn Quốc Toàn ấn định.

| WP | Bắt đầu khi, đầu mối | Phạm vi ghi dự kiến và tệp dùng chung | Xong khi | Mức |
|---|---|---|---|---|
| BC00 · Danh mục và mẫu kiểm | Có kế hoạch, Nguyễn Quốc Toàn cùng phụ trách xưởng, kho, KCS | Tài liệu, bảng T01–T21, dữ liệu thử ẩn danh, đặc tả danh sách tệp và biên nhận | Mỗi dòng có điểm gửi, đích, khóa phân biệt, vai xem, trường hợp đến muộn, hồ sơ ký và mẫu kết quả. Chỉ rõ quy tắc nào giữ nguyên. | Thường |
| BC01 · Nền nhận tệp | Sau BC00, nhóm API và dữ liệu | Hợp đồng mobile, tải tệp, kho riêng, liên kết phiếu, đối soát, chỉ mục và thay đổi dữ liệu nếu cần. Một đầu mối giữ phần dùng chung. | Nhận, tra, nối lại theo từng tệp. Thử mất phản hồi, nhiều gói, tệp chưa chuyển xong, thiết bị cũ. Có báo cáo lịch sử chỉ đọc. | Nguy hiểm |
| BC02 · App và hàng đợi | Khi hợp đồng BC01 ổn định, nhóm app | `apps/shopfloor-pwa/src`, màn chi tiết, hai màn riêng, bộ nhớ ngoại tuyến, hàng đợi, trạng thái và nâng phiên bản | Đóng mở lại không mất nháp đã lưu. Có số từng bước, tự tiếp tục phần thiếu, không dọn sớm. Kiểm T15 và T16 với nhiều ảnh. | Nguy hiểm |
| BC03 · Admin nhận đủ | Cùng điều kiện BC02, nhóm Admin và người giữ phần đọc | Đọc bằng chứng theo phiếu, `useFormEvidencePacket.ts`, `BoardFormViewContainer.tsx`, các ngăn xem chi tiết, tổng hợp trạng thái duyệt | Đọc mọi gói theo đúng quyền, kể cả quá 10 gói. Tệp thêm trên Admin không che tệp app. Đảo thứ tự duyệt không làm sai kết quả. | Nguy hiểm |
| BC04 · Nguyên liệu | Sau BC01, nhóm nguyên liệu | T01–T05, phiếu nhập, lô, xuất và nhận tại xưởng, liên kết FRM-09/14, ngăn bằng chứng nhận | 5/5 luồng đúng phiếu, dòng, lần nhận và chênh lệch. Tách ảnh chung với ảnh từng dòng. | Nguy hiểm |
| BC05 · Sản xuất và ca | Sau BC01, nhóm sản xuất | T06–T08, sự kiện sản xuất, sơ chế, nhân sự, FRM-15/16/28/29 và `COOKING_LOG` | 3/3 luồng, cả bốn bước của T06, ca qua ngày, giữ điều kiện duyệt và liên kết phiếu đến muộn. | Nguy hiểm |
| BC06 · Tem, kho, truy xuất | Sau BC01, nhóm đóng gói, kho và truy xuất | T09–T14, sự cố in, in lại, kiểm QR, thực nhận, nhật ký truy xuất và xác nhận khóa | 6/6 luồng, T12 giữ nguyên phiếu ký, hai loại quét có đúng đích. Không đổi tồn, quyền công khai hay khóa bán ngoài lệnh nghiệp vụ. | Nguy hiểm |
| BC07 · Bảy đường cũ và lịch sử | Khi BC01–BC03 dùng được, nhóm tích hợp | T15–T21, bộ nối phiếu sau sấy, đóng gói, KCS, thu hồi, gắn ảnh phiếu nhập và kiểm lại, báo cáo đối soát | 7/7 đường giữ toàn bộ tệp. Lần đối soát lịch sử thứ hai không phát sinh liên kết. Có danh sách ngoại lệ và nguyên nhân. | Nguy hiểm |
| BC08 · Chốt đồng bộ | Sau BC02–BC07, kiểm độc lập và người dùng | Bộ kiểm, kịch bản thử và biên bản mục 8. Không ghép thêm tính năng trong khi chấm bản | Đúng mã phiên bản, đủ 14/14 và 7/7, có bằng chứng kiểm từng tệp và biên bản theo vai. Đây là mốc bàn giao ưu tiên 1. | Nguy hiểm |
| BC09 · Cấu hình | Soạn bảng quy định song song, triển khai sau BC08 và phần luật liên quan | `OperationalConfig`, `OperationalConfigTab.tsx`, kiểm ở máy chủ, hiển thị yêu cầu trên hai giao diện | Kiểm vai lập, duyệt, thời điểm hiệu lực, thay đổi khi ngoại tuyến, quay lại quy định trước và phiếu đã ký. | Nguy hiểm |
| BC10 · Mở rộng | Sau BC09, chủ nghiệp vụ cùng nhóm theo từng màn | Ba lượt theo nơi làm việc. Thiết bị M01–M06, nguyên liệu và kho M07–M12, sản xuất và xử lý M13–M20 | Nghiệm thu từng điểm, đủ 6 + 6 + 8. Tách phần cần thêm nghiệp vụ gốc, giữ trạng thái chưa đạt đến khi có nơi ghi và đọc thật. | Nguy hiểm |
| BC11 · Kho bằng chứng | Sau BC08, có thể song song BC09, nhóm tra cứu | Chỉ mục đọc, quyền, màn kho riêng, liên kết mở hồ sơ, nhật ký truy cập | Tìm đúng, mở đúng, đếm đúng mọi trang. Kiểm chéo người khác ca, nhà cung cấp, QR khách và phiếu khóa. Bổ sung nguồn BC10 theo từng lượt. | Nguy hiểm |
| BC12 · Theo dõi | Có BC09 và BC11, nhóm báo cáo | Số liệu theo việc, `EfOperationalWorkItemReader.cs`, `WorkItemsBell.tsx` và danh sách việc của app | Bốn chỉ số khớp dữ liệu gốc, cảnh báo đúng người, không lặp, tự đóng. Kiểm lại khi đủ 20 điểm BC10. | Thường, kiểm riêng quyền đọc |

**Hai sóng đầu cùng phục vụ ưu tiên 1.**

- **Sóng 1.** BC00 → BC01 → BC02 và BC03. Làm xuyên suốt T05 có chênh lệch và T06 sơ chế trước để chứng minh ảnh, video, nhiều dòng, mất mạng và phiếu đến muộn. Đó là hai ca đầu của BC04 và BC05. Không đánh dấu xong cả gói dựa trên hai ca này.
- **Sóng 2.** Hoàn tất BC04, BC05, BC06 rồi ghép BC07 → BC08. Đối chiếu đủ 5 + 3 + 6 = 14 đường thiếu, sau đó kiểm lại 7 đường đã có. Chỉ công bố hoàn tất đồng bộ khi tất cả đạt trên cùng bản.
- **Sau đồng bộ.** BC09 → BC10. BC11 có thể đi cùng BC09. BC12 dùng cấu hình và kho, kiểm hết các điểm mở rộng trước khi chốt cả 5 mục.

**Tránh ghi đè.** Một đầu mối giữ hợp đồng chung, `SyncMobileOperationalEventsHandler.Dispatch*.cs`, `Helpers.cs`, đăng ký dịch vụ, thay đổi cơ sở dữ liệu, phần duyệt và bảng phiếu dùng chung. Tách xử lý từng nhóm vào tệp riêng. Nhóm app giữ hàng đợi và hai màn ảnh. Nhóm Admin giữ bộ xem chung. Ghép lần lượt các sửa đổi cùng tệp, bao gồm tích hợp với phần sửa câu chữ D-m12-227. Chỉ chạy song song trên các phạm vi đã tách khóa.

## 8. Phiếu kiểm và cách đưa vào sử dụng

### 8.1. Bộ kiểm ưu tiên 1

| Nhóm kiểm | Cách thực hiện trên dữ liệu thử | Kết quả bắt buộc |
|---|---|---|
| K01 · Đếm và mở từng tệp | Với từng T01–T21 chạy ba bộ 1, 5, 12 tệp, tổng 63 ca cơ sở. Dùng ảnh riêng ở T15/T16, trộn ảnh, video và PDF khi được phép. Thử thêm hồ sơ có trên 10 gói và nhiều trang. | So mã, tên gốc, loại, số byte và SHA-256 của bản thực gửi với nội dung đọc lại trên Admin. Nếu giới hạn mỗi lượt thấp hơn, kiểm giới hạn và nhiều lượt trên cùng hồ sơ. Một tệp vẫn phải đến khi được gửi, nhưng có thể chưa đủ điều kiện duyệt. |
| K02 · Phân tuyến | Chạy thêm từng bước T06, nhiều dòng một phiếu, nhiều lần trên một lô, hai việc cùng mẻ, hai phiếu cùng loại, phiếu tạo sau và phiếu đã ký. | Đúng từng nơi nhận, không lẫn. Không gắn tự động khi có nhiều đích, tự hoàn tất khi có đích duy nhất hợp lệ. Không thay bản đã ký. |
| K03 · Sự cố truyền | Mất mạng sau tệp 2/5, mất phản hồi tải, mất phản hồi lệnh, đóng app, mở lại, bấm đôi, hai tab, hết chỗ, bản cũ chuyển sang bản mới. | Có trạng thái thật trên cả hai bên. Thử lại chỉ truyền phần thiếu, không phát sinh bản ghi nghiệp vụ thứ hai. Không tự xóa phần chưa xác nhận. |
| K04 · Nội dung | Hai tệp trùng tên khác nội dung, hai mã khác nhau cùng nội dung, cùng mã đổi nội dung, tệp hỏng, sai định dạng, dưới/bằng/vượt giới hạn. | Giữ tệp riêng theo mã, báo rõ tệp lỗi. Không ghi nhận đủ khi cộng nhầm, đọc không được hoặc sai mã băm. |
| K05 · Duyệt | Thiếu video, đủ ảnh và video trong cùng gói, hai gói có kết quả trái nhau, duyệt đảo thứ tự, trả một tệp ở nơi cho phép, bổ sung và ký lại đúng bước. | Không tự duyệt. Chỉ dùng bằng chứng đúng mục đích và quy tắc. Tệp bổ sung không xóa lịch sử hay làm thay đổi chữ ký cũ. |
| K06 · Quyền và hồi quy | Hai tài khoản khác ca, đổi người, thu hồi quyền, thử quyền nhà cung cấp và khách, đối chiếu tồn trước và sau, quét cùng tem hai lần. | Người được phép mở đủ, người không có quyền không biết tên, số lượng, ảnh hoặc nội dung. Không nhân đôi bút toán, ký, in, phát hành hoặc đổi trạng thái khóa. |
| K07 · Lịch sử và khôi phục | Phục hồi bản sao cơ sở dữ liệu và kho tệp trong môi trường tách biệt, kiểm giải mã, đối soát hai lần, nâng và lùi phiên bản. | Đọc lại khớp nội dung và liên kết, không tạo thêm tệp hoặc liên kết ở lần hai. Có danh sách riêng cho lịch sử không thể xác minh. |
| K08 · Mục 2–5 | Đổi quy tắc có phiên bản, thử từng M01–M20, tra theo mẻ và lô, việc chưa có tệp, trường hợp miễn, bị trả, đủ lại và nhắc quá hạn. | Hai giao diện, kho, số liệu và cảnh báo khớp cùng một nhóm việc. Duy trì K01–K07 sau mỗi lượt mở rộng. |

**Mẫu ghi một ca.** Mã T hoặc M, mã bản app/API/Admin, vai, thiết bị, mã lệnh, mã hồ sơ thử, danh sách tệp dự kiến, đã nhận, đã nối, mở được, tệp thiếu/thừa/sai, mã băm so khớp, kết quả duyệt, xử lý khi gửi lại, ảnh chụp màn hình đã che thông tin, người kiểm và kết luận. Lưu bảng từng tệp ở nơi nội bộ được phép, sổ công khai chỉ ghi kết quả tổng hợp và mã thử.

**Điều kiện đạt ưu tiên 1.** Mỗi dòng T01–T21 phải có kết quả riêng, cả bốn bước T06 đều đạt. Với mọi lượt thành công, số tệp khớp 100%, số thiếu, trùng do thử lại, sai hồ sơ, sai nội dung, lộ quyền và số lần phải chọn lại tệp đã nhận đều bằng 0. Các ca lỗi phải báo đúng trạng thái và khôi phục được khi nguyên nhân được xử lý. Một luồng lỗi vẫn ghi chưa đạt. Không lấy tỷ lệ trung bình để bù.

### 8.2. Trình tự triển khai và quay lui

1. **A · Chốt mã.** Kiểm riêng từng nhóm, kiểm tích hợp với dữ liệu giả, kiểm độc lập các gói Nguy hiểm, chạy CI đầy đủ trên đúng mã ứng viên. Chụp số lượng tệp, trạng thái và liên kết trước thay đổi. Thử nâng từ bản đang chạy và từ dữ liệu rỗng, phục hồi cả dữ liệu lẫn tệp. Giữ khả năng đọc bản cũ.
2. **B · Thử trên môi trường được phép.** Sau duyệt phần luật liên quan và được phép triển khai, đưa phần lưu và API tương thích lên trước, kế đến Admin đọc được cả hai dạng, cuối cùng app gửi theo bản mới. Kiểm một nhóm thử với T05/T06, sau đó đủ 21 luồng trên Android và Admin máy tính bằng đúng vai. Đối chiếu số liệu giữa hai thiết bị. Thử lại khi nâng từ hàng đợi cũ.
3. **C · Nghiệm thu.** Xưởng, kho và KCS thực hiện theo phiếu. Nguyễn Quốc Toàn hoặc chủ dự án ghi kết quả, mã bản và ngoại lệ. Các chức năng cấu hình, mở rộng, kho và cảnh báo có biên bản riêng sau mốc BC08.
4. **D · Vận hành.** Chỉ mở theo phạm vi được duyệt. Theo dõi số lượt thiếu, thời gian chờ nối, lỗi tải/mở, dung lượng và nghiệp vụ trùng. Phân công người trực và cách xử lý từng nhóm. Lặp lại đối chiếu sau mỗi lần mở rộng.
5. **Nếu có sai lệch.** Dừng mở rộng phần bị ảnh hưởng, giữ bản nháp, tệp, biên nhận và lịch sử. Tạm dừng tự nối nếu có dấu hiệu gắn nhầm, ngăn truy cập sai quyền. Chuyển về đường tương thích đã thử, giữ dịch vụ đọc và nhận phần chờ an toàn. Không hạ phiên bản bằng cách xóa liên kết, dọn hàng đợi hay khôi phục đè lên giao dịch mới. Sửa và đối soát lại trước khi mở tiếp.

## 9. Điểm đối chiếu trong mã nguồn

Các vị trí sau thuộc `ginsengfood-ops-core` ở `00156babd`. Dùng theo tên tệp và dòng của bản này khi giao từng gói. Số dòng có thể thay đổi ở bản tiếp theo.

| Phần | Căn cứ | Tác động tới kế hoạch |
|---|---|---|
| App chọn và gửi | `shopfloor-task-detail-client.tsx:352–409,517–596`, `offline-sync-controller.ts:322–465,667–679`, `offline-evidence/index.ts:456–469` | Có gửi từng tệp nhưng lệnh thành công có thể đánh dấu cả lượt đã liên kết. Phải có biên nhận từng tệp trước khi dọn. |
| Hai màn riêng | `shopfloor-raw-intake-capture-client.tsx:387–411`, `raw-intake-field-capture-client.ts:385–398`, `field-capture-photo-store.ts:171–210`, `shopfloor-raw-lot-qc-reset-client.tsx:52–125` | Cần giữ mã và ảnh bền vững cả trước lẫn sau khi có số phiếu. |
| Gửi vào nghiệp vụ | `UploadMobileOperationalEvidenceHandler.cs:103–184`, `SyncMobileOperationalEventsHandler.Dispatch.cs:59–203,227–275,286–405,460–502,539–753`, `SyncMobileOperationalEventsHandler.Helpers.cs:47–154` | Có đường mới chuyển tham chiếu, có đường lấy gói đầu hoặc tệp đầu. Phải theo đủ danh sách đến đúng hồ sơ. |
| Đọc và duyệt | `useFormEvidencePacket.ts:40–93`, `EfOperationalWorkItemReader.cs:166–235`, `EfOperationalFormEvidenceRepository.cs:354–381`, `OperationalEvidenceFormBindings.cs:8–33` | Sửa cách chọn một gói và cách cập nhật trạng thái từng gói lên phiếu. Giữ liên kết cũ, chỉ ghi thêm quan hệ mới có căn cứ. |
| Phiếu và điều kiện | `formCatalog.ts:27–68`, `ProcessStageEvidenceMediaRule.cs:6–29`, `ConfirmWarehouseReceiptHandler.cs:151–164`, `docs/quy-tac/ve-sinh-thiet-bi-gan-me-cong-doan.md:3–14` | Giữ ranh giới công đoạn, điều kiện ký và xác nhận nhập, vệ sinh chỉ ghi nhận. |
| Quy định và vai | `MobileOperationalConfigKeys.cs:7–52`, `OperationalConfigVersionCommands.cs:179–192,381–406`, `OperationalConfigTab.tsx:319–468`, `evidenceReviewPermission.ts:4–27` | Mở rộng quy định đã quản lý theo phiên bản, không cấp thêm quyền duyệt mặc định. |
| Kho và truy cập | `EvidenceFileEndpoints.cs:19–48,94–118`, `EvidenceFileAccess.cs:95–187`, `EvidenceUploadPolicyOptions.cs:16–38`, `shopfloor-task-view-model.ts:31–34,578–592`, `TransactionBehavior.cs:168–193` | Phân biệt tuyến đọc với nguồn tệp, hạn mức, quyền và khả năng đọc sau khi chuyển tệp. |
| Kiểm hiện có | `OperationalFormsWorkflowIntegrationTests.MobileQcEvidence.cs:54–104`, `OperationalFormsWorkflowIntegrationTests.MobileBridgeReviewPreservation.cs:162–270`, `tests/frontend/shopfloor-pwa/unit/` | Kế thừa các ca gắn phiếu, giữ lịch sử duyệt, gửi đồng thời, đổi người, bộ nhớ và khôi phục khi mất mạng. Bổ sung các ca ở mục 8. |

[Trở về sổ sẵn sàng M12](../SAN_SANG.md)
