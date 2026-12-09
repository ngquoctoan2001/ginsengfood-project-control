# WP-QT-THIETBI — Phiếu thiết bị trên app xưởng

Trạng thái XONG · Mức Thường · Sóng 2 · Không migration (cần cột → báo) · Sheet M12-166 · D-m12-202/203.

## Brief

1. Repo `C:\Projects\ginsengfood-ops-core`, checkout chính `main`. Luật chung: `C:\Projects\Project Control\modules\m12\wp\WP-QT-chung.md` (đọc trước, bắt buộc). Chủ khoá `m12/WP-QT-THIETBI`.
2. Mục tiêu (bản đối chiếu 3b CD-23, 24, 27; 6D):
   - **CD-27** App xưởng (`apps/shopfloor-pwa`) có đủ phiếu thiết bị như web: báo sự cố (chọn khu trước, rồi thiết bị; đổi khu xoá thiết bị), ghi bắt đầu/xong xử lý, phiếu vệ sinh (VS), bảo dưỡng/sửa chữa (BD), phiếu kiểm tra thiết bị trước sản xuất. Dùng API sẵn có (`EquipmentMaintenanceEndpoints.cs:28-100`), đúng quyền như web (duyệt/từ chối/bàn giao chỉ người quản lý thiết bị). Có hàng chờ ngoại tuyến nếu app đang dùng cơ chế đó cho phiếu khác.
   - **CD-23** Phiếu kiểm tra thiết bị trước sản xuất dùng danh mục chung 31 thiết bị/5 khu (bộ chọn khu → thiết bị như `EquipmentAreaDevicePicker.tsx`), lọc theo nhóm dây chuyền của lệnh (`EquipmentReadinessFormLinesEditor.tsx:169-171`).
   - **CD-24** Tách bước "kiểm tra" và "bàn giao" trong luồng phiếu (`EquipmentMaintenanceWorkflow.cs:23-31` đang gộp), bàn giao có ô **người nhận** (chọn người dùng). Dữ liệu cũ đã bàn giao giữ nguyên. Nếu cần cột mới: làm phần không cần cột, ghi `CẦN MIGRATION: <bảng.cột>` để phiên chính xếp suất.
3. Phạm vi ghi: `Equipment*` backend (domain/app/api, không đổi model EF trừ khi được giao migration), `apps/shopfloor-pwa` phần thiết bị (tệp mới + điều hướng), admin-web `production/screens/equipment/*` và `operational-forms` phần phiếu kiểm tra thiết bị (kiểm khoá — nhiều tệp equipment đang bị phiên gợi ý lý do khoá), test. `StateTransitionRegistry*`/`ApiErrorCodes.cs`: khoá ngắn chủ `m12/WP-QT-THIETBI-nong`.
4. Đọc: `docs/quy-tac/phieu-thiet-bi.md` (+ "Lần sửa 08/12" do WP-QT-HOI viết); HO-SO M12-QT-012, 013; GY-M12-004.
5. Kiểm nhanh: unit/integration lọc theo `Equipment*`; vitest các màn PWA mới (chọn khu→thiết bị, đổi khu xoá thiết bị, quyền bàn giao, người nhận bắt buộc).
6. Bằng chứng: tệp đổi, số test.
7. Luật: `chung/LUAT_SUBAGENT.md` + `WP-QT-chung.md`.
8. Đầu ra theo `WP-QT-chung.md`.

## Diễn biến
- 08/12 22:4x · Giao coder (sau GIAVON), nền `248fe7e7d`.
- 08/12 23:1x · Coder ĐẠT có điều kiện: CD-23 commit `bfaade9dd` (integration 3/3, vitest admin 41/41). CD-24 + CD-27 (nhóm A backend/admin, nhóm C app xưởng, unit 79/79, vitest PWA 205/206 — 1 ca do tệp NHAP) **giữ chưa commit** dưới khoá `m12/WP-QT-THIETBI` vì cần migration: `op_equipment_maintenance_ticket` nới CHECK kind_status thêm INSPECTED, thêm `handover_recipient_user_id uuid NULL FK auth_user`, `handover_recipient_name varchar(200) NULL`; `op_equipment_maintenance_event` CHECK to_status + INSPECTED, action + INSPECT_PASS. Xếp suất migration ngay sau NHAP. Còn: hàng chờ ngoại tuyến (`SyncMobileOperationalEventsHandler.Dispatch.cs`), sửa chữ "sáu bước" ở `PermissionPolicyHandlerParityStaticGuardTests`, bỏ type khai tay trong `maintenance.ts` sau khi sinh lại.

## Vòng 2 (giao 08/12 23:5x) — migration + nốt
Brief: như vòng 1 (repo, luật chung, chủ khoá `m12/WP-QT-THIETBI` vẫn giữ nhóm A + C chưa commit), nền `475f9c25d` (NHAP đã nhả suất migration). **Giữ suất migration lúc này** (WP-QT-QR chờ sau). Làm:
1. Migration EF đúng đặc tả vòng 1: `op_equipment_maintenance_ticket` nới CHECK `op_equipment_maintenance_ticket_kind_status_check` thêm `INSPECTED`; thêm `handover_recipient_user_id uuid NULL` (FK `auth_user(user_id)`), `handover_recipient_name varchar(200) NULL`; `op_equipment_maintenance_event` CHECK `to_status` thêm `INSPECTED`, CHECK `action` thêm `INSPECT_PASS`. Cập nhật snapshot, `live-migration-inventory.json`, manifest migration-contract như cách `20261208220000_QtNhapReturnInspectionAndDemandPurpose` đã làm; Testcontainers áp từ đầu. Chạy `EquipmentMaintenanceApiIntegrationTests`.
2. Hàng chờ ngoại tuyến cho màn Thiết bị app xưởng qua `SyncMobileOperationalEventsHandler.Dispatch.cs` (kiểm khoá; RAO vòng 2 có thể đang giữ → CHỜ KHOÁ).
3. Sửa chữ "sáu bước" ở `PermissionPolicyHandlerParityStaticGuardTests` cho đúng luồng mới.
4. Danh sách người nhận: thay `shortcut` 100 tài khoản đầu bằng ô tìm người dùng (API tìm sẵn có) nếu làm gọn được.
Không sinh lại openapi/kiểu (phiên chính làm cuối sóng). Báo đủ danh sách tệp nhóm A + C + tệp mới vòng 2.
- 09/12 00:1x · Vòng 2: migration `20261208233000_QtThietBiInspectAndHandoverRecipient` (SQL thô, Up/Down/Up thử), sửa câu sáu bước, ô tìm người nhận. Tích hợp 21/22 (1 ca đỏ do openapi.json chưa sinh lại có INSPECTED), schema lọc 27/27, vitest PWA 121/121, tsc PWA 0 lỗi. Commit `2f76f9dc1` (34 tệp), giải khoá. Còn vòng 3 sau khi phiên chính sinh lại kiểu: hàng chờ ngoại tuyến (lệnh mobile mới + seed 25 + manifest), bỏ kiểu khai tay trong `maintenance.ts`.

## Vòng 3 (giao 09/12 01:4x) — V9 + lọc theo dây chuyền (migration chung với MRP vòng 2)
Brief: như vòng 1, chủ khoá `m12/WP-QT-MRP-THIETBI`, nền `708d4954e`. Theo [báo cáo rà lại](../ra-soat/2026-12-09-ra-lai-song-qt.md) V9 và D-m12-207 Q5:
1. **Danh mục thiết bị** thêm cột `is_critical` (trọng yếu) và dây chuyền/nhóm dây chuyền (migration chung), sửa được trên màn Danh mục thiết bị (có quyền, nhật ký); phiếu kiểm tra trước SX (CD-23) lọc theo dây chuyền của lệnh, mặc định chỉ thiết bị thuộc dây chuyền đó (thiết bị trọng yếu bắt buộc chấm).
2. **V9:** màn web "Thực thi công đoạn" (`processControls.tsx:430-438, 513-519`) chọn thiết bị từ danh mục thay ô gõ tự do (máy chủ đã chỉ nhận mã thuộc danh mục từ `475f9c25d`); app lọc thiết bị ngưng dùng; bảng điều khiển nhà máy tính trạng thái INSPECTED và sửa nhãn (`EfFactoryOverviewRepository.EquipmentSystem.cs`, `dashboard/factory-overview.ts`); app lọc + phân trang danh sách phiếu thiết bị.
3. Hàng chờ ngoại tuyến của màn Thiết bị **chưa làm** ở vòng này (chờ phiên chính sinh lại kiểu).
4. Test đỏ trước; unit + integration lọc; vitest phần UI.
- 09/12 03:0x · Vòng 3: danh mục thiết bị thêm trọng yếu + dây chuyền (sửa trên màn Danh mục), phiếu kiểm tra trước SX lọc theo dây chuyền của lệnh (trọng yếu bắt buộc), màn Thực thi công đoạn chọn thiết bị từ danh mục, app ẩn thiết bị ngưng dùng + phân trang, bảng điều khiển tính INSPECTED. Integration 6/6 mới + 41/41 nhóm, vitest admin + PWA đạt, typecheck PWA sạch. Commit `38276facf`. Còn cuối sóng: hàng chờ ngoại tuyến màn Thiết bị (sau sinh kiểu), nhãn EQUIPMENT_NOT_IN_ACTIVE_CATALOG.

## Vòng 4 (giao 09/12 04:5x) — hàng chờ ngoại tuyến màn Thiết bị app xưởng
Brief: chủ khoá `m12/WP-QT-THIETBI`, nền `5723d9302`. Làm đúng mục 2.4 của `WP-QT-CHOT.md`: lệnh thiết bị (báo sự cố, bắt đầu/xong xử lý, VS, bảo dưỡng/sửa chữa, kiểm tra, bàn giao) đi qua hàng chờ ngoại tuyến và đồng bộ `SyncMobileOperationalEvents` như các lệnh app xưởng khác (khoá idempotency theo lệnh, trùng lệnh không ghi hai lần, lỗi nghiệp vụ trả về hàng chờ để người dùng xem). Kiểu sinh chưa có thì dùng kiểu tạm `shortcut:` (phần B của WP-QT-CHOT sẽ sinh lại). Không sửa `openapi.json`/`generated/*`. Song song: WP-QT-CHOT phần A (nốt nhỏ, governance, catalog route, UAT) — kiểm khoá.
- 09/12 04:5x · Giao coder vòng 4 (hàng chờ ngoại tuyến).
- 09/12 05:3x · Vòng 4: phiếu thiết bị trên app xưởng (lập phiếu sự cố/VS, duyệt, bắt đầu/xong, kiểm tra, bàn giao) đi hàng chờ ngoại tuyến + `/mobile/operational/sync`, máy chủ chạy lại đúng lệnh của web (quyền giữ như web), trùng không ghi hai lần, CONFLICT/REJECTED về lại màn. Seed 25: màn SCR-PWA-EQUIPMENT + 2 lệnh mobile. Vitest PWA 1669/1670 (1 đỏ có sẵn chữ "QC"), tsc PWA 0, unit lọc 348/349 (1 đỏ có sẵn Supplier message của `475f9c25d` → CHOT A), guard 8/8, integration 9/9 + seed 2/2. Commit `067287b97` (22 tệp), giải khoá. Chờ phần B: sinh lại openapi (guard parity lệnh mobile đang đỏ đúng), sha seed 25, bỏ 2 kiểu tạm. Còn ngoài phạm vi: tab Kiểm tra trước SX vẫn cần mạng.
