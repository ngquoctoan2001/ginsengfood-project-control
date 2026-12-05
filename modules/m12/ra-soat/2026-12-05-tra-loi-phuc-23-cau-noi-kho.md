# Trả lời Phúc · 23 câu về nối kho M3–M12

Đối chiếu trên `.99` sáng 05/12/2026, giờ Việt Nam.

## Tin 1 · Tồn kho, quyền và bản chạy

**1.** Danh mục nối kho đã có đủ **19 mã cháo và 4 mã TPCN**, tổng cộng **23 SKU**. Lượt đọc sáng nay ghi nhận **22 mã có tồn, tổng 44.580 hộp khả dụng**. Riêng C9 Thịt bò được chủ động để **0 hộp** làm ca kiểm hết hàng. Phạm vi gọi kiểm tồn là cả 23 mã. Ca tạo đơn có thể chọn một SKU có tồn, ví dụ A1 đang có **3.600 hộp**. [Hồ sơ nhập kho](<C:/Projects/Project Control/modules/m12/wp/NHAP-KHO-19-SKU.md:87>)

**2.** Anh vừa gọi `/v1/availability/check` từ backend M3, theo kho thành phẩm và đơn vị `hộp`. Cả bốn mã đều `SELLABLE`, `fulfillable=true`. BeautySAM **300**, BojoSAM **2.500**, NeuroSAM **80**, PowerSAM **500** hộp. Em dùng kết quả API này để bán. Nếu màn kho vẫn hiện «Chưa có tồn», anh kiểm màn đó riêng.

**3.** Đúng, ghim kho thành phẩm `WH-20112026-000002` theo **UUID kho**. Kho `-000001` là nguyên liệu. Màn chọn kho bản mới đã kèm mã kho. Đổi tên hiển thị xử lý riêng nếu kho vẫn thấy khó phân biệt. [Nhật ký M12](<C:/Projects/Project Control/modules/m12/nhat-ky/2026-12-05.md>)

**4.** Số **482** đếm các dòng tồn theo lô có trạng thái khác khả dụng, có lượng giữ hoặc đặt trước, hoặc khả dụng âm. Số **1** đếm bản ghi KCS có kết quả `HOLD` hoặc `REJECT`. Đây là hai chỉ số dashboard nội bộ. `/v1/inventory/stock-alerts` là danh sách cảnh báo riêng, cần quyền `STOCK_ALERT_VIEW`. [Cách tính dashboard](<C:/Projects/ginsengfood-ops-core/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Writers/Reporting/EfReportingDashboardProjectionWriter.cs:499>)

**5.** Gọi được. Anh đã dùng `SVC-M3-SELLABLE` từ backend M3 gọi `GET /v1/inventory/stock-balances` với UUID kho, `itemType=FINISHED_GOOD` và `limit=100`. Kết quả **HTTP 200, 36 dòng, `complete=true`**. Lượt nào còn trang thì đi tiếp theo `next_cursor`.

**6.** Gom và gọi thưa như em nói là ổn. Theo hợp đồng, nhóm đọc chung là **2 lượt/giây mỗi principal**, còn `stock-balances` và `allocations` dùng nhóm riêng **5 lượt/giây**. Gặp `429` thì theo `Retry-After`. `SELLABLE_STATUS_VIEW` dùng khi gọi danh sách trạng thái bán, `WAREHOUSE_RECEIPT_VIEW` dùng khi đọc phiếu nhập. Việc rà hai quyền này làm riêng theo API M3 thực sự dùng. [Hợp đồng giới hạn gọi](<C:/Projects/ginsengfood-contracts/openapi/ops-core/inventory.v1.yaml:27>)

**7.** Gọi `GET /health/ready` mỗi phút qua cùng địa chỉ nội bộ được. Route này nằm ngoài nhóm quota đọc `/v1`. Anh đã gọi được **HTTP 200**. Body báo `DEGRADED` do MISA đang hoãn, còn API, DB và outbox đều `HEALTHY`. Readiness hiện giữ khung riêng cho tình trạng dịch vụ. Phiên bản đọc từ image và `PHIEN_BAN`.

**8.** Lúc 08:12, image và `PHIEN_BAN` đều xác nhận M12 chạy **`215703e0e`**, M3 chạy **`d8fdd64b`**. Biến `M12_BAN` trong container M12 còn ghi `4d927714c`. Khi đối chiếu phiên bản, lấy image thực tế và `PHIEN_BAN`.

## Tin 2 · Giữ hàng và xử lý đơn

**9.** Anh xác nhận cấu hình `.99` hiện hành là **tối đa 26 giờ mỗi lượt giữ hoặc gia hạn, trần tổng 7 ngày tính từ lần giữ đầu**. Trần 7 ngày đã lên `.99` từ **11:43 ngày 02/12**. Mốc **60 phút và 200 lượt giữ** là mức bảo đảm tối thiểu của hợp đồng chung. Em cấu hình M3 theo mức `.99` đã chốt và lấy `expires_at` trong phản hồi làm mốc thực tế. Sự kiện chạm trần đã có schema và fixture tại `be9cb21`, PR #3 đang mở. [Quyết định trần giữ](<C:/Projects/Project Control/modules/m12/QUYET_DINH.md:178>) · [PR hợp đồng #3](https://github.com/sasamviet-ai/ginsengfood-contracts/pull/3)

**10.** Tự nhả đang **bật có chủ đích**. Cấu hình đọc được là **4.800 giữ đang hoạt động mỗi principal, tối đa 1.000 đơn vị mỗi dòng, tỷ lệ 100% và sàn 50**. Tỷ lệ trên `.99` đã ở 100%.

**11.** Kết quả giữ hoặc gia hạn đã có `expires_at`. `GET /v1/inventory/allocations` hiện có `requested_at`, `confirmed_at` và `released_at` khi có dữ liệu tương ứng. Việc thêm `expires_at`, `issued_at` và mã nguồn nhả vào GET là thay đổi hợp đồng riêng. **`RELEASED` tự nó chưa phân biệt được hết hạn với nhả tay.** [Khung phản hồi GET](<C:/Projects/ginsengfood-ops-core/packages/api-contracts/src/Ginsengfood.Operational.Contracts/WarehouseInventory/ExternalCheckoutV1Contracts.cs:98>)

**12.** Em gửi mã đơn hoặc mã dòng vào `source_object_no` để kho nhận diện. M3 tra lại qua `sourceObjectId` của dòng đơn. Ô lọc theo mã đơn web trên màn kho ghi thành việc cải tiến riêng.

**13.** Đơn đã `CONFIRMED` mà khách hủy thì gửi yêu cầu cho ca kho, kèm mã đơn, mã giữ, lô, số lượng và lý do. Kho nhả theo SOP, M3 đọc lại để đối soát. Tích hợp tự đưa yêu cầu vào màn Việc cần làm là bước riêng. [SOP giữ và nhả](<C:/Projects/ginsengfood-ops-core/docs/runbooks/release/25-11-sop-kho-giu-hang-m3.md:136>)

**14.** Đồng ý đối soát **5 phút một lần** cho các dòng còn mở. Xác nhận, xuất và nhả thông thường đọc lại qua GET phân bổ. Sự kiện chạm trần bảy ngày là luồng riêng. Khi nhận sự kiện này, chống trùng theo `eventId` rồi đọc lại phân bổ của dòng.

**15.** Được. M3 cho kho xem đơn, kho xác nhận và xuất ở M12. Đối chiếu bằng mã đơn và định danh dòng đã gửi sang M12. Lịch trực ngoài giờ cần kho chốt riêng. Ca thử với một SKU có tồn hôm nay có thể chạy giữ rồi nhả trước bước kho xác nhận.

**16.** M3 báo mã đơn, dòng, lô, lượng và lý do giao thất bại hoặc hoàn trả. Kho tiếp nhận hàng, QC quyết định nhập lại, cách ly hay xử lý khác. M12 có nghiệp vụ nhập hàng trả về nội bộ. `POST /v1/inventory/returns` **chưa là API cho M3**, theo quyết định hàng trả phải qua QC. [Quyết định hàng trả](<C:/Projects/Project Control/modules/m34/QUYET_DINH.md:94>)

## Tin 3 · Hợp đồng, nghiệm thu và phân việc

**17.** `bbf480e9f` là mốc trước phần sự kiện chạm trần. Image M12 đang ghim **`be9cb21`**. Anh đọc cây mã của M3 `d8fdd64b` đang chạy thì vẫn ghim **`a3b4bbf84`**. Em đối chiếu nhánh vừa nâng riêng, dùng `be9cb21` để làm và kiểm bộ nhận sự kiện mới.

**18.** Chốt dùng HTTP **nội bộ** từ backend M3 trong mạng `m34_app` tới M12 trên cùng `.99`, theo cấu hình đã duyệt. Webhook đến M3 dùng HTTPS. [Quyết định đường gọi nội bộ](<C:/Projects/Project Control/modules/m12/QUYET_DINH.md:194>)

**19.** Chạy được trên máy cá nhân theo README M12. `docker-compose.local.yml` dựng PostgreSQL, sau đó chạy init, migrate, seed demo và `pnpm run api:dev`. Dùng dữ liệu và tài khoản thử của môi trường local. [Hướng dẫn chạy M12 local](<C:/Projects/ginsengfood-ops-core/README.md:80>)

**20.** **Kiểm tồn đủ 23 SKU ngay sau khi bật các cờ đã duyệt.** Đối chiếu tồn của 22 mã có hàng và xác nhận C9 trả hết hàng. Dùng API thật cho một đơn nội bộ 1 hộp ở một mã có tồn, giữ rồi nhả. A1 là một ví dụ. Bản M3 đang chạy chưa tìm thấy bộ xử lý sự kiện chạm trần trong mã. Khi bộ nhận sẵn sàng thì kiểm webhook riêng. S01–S18 chạy theo phạm vi nghiệm thu, các ca ghi kho như S13 dùng DB thử riêng. [Bộ chạy nghiệm thu](<C:/Projects/ginsengfood-ops-core/tools/integration/m3-acceptance/README.md:171>)

**21.** Phần M3, em chạy và kiểm link **M3-122**, đối soát **M3-128**, chạy đồng bộ **M3-129**, ghim hợp đồng **M3-131** và dọn nguồn demo **M3-157**. Anh giữ phần sửa lõi script đồng bộ nếu phát hiện lỗi, phần API và sổ kho M12, cùng **M3-153** thuộc luồng M3→M8. Đây là phân việc cho lượt chạy. [Kế hoạch nối](<C:/Projects/Project Control/modules/m12/ke-hoach/ke-hoach-chi-tiet-2-repo-sau-ra-soat-2026-11-11.md:133>)

**22.** Giữ chất lượng và cách ly được quản trong trạng thái tồn lô và lượng giữ. API tồn hiện có các lượng giữ chất lượng, thu hồi và khóa bán. M3 dùng `block_reasons` từ availability để xử lý quyết định bán. Danh sách lý do chi tiết theo từng lô là yêu cầu API riêng.

**23.** `/health/ready` hiện cho web đọc tình trạng **`OUTBOX_QUEUE`**. Lượt anh kiểm sáng nay là `HEALTHY`. Vết lần đọc thành công gần nhất của `SVC-M3-SELLABLE` chưa có trường công khai tương ứng. Trước mắt em lưu thời điểm M3 gọi thành công và `correlationId` ở phía M3 để đối chiếu.

Phúc xác nhận nhận việc một dòng rồi kiểm tồn đủ 23 mã và chạy một đơn nội bộ ở SKU có tồn nghen. Các mục cải tiến làm riêng. Em báo lại khi ca thử đạt hoặc có lỗi cụ thể đang chặn.
