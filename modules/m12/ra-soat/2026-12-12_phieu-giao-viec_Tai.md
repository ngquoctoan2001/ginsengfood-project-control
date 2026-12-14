# Phiếu giao việc cho Tài: nối thật chat M4 với mốc hàng của kho

**Từ Toàn · 12/12/2026**

## Việc

Chat web M4 hiện trả lời "khi nào có hàng" bằng dữ liệu mẫu. Anh nhờ Tài nối nó với cổng đọc mốc hàng thật mà Phúc đã làm bên M3, để khi sản phẩm hết hàng mà kho đã có lệnh sản xuất thì trợ lý tư vấn đúng cho khách (báo tiến độ, báo ngày có hàng khi kho đã đặt mốc). Làm luôn, không cần chờ việc nào khác.

## Vì sao làm được ngay bây giờ

- Phúc đã bật bộ kéo mốc hàng từ kho trên .99, cứ 15 phút một vòng, 23 mã mỗi vòng, không lỗi. Hôm nay anh đặt thử một lệnh cho mã B1 và M3 thấy đúng: có lệnh đã duyệt, công đoạn chưa bắt đầu, mốc 17/12 là 50 hộp, trạng thái đúng tiến độ. Anh huỷ lệnh thử rồi thì M3 cũng về lại không có lệnh. Tức cổng chạy thật và khớp.
- Cổng nằm sẵn trên `dev`: `OpsCoreProductionAvailabilityReadPort` (thư mục `inventory/port/in`). Nó đọc bản M3 đã lưu, không gọi kho mỗi lần khách hỏi. M4 chỉ cần đọc qua cổng này, không gọi kho trực tiếp.

## Luật chú đã chốt (đúng như trong tệp `docs/quy-tac/m4-moc-hang-va-bao-lai.md` của mình)

Bốn bậc, từ bản Word 04/12:
1. Sản phẩm hết hoặc bị khoá mà kho chưa có lệnh sản xuất đã duyệt: báo hết hàng, chưa có lịch, mời khách chọn sản phẩm khác; không nhận đăng ký báo lại.
2. Có lệnh đã duyệt: báo tiến độ (chưa bắt đầu, sơ chế, nấu, cấp đông, sấy, đóng gói, chờ kiểm, chờ nhập kho).
3. Có mốc hàng đã duyệt và đúng tiến độ: mới nói ngày có hàng, mới hẹn giao hoặc gửi link đặt trước. Ngày chỉ lấy từ kho, AI không tự nghĩ ngày.
4. Hàng nhập kho và bán được (theo kiểm tra bán được của M3, không theo mốc): mới báo "mua ngay".

## Code đang có và còn thiếu (anh đọc trên `dev` sáng nay)

Đã có, đang chạy trên dữ liệu mẫu: `AiRestockMilestoneAnswer` (4 bậc), `RestockDateGuard` (chốt không có ngày ngoài dữ liệu kho), nhắc khách đã đăng ký, hạn 90 ngày.

Còn thiếu, đây là phần của Tài:
1. **Bộ nối thật** cho `AiSkuProductionAvailabilityPort`, đọc từ `OpsCoreProductionAvailabilityReadPort`. Bộ mẫu `FixtureSkuProductionAvailabilityAdapter` chỉ để lại cho dev và test. Cách đổi:
   - Khách đọc được khi kết quả là `READ` và chưa quá hạn (`stale` sai). Các trường hợp khác (`NOT_ENABLED`, `NOT_LINKED`, `NEVER_READ`, `UNKNOWN_AT_M12`, quá hạn) trả rỗng để chat nói "em chưa xem được lịch". Tuyệt đối không hiểu "chưa đọc được" thành "chưa có lệnh" hay "hết hàng".
   - `READ` mà `hasApprovedOrder` sai: bậc 1.
   - Có `unreadableOrders` lớn hơn 0: chỉ nói tiến độ, không nói ngày (bỏ mốc của các lệnh).
   - Mốc có đơn vị khác hộp: coi như không có mốc, không đếm số lượng.
   - Mốc `ON_TRACK` mới có ngày; `LATE` báo trễ, không hẹn; `RECEIVED`, `CANCELLED` theo luật 14 ngày (kho giữ lệnh huỷ và lệnh đã nhập kho 14 ngày rồi tự ẩn).
   - Số lần sửa mốc (`revisionNo`) tăng thì khách đã nhận tin phải được báo lại, đúng như phần nhắc khách đang làm.
2. **Bộ kiểm môi trường** `AiRuntimeEnvironmentPolicyValidator` mục 12 hiện chặn production khi cờ mốc hàng bật vì dữ liệu giả. Sửa cho khớp bộ nối thật: dữ liệu giả chỉ bật được ở dev và test. **Production vẫn để cờ tắt** tới khi xong việc chốt ngày cho câu do mô hình tự soạn (anh thấy trong tệp luật là việc phải xong trước khi bật mô hình ở production).
3. **Test**: bộ nối thật (đủ các kết quả `kind` ở trên, có mốc và không mốc, có lệnh không mốc, lệnh huỷ); chạy lại các test ranh giới module vì M4 sẽ gọi cổng của kho hàng (`ModuleBoundaryArchitectureTest`, `OpsCoreModuleBoundaryTest`, các test ranh giới của M4); chat 4 bậc không đổi.

Phần "đặt trước" (danh sách khách đặt trước) vẫn chờ M3, đừng đụng; bộ giả của nó giữ nguyên.

## Cách thử trên dữ liệu thật

Cổng M3 trên .99 đang đọc kho thật. Mã cháo sâm nào cũng thử được. Khi Tài code xong và muốn xem đủ bậc (có lệnh, có mốc, lệnh huỷ, quá ngày), Tài nhắn anh, anh đặt lệnh thử và mốc trên kho cho đúng bậc Tài cần, rồi huỷ lại sau khi thử. Lưu ý M3 kéo 15 phút một vòng nên mốc mới hiện sau vòng kế tiếp. Hiện M3 còn thấy hai lệnh cũ của B1 hôm 03/12 ở dạng "Đã nhận", đó là mẻ chạy thử đã nhập kho, tới khoảng 17/12 sẽ tự hết.

## Xong khi

- Code nối thật trên `dev`, test ở mục 3 xanh (ghi tên test và đầu nhánh vào báo cáo).
- Chat web với mã thử trả lời đúng 4 bậc theo dữ liệu kho thật, không còn đọc từ tệp mẫu ở dev.
- Phúc lên .99 (Tài không tự lên), cờ production vẫn tắt.
- Báo anh một câu khi xong.

## Không làm

Không gọi kho trực tiếp. Không để AI nói ngày không có trong dữ liệu kho. Không bật cờ production. Không đụng phần đặt trước.
