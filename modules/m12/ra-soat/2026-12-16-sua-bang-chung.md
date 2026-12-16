# M12 · Sửa đồng bộ bằng chứng xưởng và Admin

Nguyễn Quốc Toàn · 16/12/2026 · D-m12-228 · [Kế hoạch](../ke-hoach/2026-12-16-bang-chung-app-xuong-admin.md) · [Các lỗi phát hiện khi rà lần đầu](2026-12-16-m12-bc00-bc12.md)

**Admin đã đọc đúng 378/378 tệp thử ở 21/21 đường nhận. Chưa nghiệm thu trên máy xưởng.** Mỗi đường được kiểm ba lượt 1, 5 và 12 tệp. Tệp đọc lại từ Admin trùng từng byte với dữ liệu gốc. Người có quyền dùng gói xưởng đã gửi trên hồ sơ tương ứng. Khi phản hồi bị ngắt, app tra biên nhận trước khi gửi phần thiếu. Với hồ sơ cũ không có danh sách gốc, giữ trạng thái chờ xác minh.

| Phạm vi | Cách tạo dữ liệu | Kết quả đọc nội dung qua Admin |
|---|---|---|
| T01–T14, T17–T21 | Dựng sự kiện trong cơ sở dữ liệu kiểm thử và ghi tệp vào kho tách biệt | 19 đường × 3 lượt. Đọc khớp 342/342 tệp |
| T15 | Tải ảnh qua HTTP, lặp một lần tải và kiểm số lượng khi lượt còn dở | 3 lượt. Đọc khớp 18/18 ảnh |
| T16 | Tải ảnh qua HTTP, tạo điều chỉnh và kiểm liên hệ với lô và tồn | 3 lượt. Đọc khớp 18/18 ảnh |
| **Tổng** | **63 tổ hợp kiểm đường đọc** | **378/378 tệp** |

Bản chốt `c48360a190e08d36c71ac700760409b442883635` trên `main` của ops-core, sau `7e7f5ea11`. Cả ba lỗi phát hiện ở lượt kiểm độc lập thứ nhất đã được sửa, kiểm lại độc lập đạt ở mức mã. Bộ chọn lọc có 42/42 ca tích hợp, 395/395 ca đơn vị máy chủ, 357/357 ca app xưởng và 163/163 ca Admin. Hai giao diện dựng thành công. Lượt cuối chỉ thay ứng dụng xưởng, máy chủ và kiểm thử, giữ kết quả giao diện Admin từ lần liền trước. Còn thiếu ca HTTP T06 sang T07 với hai mẻ từ đầu đến cuối.

## Quyền và hồ sơ đối chiếu cho 21 chức năng

Khi kiểm kho bằng chứng, tài khoản nội bộ có `OPERATIONAL_EVIDENCE_VIEW` và quyền ở dòng tương ứng. Muốn lọc theo phiếu cần thêm `OPERATIONAL_FORM_VIEW`. Với mỗi dòng, thử lại bằng tài khoản chỉ có quyền kho, thiếu quyền hồ sơ. Không được đọc tên, số lượng, chi tiết hay nội dung của hồ sơ đó. Kiểm riêng việc ẩn dữ liệu chấm công của người khác, đổi ca, tài khoản nhà cung cấp và khách. Quyền trình, duyệt và ký vẫn theo nghiệp vụ. Bảng dưới đây là điều kiện kiểm, không tính thay kết quả trên thiết bị.

| Mã | Thao tác | Quyền hồ sơ cần kiểm | Đích và ca kiểm đặc biệt |
|---|---|---|---|
| T01 | Tiếp nhận trên phiếu có sẵn | `RAW_INTAKE_VIEW` | Đúng phiếu và dòng giao. Hai lượt giao không lẫn tệp. |
| T02 | Kiểm chất lượng lô đầu vào | `RAW_LOT_VIEW` | Đúng lô và lần kiểm. Giữ kết quả cũ khi kiểm lại. |
| T03 | Duyệt lô sẵn sàng | `RAW_LOT_VIEW` | Giữ riêng sự kiện duyệt và bằng chứng kiểm lô. |
| T04 | Xuất nguyên liệu | `MATERIAL_ISSUE_VIEW` | Đúng dòng yêu cầu và lô thực xuất. Thử hai lô trên một dòng. |
| T05 | Xưởng nhận nguyên liệu | `MATERIAL_RECEIPT_VIEW` | Từ phiếu xuất sang đúng lần nhận. Dùng gói chênh lệch đã duyệt, chặn phiếu khác. |
| T06 | Ghi công đoạn | `WORK_ORDER_VIEW` | Tách sơ chế, nấu, cấp đông, sấy. Kiểm dừng, làm tiếp và tạo phiếu sau khi đã gửi tệp. |
| T07 | Gửi biên bản sơ chế | `WORK_ORDER_VIEW` | Chỉ dùng lại trong lượt còn mở, đúng mẻ. Không lấy tệp đã gắn phiếu trước. |
| T08 | Vào ca, ra ca | `OPERATIONAL_FORM_VIEW` | Người ghi hoặc quản trị toàn quyền. Kiểm chiều, mốc ca và ca giao ngày. |
| T09 | Báo lỗi in | `PRINT_JOB_VIEW` | Sự cố của đúng lệnh in. Không phát lệnh thay thế khi tải ảnh. |
| T10 | Xác nhận in lại | `PRINT_JOB_VIEW` | Kiểm ảnh T09 và lệnh gốc. Theo OD-16A, xác nhận với quyền `QR_REPRINT` có tác dụng duyệt và xếp hàng in. |
| T11 | Kiểm QR | `QR_VIEW` | Đúng tem, đúng sự kiện. Tách khỏi quét truy xuất. |
| T12 | Nhập kho thành phẩm | `WAREHOUSE_RECEIPT_VIEW` | Đúng phiếu kho, giữ nguyên hồ sơ đã ký. Gửi lại không tạo bút toán nhập mới. |
| T13 | Quét truy xuất tại xưởng | `TRACE_INTERNAL_VIEW` | Chỉ ghi vào đối tượng đã khớp. Chưa có nhật ký độc lập cho mã chưa nhận diện. |
| T14 | Xác nhận khóa bán | `RECALL_HOLD_VIEW` | Đúng khóa và lần xác nhận. Không đổi phạm vi khóa bằng thao tác gửi ảnh. |
| T15 | Ảnh sau tạo phiếu nhận | `RAW_INTAKE_VIEW` | Lượt nhận và danh sách ban đầu. Gửi lại ảnh thứ hai, đọc lại đủ số mã riêng. |
| T16 | Đưa lô cũ về chờ kiểm | `RAW_INTAKE_VIEW` | Đúng dòng, lô, tồn và điều chỉnh. Thiếu danh sách chỉ hiển thị tệp còn tìm được, chưa kết luận đủ. |
| T17 | Kiểm sau sấy | `QC_INSPECTION_VIEW` | Chờ đúng một phiếu sấy hợp lệ. Tách ảnh vận hành T06. |
| T18 | Đóng gói cấp 1 | `PACKAGING_JOB_VIEW` | Đúng việc và phiếu cấp 1 kể cả phiếu tạo sau. |
| T19 | Đóng gói cấp 2 | `PACKAGING_JOB_VIEW` | Đúng việc và phiếu cấp 2. Tách khỏi sự cố và in lại. |
| T20 | Kiểm thành phẩm | `QC_INSPECTION_VIEW` | Đúng mẻ và phiếu KCS. Thử nhiều việc cùng mẻ. |
| T21 | Ghi bằng chứng thu hồi | `RECALL_CAPA_VIEW` | Đúng vụ việc và từng loại tệp. Không tự kết thúc thu hồi. |

Nguồn đối chiếu ở ops-core gồm `EfWorkshopEvidence.Read.cs`, `EfWorkshopEvidence.Visibility.cs`, `WorkshopFormResolver.Routes.cs`, `WorkshopFormResolver.Bindings.cs`, `WorkshopEvidenceInventoryTests.cs` và `RawIntakeFieldAppRemainderHttpIntegrationTests.WorkshopEvidence.cs`.

## Thay đổi sau rà soát

Khi bắt đầu sửa, mã nguồn ở `f07dde650`. Các thay đổi khác về câu chữ và CI đưa nhánh đến `c855a3a97` trước lần lưu thứ nhất. Bản `7e7f5ea11` sửa biên nhận, nối phiếu, ứng dụng xưởng, kho và nhắc việc. Lượt kiểm độc lập phát hiện ba điểm cần sửa tiếp, đã xử lý tại `c48360a19`. Admin kiểm nội dung tệp đang lưu trước khi báo đủ. Hệ thống chặn ảnh sơ chế thuộc mẻ hoặc lượt đã đóng trước khi ghi lệnh. Lô cũ chỉ còn tham chiếu ảnh dự phòng được giữ ở trạng thái chờ.

| Việc | Thay đổi | Phần cần kiểm tiếp |
|---|---|---|
| BC01 · M12-194 | Biên nhận từng tệp theo đúng người, thiết bị và lượt. Tra cứu trước khi gửi lại, đối chiếu tệp đang lưu và giữ lượt cũ nếu thiếu danh sách. | Thử mất kết nối và nâng phiên bản trên máy xưởng. |
| BC02 · M12-195 | App giữ nháp đến khi xác minh cả lượt. Ảnh nhận hàng và QC có đường tra từng biên nhận khi mở lại. | Thử đóng app, nâng bản và đầy bộ nhớ trên thiết bị. |
| BC03 · M12-196 | Lọc quyền trước khi đếm, phân trang, trả chi tiết và mở tệp. Giới hạn thông tin chấm công. | Kiểm thêm đổi ca, thu hồi quyền, nhà cung cấp và khách. |
| BC04 · M12-197 | Liên kết phiếu xuất với đúng lần thực nhận và lượng thực xuất. Admin duyệt, chấp thuận chênh lệch bằng gói của xưởng. | Thử giao từng phần nhiều lần, khác lô và số lượng lẻ tại xưởng. |
| BC05 · M12-198 | Liên kết tệp đã kiểm vào phiếu công đoạn, kể cả tạm dừng, làm tiếp rồi hoàn tất không kèm tệp. Kiểm mẻ trước khi dùng lại. Tách chiều chấm công. | Thử hai lần làm cùng lệnh, ca giao nhau và phiếu ký trên thiết bị. |
| BC06 · M12-199 | T10 chọn lại ảnh lỗi của lệnh in gốc và nói rõ tác động khi xác nhận. Giữ nguyên quyền in lại. T13 có tra cứu và đối soát sau mất phản hồi. | Kiểm T11–T14 trên thiết bị. Theo dõi tình huống quét chưa xác định được đích. |
| BC07 · M12-200 | T15–16 phân biệt lượt cũ và đếm theo danh sách gốc. T17 chờ đúng phiếu. T21 phân loại từng tệp. | Thử nhiều việc cùng mẻ, đối soát lịch sử và khôi phục kho tách biệt. |
| BC08 · M12-201 | Đã mở rộng kiểm tra đường đọc và nội dung tệp Admin cho 21 chức năng. Tách rõ dữ liệu kiểm dựng sẵn và các ca truyền qua API. | Chạy K01–07 trên cùng bản, đủ 63 ca từ thiết bị, kiểm khôi phục và CI. |
| BC09 · M12-202 | Đối chiếu chênh lệch bằng số thực xuất và nhận, giữ quy tắc từ lượt tải đang làm dở. Không tăng mức bắt buộc. | Thử thay đổi trước tệp đầu, lùi bản và kiểm hồ sơ đã ký. |
| BC10 · M12-203 | Tách lần vệ sinh, kiểm đếm, dòng hao hụt và điều chỉnh tồn. Xác minh đích và đọc lại trước khi dọn nháp. | Chạy đủ M01–M20 bằng hồ sơ có dữ liệu và đối chiếu từng vai. |
| BC11 · M12-204 | Kho lọc quyền, hiển thị ca, chiều, dòng và đường về hồ sơ. Kiểm tệp trước khi tính đã nhận. | Đo tốc độ kho nhiều tệp, kiểm từng đường liên kết theo vai. |
| BC12 · M12-205 | Tách số tệp, số lượt, hồ sơ đủ và hồ sơ duyệt. Nhắc người phụ trách khi thiếu tệp kể cả lúc chưa có phiếu. | Còn thử nhắc theo hạn và chuyển cấp. Chưa bật gửi bên ngoài. |

## Kiểm tra có thể lặp lại

- Chạy bằng .NET 10 với PostgreSQL và Redis tách biệt, kiểm thử ở thư mục `tests/backend`. Nhóm tích hợp gồm `WorkshopEvidence`, `WorkshopBinding`, `Mobile_level1_evidence_late_binding_preserves_metadata_and_supports_review`, `Mobile_after_drying_evidence_binds_before_review_without_mutating_evidence_or_releasing_batch`, `MobileEvidenceUploadFailure` và `ShopfloorPwaMobileWorkflowIntegrationTests`. Bật `REQUIRE_DATABASE_BACKED_TESTS=1`.
- Ma trận đối chiếu tại API Admin gồm 19 loại lệnh có dữ liệu thử tạo qua kho và cơ sở dữ liệu, cùng hai đường tải ảnh qua HTTP cho T15, T16. Các bài kiểm dùng dữ liệu giả lập tách biệt, đọc cả nội dung qua API Admin. Mỗi đường có lượt 1, 5, 12 tệp. Kiểm gửi lại và đếm riêng theo mã, không nhân số tệp bởi số lần thử. Đây là kiểm đường đọc, chưa đủ nghiệm thu từng quy trình trên điện thoại.
- T13 có kiểm truyền tệp thật qua HTTP với ảnh, video và PDF thử, gói chung và nhiều gói, thử lại và tạm chuyển kho tệp ra khỏi đường đọc. Admin phải báo chờ ngay khi thiếu tệp, trước khi thiết bị phát lại. T05 kiểm dùng chính gói của xưởng để duyệt chênh lệch. T06 kiểm nhật ký khi tạo phiếu sau lúc tạm dừng. M03, M10, M18, M19 kiểm đích có dữ liệu. Truy vấn thành công cho 20 mã mở rộng không tự chứng minh đủ 20 quy trình thực.
- App xưởng chạy Vitest trên 25 tệp liên quan hàng đợi, biên nhận, dùng lại, nhận hàng, đặt lại QC, điểm bổ sung và phạm vi API. Admin chạy Vitest trên 9 tệp liên quan phiếu nhận, kho, cấu hình, thiết bị. Đã kiểm ESLint cho 28 tệp mã giao diện sửa, TypeScript và bản dựng Next.js với địa chỉ API dành cho kiểm thử của CI.
- Đã xuất OpenAPI và kiểm đồng bộ kiểu dữ liệu ở Admin, app xưởng và truy xuất công khai. Hai đường mới là `/api/v1/mobile/operational/evidence-receipts` và `/api/v1/admin/raw-material/intakes/{id}/evidence/confirmation`. Không thay cấu trúc cơ sở dữ liệu.
- Nhật ký kiểm trên máy làm việc ở `.artifacts/bc-fix` trong ops-core. Không đưa nhật ký thô hoặc tệp nghiệp vụ lên Project Control.

## Giới hạn khi bàn giao

Chưa có bằng chứng vận hành cho 63 lượt từ thiết bị tới giao diện Admin theo K01–K07, phục hồi đồng thời cơ sở dữ liệu và kho tệp, kiểm đủ 20 điểm mới với hồ sơ thật theo K08, kiểm CI trên bản cuối hoặc triển khai lên máy dùng chung. Đồng bộ thỏa khi tài khoản đúng quyền mở được đúng tệp, đúng hồ sơ. Tệp thất lạc cần phục hồi từ nguồn còn giữ bản gốc. Không suy ra tệp còn nguyên chỉ từ trạng thái thành công cũ.

Quy tắc đang áp dụng được giữ nguyên. Việc xét lại nội dung trong kho khi đọc có chi phí theo số tệp, cần đo với dữ liệu lớn. Nhắc việc tính tại thời điểm truy vấn. Chưa có lịch tự chuyển cấp. Chưa bật kênh gửi bên ngoài.


## Mốc kiểm cuối

Lúc 15:26 ngày 16/12, truy vấn chỉ đọc nhánh chính GitLab công ty trả `c48360a19`. Phiên sửa không chạy lệnh đẩy. Lúc 15:27, kiểm chỉ đọc máy dùng chung cho thấy API, Admin, app xưởng và truy xuất công khai đều hoạt động ở `00156babd`. Không triển khai, đổi cấu hình, gửi thông báo hoặc ghi dữ liệu nghiệp vụ lên máy dùng chung. Chưa có bằng chứng CI cho bản sửa. Bộ kiểm tại máy làm việc dùng nhật ký `int6.log`, `unit3.log`, `pwa7.log`, `admin3.log`, `build5-shopfloor-pwa.log` và `build4-admin-web.log`. Các bài thử đã kết thúc và đã dừng máy chủ biên dịch .NET.


Đã ghi và đọc lại Sheet lúc 15:28. Đủ 12/12 mã M12-194 đến M12-205 cùng trỏ đến `c48360a19`. Tám việc ở trạng thái chờ rà mã. BC06, BC08, BC10 và BC12 đang làm vì còn ca kiểm nghiệp vụ, nghiệm thu, kiểm 20 điểm và nhắc quá hạn. Cột đánh giá của người duyệt vẫn giữ kết luận “Cần sửa” từ lượt rà trước. Không tự đổi đánh giá hoặc đánh dấu hoàn tất. Không cập nhật M12-193.
