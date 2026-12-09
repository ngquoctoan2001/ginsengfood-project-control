# WP-QT-MRP — Đóng đợt MRP và bật dự báo theo kỳ

Trạng thái XONG · Mức Thường · Sóng 2 · Không migration (cần cột → báo) · Sheet M12-168 · D-m12-202/203.

## Brief

1. Repo `C:\Projects\ginsengfood-ops-core`, checkout chính `main`. Luật chung: `C:\Projects\Project Control\modules\m12\wp\WP-QT-chung.md` (đọc trước, bắt buộc). Chủ khoá `m12/WP-QT-MRP`.
2. Mục tiêu (bản đối chiếu 3b CD-14, CD-16):
   - **CD-14** Phần đợt MRP chiếm chỉ là số tính (giữ kho thật ở bước xác nhận cấp phát, M12-QT-020). `OpenMrpRunStockClaims.cs:18-19` cứng 30 ngày (`OpenRunWindowDays`, có comment `shortcut:`): đưa số ngày lên Cấu hình vận hành (mặc định 30). Thêm hành động **"Đóng đợt"** kèm lý do cho người lập kế hoạch (đợt đóng thôi chiếm, có nhật ký); màn MRP hiện nhãn cảnh báo khi đợt còn ≤ 3 ngày là tự hết (số 3 cũng cấu hình được). Trạng thái mới cần `StateTransitionRegistry*` thì khoá ngắn chủ `m12/WP-QT-MRP-nong`; trạng thái lưu bằng chuỗi sẵn có thì không cần migration.
   - **CD-16** Bật dự báo theo kỳ: `OpStockAlertPolicy.cs:22-25` đã có số ngày phủ mục tiêu, kỳ xem lại, số ngày lịch sử tối thiểu, vai duyệt. Mặc định số ngày lịch sử tối thiểu = 28. Tính từ ngày bán thật đầu tiên của SKU (lịch sử bán từ M3 nếu đã có nguồn; chưa có thì hiện "chưa có dữ liệu bán"). Kế hoạch đề nghị bật dự báo cho SKU × kho; chú hoặc BGĐ (vai duyệt của chính sách) duyệt trên màn cấu hình chính sách. Dự báo chỉ hiện để tham khảo, kế hoạch vẫn trình ký. Nếu cần cột mới cho trạng thái đề nghị/duyệt: ghi `CẦN MIGRATION` và làm phần còn lại.
3. Phạm vi ghi: `DemandMrp/*` phần MRP run/claims và stock alert policy, Application/Api tương ứng, admin-web `demand-mrp-stock-alert/*` phần MRP run và chính sách (kiểm khoá — `StockAlertPolicyTab.dialogs.tsx` đang bị phiên gợi ý lý do khoá; phần đơn ngoài kế hoạch `dialogs.tsx` thuộc WP-QT-NHAP, không sửa), test.
4. Đọc: `docs/quy-tac/dot-mrp-dong.md`, `du-bao-theo-ky.md` (WP-QT-HOI viết); `van-hanh-lien-thong-04-12-2026.md:36` (QĐ-3); HO-SO M12-QT-016, 020, 021.
5. Kiểm nhanh: unit/integration lọc `DemandMrp`/`StockAlertPolicy`/`MrpRun`; vitest phần UI.
6. Bằng chứng: tệp đổi, số test.
7. Luật: `chung/LUAT_SUBAGENT.md` + `WP-QT-chung.md`.
8. Đầu ra theo `WP-QT-chung.md`.

## Diễn biến
- 08/12 23:5x · Giao coder, nền `475f9c25d`.
- 09/12 00:3x · Coder ĐẠT CD-14: số ngày tự hết `mrp.open_run_claim_days` (30) + cảnh báo `mrp.open_run_expiry_warning_days` (3) trên Cấu hình vận hành, nút Đóng đợt kèm lý do (lưu CANCELLED, hiện "Đã đóng", có nhật ký), cột Tự hết ngày. CD-16 phần đọc: mức sẵn sàng dự báo theo ngày bán thật đầu tiên (từ phiếu xuất bán, `shortcut:` chờ nguồn M3) so với 28 ngày. Unit lọc 501/501, integration 19/19, vitest 63/63. Commit `2041f2abd` (37 tệp), giải khoá. Còn vòng 2 (cần migration): `op_stock_alert_policy` thêm forecast_status + người/giờ đề nghị + người/giờ duyệt + ghi chú → kế hoạch đề nghị, chú/BGĐ duyệt. Governance đỏ: IdempotencyMatrix chờ sinh lại openapi.

## Vòng 2 (giao 09/12 01:4x) — đề nghị/duyệt bật dự báo (migration), giao chung một coder với THIETBI vòng 3
Brief: như vòng 1 (repo, luật chung), chủ khoá `m12/WP-QT-MRP-THIETBI`, nền `708d4954e`. **Giữ suất migration** — một migration duy nhất cho cả phần này và THIETBI vòng 3.
1. **CD-16 đề nghị/duyệt:** `op_stock_alert_policy` thêm `forecast_status` (NOT_PROPOSED/PROPOSED/APPROVED/REJECTED), người/giờ đề nghị, người/giờ quyết, ghi chú. Kế hoạch đề nghị bật dự báo cho SKU × kho khi đủ 28 ngày bán thật (mốc sẵn sàng đã có ở `2041f2abd`); vai duyệt của chính sách (chú/BGĐ) duyệt hoặc từ chối, khác người đề nghị; có nhật ký. Dự báo chỉ hiện để tham khảo khi APPROVED.
2. Test đỏ trước; unit + integration lọc; vitest phần màn chính sách.
- 09/12 03:0x · Vòng 2 (chung coder với THIETBI vòng 3): đề nghị/duyệt bật dự báo (kế hoạch đề nghị khi đủ 28 ngày bán thật, người duyệt khác, có nhật ký; dự báo chỉ tham khảo khi đã duyệt). Migration chung `20261209030000_QtMrpForecastApprovalAndDeviceLine`. Unit lọc 272/272, integration 41/41 nhóm, vitest đạt (unit MRP và vitest dự báo không có pha đỏ trước). Commit `38276facf` (53 tệp). Cuối sóng: R-PLAN được đề nghị (hiện quyền đề nghị chưa có ở R-PLAN), R-BOD thêm STOCK_ALERT_VIEW (seed 20), bỏ kiểu tạm sau sinh lại.
