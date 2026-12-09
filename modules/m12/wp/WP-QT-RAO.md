# WP-QT-RAO — Rào QC, thu hồi và quyền

Trạng thái CẦN SỬA · Mức **Nguy hiểm** (phân quyền, cổng phát hành, dữ liệu tồn): verifier độc lập một lần ở cổng trước `.99` · Sóng 1 · Sheet M12-162 · D-m12-202 · Nền `3c543edeb`.

## Brief

1. Repo `C:\Projects\ginsengfood-ops-core`, checkout chính `main`. Luật chung: `C:\Projects\Project Control\modules\m12\wp\WP-QT-chung.md` (đọc trước, bắt buộc). Chủ khoá `m12/WP-QT-RAO`.
2. Mục tiêu: chặn các đường đang trái luật chú đã duyệt và làm đủ rào thu hồi:
   - **K1** KCS hai người qua app xưởng (`docs/quy-tac/ky-kcs-hai-nguoi.md`, chú duyệt 03/12). App chỉ "Gửi" (phiếu SUBMITTED); hoàn tất qua bước Finalize sẵn có (`FinalizeQcInspectionHandler.cs:49-51` đã chặn cùng người). Kết quả QC của mẻ (`batch.ApplyFinishedGoodsQcResult`, `SignMobileQcInspectionHandler.cs:180-200`) chỉ ghi khi hoàn tất. `OpQcInspection.cs:80-125` `Sign(...)` đang chốt luôn. App hiện "Đã gửi, chờ người thứ hai ký".
   - **K2** KCS nguyên liệu hai người: `SignLotQcHandler.cs:37` không so người lập/người ký; đường đồng bộ app `SyncMobileOperationalEventsHandler.Dispatch.cs:119-128`. Người nhập kết quả kiểm ≠ người ký; nếu thiếu dữ liệu người lập thì thêm bước gửi → hoàn tất bằng trường/trạng thái sẵn có (không migration).
   - **K3** Hàng thu hồi trả về vào cách ly, giữ khoá bán (E16, M12-QT-024): `CreateWarehouseReturnReceiptHandler.cs:119-135` đang đảo bút toán về vị trí do request đưa. Phiếu nhận hàng thu hồi bắt buộc vị trí/trạng thái cách ly (dùng lại `QUARANTINE_MOVE`/trạng thái cách ly sẵn có); nhả cách ly đi qua luồng duyệt sẵn có. Đóng hồ sơ thu hồi không tự biến hàng này thành tồn bán được. `Recall/OpRecallRecoveryItem.cs`.
   - **K4** Khoá toàn SKU là quyền riêng (CD-5): `ApplyRecallSaleLockHandler.cs:48` truyền `approvalReferences: null`, dùng chung quyền khoá lô. Thêm quyền riêng cho phạm vi SKU, cấp cho vai của chú Dũng (OPS/quản đốc/R-QA-REL — tra seed 02) và vai BGĐ (R-BOD); bắt buộc **số quyết định + lý do**, lưu vào nhật ký; khoá lô giữ quyền cũ.
   - **K5** Thu hồi báo người phụ trách: `RecallNotificationJobPort.cs:6-20` chỉ tạo mã tham chiếu. Khi khoá bán (lô hoặc SKU) đẩy cảnh báo nội bộ tới vai phụ trách bằng cơ chế cảnh báo/outbox nội bộ đã có trong repo (tìm bằng graphify; không gọi kênh ngoài thật).
   - **CD-17** Quản trị toàn quyền (ADMIN_FULL) được đóng phiếu nhập nguyên liệu để gỡ phiếu kẹt, bắt buộc lý do, có nhật ký (M12-QT-008 kế toán đóng vẫn giữ).
   - **CD-20 (phần seed)** cấp `COST_FIGURE_VIEW` thêm cho vai quản lý kinh doanh trong seed 02 (vai kế hoạch, kế toán, kiểm toán, BGĐ giữ như cũ). Đường đọc giá vốn do WP-QT-GIAVON làm.
   - **K13 phần seed** sửa chú thích cũ `db/seeds/02_roles_permissions.sql:1117` ("Handler kiểm thêm vai").
3. Phạm vi ghi: QC (`Domain/Qc/*`, `Application/Commands/Qc*`, `SignLotQc/*`, mobile QC handlers), `CreateWarehouseReturnReceipt/*`, `Recall*` backend, `ApplyRecallSaleLock/*`, `Infrastructure/Integrations/Recall/*`, đóng phiếu nhập NL (backend), test tương ứng; UI: màn KCS app xưởng, `apps/admin-web/src/features/recall/*`, `qc-release/*`, `raw-material/*` (chỉ phần cần — nhiều tệp đang khoá bởi phiên gợi ý lý do: kiểm khoá trước, khoá thì ghi CHỜ KHOÁ). **Tệp nóng WP này giữ:** `OperationalPermissionCatalog.cs`, `db/seeds/02_roles_permissions.sql`, `StateTransitionRegistry*`, `ApiErrorCodes.cs` (WP khác chỉ thêm dòng bằng khoá ngắn). **Không migration** (cần cột → `CẦN MIGRATION`).
4. Đọc: `docs/quy-tac/ky-kcs-hai-nguoi.md`, `van-hanh-04-12-phien-chieu.md` (khoá toàn SKU), `van-hanh-lien-thong-04-12-2026.md`; bản đối chiếu mục 2 (K1–K5), 3b (CD-5, 17, 20), 6C/6D; HO-SO M12-QT-024. Tệp luật mới WP-QT-HOI đang viết: `docs/quy-tac/thu-hoi-cach-ly-khoa-sku.md`, `docs/quy-tac/dong-phieu-nhap.md`, `docs/quy-tac/gia-von-ai-xem.md`.
5. Kiểm nhanh: build các project đổi; unit + integration (Testcontainers) lọc theo lớp QC/Recall/WarehouseReturn/ReceiptClose/Permission của WP; vitest các tệp UI đổi. Test đỏ trước cho: cùng người gửi-ký bị chặn (app + nguyên liệu), kết quả mẻ chưa ghi khi chỉ gửi, hàng thu hồi về đúng cách ly, khoá SKU thiếu quyền/thiếu số quyết định bị chặn, quản trị đóng phiếu có lý do.
6. Bằng chứng: tệp đổi, số test đạt/hỏng, ca chặn đã thử.
7. Luật: `chung/LUAT_SUBAGENT.md` + `WP-QT-chung.md`.
8. Đầu ra theo `WP-QT-chung.md`.

## Diễn biến
- 08/12 21:5x · Giao coder sóng 1.
- 08/12 23:0x · Coder vòng 1 ĐẠT backend K1–K5, CD-17, K13: unit lọc 1213/1218 (4 đỏ do fixture quyền chờ sinh lại, 1 đỏ có sẵn RecallApi đếm 34/33 từ `4a64cfe4b`), integration 17/17. Commit `16969cfd9`. Khoá SKU cấp R-OPS-MGR, R-PROD-MGR, R-BOD; API v1 khoá SKU nay bắt buộc số quyết định (báo Phúc). Còn: giao diện (chờ khoá, nay đã nhả), hai đường ký một người (ký QC web một lần, xác nhận phiếu QC thành phẩm), vai quản lý kinh doanh, hàng trả về sau khi đóng thu hồi.

## Vòng 2 (giao 08/12 23:0x)

Brief: như vòng 1 (repo, luật chung, chủ khoá `m12/WP-QT-RAO`), nền `16969cfd9`. Làm nốt:
1. **Giao diện** (khoá phiên gợi ý lý do đã nhả, commit `43c54cf5e`): app xưởng màn KCS chỉ "Gửi", hiện "Đã gửi, chờ người thứ hai ký"; KCS nguyên liệu hai bước gửi → ký trên admin-web `raw-material/*` và app (nếu app có); admin-web `recall/screens/HoldSaleLockPanel.tsx`: phạm vi toàn SKU chỉ hiện khi có quyền `RECALL_SALE_LOCK_SKU_APPLY`, bắt buộc ô số quyết định + lý do; màn phiếu nhập NL: nút đóng phiếu cho quản trị kèm lý do (CD-17) nếu chưa có.
2. **Hai đường còn ký một người** (luật `ky-kcs-hai-nguoi.md`: mọi phiếu KCS hai người khác nhau): ký QC trên web một lần, và xác nhận phiếu QC thành phẩm (form confirm, hướng A 04/08). Người gửi ≠ người hoàn tất; test đỏ trước.
3. **CD-20 vai quản lý kinh doanh:** thêm vai `R-SALES-MGR` "Quản lý kinh doanh" trong seed 02, chỉ quyền đọc tối thiểu để xem giá vốn tạm tính (`COST_FIGURE_VIEW` + quyền xem phiếu nhập kho), không quyền ghi; cập nhật test vai/quyền.
4. **Hàng thu hồi trả về sau khi đã đóng hồ sơ thu hồi** cũng vào cách ly (theo lô thuộc hồ sơ thu hồi, không phụ thuộc trạng thái hồ sơ).
5. **Sinh lại** `tests/contracts/operational-permission-catalog.fixture.json` (và fixture quyền liên quan) dưới khoá của gói; sửa ca ghim RecallApi đếm route (33 → số đúng) nếu đúng là do route mới của `4a64cfe4b`.
Khoá dài chỉ giữ: `OperationalPermissionCatalog.cs`, `db/seeds/02_roles_permissions.sql`, fixture quyền. `StateTransitionRegistry*`, `ApiErrorCodes.cs` chỉ khoá ngắn chủ `m12/WP-QT-RAO-nong` (WP-QT-THIETBI, WP-QT-NHAP cũng cần). Không migration.
- 09/12 00:1x · Vòng 2 ĐẠT: ký web một bước chỉ gửi (IN_REVIEW); xác nhận phiếu QC thành phẩm chặn tự xác nhận (FORM_SELF_REVIEW_FORBIDDEN); app KCS nút Gửi; khoá SKU chỉ hiện khi có quyền đúng mã, bắt số QĐ + lý do; đóng phiếu nhập cần lý do; hàng trả của lô từng thuộc hồ sơ thu hồi vào cách ly; vai R-SALES-MGR (COST_FIGURE_VIEW + WAREHOUSE_RECEIPT_VIEW); fixture quyền, RecallApi 34. Unit lọc 2813/2813, integration 252/252 (sau seed vai), vitest admin 102/102, PWA 87/87. Commit `63a3f5473`, giải khoá. Còn nhỏ (cuối sóng, sau sinh kiểu): RawLotResponse thêm trạng thái chờ ký; app báo đúng khi người thứ hai ký. Chờ verifier ở cổng.

## Vòng 3 (sửa sau cổng V1) — chủ khoá `m12/WP-QT-SUA-V1`
Brief: repo ops-core `main` (nền HEAD lúc giao). Sửa theo [WP-QT-CONG](WP-QT-CONG.md) dòng V1:
1. KCS thành phẩm/sau sấy: lúc gửi lưu kết quả đề xuất trên phiếu (web hiện chỉ ghi outbox, `SignQcInspectionHandler.cs:71-81`; app đi chung đường); hoàn tất (`FinalizeQcInspectionHandler.cs:80`) bắt buộc trùng kết quả đề xuất, khác thì phải Trả lại (có lý do) — cùng cách KCS nguyên liệu và FRM-20 (D-m12-207 mở rộng, Toàn giao tự quyết). Migration nếu cần cột (chủ khoá giữ snapshot + inventory, viết tay, Down có rào). Test đỏ trước.
2. Nợ: `RawLotResponse` trả lý do trả lại + số đã gửi để người gửi sửa tiếp (admin + app hiện ra); xoá `OpQcInspection.Sign` chết (kiểm không ai gọi); `DecisionNo` giới hạn độ dài (theo cột DB); app không báo "Đã ký" khi máy chủ chặn chính người gửi (hiện câu lỗi); web chặn gửi thêm phiếu KCS khi đã có phiếu chờ hoàn tất (như app; máy chủ cũng chặn); test thiếu lý do / số quyết định khi khoá và gỡ khoá SKU.
Kiểm: test lọc + đột biến lại chỗ 1, integration dưới `@bo-kiem-du`. Đổi API thì sinh lại openapi/kiểu theo lệnh repo, không kiểu tạm.
- 09/12 07:xx · Cổng V1: CẦN SỬA (người hoàn tất KCS thành phẩm tự đổi kết quả). Phiếu sửa: mục Vòng 3.
