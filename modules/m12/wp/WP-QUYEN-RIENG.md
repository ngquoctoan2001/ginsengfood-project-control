# WP-QUYEN-RIENG — Quyền riêng từng người ở M1–M2, theo cách của M3

Trạng thái: XONG tại máy cả 7 gói và kiểm cuối (`cb7d97400`…`2f92dffe4`), chưa đẩy, chưa lên .99, Toàn chốt luật, không chờ chú duyệt (D-m12-292 đến D-m12-294) · Mức: Nguy hiểm (phân quyền) · Giao: D-m12-291, 31/12/2026
Chỗ làm: checkout chính `ginsengfood-ops-core`, nhánh `main` · Base lúc khảo sát: `9be05c976` (hơn .66 25 commit) · Mẫu M3: `toandeptrai` `44c29df0b`, chỉ đọc
Ngoài phạm vi: đăng nhập chung, menu chung, màn cấp quyền chung (Toàn chưa chốt).

## Khảo sát (đọc code, chưa chạy test)

Đính chính: **M3 cũng đăng xuất người bị đổi vai hoặc quyền riêng** (`RbacAdminServiceImpl:220, 306, 358`), giống M1–M2.

| Chức năng của M3 | M1–M2 | Làm |
|---|---|---|
| Cho phép hoặc Từ chối riêng từng người, kèm lý do, thu hồi | Không có bảng nào | Gói 1, 2, 3 |
| «Từ chối» luôn thắng | Không có | Gói 1 |
| Thêm nhiều quyền một lần (M3 gửi lần lượt từng quyền) | Không có | Gói 2, một lệnh, được hết hoặc không gì |
| Danh sách quyền hiệu lực (M3 không ghi nguồn) | Có, chưa ghi nguồn | Gói 2, 3: ghi «từ vai nào», «cho phép riêng», «bị chặn riêng» |
| Màn Danh mục quyền | Chỉ có danh sách thao tác ở màn Màn hình | Gói 3, thêm thẻ |
| Không tự sửa quyền của mình | Có với vai | Gói 2, thêm cho quyền riêng |
| Vai quản trị toàn hệ thống phải có người khác duyệt (M3: 2 người, chưa có màn) | Gán được ngay | Gói 5, một người khác duyệt |
| Thư báo khi được cấp hoặc gỡ vai quản trị | Có sẵn đường gửi thư, chưa có thư này | Gói 5 |
| Không gỡ người quản trị cuối cùng | Có, cả khi ngừng tài khoản (M3 thiếu chỗ này) | Gói 1, tính thêm Từ chối |
| Lịch sử đổi quyền | Có nhật ký theo người | Gói 1, 3: thêm sự kiện mới, giữ dòng đã thu hồi |
| Nhật ký đăng nhập | Có theo từng người; màn Nhật ký thao tác lọc được toàn hệ thống | Đủ |
| Tạo, sửa, ngừng vai | Có, chốt chặt hơn M3 | Đủ |
| Chặn trao quyền mình không có | Có với vai; **M3 không có** | Giữ, áp cho quyền riêng |
| Công tắc «Cho vào khu quản trị» | Không có | Không làm: M3 cần vì khách và nhân viên chung một bảng; M1–M2 thì ngừng tài khoản là đủ |

Chỗ dễ lọt đã thấy ở M1–M2:
1. Người giữ `ADMIN_FULL`: thẻ phiên gọn còn một mã nên trừ quyền trong danh sách không đủ. Thẻ phải mang riêng danh sách bị chặn.
2. Quyền hàm ý (`CommandContext.ImpliedPermissionHolders`) và 15 policy nhận nhiều mã: phải xét «bị chặn» trước ở cả endpoint lẫn handler.
3. Sáu chỗ ký phiếu tự cộng thêm quyền (`*Recorder.EnsurePermission`: phát hành mẻ, nhận thành phẩm, đề nghị và xuất nguyên liệu, duyệt lệnh sản xuất): người bị chặn vẫn làm được qua đường ký phiếu.
4. `APPROVAL_APPROVE` cho duyệt mọi yêu cầu mà không cần đúng vai của luật duyệt. `ADMIN_FULL`, vai `R-ADMIN` ký được mọi ô. Không cho cấp riêng các mã này.
5. Ba nơi tự tính quyền bằng code chép lại (`InternalUserAccess`, `AdminIdentityProjection`, `UserDetailBuilder`): gom về một.
6. Web và app xưởng có nhiều chỗ đọc thẳng danh sách quyền, không qua `usePermissions`.

Luật hai người ký so mã người, không so quyền, nên quyền riêng không phá. Ô ký phiếu vẫn đòi đúng vai: cho phép riêng không thay được vai ký.

## Thiết kế

**Bảng mới `auth_user_permission`:** mã dòng, người, `action_code` (khoá ngoại tới `auth_permission`), `effect` (ALLOW, DENY), `status` (ACTIVE, INACTIVE), lý do cấp, người và giờ cấp, lý do, người và giờ thu hồi. Duy nhất (người, quyền) trong các dòng ACTIVE. Thu hồi thì chuyển INACTIVE, không xoá. Chỉ cho tài khoản nội bộ. Migration chỉ thêm bảng, không đổi dữ liệu cũ.

**Cách tính:** (quyền từ các vai đang bật + cho phép riêng) trừ bị chặn riêng. Bị chặn thắng cả `ADMIN_FULL`, quyền hàm ý và quyền tự cộng khi ký phiếu. Thẻ phiên thêm claim `permissions_denied`; `CommandContext` thêm `DeniedPermissions`.

**Luật cấp:** không tự sửa của mình · chỉ cấp mã mình đang có; quản trị toàn quyền cấp được mọi mã trừ 6 mã `AdminFullExemptPermissions` (xem giá vốn, nhập giá mua, hai tầng duyệt huỷ, khoá bán toàn SKU, duyệt số vận hành) · không tác động người có quyền rộng hơn mình · không cho phép riêng `ADMIN_FULL`, `admin.full`, `APPROVAL_APPROVE`, mã cổng nhà cung cấp, mã máy `SVC_*`, `DEVICE_CALLBACK` · lý do bắt buộc · đổi xong người đó phải đăng nhập lại.

**API** (quyền `USER_MANAGE`, có Idempotency-Key):
- `POST /api/v1/admin/users/{userId}/permissions` {effect, actionCodes[], reasonText}
- `POST /api/v1/admin/users/{userId}/permissions/revoke` {actionCodes[], reasonText}
- `GET /api/v1/admin/auth/permissions`: mã, tên, nhóm, vai đang có, số người cho phép riêng, số người bị chặn, có cấp riêng được không
- Chi tiết người dùng thêm `directPermissions`, nguồn của từng quyền; `/auth/me` và đăng nhập thêm `deniedPermissions`

**Màn hình** (Hệ thống › Người dùng & Vai trò):
- Trang người dùng, thẻ «Vai trò & quyền»: khối **Quyền riêng** (Tên quyền, Cho phép/Từ chối, Lý do, Người cấp, Ngày, Thu hồi), nút «Thêm quyền riêng». Hộp thêm: chọn nhiều quyền theo nhóm, Cho phép hoặc Từ chối, lý do, câu báo «người này sẽ phải đăng nhập lại».
- Khối **Quyền hiệu lực** ghi nguồn từng quyền, lọc được phần riêng.
- Danh sách người dùng: nhãn và bộ lọc «Có quyền riêng» để rà định kỳ.
- Thẻ mới **Danh mục quyền**. Hộp gán quyền cho vai đọc cùng danh mục này, sửa luôn nợ không lưu được vai giữ `DISPOSAL_REQUEST_QA_REVIEW`.

## Gói việc

| Gói | Vùng tệp | Bắt đầu khi | Xong khi |
|---|---|---|---|
| 0 Luật | `docs/quy-tac/quyen-rieng-tung-nguoi.md` | Toàn duyệt kế hoạch | Có tệp luật ghi CHỜ DUYỆT, kèm ví dụ |
| 1 Lõi tính quyền | Domain/Auth, Persistence/Auth, migration, `CommandContext`, `Api/Auth`, 6 recorder, `ApprovalNoticeSource` | Gói 0; không ai giữ khoá Auth và migration | Bảng kiểm bên dưới xanh, migration chạy trên CSDL thử dùng một lần |
| 2 API, nhật ký | `Commands/Auth`, `Queries/Auth`, `UserEndpoints`, hợp đồng API, `api:sync` | Gói 1 đã commit | Cấp, chặn, thu hồi, danh mục chạy đúng; mỗi lần đổi có dòng nhật ký kèm lý do |
| 3 Màn quản trị | `features/system/screens`, `usePermissions` và các tệp `*.access.ts`, nhãn nhật ký | Gói 2 | Làm được ca kế toán A, B trên màn tại máy; đọc được ở 1366 và điện thoại |
| 4 App xưởng | `apps/shopfloor-pwa/src/lib/auth`, `lib/pwa` | Gói 2, song song gói 3 | Người bị chặn không thấy và không gửi được việc đó, kể cả khi mở lại lúc mất mạng |
| 5 Vai quản trị | `AssignUserRole`, `RemoveUserRole`, luật duyệt, thư báo, seed luật duyệt | Gói 2 | Gán hoặc gỡ vai có `ADMIN_FULL` phải chờ một quản trị khác duyệt; người bị đổi nhận thư |
| 6 Kiểm độc lập | chỉ đọc và khoá `@dot-bien` | Gói 1–5 đã commit | Verifier báo ĐẠT, lỗi nặng và vừa đã sửa |

Thứ tự: 0 → 1 → 2 → (3 song song 4) → 5 → 6. Gói 1 và 5 không chạy cùng lúc vì cùng vùng Auth.

## Bài kiểm chính
- Từ chối thắng: vai, `ADMIN_FULL`, quyền hàm ý, policy nhiều mã, 6 đường ký phiếu.
- Cho phép riêng làm được đúng việc đó; không ký thay được ô đòi vai; không vượt được luật hai người.
- Chặn: tự sửa, cấp mã mình không có, cấp mã cấm, tài khoản nhà cung cấp, người có quyền rộng hơn.
- Đổi xong thẻ cũ bị từ chối ngay; gia hạn phiên không trả lại quyền đã chặn.
- Thẻ phiên với bộ quyền lớn nhất kèm nhiều quyền bị chặn vẫn đăng nhập được (giới hạn cỡ cookie).
- Quản trị cuối cùng: không bị chặn hay gỡ tới mức hết người quản lý.
- Bài canh tĩnh: code mới không được tự so danh sách quyền ngoài chỗ chung.
- Chép ca của M3: `IdentityPermissionPortImplTest`, `RbacAdminServiceImplTest`.

## Rủi ro
- Sót một đường kiểm thì «Từ chối» không có tác dụng: gom một chỗ, bài canh tĩnh, verifier thử đột biến.
- Lùi về bản cũ thì bản cũ không biết bảng mới, người bị chặn có lại quyền. Trước khi lùi phải gỡ vai tương ứng.
- Quyền riêng bị quên: có lý do, bộ lọc và số đếm ở Danh mục quyền.
- `main` tại máy hơn .66 25 commit, quyền đẩy đang khoá từ 26/12; máy chú có thể cũng sửa vùng này. Bốn tệp nguồn gốc nguyên liệu đang sửa dở của người khác: không đụng.
- Vận hành trên .99 chỉ sau khi Toàn nói đưa lên (D-m12-294).

## Kết quả kiểm độc lập
Ba lượt, đều CẦN SỬA, đã sửa hết lỗi nặng và vừa. Lượt 1 và 2 ở [nhật ký 31/12](../nhat-ky/2026-12-31.md); lượt 3 (không lỗi nặng, hai lỗi vừa) và bộ kiểm đủ ở [nhật ký 01/01](../nhat-ky/2027-01-01.md). Phần sửa sau lượt 3 (`d16620465`, `2f92dffe4`) có bài riêng và qua bộ kiểm đủ, không nhờ thêm lượt 4.

Kẽ còn lại, đã ghi trong luật: một quản trị đặt lại mật khẩu người khác hoặc tạo tài khoản ban giám đốc rồi chờ quá 24 giờ mới dùng tài khoản đó.

Bỏ qua có chủ ý: lần bị chốt 24 giờ chặn chưa ghi vào nhật ký. Người khác bấm «đăng xuất mọi máy» cũng làm chủ tài khoản bị chốt 24 giờ. Màn 375 px: nút Phê duyệt, Từ chối ở trang chi tiết bị đè chữ, lỗi có sẵn.

## Bước kế tiếp chính xác
Mở quyền đẩy .66 → Toàn nói đưa lên → đẩy `main`, lên .99, chạy migration `20261231130000_UserDirectPermission` rồi dữ liệu nền (ảnh nạp tự chạy hai lượt) → mở màn Người dùng trên .99 xem khối Quyền riêng, thử gửi và duyệt một yêu cầu vai quản trị bằng hai tài khoản, xem thư báo có tới không.
