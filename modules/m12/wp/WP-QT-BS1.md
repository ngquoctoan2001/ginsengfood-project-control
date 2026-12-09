# WP-QT-BS1 — Khoá/gỡ khoá toàn SKU, KCS mẻ và KCS nguyên liệu đúng hai người

Trạng thái XONG · Mức **Nguy hiểm** (phân quyền, thu hồi): verifier ở cổng cùng RAO · Sóng bổ sung · Sheet M12-174 · Không migration (cần cột → báo) · D-m12-207.

## Brief

1. Repo `C:\Projects\ginsengfood-ops-core`, checkout chính `main`. Luật chung: `C:\Projects\Project Control\modules\m12\wp\WP-QT-chung.md` (đọc trước, bắt buộc). Chủ khoá `m12/WP-QT-BS1`.
2. Mục tiêu: làm V1, V2, V3 trong `C:\Projects\Project Control\modules\m12\ra-soat\2026-12-09-ra-lai-song-qt.md` (đọc mục 1a và 2 để có bằng chứng `tệp:dòng`), theo quyết định D-m12-207:
   - **V1** Gỡ khoá phạm vi toàn SKU bắt buộc quyền `RECALL_SALE_LOCK_SKU_APPLY` + lý do + số quyết định gỡ (đối xứng với khoá; cả đường `/v1`). Seed 02: quyền khoá SKU **chỉ** cấp `R-BOD` (bỏ `R-OPS-MGR`, `R-PROD-MGR`); sửa mô tả `R-BOD`, `COST_FIGURE_VIEW` cho đúng. Giao diện `HoldSaleLockPanel.tsx`: gỡ khoá SKU cũng bắt ô số quyết định + lý do, chỉ hiện khi có quyền.
   - **V2** KCS mẻ: hoàn tất chặn cả người lập nháp lẫn người bấm Gửi (mọi người đã ghi kết quả); FRM-20 (phiếu QC thành phẩm) chặn người lập và người sửa dòng kết quả, không chỉ người sửa cuối.
   - **V3** KCS nguyên liệu: bước ký dùng kết quả người gửi đã nhập, người ký chỉ Ký hoặc Trả lại (không nhập lại số đo, bản ký giữ số của người gửi); hộp thoại hiện kết quả người gửi; `RawLotResponse` có trạng thái "đã gửi, chờ ký" và màn lô hiện trạng thái đó; app xưởng báo đúng khi người thứ hai ký (không báo "chờ người thứ hai").
3. Phạm vi ghi: `Commands/Recall/ReleaseRecallSaleLock/*`, `RecallSaleLockActivationPolicy.cs`, `Domain/Qc/OpQcInspection.cs`, `FinalizeQcInspectionHandler.cs`, `…FinishedGoodsQcForm.cs`, `Commands/RawMaterial/SignLotQc/*`, `Domain/RawMaterial/OpRawMaterialLot.cs`, hợp đồng `RawLotResponse`, admin-web `recall/screens/HoldSaleLockPanel.tsx`, `raw-material/screens/RawLotsPage.*`, PWA `shopfloor-pwa-display.ts`/màn KCS, test. Seed 02, `OperationalPermissionCatalog.cs`, fixture quyền, `ApiErrorCodes.cs`: khoá ngắn chủ `m12/WP-QT-BS1-nong` (WP-QT-QR vòng 2 cũng có thể cần).
4. Đọc: `docs/quy-tac/ky-kcs-hai-nguoi.md`, `thu-hoi-cach-ly-khoa-sku.md`; commit `16969cfd9`, `63a3f5473` (RAO đã làm gì).
5. Kiểm nhanh: test đỏ trước THẬT cho từng đường vòng (gỡ khoá SKU không quyền/không số QĐ; người lập nháp tự hoàn tất; FRM-20 người lập tự xác nhận; người ký NL nhập lại số đo); unit + integration (Testcontainers) lọc; vitest phần UI.
6. Bằng chứng: tệp đổi, số test (kể cả số đỏ trước).
7. Luật: `chung/LUAT_SUBAGENT.md` + `WP-QT-chung.md`.
8. Đầu ra theo `WP-QT-chung.md`. Không sinh lại openapi/kiểu (trường mới: kiểu tạm `shortcut:`).

## Diễn biến
- 09/12 00:4x · Giao coder, nền `e0814031d`.
- 09/12 01:2x · Coder ĐẠT V1–V3: gỡ khoá toàn SKU cần quyền SKU + lý do + số QĐ; quyền SKU chỉ R-BOD (seed ngưng R-OPS-MGR/R-PROD-MGR, sửa mô tả R-BOD); KCS mẻ chặn người lập nháp + người gửi, FRM-20 chặn người lập + người sửa kết quả; KCS NL người ký chỉ Ký/Trả lại, giữ số người gửi, `pendingQcSubmission`, app báo đúng. Đỏ trước: unit 13/13, hộp thoại 2/2, app 3/3 (integration đỏ trước bị nhiễu do model QR chưa có migration). Sau: unit lọc 763/763, integration 4/4, vitest 52+10+13, tsc 0 lỗi. Commit `0d5ac1a7b` (30 tệp), giải khoá. Chuyển sang BS2: `allowedActions` gỡ khoá SKU trong `RecallMappings`; app điền sẵn `proposedQcStatus` + nút Trả lại (`shopfloor-task-detail-material-fields.tsx`); nhãn chờ ký trên `RawLotsPage.tsx`/`.panels.tsx` (UX đang khoá). Chờ verifier ở cổng.
- 09/12 07:xx · Cổng V1: ĐẠT (đột biến 3/3 đỏ: gỡ khoá đi quyền chung, người lập nháp hoàn tất, bản ký lấy số người ký).
