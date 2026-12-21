# M12-228 · Kiểm nhận nguyên liệu, vị trí kho và phân công kiêm nhiệm

Ngày 21/12/2026, theo [D-m12-244](../QUYET_DINH.md). Từ mốc `20725e5d6` trên `main`, đã kiểm tại máy. Sheet ở trạng thái **Chờ review**. Bản `edfe61279` đã lên .99 lúc 14:44 ngày 21/12 qua [pipeline 297](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/297). Còn kiểm theo vai.

## Thay đổi

| Phạm vi | Kết quả và cách kiểm | Commit |
| --- | --- | --- |
| Mẫu chi tiết | Tách nội dung nghiệp vụ và đối soát ở [nhật ký](https://ops.ginsengfood.vn/admin/system/audit-log) và [hàng đợi](https://ops.ginsengfood.vn/admin/integrations/outbox). Rà thêm các trang dùng cùng mẫu, thiết bị, dịch vụ, công thức, đóng gói, in, QR và phát hành. Dùng nhãn 14 px, nội dung 16 px, nút liên kết KCS cỡ chuẩn. Bảng nhúng có khoảng cách 12 px với thanh lọc. | `0a207c77b` |
| [Phiếu nhập nguyên liệu](https://ops.ginsengfood.vn/admin/raw-material/intakes) | Cùng một phần xử lý cho trang và hộp thoại. Tải tệp vào đúng dòng theo quyền. Chỉ chấp nhận số nhỏ hơn hoặc bằng cả hai mức còn lại của dòng và của các lô đã ký đạt. Thiếu số liệu thì chờ kiểm lại. Có hướng dẫn mở lô, tải lại KCS và giữ mã đối soát khi bị từ chối. | `e29e7075d` |
| [Kho và vị trí](https://ops.ginsengfood.vn/admin/master-data/warehouses) | Khi chọn kho hoặc kệ, lọc trước khi phân trang. Xem thực có, khả dụng, đã giữ, tạm giữ, đúng lô và đơn vị. Có thể xem tổng theo nguyên liệu hoặc SKU sản xuất tùy quyền. Có tên lô nhập ngoài và túi combo. Bao bì chưa có địa chỉ kho và kệ, giữ tra cứu theo lô riêng. | `358cbd5d5` |
| [Người dùng](https://ops.ginsengfood.vn/admin/system/users-roles) | Tab Bộ phận & chức danh dành cho người có quyền quản lý tài khoản. Cho thêm, ngừng dùng và dùng lại từng cặp. Hồ sơ chọn vị trí chính và các vị trí kiêm nhiệm, quyền hiệu lực trình bày tiếng Việt trước, tiếng Anh dưới. Thay đổi vị trí giữ nguyên phân quyền. | `bf0996046` |
| Hợp đồng | Bổ sung thuộc tính nhận hàng, lọc tồn và vị trí công tác. Khai báo túi combo trên các phản hồi tra cứu tồn và sổ. Đồng bộ OpenAPI và mã máy khách. | `71a501564` |
| Theo dõi | Đã đọc lại Sheet, khớp mã, trạng thái và năm commit. | `eb9a4da98` |

Nhật ký máy thử xác nhận lỗi `RAW_MATERIAL_LOT_QC_NOT_PASSED` tại lệnh chấp nhận dòng. Điều kiện từ chối là tổng đã nhận cộng số đề nghị vượt lượng đã ký đạt, kể cả khi chưa có lô nào đạt. Chưa có số liệu chi tiết của từng lô tại thời điểm phát sinh. Tệp bằng chứng và kết quả ký KCS độc lập.

## Kết quả kiểm tại máy

| Bộ kiểm | Số ca đạt |
| --- | ---: |
| Toàn bộ Admin, 806 tệp | 7.452 |
| Toàn bộ app xưởng, 165 tệp | 1.967 |
| Đơn vị máy chủ theo phạm vi | 629 |
| Hợp đồng API theo phạm vi | 177 |
| Tích hợp PostgreSQL và HTTP | 49 |
| Chuỗi dữ liệu khởi tạo và gói chạy hai lượt | 2 |
| **Tổng** | **10.276** |

Kiểm kiểu Admin, mã kiểm Admin, app xưởng, dựng cả hai ứng dụng, biên dịch máy chủ và đối chiếu ba bộ mã máy khách đều đạt. Lượt kiểm Admin đầu bắt được nhãn kho và sự kiện mới còn thiếu, số hàm truy vấn, cột thao tác theo quyền. Đã sửa và chạy lại toàn bộ. Quét bí mật khi commit đạt, máy chưa cấu hình bản Gitleaks ghim.

Đã áp dụng `20261221094000_StaffPositions` bằng `db.GetService<IMigrator>().MigrateAsync(target)` trong Testcontainers PostgreSQL riêng. Đối chiếu 12 bộ phận, 24 vị trí sau khi lên, xuống rồi lên lại. Khi có vị trí tự thêm, lệnh quay lui bị chặn. Lệnh chạy bộ tích hợp từ gốc kho mã sau khi đã khôi phục phụ thuộc, không trỏ đến cơ sở dữ liệu dùng chung.

```powershell
dotnet test --logger "console;verbosity=normal" tests/backend/integration/Ginsengfood.Operational.Integration.Tests/Ginsengfood.Operational.Integration.Tests.csproj --artifacts-path .artifacts/dotnet/m12228-integration --no-restore -m:1 --disable-build-servers --filter "FullyQualifiedName~UserDetailWp29IndependentTests|FullyQualifiedName~RawWarehouseStockExpiryIntegrationTests|FullyQualifiedName~InventoryBalanceLotCodeSearchIntegrationTests|FullyQualifiedName~RawQcGateAndProvisionalCostIntegrationTests|FullyQualifiedName~FinishedGoodsStock_ExcludeZeroStock_FiltersConsumedSkuBeforePaging|FullyQualifiedName~Signing_takes_a_second_person_and_counts_packs_against_the_settled_combo_number|FullyQualifiedName~AuthUserProfileMigrationIntegrationTests"
```

## Kiểm tiếp trên bản được duyệt

1. Trên phiếu nhập thử, tạo hai dòng và mở kiểm nhận. Thêm tệp dòng thứ nhất, mở dòng thứ hai, kiểm tệp chỉ hiện đúng nơi. Với 6,5 kg đã ký đạt và 1,2 kg đã chấp nhận, còn tối đa 5,3 kg nếu phần chưa xử lý đủ. Thử vượt mức và tải lại sau khi có chữ ký mới.
2. Chọn từng kệ, đổi trang, quay về toàn kho. So từng lô và từng đơn vị, kể cả hàng tạm giữ, chưa xếp vị trí, hàng nhập ngoài và túi combo. Kiểm lại bằng tài khoản chỉ được xem danh mục.
3. Tạo cặp bộ phận và chức danh thử. Kiêm nhiệm hai nơi, đổi vị trí chính rồi kiểm quyền trước và sau. Ngừng dùng một cặp và kiểm hồ sơ cũ vẫn đọc được.
4. Mở hai trang đối soát, bảng nguyên liệu nhà cung cấp và phiếu KCS trên màn hình rộng và hẹp. So khoảng cách, chữ, ba liên kết KCS và nút quay về.

Ảnh tại máy dùng dữ liệu mẫu. Có thể dùng các đường dẫn trên để kiểm bản đã triển khai. Chưa xác nhận vận hành sau đăng nhập hoặc nghiệm thu.

## 21/12 · Lượt triển khai được giao cho đúng eb9a4da98

Máy và GitLab cùng `eb9a4da98`. [Pipeline 295](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/295) được tạo trên đúng mã này. [Kiểm nguồn 1997](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/jobs/1997) dừng do thiếu hồ sơ cho `NON_NULL_ADD` và `DATA_INSERT` của `20261221094000_StaffPositions`. Bước kiểm cơ sở dữ liệu và triển khai bị bỏ qua. Lúc 11 giờ 42, .99 vẫn có bốn dịch vụ khỏe ở `72b266e85` và chưa áp dụng migration mới.

Tái hiện hai lỗi ở mốc so sánh `1b2edfbc5`. Bộ kiểm schema chọn lọc đạt 52/53, một ca R016 cùng nguyên nhân. EF không báo thay đổi mô hình ngoài migration. Đã thử riêng hồ sơ phân loại cùng danh mục 191 mục bằng công cụ kiểm thay đổi, đạt tại máy. Chưa đưa bản nháp vào kho mã. Cần xác nhận đổi SHA khi bổ sung hai tệp hồ sơ. Không thêm ngoại lệ hoặc thay đổi SQL.

## 21/12 · Đã cập nhật máy thử theo yêu cầu tiếp tục triển khai

Nguyễn Quốc Toàn duyệt bổ sung hai tệp và đưa bản mới nhất lên .99. Commit `e6b4f52a1` thêm hồ sơ vị trí công tác và cập nhật danh mục migration. Không đổi SQL hoặc miễn bước kiểm. Phép so với `1b2edfbc5` đã đạt, bộ kiểm cấu trúc đạt 53/53. Đã đẩy `main` lên GitLab .66 đến `edfe61279`, gồm nhật ký M12-229. [Lượt 296](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/296) đã hủy theo yêu cầu tạm dừng trước khi triển khai.

Khi Nguyễn Quốc Toàn yêu cầu tiếp tục, [CI nhanh 297](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/297) trên cùng commit đạt cả bốn bước. [Kiểm nguồn](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/jobs/2005), [kiểm dữ liệu](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/jobs/2006), [dựng năm ảnh](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/jobs/2007) và [triển khai](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/jobs/2008) đều đạt.

- Lúc 14:43 giờ Việt Nam, sao lưu trước nâng cấp thành công. Đã đối chiếu mã băm, dung lượng và 2.166 mục qua `pg_restore --list`. Chưa thử phục hồi từ bản này.
- Lúc 14:44, .99 chuyển từ `72b266e85` sang `edfe61279`. API, Admin, trang QR và app xưởng cùng mã, đều khỏe và không khởi động lại. Hai đường kiểm sức khỏe trả 200.
- Số migration từ 190 lên 191, mới nhất `20261221094000_StaffPositions`. Có 12 bộ phận, 24 cặp bộ phận và chức danh đang dùng. Mọi danh sách kiêm nhiệm đều là mảng JSON hợp lệ.
- Có đủ tệp của sáu trang chi tiết trong bản Admin. Trang đăng nhập trả 200, năm đường dẫn danh sách khi chưa đăng nhập đều chuyển đến đó. Còn kiểm các bước nghiệp vụ theo vai nêu trên.

Đã đọc lại Sheet M12-228 ở trạng thái Chờ review. Commit nhật ký `4c79a467b` giữ tại máy sau triển khai.
