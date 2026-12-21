# M12-223 · Nguyên liệu và chi tiết hồ sơ

Nguyễn Quốc Toàn giao ngày 19/12/2026 theo D-m12-240. Kiểm trên máy cá nhân từ `f9ad49f04` đến `44fe0d429`. Checkout dùng chung với [M12-224](WP-NHATKY-1912.md) và [M12-225](WP-BANG-1912.md). Chưa có nghiệm thu trên bản chạy.

> **Cập nhật 21/12 theo D-m12-243.** Chỉ dùng bốn nhóm cho công thức của SKU và các bước sản xuất theo công thức. Năm bảng tra cứu kho xếp theo thời gian, ngoài luồng này giữ thứ tự chứng từ hoặc nhóm nghiệp vụ riêng. Phần dưới ghi lại phạm vi ngày 19/12. [Thay đổi và cách kiểm](../nhat-ky/2026-12-21.md).

## Cách đọc nguyên liệu ngày 19/12

Dùng thứ tự **Thành phần riêng của SKU**, **Nền dinh dưỡng**, **Nước hầm, chiết xuất**, **Gia vị, tạo hương**. Hiện nhóm có dữ liệu. Danh sách phân trang từ máy chủ chia nhóm trên các dòng của trang đang xem. Lọc, sắp xếp và đổi trang không đổi mã dòng dùng để lưu hay xác nhận.

- Ưu tiên nhóm ghi trên dòng công thức của lệnh. Tại kho và danh mục, trả các nhóm của công thức đã duyệt hoặc đang dùng, chỉ cho những nguyên liệu người xem được phép đọc. Không mở quyền xem công thức.
- Khi nguồn cũ chỉ có mã, dùng bảng đối chiếu G1 có 55 mã, trong đó 6 mã có nhiều vai trò. Một dòng dùng cho nhiều nhóm chỉ xuất hiện một lần, kèm nhãn nhóm còn lại. Hai dòng thật trên lệnh vẫn là hai dòng riêng. Mã thiếu căn cứ hiện “Chưa xác định nhóm công thức”. Bao bì, vật tư và thành phẩm không cộng vào nhóm nguyên liệu.
- Đã rà các bảng, ô chọn và biểu mẫu ở Admin, nhập kho và nhà cung cấp, kế hoạch và cảnh báo, danh mục, lệnh và phả hệ, theo dõi công đoạn, Pilot, quyết toán, truy xuất và app xưởng. Giữ riêng các nhóm mua hàng, đơn vị và quyền xem giá.

## Số nhận trên phiếu sơ chế

Trên `/admin/forms/preprocessing-log/[id]`, mỗi dòng nguyên liệu có hướng dẫn và số **Đã nhận**. Đối chiếu từ dòng lệnh qua yêu cầu, lần xuất đã thực hiện và phiếu nhận mới nhất đã xác nhận. Cộng các lô cùng dòng, cùng lệnh công việc. Không lấy số yêu cầu, số xuất hay định mức để thay cho thực nhận.

Ví dụ hai lô cùng dòng đã nhận 2 kg và 500 g sẽ hiện 2,5 kg. Quy đổi kg, g, mg. Lít, ml và các đơn vị khác giữ nguyên. Số 0 đã xác nhận khác với chưa có dữ liệu. Phiếu mới lưu số nhận tại thời điểm lập. Phiếu cũ thiếu số liệu chỉ bổ sung tại màn xem khi đối chiếu đúng phiếu, đối tượng, lệnh và mẻ. Có ghi rõ nguồn hiện tại. Không ghi đè nội dung đã ký.

## 24 đường dẫn mới

Bấm dòng hoặc dùng bàn phím để mở đúng hồ sơ. Có nút Trở về kèm ngữ cảnh danh sách. Liên kết cũ của ba phiếu và hai danh sách lô vẫn dẫn vào trang tương ứng. Màn nhập nguyên liệu đã có đường dẫn riêng. Bổ sung trang từng dòng để xem lô, số lượng, bằng chứng, giá theo quyền và chuyển sang KCS. Giữ hộp nhập, xác nhận, chọn nhanh và tác vụ ngắn.

| Màn hình | Đường dẫn |
| --- | --- |
| Yêu cầu cấp | `/admin/material/requests/[materialRequestId]` |
| Phiếu xuất | `/admin/material/issues/[materialIssueId]` |
| Phiếu nhận | `/admin/material/receipts/[materialReceiptId]` |
| Dòng nhập nguyên liệu | `/admin/raw-material/intakes/[id]/lines/[lineId]` |
| Lô nguyên liệu | `/admin/raw-material/lots/[rawMaterialLotId]` |
| Lô bao bì | `/admin/raw-material/packaging-lots/[packagingLotId]` |
| Nhu cầu hoặc lượt MRP | `/admin/demand-mrp-stock-alert/[kind]/[id]` |
| Phân bổ tồn kho | `/admin/inventory/allocations/[id]` |
| Hàng bán được | `/admin/sellable/[skuId]` |
| Lệnh đóng gói | `/admin/packaging/jobs/[id]` |
| Lệnh in | `/admin/printing/queue/[id]` |
| Mã QR | `/admin/printing/qr-registry/[id]` |
| Phát hành theo mẻ | `/admin/qc-release/batches/by-batch/[batchId]` |
| Thiết bị và SKU | `/admin/production/equipment/[equipmentCode]/usage` |
| Vị trí trong kho | `/admin/master-data/warehouses/[id]/locations` |
| Phiên bản cấu hình | `/admin/master-data/reason-config/[id]/versions` |
| Phê duyệt | `/admin/system/approvals/[id]` |
| Ghi đè | `/admin/system/overrides/[id]` |
| Tài khoản dịch vụ | `/admin/system/service-accounts/[id]` |
| Xác minh nhật ký | `/admin/system/audit-integrity/[id]` |
| Nhật ký hệ thống | `/admin/system/audit-log/[id]` |
| Nhật ký đồng bộ MISA | `/admin/integrations/misa/sync-jobs/[id]` |
| Sự kiện gửi đi | `/admin/integrations/outbox/[id]` |
| Nội dung công khai | `/admin/traceability/public-preview/content/[id]` |

Với một số API chỉ trả danh sách ở nhu cầu, sự kiện gửi đi, kho, ghi đè và nhật ký, nếu hồ sơ chuyển trang sau khi đã lưu liên kết, màn hình cho tìm tiếp theo mã. Không lấy dòng đầu thay thế. Từ chối quyền khi đang mở hồ sơ cũng ẩn các hộp thao tác liên quan.

## Kiểm lại trước khi nghiệm thu

1. Từ từng danh sách yêu cầu, xuất, nhận, lọc sang trang khác, mở một phiếu rồi tải lại đường dẫn. So mã, quyền và dòng nguyên liệu. Bấm Trở về và đối chiếu bộ lọc.
2. Chọn một phiếu nhập có gạo và gia vị. Mở dòng thứ hai sau khi xếp nhóm, thử với vai xem giá và vai không được xem giá. Đối chiếu số đề xuất với số nhận.
3. Trên cùng lệnh công việc, so số nhận của một nguyên liệu tách hai lô với phiếu sơ chế và app xưởng. Kiểm thêm trường hợp thiếu xác nhận, cùng mã khác nhóm, số 0 và đơn vị ml.
4. Thử máy tính và màn hình xưởng. Kiểm việc thay đổi quyền khi mở hồ sơ, đường trở về và thao tác nhập lại dòng có lỗi. Không ký thay người vận hành.

## Các mốc mã trong ops-core

| Commit | Phạm vi |
| --- | --- |
| `48b22e38b`, `87f48ecd4` | Bảng và ô chọn theo nhóm, khung trang, đường về và MISA |
| `f46f00471`, `93e1c8830` | Dữ liệu API, nhóm đúng dòng lệnh, số thực nhận, biểu mẫu và app xưởng |
| `f18b3c072`, `f59796297` | Chi tiết phân bổ kho, yêu cầu, xuất và nhận |
| `1ca36c277`, `089813d05` | Bảng theo nhóm, chi tiết nhập, lô, sổ kho, danh mục, nhà cung cấp và CSV |
| `dca074cbc` | Mở trang riêng cho các hồ sơ dài còn lại, quyền và điều hướng |
| `19cee65a6`, `44fe0d429` | Định mức hao hụt tùy chọn trong Pilot, kiểm số lượng, kiểm hạn lúc gửi và lỗi tại ô |

## Bằng chứng kiểm tại máy ngày 19/12

- Máy chủ dựng thành công, 0 cảnh báo, 0 lỗi. Qua 424/424 ca đơn vị và 36/36 ca ghép với PostgreSQL, trong đó có nhận nhiều lô, sơ chế, truy xuất và đối chiếu theo ID. Dùng đầu ra .NET riêng và tách các thay đổi máy chủ đang làm của phiên khác khi biên dịch. Kiểm OpenAPI và kiểu dữ liệu hai ứng dụng.
- App xưởng qua kiểm kiểu và 1.961/1.961 ca trên 165 tệp. Admin qua kiểm kiểu mã và kiểm kiểu tệp kiểm. ESLint trên các nguồn đã sửa được kiểm theo phần. Bản dựng Next.js cục bộ lần hai thành công sau khi kiểu API cho mã lệnh và SKU của M12-225 đã có. Đã mở danh sách đường dẫn trong bản dựng và kiểm tồn tại tệp đầu ra của 24/24 trang.
- Nhóm trọng tâm Admin đạt 247/247 trên 22 tệp. Lần chạy rộng Admin có 797 tệp với 7.369 ca, trong đó 88 ca ở 34 tệp báo lỗi khi đang sửa. Chạy lại đủ 34 tệp đạt 414/414, gồm một ca kiểm đường về mới. Các lượt có trùng ca nên không cộng dồn. Chưa chạy lại toàn bộ 797 tệp trong một lượt sau khi sửa.
- Khi M12-225 bỏ các nút trùng trên cùng checkout, lượt kiểm bổ sung có 84/91 tệp đạt. Bảy tệp còn lại phụ thuộc cách bấm dòng. Kiểm đối chứng trực tiếp từ Git với mã Admin và ca kiểm ở `44fe0d429` cho 5 tệp hành vi và khung trang đạt 78/78. Hai tệp kiểm mã tĩnh đã qua ở lượt Admin trước khi đổi cột. Sau khi M12-225 chỉnh cách kiểm thao tác dòng, lượt ghép cả 7 tệp cùng 7 tệp về phiếu, lô và sơ chế đạt 194/194. Đối chiếu kiểu dữ liệu riêng 815 tệp kiểm Admin từ Git tại `44fe0d429` không có lỗi. Sau khi M12-225 chỉnh cách lấy mã lô ở tệp kiểm, chạy lại 59/59 ca lô nguyên liệu và kiểm kiểu toàn bộ tệp kiểm Admin trên mã ghép đều đạt.
- Bộ quy tắc mã nguồn máy chủ đạt 1.136/1.141. Năm ca còn lại nằm trong các phần đã có từ `f9ad49f04`. Đối chiếu 15 tệp liên quan không có thay đổi. `EfDemandMrpRepository` dài hơn mốc 6 dòng, `EfSellableRepository` ngắn hơn mốc 6 dòng. `ResolveForPreviousFormAsync` dài 252 dòng, `InventoryAdjustmentCommandSupport.cs` dòng 226 chuyển thông báo lỗi trực tiếp, `PackagingLabelDateReader.cs` dòng 101 còn tên phiếu cũ. Không nới quy tắc để cho qua.
- Bằng chứng riêng tại máy trong `.artifacts/m12-nhom1912/` của ops-core gồm `gu2.log`, `gp3.log`, `ggov3.log`, `mat5.log`, `admin-all.log`, `rerun34.log`, `changed91.log`, `pin2.log`, `share14.log`, `lot15.log`, `pin-tests-types.log`, `typeT5.log`, `pwa-all.log`, `next-build2.log` và `route-check.json`. Nhật ký này không đưa lên kho công khai.
- Đã đọc lại Sheet M12-223 ở trạng thái “Chờ review”, mốc `44fe0d429`. Sổ tuần `a8d740101` và `3c139dd96`. Phiên M12-223 chỉ commit cục bộ. Trong lúc ghép, một lượt đẩy khác đã đưa một phần lịch sử lên main. Không chạy CI, không triển khai và chưa thao tác bằng tài khoản vận hành trên bản đang chạy trong việc này. Sổ dùng chung đang do M12-225 giữ. Theo dõi riêng tại đây và trên Sheet M12-223 để tránh ghi đè.
