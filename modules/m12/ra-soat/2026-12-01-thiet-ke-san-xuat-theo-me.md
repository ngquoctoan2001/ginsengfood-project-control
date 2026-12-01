# Thiết kế triển khai "sản xuất theo mẻ" (D-m12-154…157) · 01/12/2026

Agent Plan chỉ đọc, mốc `origin/main` = `dc670ab5f`. Nguồn: [phân tích](2026-12-01-san-xuat-theo-me-phan-tich.md), bộ Excel chú 30/11 (đọc cả công thức ô), mã.
CHƯA code. Chờ Toàn duyệt m12.272–274 + câu hỏi chú (mục 6).

## 0. Ba phát hiện đổi hướng so với bản phân tích

1. **Sản lượng chuẩn sau pilot ĐÃ có một phần** trên công thức chính thức: `OpProductionRecipe.cs:22` `AnchorBaselineQuantity` (kg gạo chuẩn), `:51-53`
   `Official{Pack,Box,Carton}OutputPerBatch`, ghi khi `PromoteToOfficial` (`OpProductionRecipe.Pilot.cs:103-140`), đề nghị `EfRecipePilotRepository.cs:261`, duyệt
   `RECIPE_OFFICIAL_APPROVE` — theo **từng phiên bản công thức** (đúng "SKU × phiên bản"). `RefSkuManufacturingProfile` theo SKU, không đơn vị, không mã nào dùng, không seed.
   ⇒ CHỐT PILOT mở rộng công thức chính thức (m12.272).
2. **MRP bao bì đã đọc sản lượng chính thức** (`PackagingMrpRequirementCalculator.cs:62-80`) nhưng: cố định một mẻ (không theo kg), không nhân số mẻ, mẻ Pilot tự tính
   bằng mặc định 7.200 gói / 1.800 hộp / 300 thùng (seed 31 dòng 290-327) — trái luật chú (pilot cấp theo đề nghị).
3. **Có mẫu cho QTM + chặn phát hành**: phiếu `PILOT_RUN_RESULT` (KQCT, khoá ngữ nghĩa, gắn lệnh, có ô gói/hộp/thùng `PilotRunResultFormFields.cs:40-45`) và cổng
   `PilotRunResultReleaseGate.cs:14-57` gọi ở `ApproveBatchReleaseHandler.cs:116`, `GetBatchReleaseReadinessHandler.cs:91`, `ListBatchReleasesHandler.cs:85,143`.
   "Loại mẻ" hiện do phiên bản chọn ở FRM-03 quyết định (`FormulaResolutionGuards.cs:89-120`).

## 4.1 CHỐT PILOT / sản lượng chuẩn (~8 giờ AI)
- Hiện có: đề nghị chốt chỉ nhận gói/hộp/thùng mỗi mẻ (`RecipePilotRequestValidators.cs:99-131`, `RecipeOfficialApprovalSideEffectHandler.cs:28-70`). Thiếu kg min/max,
  gói/hộp, gói lẻ mẫu, hộp/thùng, dung sai, luật F = G×H + I. Gói/hộp, hộp/thùng có ở thương phẩm (`OpTradeItem.cs:29-30`, D-m12-151).
- **Migration A**: `op_production_recipe` thêm `official_rice_kg_min/max` (numeric 18,3), `official_units_per_box`, `official_loose_pack_count`, `official_boxes_per_carton`
  (int, rỗng được), `official_yield_tolerance_percent` (numeric 5,2); CHECK: tất cả rỗng hoặc đủ (min > 0, min ≤ chuẩn ≤ max, H > 0, I ≥ 0, J rỗng hoặc > 0, dung sai 0–100,
  gói đạt = hộp × H + I). Kèm manifest + inventory + snapshot.
- `PromoteToOfficial` nhận trường mới, kiểm như ô L6 sheet CHỐT PILOT; thùng = ⌈G/J⌉. Request thêm `RiceKgMin/Max`, `LoosePackCount`, `YieldTolerancePercent` (mặc định 5);
  H, J không nhập tay — chụp từ thương phẩm BOX/CARTON đang dùng (thiếu BOX ⇒ 422).
- Đọc: `GET /api/v1/admin/recipes/standard-yields` (quyền `RecipeView`) 19 dòng như sheet; trạng thái tính khi đọc: CHỜ PILOT / ĐÃ DUYỆT / KIỂM HỒ SƠ – SỐ LIỆU;
  số hồ sơ duyệt lấy từ `official_evidence_refs`.
- Quyền có sẵn, không chạm seed 02, không mã lỗi mới, không đổi seed 21. Admin-web: hộp thoại chốt + màn duyệt + tab "CHỐT PILOT" trong trang Công thức.
- `.99`: cột rỗng, 19 G1 vẫn PILOT ⇒ CHỜ PILOT. Mức: Thường; migration lên `.99` qua cổng Nguy hiểm (verifier đọc SQL).
- Test: `RecipeStandardYieldBehaviorTests`, mở rộng validator/side-effect/integration Official, `StandardYieldMigrationIntegrationTests`, FE grid + dialog.

## 4.2 Kế hoạch theo mẻ FRM-01/02, một lệnh một mẻ (~16 giờ AI)
- Hiện có: `OpProductionDemand` chỉ số hộp (`RequiredQuantity` > 0); FRM-01/02 trường GENERATED theo hộp (seed 21 dòng 2596-2625, 2490-2535); số mẻ cố định 0/1
  (`FormulaResolutionGuards.cs:132-149`); neo gạo ở FRM-03; lệnh bắt buộc có đợt MRP; nhu cầu hộp tự sinh từ đơn M3 + cảnh báo tồn + tự lập nháp FRM-01.
- **Kế hoạch theo mẻ = một dòng `op_production_demand` mang thêm phần mẻ** (giữ chuỗi FRM-01→02→03→04→lệnh khoá theo `productionDemandId`).
- **Migration B**: `op_production_demand` + `batch_type` (PILOT/PRODUCTION), `planned_batch_count` (1–20), `rice_kg_per_batch`; `op_mrp_run.planned_batch_count` (mặc định 1);
  `op_production_order.batch_plan_seq_no` + unique `(mrp_run_id, seq)` trừ lệnh huỷ; thêm seq vào trigger khoá đầu lệnh (mẫu PIL-07).
- Tạo kế hoạch: request thêm `BatchPlan`; PILOT cần bản đang thử; PRODUCTION cần CHỐT PILOT ĐÃ DUYỆT + kg trong [min,max] (ngoài ⇒ 422). `RequiredQuantity` = 0 với kế hoạch
  theo mẻ; nhu cầu hộp ghi vào `EvidenceRefs` loại `PRODUCTION_DEMAND_SUGGESTION` ("nhu cầu giao hàng đưa vào tài liệu tham chiếu").
- Gợi ý hộp → mẻ (chỉ đọc). FRM-01 seed 21 thêm trường mẻ + `total_rice_kg` + `plan_calc_status` + `estimated_good_boxes`; **bỏ tự lập nháp FRM-01 cho nhu cầu hộp** (m12.273).
- FRM-02: `batch_schedule_lines` (seq, ngày, ca seed 05d, ghi chú; ký đòi đủ N dòng), `batch_order_refs`; nhu cầu hộp không có kế hoạch ⇒ TO_MRP bị chặn "Lập kế hoạch theo mẻ".
- FRM-03: neo khoá bằng kg/mẻ của kế hoạch (khác ⇒ 409); PILOT chỉ nhận bản PILOT, PRODUCTION chỉ OFFICIAL đủ chuẩn; BOM vẫn cho MỘT mẻ.
- Lệnh: request thêm `BatchPlanSeqNo` (1..N, trùng ⇒ 409), ngày từ lịch; nút "Lập lệnh mẻ k" / "Lập đủ N lệnh".
- `.99`: dữ liệu cũ cột rỗng đi đường cũ; chỉ FRM-02 ký sau khi lên bản mới bị chặn với nhu cầu hộp. Thay CONFLICT-10, DATA-ASSUMP-007; hồ sơ quyết định 01-12.
- Quy tắc: tổng kg = ROUND(N × kg, 3); gợi ý Y = ⌈X / (G × kg/C)⌉; chưa CHỐT PILOT chỉ cho Pilot, gợi ý "CHỜ PILOT".
- Mức: Thường; migration B qua cổng Nguy hiểm. Test: `BatchPlanPolicyTests`, guard FRM-02/03, `CreateProductionOrderBatchSeqTests`, `BatchPlanChainIntegrationTests` (3 mẻ → 3 lệnh, lệnh 4 chặn), FE.

## 4.3 MRP nhân số mẻ + bao bì theo chuẩn (~7 giờ AI, không migration)
- `MrpRunDraft.PlannedBatchCount` từ nhu cầu, lưu `op_mrp_run`. NL: lượng 1 mẻ làm tròn 3 số × N rồi mới làm tròn mua.
- Bao bì PRODUCTION: gói/mẻ = ⌈F × kg/C⌉, hộp/mẻ = ⌈G × kg/C⌉, thùng/mẻ = ⌈hộp/J⌉ (ô D6-D8 TÍNH BAO BÌ); tổng × N; dự phòng trên tổng.
- Bao bì PILOT: không sinh dòng B1/B2; FRM-04 hiện "Mẻ Pilot: bao bì cấp theo đề nghị" + nút `CreatePackagingRequirement`. Đợt cũ (N = 1) giữ cách tính cũ.
- Mức: Thường. Test: `BatchPackagingRequirementCalculatorTests`, `MrpRecipeLineBatchMultiplierTests`, integration Official Packaging MRP (3 mẻ × 180 kg; pilot không B1/B2).

## 4.4 Quyết toán mẻ + gói lẻ lưu mẫu + chặn phát hành (~4 + 20 giờ AI)
- 4.4a FRM-19 (seed 21): `loose_pack_retained_qty`, mã mẫu, vị trí, người nhận, giờ giao — bắt buộc khi lệnh có `batch_plan_seq_no`. Domain thuần `BatchPackBalance`, `BatchYieldVariancePolicy`.
- 4.4b **Migration D**: khoá phiếu `BATCH_SETTLEMENT` vào 3 CHECK. Phiếu **QTM** (khoá ngữ nghĩa, nguồn lệnh, tiền tố QTM, mẫu KQCT), tự lập nháp khi FRM-30 ký:
  NL + bao bì (thực cấp điền sẵn, hoàn trả nhập, tiêu hao, phế phẩm, chênh bản chụp, lý do khi chênh); đầu ra (gói đạt FRM-18, hộp FRM-19, gói/hộp, gói lẻ, mẫu QC, huỷ +
  số YCHUY, thùng/hộp dư FRM-30); tính sẵn chênh cân đối, kỳ vọng, % lệch, trạng thái cổng; ký `DAY_LEADER` + `WH_ACCOUNTANT`; validation 21 đổi 32 → 33 phiếu.
- Lệch quá dung sai + giải trình (≥ 20 ký tự) ⇒ tự tạo `ApprovalRequest` (object `OP_BATCH_SETTLEMENT`, action **dùng lại `BATCH_RELEASE_APPROVE`** — m12.274), vai R-QA-REL, tách người.
- Cổng `BatchSettlementReleaseGate` (mẫu cổng KQCT, 3 chỗ gọi): lệnh có seq ⇒ QTM đã ký; mẻ PRODUCTION lệch quá dung sai ⇒ cần đề nghị APPROVED khớp băm.
  Thông điệp `BATCH_SETTLEMENT_REQUIRED` / `YIELD_VARIANCE_APPROVAL_REQUIRED` + `STATE_CONFLICT`.
- Quy tắc: chênh cân đối = gói đạt − (hộp × H + lẻ + mẫu QC + huỷ) phải = 0 mới ký; kỳ vọng = F × kg/C; % lệch = ROUND((thực − kỳ vọng)/kỳ vọng × 100, 2); chặn khi
  |%| > dung sai. Mẻ Pilot: bắt buộc QTM, không xét dung sai.
- `.99`: lệnh cũ seq rỗng không bị chặn. **Mức: Nguy hiểm** (cổng phát hành, duyệt tách người, migration) ⇒ verifier ở cổng trước khi lên `.99`.

Tổng ~58 giờ AI + ~3 giờ tài liệu.

## 5. Chia sóng (2 coder, mỗi sóng một migration, một người chạm seed 21)
| Sóng | Coder A | Coder B |
|---|---|---|
| 1 | 4.1 trọn (migration A, công thức, tab CHỐT PILOT) | tài liệu (hồ sơ quyết định, CONFLICT-10, DATA-ASSUMP-007) + 4.4a phần tính thuần + unit test |
| 2 | 4.2 backend (migration B, seed 21 FRM-01/02, lệnh có seq) | 4.2 admin-web theo DTO chốt |
| 3 | 4.3 backend + màn FRM-04 | 4.4a FRM-19 seed 21 + validation 21 + màn |
| 4 | 4.4b backend (migration D, QTM seed 21, cổng, seed duyệt) | 4.4b admin-web (màn QTM, tab duyệt, lý do chặn) |
Mỗi sóng: A commit → phiên chính `api:sync`, manifest seed, `docs:api:sync` → commit B. Lên `.99` chỉ khi Toàn nói "deploy", sau verifier đọc SQL; 4.4 qua cổng Nguy hiểm.

## 6. Câu hỏi chú (đề xuất mặc định)
1. So sản lượng theo gói đạt hay hộp nguyên đạt? — gói đạt cấp 1 (hộp làm tròn ⇒ mẻ nhỏ lệch giả); hiện cả hai.
2. Kg làm mốc kỳ vọng: kg theo lệnh hay kg gạo tiêu hao thực? — kg theo lệnh; lệch gạo hiện ở phần NL.
3. Dung sai hai chiều? — ±5%, thừa cũng giải trình, đúng 5% vẫn đạt; chú chốt số theo SKU × phiên bản.
4. Mẫu QC theo gói hay hộp? — theo gói; lấy nguyên hộp thì quy ra gói, không tính vào hộp đạt.
5. Cân đối gói lệch ≠ 0? — không cho ký QTM tới khi khớp.
6. Hoàn trả trong QTM chỉ ghi số hay ghi tăng tồn thật? — chỉ ghi số (chưa có phiếu trả kho).
7. Mẻ Pilot có phải ký QTM trước phát hành? — có, lệnh mới, không xét dung sai.
8. Số mẻ tối đa một kế hoạch? — 1–20, cùng một cỡ gạo.
9. Gói lẻ lưu mẫu có vào sổ kho? — không; chỉ ghi theo mẻ ở DG2, đối chiếu QTM; NKTP chỉ hộp nguyên.
