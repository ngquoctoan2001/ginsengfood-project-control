# M12-191 · Kết quả kiểm tài khoản, người duyệt và phiếu vệ sinh

Nguyễn Quốc Toàn · 14/12/2026 · Môi trường thử nội bộ

## Phạm vi

- Khi tạo hoặc sửa nhân viên, phải có số điện thoại. Nếu để trống số Zalo, dùng số điện thoại đã khai báo. Nhân viên cũ chưa có số vẫn đăng nhập và xem được hồ sơ.
- Chuông đỏ giữ nguyên. Tin Zalo cho người có thẩm quyền chỉ chứa lời nhắc và đường dẫn đến đúng việc. Việc nhắc duyệt giá nhập, thuế suất và thay đổi đơn phân phối là phạm vi đề xuất từ các luồng đã có trong M12.
- Hồ sơ nguồn gốc đã xác minh chặn thêm tệp và tham chiếu mới. Bàn giao thiết bị chỉ nhận nhân viên nội bộ đang hoạt động. Phiếu vệ sinh có thể chọn mẻ, công đoạn hoặc để trống. Phiếu này không thay phiếu kiểm thiết bị đầu lệnh.
- Giữ nguyên dữ liệu thử, các tài khoản, cờ và lịch vận hành. Không ký thay người khác, không gọi khách và không gửi Zalo thật.

## Kiểm mã và thử trên máy

| Mốc | Bằng chứng |
| --- | --- |
| `1bf7d59fd`, `5d86abb9e` | Hai sửa đổi của M12 về hồ sơ đã xác minh và người nhận thiết bị. Cả hai đã nằm trong `098aa8077`. |
| `098aa8077` | Chạy lại độc lập 814 ca đơn vị, 101 tích hợp, 13 hợp đồng API và 11 kiểm cấu trúc dữ liệu. Cả 939 ca đều đạt. Khi rà mã phát hiện thiếu ca phân quyền theo ô ký. |
| Tái hiện lỗi | Hai phiếu nhu cầu 01, 02 và hai tài khoản thử. Người thứ nhất có quyền xác nhận chung nhưng sai vai. Người thứ hai có vai ký, riêng phiếu 02 do chính người này lập và quy tắc thử cấm tự ký. Mã cũ tạo 4 lượt nhắc dù chỉ 1 lượt hợp lệ. Đây là dữ liệu kiểm thử, chưa gửi đi. |
| `c70c1a702` | Dùng lại quy tắc ký của từng phiếu. Chỉ người ký phiếu 01 có tin. Khi chuyển sang xem lại thì không còn nhắc ký. Chuông cho người xem vẫn còn cả hai dòng. Thêm bộ lọc theo mẻ độc lập với ô mẻ lúc lập phiếu. Trước khi đóng gói, 104/104 ca tích hợp PostgreSQL và 42/42 ca giao diện đạt. Cả hai lệnh kiểm kiểu đều đạt. |

Lệnh kiểm chính trên máy Toàn

```powershell
$env:REQUIRE_DATABASE_BACKED_TESTS = '1'
dotnet test tests/backend/integration/Ginsengfood.Operational.Integration.Tests/Ginsengfood.Operational.Integration.Tests.csproj --artifacts-path .artifacts/sk41-sign --disable-build-servers --filter 'FullyQualifiedName~ApprovalNoticeIntegrationTests|FullyQualifiedName~DealerOrderDemandRevisionIntegrationTests|FullyQualifiedName~UserDetailWp29|FullyQualifiedName~RoleAdminWp33P13|FullyQualifiedName~UserRoleAssignmentEscalationWp33No17|FullyQualifiedName~Wp33F2F3|FullyQualifiedName~Auth002StalePrivilege|FullyQualifiedName~OperationalConfigVersionWorkItems|FullyQualifiedName~EquipmentMaintenanceApiIntegrationTests|FullyQualifiedName~EquipmentMaintenanceMigrationIntegrationTests|FullyQualifiedName~Cleaning_record|FullyQualifiedName~cleaning_record|FullyQualifiedName~cleaning_ticket|FullyQualifiedName~record_only|FullyQualifiedName~never_blocks|FullyQualifiedName~SourceOriginEvidence|FullyQualifiedName~SourceOriginWorkflow|FullyQualifiedName~EquipmentManagement'
pnpm --filter @ginsengfood/admin-web run test equipment-maintenance-page equipment-cleaning equipment-list-page hook-return-type-ratchet-static
pnpm --filter @ginsengfood/admin-web run typecheck
pnpm --filter @ginsengfood/admin-web run typecheck:tests
```

## Dữ liệu thử và bản sao lưu

- Lúc kiểm ban đầu, cả bốn ứng dụng M12 trên .99 ở `94ee7bb7d`. Migration mới nhất khi ấy là `20261209150000_ProductionAvailabilityMilestone`. Màn lập phiếu chưa có hai ô mới.
- Lúc 14h51 đã sao lưu 56.685.026 byte và đối chiếu SHA-256. Khôi phục được vào một PostgreSQL 18 tách mạng ngay trên máy thử. Chạy cả hai đoạn SQL nâng cấp từ `EquipmentCleaningBatchStage` và `ApprovalZaloContacts`. Ba phiếu cũ, 16 tài khoản, 28 mẻ được giữ đủ, các ô bổ sung của dữ liệu cũ đều trống. Kiểm ba ràng buộc, chỉ mục và bảng giao nhận. Đã hoàn tác giao dịch thử và dọn container riêng.
- Mẻ dành cho thử liên kết là `BATCH-04122026-000018`, mẻ đối chiếu là `BATCH-04122026-000017`. Cả hai thuộc lệnh chạy thử. Giữ nguyên phiếu cũ `VS-12122026-000001` và lệnh thử đang chờ ký của phiên vận hành.

## Kiểm lại đúng bản c70c1a702

- Đối chiếu `main` tại `c70c1a70293bdc487fa3b5238532ef719f0442dc`. Bản này kế tiếp trực tiếp `098aa8077`. Chín tệp sửa bổ sung và 96 tệp thuộc gói đều khớp khi bắt đầu và khi kết thúc kiểm. Phần đang làm của phiên khác ở public-trace và sổ tuần được giữ riêng.
- **Vòng tự kiểm.** 1.227 ca đạt, gồm 814 đơn vị, 104 tích hợp, 51 hợp đồng API, 11 cấu trúc dữ liệu và 247 giao diện. Nhóm hợp đồng lấy cả các lớp có tên chứa `AuthApiContractTests`. Nhật ký báo lỗi kết nối và lỗi 422 trong Vitest là tình huống giả lập có kiểm kết quả hiển thị. Bộ kiểm không có ca hỏng hay bỏ qua.
- **Vòng độc lập.** 1.189 ca đạt, gồm 814 đơn vị, 104 tích hợp, 13 hợp đồng API riêng của lớp `AuthApiContractTests`, 11 cấu trúc dữ liệu và 247 giao diện. Lần nạp Vitest đầu dừng do thiếu biến thư mục trong tiến trình kiểm. Sau khi đặt lại biến trong tiến trình và chạy từ đầu, cả 13 tệp đều đạt. Rà tay xác nhận quy tắc ký đã được dùng lại. Không cộng hai vòng thành số tình huống duy nhất.
- Báo cáo máy Toàn đặt riêng ở `.artifacts/sk41-onsha/result/` và `.artifacts/sk41-review2-1412/results/`, kết quả giao diện ở `.artifacts/sk41-onsha/ui-13.log` và `.artifacts/sk41-review2-1412/frontend-2/admin.xml`. Gitleaks quét khoảng từ bản đang chạy đến bản sửa không có phát hiện. Tham chiếu kho hợp đồng đã có trên máy chủ.

<details>
<summary>Lệnh tái hiện các nhóm kiểm bổ sung</summary>

Dùng lại bộ lọc tích hợp nêu trên với `--artifacts-path .artifacts/sk41-onsha`. Chạy trên máy có Docker và không chỉ định cơ sở dữ liệu bên ngoài. Phiên kiểm độc lập dùng thư mục riêng.

```powershell
dotnet test tests/backend/unit/Ginsengfood.Operational.Unit.Tests/Ginsengfood.Operational.Unit.Tests.csproj --artifacts-path .artifacts/sk41-onsha --disable-build-servers --filter 'FullyQualifiedName~AdminLoginSessionBehaviorTests|FullyQualifiedName~ApprovalNoticeTests|FullyQualifiedName~EquipmentMaintenanceCommandTests|FullyQualifiedName~EquipmentMaintenanceWorkflowTests|FullyQualifiedName~EquipmentReadinessFormGuardsTests|FullyQualifiedName~InternalPermissionCookieBehaviorTests|FullyQualifiedName~InternalUserPasswordValidatorTests|FullyQualifiedName~MobileEquipmentMaintenanceSyncTests|FullyQualifiedName~OperationalWorkItemsTests|FullyQualifiedName~PasswordResetWp32HandlerUnitTests|FullyQualifiedName~PasswordResetWp32UnitTests|FullyQualifiedName~PermissionNotRoleSeedWp33No17Tests|FullyQualifiedName~PermissionNotRoleWp33No17Tests|FullyQualifiedName~RoleAdminWp33P13AdminFullExemptTests|FullyQualifiedName~SourceOriginEvidenceUploadBehaviorTests|FullyQualifiedName~SourceOriginLifecycleBehaviorTests|FullyQualifiedName~SourceZoneAdministrativeLocationBehaviorTests|FullyQualifiedName~StartResponseFloorUnitTests|FullyQualifiedName~TargetUserEscalationWp33F2F3InactiveRoleTests|FullyQualifiedName~TargetUserEscalationWp33F2F3Tests|FullyQualifiedName~UserAdminHandlersWp33F2F3Tests|FullyQualifiedName~UserDetailWp29UnitTests|FullyQualifiedName~UserPasswordPolicyBehaviorTests|FullyQualifiedName~UserRoleAssignmentEscalationWp33No17Tests|FullyQualifiedName~UserRoleAssignmentWp33P13AdminFullTests|FullyQualifiedName~UserRoleSelfAssignmentTests|FullyQualifiedName~WorkEmailIssueDispatchUnitTests|FullyQualifiedName~WorkEmailLoginUnitTests|FullyQualifiedName~WorkEmailMailTemplateTests|FullyQualifiedName~WorkEmailNoLiveCodeLockUnitTests|FullyQualifiedName~WorkEmailWave2UnitTests'
dotnet test tests/backend/api-contract/Ginsengfood.Operational.ApiContract.Tests/Ginsengfood.Operational.ApiContract.Tests.csproj --artifacts-path .artifacts/sk41-onsha --disable-build-servers --filter 'FullyQualifiedName~AuthApiContractTests'
dotnet test tests/backend/schema-smoke/Ginsengfood.Operational.SchemaSmoke.Tests/Ginsengfood.Operational.SchemaSmoke.Tests.csproj --artifacts-path .artifacts/sk41-onsha --disable-build-servers --filter 'FullyQualifiedName~EquipmentReadinessFormDbContractSmokeTests|FullyQualifiedName~ExpandContractAdoptionSmokeTests'
pnpm --filter @ginsengfood/admin-web run test wp31-r3-session-expired-redirect.test.ts useUsersRolesAndApprovals.test.ts admin-return-route.test.ts user-detail-shared.test.ts RouteGuard.verified-session.test.tsx operational-config-tab.test.tsx operational-config-versions.test.tsx equipment-cleaning.test.tsx equipment-maintenance-page.test.tsx source-origin-detail-evidence.test.tsx user-detail-page.test.tsx user-detail-profile-sessions.test.tsx users-roles-create-user-dialog.test.tsx
```

</details>

## Kiểm trên GitLab và máy thử lúc 18h44

| Bước | Kết quả |
| --- | --- |
| Bản ghép | `main` và `may-thu` trên GitLab .66 cùng ở `c70c1a702`. Hai migration không đổi so với `098aa8077`. Đã dừng lượt 107 của bản cũ trước khi có bước nào chạy. |
| [CI 116](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/116) | Bản thử trên `main`, dùng quy trình `M12_FAST_DEPLOY`. [Kiểm mã nguồn](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/jobs/833) đạt lúc 18h08. [Nâng dữ liệu và kiểm dữ liệu khởi tạo](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/jobs/834) đạt lúc 18h19. [Dựng ảnh ứng dụng](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/jobs/835) đạt lúc 18h43. Đây là quy trình cho máy thử. |
| Kiểm trên bản sao tại .99 | Đã khôi phục bản sao lần nữa, chạy hai đoạn SQL nâng cấp trong PostgreSQL tách mạng. Thử ghi kết quả Chưa đạt trên mẻ 18, lọc mẻ 17 không lẫn, phiếu cũ không có mẻ vẫn đọc được. Cả bốn công đoạn hợp lệ và hai trường tùy chọn đều qua. Từ chối bước đóng gói, mẻ không tồn tại và gắn mẻ vào phiếu sửa chữa. Dấu đối chiếu dữ liệu mẻ, lệnh sản xuất và lệnh công việc giữ nguyên. Đã hoàn tác, không còn container tạm. Kiểm lại cơ sở dữ liệu đang chạy vẫn có đúng ba phiếu thiết bị cũ. |
| [Đưa lên máy thử](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/jobs/836) | Nút đang ở trạng thái thủ công. Bản được giao ban đầu là `098aa8077`, cần Toàn xác nhận sử dụng bản thay thế `c70c1a702` do sửa quyền chọn người nhận tin. Máy .99 vẫn dùng `94ee7bb7d` và chưa có ba cột mới. |
| Kiểm qua Chrome | Hồ sơ Nguyễn Quốc Toàn báo hết phiên đăng nhập quản trị. Chưa ghi phiếu nào vào hệ thống đang chạy. Có hồ sơ `ORG-20112026-000001` đã xác minh để kiểm. Hai phiếu thiết bị cũ đã bàn giao hoặc bị từ chối nên không dùng để kết luận về danh sách người nhận khi bàn giao. |

### Thao tác sau khi có xác nhận

1. Đối chiếu lại mã bản, ba bước CI, không có lượt triển khai trùng và sao lưu trước khi nâng dữ liệu. Kiểm lại bốn ứng dụng, tình trạng API và lịch sử migration.
2. Trên [màn vệ sinh thiết bị](https://ops.ginsengfood.vn/admin/production/equipment/cleaning), dùng một phiếu thử ghi rõ mô phỏng cho mẻ 18, công đoạn Sơ chế. Mở lại, lọc lần lượt mẻ 18 và 17. Kiểm phiếu cũ, sự kiện ghi phiếu và đối chiếu lệnh trước, sau thao tác.
3. Trên tài khoản nội bộ, xem ô bắt buộc, ô Zalo và chuông. Mở hồ sơ đã xác minh để kiểm khóa thêm bằng chứng. Khi có phiếu đúng bước bàn giao, kiểm danh sách loại nhà cung cấp. Không dùng kết quả kiểm trên bản sao thay cho thao tác qua giao diện.

## Điều kiện để kiểm nhận Zalo

Tại lần đối chiếu lúc 15h11, M3 trên .99 dùng `7a4125c1e`, nhánh dev ở `2ad6fa7ab`, trạm SK-06 nằm ở [đề nghị M3 số 41](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/41) tại `d4d3b5985`. Phúc phụ trách đưa M3 lên máy thử. Sau khi có trạm cần đối chiếu từng quyền với một người đang hoạt động và đúng số nhận, rồi thử trên tài khoản nội bộ. Kiểm nút mở đúng phiếu khi đang đăng nhập và sau khi đăng nhập lại, rút quyền, xử lý xong và liên lạc bị gián đoạn. Không ghi số liên hệ hoặc mã kết nối vào sổ.
