# M12 · Sửa đồng bộ bằng chứng xưởng và Admin

Nguyễn Quốc Toàn · 16/12/2026 · D-m12-228 · [Kế hoạch](../ke-hoach/2026-12-16-bang-chung-app-xuong-admin.md) · [Các lỗi phát hiện khi rà lần đầu](2026-12-16-m12-bc00-bc12.md)

**Đang kiểm bản sửa cục bộ. Chưa nghiệm thu trên máy xưởng.** Xưởng chỉ gửi phần còn thiếu của lượt có biên nhận hợp lệ. Người duyệt xem lại gói của xưởng trên hồ sơ Admin. Tệp chưa được kiểm đủ, sai hồ sơ, mất quyền hoặc thiếu danh sách gốc cần được hiển thị đúng tình trạng.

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

Bản nền trước khi ghi mã là `c855a3a97`. Commit `7e7f5ea11` sửa biên nhận, nối phiếu, ứng dụng xưởng, kho và nhắc việc. Kiểm độc lập tại bản này phát hiện ba điểm cần sửa tiếp. Cần đọc lại tệp thực trước khi báo đủ, chặn dùng lại ảnh sơ chế qua lượt làm khác và giữ trạng thái chờ khi lô cũ chỉ có tham chiếu dự phòng.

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
