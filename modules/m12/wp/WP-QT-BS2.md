# WP-QT-BS2 — Báo người phụ trách, việc KCS chờ hoàn tất, mục đích đơn M3 và sửa nhỏ

Trạng thái XONG · Mức Thường · Sóng bổ sung · Sheet M12-177 · Không migration (cần cột → báo) · D-m12-207.

## Brief

1. Repo `C:\Projects\ginsengfood-ops-core`, checkout chính `main`. Luật chung: `C:\Projects\Project Control\modules\m12\wp\WP-QT-chung.md` (đọc trước, bắt buộc). Chủ khoá `m12/WP-QT-BS2`.
2. Mục tiêu: V6, V7, V8, V10 trong `C:\Projects\Project Control\modules\m12\ra-soat\2026-12-09-ra-lai-song-qt.md` (mục 1, 2: có `tệp:dòng`), thêm các việc nhỏ do WP-QT-TAILIEU báo:
   - **V6** Khoá bán mở cảnh báo `RECALL_SALE_LOCK_APPLIED` nhưng không ai đọc `notify_roles`: đưa vào hàng việc/chuông cho đúng các vai trong `notify_roles` của luật cảnh báo; nhãn tiếng Việt cho mã cảnh báo và tên luật (`value-labels/system.ts`, seed 18).
   - **V7** Việc "KCS chờ hoàn tất" cho người thứ hai (phiếu KCS đã gửi, chưa ai ký; không hiện cho chính người gửi) trong hàng việc (`EfOperationalWorkItemReader.cs` + query WorkItems).
   - **V8** Đơn ngoài kế hoạch đi từ sự kiện M3 (`EfDealerOrderDemandRevisionProcessor.cs:131-138`) gán Mục đích (mặc định từ danh mục `demand.external_order_purposes`, ghi rõ nguồn M3); hiện Mục đích ở danh sách, chi tiết, FRM-01/02; đơn phát sinh đã xác nhận bắt ngày cần.
   - **V10** Sửa nhỏ: nhãn nhóm cấu hình; nhãn audit `MRP_RUN_CLOSE`; chú thích ±5% còn sót (K13); "để trống = 28 ngày"; đổi tên "KCS dòng nguyên liệu"; bộ lọc NCC "chưa có tài khoản cổng"; câu báo đóng phiếu NL.
   - **Thêm:** mô tả khoá cấu hình trong `MrpRunClaimOperationalConfigKeys.cs` đang ghi "đợt cũ giữ mốc đã tính" — luật `dot-mrp-dong.md` (đã sửa `0744cadf6`) nói số mới áp cho mọi đợt đang mở: kiểm mã tính mốc, sửa mã hoặc mô tả cho khớp luật; vai `R-PLAN` được Đóng đợt MRP (D-m12-207 Q4: kiểm quyền route close, thêm nếu thiếu); `tools/integration/m3-acceptance/README.md:223` còn "26 giờ" → 24/48 giờ trên cấu hình.
   - **Từ BS1 (`0d5ac1a7b`):** `RecallMappings` — `allowedActions` không cho nút gỡ khoá ở khoá toàn SKU khi thiếu `RECALL_SALE_LOCK_SKU_APPLY`, rồi bỏ `shortcut:` chặn tạm ở `HoldSaleLockPanel.tsx`; app xưởng KCS lô NL: người ký thứ hai thấy kết quả đề xuất (`proposedQcStatus`) điền sẵn, chỉ Ký hoặc Trả lại (`shopfloor-task-detail-material-fields.tsx`); nhãn "Đã gửi, chờ ký" trên danh sách và panel lô (`RawLotsPage.tsx`, `RawLotsPage.panels.tsx`, API đã có `pendingQcSubmission`) — nếu UX còn khoá thì ghi CHỜ KHOÁ.
3. Phạm vi ghi: các tệp nêu trên, admin-web `lib/ui/value-labels/*`, `demand-mrp-stock-alert/*` phần Mục đích/MRP close, `operational-forms/production-demand-*`, `suppliers/screens/SupplierListPage.tsx`, `raw-material/screens/RawIntakeLineQcPage.tsx`, `batchSettlementForm.lines.ts`, `BatchYieldVariancePolicy.cs`, `StockAlertPolicyTab.parts.tsx`, `RawIntakeClosePolicy.cs`, seed 18, test. Thêm `RecallMappings`, `HoldSaleLockPanel.tsx`, `shopfloor-task-detail-material-fields.tsx`, `RawLotsPage.tsx`, `RawLotsPage.panels.tsx` (BS1 đã xong). Kiểm khoá — không sửa vùng của WP-QT-NHAP vòng 3 (điều chỉnh kho, giữ hàng), WP-QT-QR (đóng gói, combo, public-trace). Seed 02/catalog quyền/ApiErrorCodes: khoá ngắn chủ `m12/WP-QT-BS2-nong`.
4. Đọc: `docs/quy-tac/thu-hoi-cach-ly-khoa-sku.md`, `ky-kcs-hai-nguoi.md`, `don-ngoai-ke-hoach.md`, `dot-mrp-dong.md`.
5. Kiểm nhanh: test cho V6, V7, V8 (đỏ trước); unit + integration lọc; vitest phần UI.
6. Bằng chứng: tệp đổi, số test.
7. Luật: `chung/LUAT_SUBAGENT.md` + `WP-QT-chung.md`.
8. Đầu ra theo `WP-QT-chung.md`. Không sinh lại openapi/kiểu (kiểu tạm `shortcut:`).

## Diễn biến
- 09/12 01:2x · Giao coder, nền `0d5ac1a7b`.
- 09/12 02:4x · Coder ĐẠT V6, V7, V8 (gồm FRM-01/02), V10, mục Thêm và Từ BS1: hàng việc khoá bán theo notify_roles + KCS chờ hoàn tất cho người thứ hai; Mục đích cho đơn từ sự kiện M3 (danh mục cấu hình) + hiện ở danh sách/chi tiết/FRM-01/02, đơn phát sinh bắt ngày cần; quyền mới MRP_RUN_CLOSE (R-ADMIN, R-OPS-MGR, R-PROD-MGR, R-PLAN; R-PLAN thêm DEMAND_VIEW, MRP_VIEW); số ngày mới áp mọi đợt đang mở; allowedActions khoá SKU; app KCS NL điền sẵn kết quả đề xuất + Ký/Trả lại; nhãn "Đã gửi, chờ ký"; lọc NCC chưa có tài khoản cổng; nhãn ±2%, 28 ngày; README M3 24/48 giờ. Unit lọc 1768/1770 (2 đỏ chờ sinh fixture/openapi), integration 8/8, vitest 1437/1438 + 289 + 473 + PWA 62, tsc PWA 0. Commit `e64e4d4e0` (69 tệp), giải khoá. Cuối sóng: sinh lại openapi/kiểu + fixture quyền, sha manifest seed 18/20/21, bỏ 4 shortcut kiểu.
