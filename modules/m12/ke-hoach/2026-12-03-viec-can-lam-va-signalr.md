# M1–M2 · Việc cần làm và thông báo thời gian thực

Ngày 03/12/2026. Bản đề xuất trước khi triển khai. Phạm vi là người dùng nội bộ M1–M2.

## 1. Hiện trạng đã đối chiếu

Mã ops-core tại `554b71ad5`. Ba ref cục bộ `main`, `origin/main` và `gitlab/main` cùng SHA. Nhật ký triển khai ghi bản này đã lên `.99` ngày 03/12. Kết luận bên dưới dựa trên mã và nhật ký triển khai. [Nhật ký M12](../nhat-ky/2026-12-03.md)

| Hạng mục | Hiện trạng | Hệ quả với việc cần làm |
| --- | --- | --- |
| SignalR | API dùng `Microsoft.NET.Sdk.Web` và `net10.0`. Rà mã tại SHA trên chưa thấy `AddSignalR`, `MapHub`, `IHubContext` hoặc client `@microsoft/signalr`. | Cần bổ sung hub và client. [Project API](C:/Projects/ginsengfood-ops-core/services/operational-api/src/Ginsengfood.Operational.Api/Ginsengfood.Operational.Api.csproj:65) |
| Thanh trên Quản trị | Có chuông **Cảnh báo** và nút **Phê duyệt**. Hai query REST lấy số cảnh báo OPEN và tổng yêu cầu PENDING theo quyền xem màn. Truy vấn phê duyệt đang dùng bộ lọc danh sách và đọc tổng từ repository. Quyền thực hiện còn được kiểm riêng trong handler. | Tổng hiện tại có thể chứa yêu cầu người đang đăng nhập thấy được nhưng chưa đến lượt hoặc thiếu quyền duyệt. [Thanh trên](C:/Projects/ginsengfood-ops-core/apps/admin-web/src/components/layout/TopNavigation.tsx:125) · [Truy vấn phê duyệt](C:/Projects/ginsengfood-ops-core/services/operational-api/src/Ginsengfood.Operational.Application/Queries/Approval/ListPendingApprovals/ListPendingApprovalsHandler.cs:22) · [Kiểm quyền duyệt](C:/Projects/ginsengfood-ops-core/services/operational-api/src/Ginsengfood.Operational.Application/Commands/Approval/ApproveRequest/ApproveRequestHandler.cs:31) |
| Ký phiếu và duyệt bằng chứng | Hai luồng có API và luật riêng. Ký phiếu dựa vào ô ký, vai, trạng thái của phiếu và điều kiện bằng chứng. Duyệt bằng chứng kiểm người gửi và quyền duyệt. | Hộp Phê duyệt hiện tại chưa bao được hai nhóm này. Cần lấy việc từ đúng mỗi luồng. [Luật ký](C:/Projects/ginsengfood-ops-core/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Repositories/OperationalForms/EfOperationalFormWriteRepository.RoleConfirmationLifecycle.cs:29) · [Luật duyệt bằng chứng](C:/Projects/ginsengfood-ops-core/services/operational-api/src/Ginsengfood.Operational.Infrastructure/Persistence/Repositories/OperationalForms/EfOperationalFormEvidenceRepository.ReviewGuards.cs:89) |
| Tổng quan và app Xưởng | Quản trị có **Việc cần xử lý** gom nhóm hàng đợi, cảnh báo và tình trạng hệ thống. App Xưởng đã có **Việc của tôi**, lấy nhiệm vụ từ API mobile. | Tận dụng vị trí quen thuộc. Đợt đầu làm Quản trị. Khi mở rộng app Xưởng, gắn chỉ báo vào màn đang dùng. [Tổng quan](C:/Projects/ginsengfood-ops-core/apps/admin-web/src/features/dashboard/components/PriorityWorklist.tsx:19) · [App Xưởng](C:/Projects/ginsengfood-ops-core/apps/shopfloor-pwa/src/components/shopfloor-task-inbox.tsx:157) |

Trong ca ngày 03/12, 26 phiếu xuất đã được gửi và chờ người ký tiếp. Đây là tình huống nên dùng để thử hàng đợi theo vai và gom nhiều lần cập nhật trong cùng một lượt. [Nhật ký ca vận hành](../nhat-ky/2026-12-03.md)

## 2. Trải nghiệm đề xuất

- Chuông trên thanh Quản trị mở khung **Việc cần làm**. Hiện 8 việc gần nhất, bộ lọc **Cần ký**, **Duyệt bằng chứng**, **Duyệt yêu cầu** và nút **Xem tất cả**. Dành một thẻ **Cảnh báo** cho cảnh báo vận hành. Số trên chuông lấy từ số việc người dùng còn có thể xử lý.
- Một dòng cho biết việc gì, mã phiếu hoặc mẻ, bước hoặc ô ký đang tới lượt và thời điểm vào hàng đợi. Ví dụ **FRM-22 · Ký ô Kế toán kho · Mở phiếu**. Bấm dòng mở đúng chứng từ và khu vực cần làm. Luồng ký, lý do từ chối và xác nhận dùng màn đã có. [Đường mở phiếu đang dùng](C:/Projects/ginsengfood-ops-core/apps/admin-web/src/features/operational-forms/board/FormGenerateAction.tsx:101)
- Chỉ hiện khi tài khoản đủ điều kiện thực hiện tại thời điểm đó. Nếu cùng ô có hai người có thể ký, cả hai thấy và mục tự biến mất cho cả hai ngay khi một người ký thành công. Với yêu cầu phải có hai người duyệt, người đã duyệt hết phần của mình và người duyệt hợp lệ tiếp theo vẫn thấy yêu cầu. Với quy trình cho ký song song, các ô đủ điều kiện hiển thị cùng lúc.
- Bấm mở hoặc đọc phiếu vẫn giữ mục trong danh sách tới lúc hành động được ghi nhận. Nếu phiếu vừa được người khác xử lý, màn mở hiển thị trạng thái mới và tải lại danh sách. Khi mất kết nối, hiển thị thời điểm cập nhật gần nhất.
- Đợt đầu đề xuất **FRM-13, FRM-21, FRM-22**, duyệt bằng chứng của các phiếu trong phạm vi và hàng đợi **Phê duyệt** hiện tại. Mở tiếp FRM-14, FRM-16, việc cần bổ sung sau trả lại và nhóm chứng từ còn lại theo dữ liệu sử dụng. App Xưởng dùng cùng cách đọc quyền nghiệp vụ trên bề mặt mobile. Nhắc khi đóng ứng dụng có thể xét riêng sau khi các luồng trong ứng dụng đã qua nghiệm thu.

## 3. Thiết kế kỹ thuật đề xuất

### Danh sách việc theo tài khoản hiện hành

- Thêm API đọc `GET /api/v1/admin/me/work-items` với tổng theo nhóm, trang gần nhất và bộ lọc. Dùng danh tính từ phiên đã xác thực để truy vấn. API trả mã chứng từ, nhãn hành động, thời điểm và đích nội bộ theo danh mục route. Phần xem trước và trang đầy đủ dùng cùng điều kiện và cách đếm.
- Tạo các truy vấn hẹp theo nguồn dữ liệu sẵn có. Phiếu dùng trạng thái FRM, ô ký chưa xử lý, chính sách ký của chính phiếu và điều kiện đã tới lượt. Bằng chứng dùng gói hiện hành, trạng thái chờ duyệt và luật tách người gửi/người duyệt. Phê duyệt dùng guard của hành động, phạm vi, luật tự duyệt và số người còn cần. Bóc phần kiểm điều kiện thuần đọc để dùng chung nếu cần. Endpoint ký/duyệt vẫn kiểm tra lại khi người dùng thao tác.
- Một việc tương ứng với một hành động và một ô ký nếu có. Cùng một người có nhiều vai đủ cho một ô chỉ thấy một việc. Lọc quyền và điều kiện trước khi tính số và phân trang. Đọc theo lô, kiểm kế hoạch truy vấn với phiếu lịch sử và số lượng thực tế trước khi quyết thêm chỉ mục hoặc bảng chiếu. Cách đọc trạng thái hiện hành đưa cả các phiếu đang treo trước lúc bật vào danh sách.
- Cache giao diện theo tài khoản. Xóa cache khi đăng xuất hoặc chuyển tài khoản. Phân biệt đang tải, lỗi đọc và thực sự không có việc. Lịch sử thông báo, đã đọc và sở hữu việc đích danh là các quyết định sản phẩm riêng nếu cần sau lượt đầu.

### SignalR gửi tín hiệu để tải lại

```mermaid
sequenceDiagram
    actor D as Người xử lý trước
    participant A as API nghiệp vụ
    participant DB as PostgreSQL
    participant H as SignalR
    participant U as Quản trị của người nhận
    D->>A: Gửi phiếu, ký hoặc duyệt
    A->>DB: Ghi và commit trạng thái
    A->>H: Báo thay đổi sau commit ngoài cùng
    H-->>U: Yêu cầu tải lại danh sách
    U->>A: Đọc việc của phiên hiện hành
    A->>DB: Tính việc theo trạng thái và quyền
    A-->>U: Cập nhật số và danh sách
```

- Đăng ký hub nhận tín hiệu trên cùng origin, dự kiến `/api/v1/admin/realtime/work-items` để đi theo tuyến API của Caddy. Client JavaScript dùng `@microsoft/signalr`. Dùng cookie phiên HttpOnly hiện tại cho kết nối, gửi CSRF đúng quy ước cho POST negotiate, kiểm Origin WebSocket trên đúng miền được phép và kiểm quyền người dùng nội bộ. Xác minh CSP, HTTPS/WSS và đường proxy thực tế trên lab trước khi lên máy. [Auth lúc nhận JWT từ cookie](C:/Projects/ginsengfood-ops-core/services/operational-api/src/Ginsengfood.Operational.Api/Program.cs:227) · [CSRF](C:/Projects/ginsengfood-ops-core/services/operational-api/src/Ginsengfood.Operational.Api/Middleware/AdminCsrfMiddleware.cs:18) · [Route qua Caddy](C:/Projects/ginsengfood-ops-core/deploy/m12/Caddyfile:67) · [Bảo mật SignalR](https://learn.microsoft.com/en-us/aspnet/core/signalr/security?view=aspnetcore-10.0#websocket-origin-restriction) · [WebSocket qua Caddy](https://caddyserver.com/docs/caddyfile/directives/reverse_proxy#streaming)
- Hub gắn định danh với `sub` đã kiểm vì API giữ nguyên tên claim JWT. Chỉ server chọn người nhận. Gửi tín hiệu rỗng nội dung cho các tài khoản bị ảnh hưởng, bao gồm người vừa nhận việc và người vừa hết việc. Client tải lại qua REST, máy chủ kiểm lại quyền mỗi lần đọc. Bật CloseOnAuthenticationExpiration để đóng kết nối khi JWT hết hạn. Kiểm thu hồi phiên, thu hồi vai, logout và đổi tài khoản riêng với kết nối đang mở. Tác vụ nền và nhịp tải dự phòng không gia hạn phiên thay cho thao tác người dùng. [Xác thực và thay đổi quyền khi đang kết nối](https://learn.microsoft.com/en-us/aspnet/core/signalr/authn-and-authz?view=aspnetcore-10.0)
- Chỉ báo sau commit ngoài cùng thành công của luồng gửi, duyệt, ký, trả lại hoặc huỷ. Xác định cả đường từ web, PWA và các tác vụ máy chủ dùng nghiệp vụ đó. Gộp tín hiệu trùng trong lượt xử lý nhiều phiếu. Nếu phát tín hiệu lỗi, ghi số đếm vận hành và dựa vào lần đọc REST kế tiếp. Ràng buộc việc phát vào commit ngoài cùng để tránh báo sớm ở giao dịch lồng. [TransactionBehavior](C:/Projects/ginsengfood-ops-core/services/operational-api/src/Ginsengfood.Operational.Application/Behaviors/TransactionBehavior.cs:34)
- Tải danh sách ngay khi vào màn, khi trở lại tab và sau kết nối lại. Dự phòng đề xuất 30 giây khi tab đang hoạt động và hub gặp lỗi, cộng một nhịp đối chiếu thưa khi hub khỏe để bắt tín hiệu bị bỏ lỡ. Retry khởi tạo và tự nối lại xử lý riêng, có giãn nhịp và dừng theo trạng thái đăng nhập. [JavaScript SignalR client](https://learn.microsoft.com/en-us/aspnet/core/signalr/javascript-client?view=aspnetcore-10.0#automatically-reconnect)
- Compose mẫu có một dịch vụ API `ops-core-api`. Đề xuất dùng một tiến trình SignalR cho thí điểm. Khi có nhiều instance, đánh giá Redis backplane, điều phối phiên và tải kết nối theo topology lúc đó. [Compose M12](C:/Projects/ginsengfood-ops-core/deploy/m12/compose.yml:102) · [Mở rộng SignalR](https://learn.microsoft.com/en-us/aspnet/core/signalr/scale?view=aspnetcore-10.0)

## 4. Các đợt làm và tiêu chí qua đợt

| Đợt | Phạm vi | Tiêu chí |
| --- | --- | --- |
| 0 · Chốt lát cắt | Xác định hành động đủ điều kiện trên FRM-13/21/22, nhóm bằng chứng và phê duyệt. Xác nhận cách đếm, đích mở và vai thử. | Khóa danh sách tình huống cho Trưởng ngày, QC, Kế toán kho và một người thiếu quyền. Chọn bước ký tuần tự hoặc song song theo luật của từng phiếu đang chạy. |
| 1 · Danh sách và nhấn mở | Application/Infrastructure query, API/OpenAPI và chuông/trang Việc cần làm. Bật nhịp tải dự phòng trước trên lab để kiểm tính đúng của truy vấn. | Người dùng đúng thấy phiếu tồn cũ và phiếu mới. Tổng khớp danh sách. Bấm mở đúng mã phiếu hoặc đúng yêu cầu. Phiếu xong tự rời danh sách khi đồng bộ. |
| 2 · SignalR | Hub, publisher sau commit, điều phối quyền phiên, nối lại, telemetry và công tắc bật trên Quản trị. | Luồng ký/duyệt giữa hai trình duyệt cập nhật trực tiếp. Mất mạng, hub restart, phiên hết hạn và cập nhật lô lớn tự đồng bộ lại đúng. |
| 3 · Nghiệm thu và mở rộng | Chạy kiểm quyền, qua proxy như .99 trong lab, thí điểm nhóm vận hành sau khi duyệt. Mở các họ phiếu và app Xưởng trong lượt riêng. | Qua ca chặn quyền và không lộ dữ liệu. Tắt riêng SignalR vẫn đọc được danh sách. Người dùng thí điểm đi từ chuông tới đúng màn ký/duyệt. |

Ước lượng đợt 0–2 và kiểm lab đầu tiên khoảng **3–5 ngày công**, nếu dùng lại được các kiểm tra điều kiện và auth/CSRF đã có. Ước lượng chưa gồm mở rộng app Xưởng và các họ phiếu sau thí điểm.

## 5. Ca nghiệm thu bắt buộc đề xuất

1. Toàn bộ vòng đời gồm gửi, tới đúng ô hoặc vai, ký/duyệt, trả lại, huỷ, gửi lại và xử lý đồng thời từ hai tab. Việc xuất hiện rồi rời danh sách đúng lúc, số khớp danh sách và không nhân bản.
2. Người gửi bị cấm tự duyệt theo policy, người có quyền xem nhưng thiếu quyền thao tác, người nhận đang bị thu hồi vai, tài khoản dịch vụ và tài khoản NCC. Kiểm cả API đọc lẫn kết nối hub, rồi mở phiếu cũ đã từng được phép.
3. Reconnect sau mất mạng, restart API, token hết hạn, đổi tài khoản, đợt xử lý 26 phiếu. Kiểm tắt riêng hub và lần đồng bộ tiếp theo. Chi tiết phiếu vẫn theo quyền hiện hành.
4. Mục tiêu đo đề xuất là **p95 ≤ 3 giây** từ commit tới badge đổi khi đường thời gian thực khỏe trên tải thí điểm. Khi hub lỗi trên tab đang hoạt động, cập nhật ở chu kỳ REST kế tiếp, dự kiến 30 giây. Ghi số kết nối, độ trễ, lỗi authorize và tải truy vấn trước khi mở rộng.

Đề xuất chốt trước khi code là **Quản trị trước**, chuông ưu tiên việc ký/duyệt, ba họ phiếu FRM-13/21/22 như trên, và dùng trạng thái nghiệp vụ hiện hành cho số việc.
