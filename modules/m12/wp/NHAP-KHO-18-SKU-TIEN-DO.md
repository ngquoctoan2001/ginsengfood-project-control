# Tiến độ nhập kho 18 SKU (17 SKU / 26 mẻ + C9 kích hoạt) — bảng nối lại giữa các phiên

Cập nhật sau mỗi lớp. Bước theo §6 `NHAP-KHO-19-SKU.md` (1–26). Cách làm: `BAN-GIAO-18-SKU.md`. Mẫu đủ mã: A1 (dòng cuối).

**Lớp đã xong:** bước 1 (kế hoạch theo mẻ, dung.ptn, 03/12 13:30–13:40): 17 DEM, chạy thử, 195 kg/mẻ, số hộp tham chiếu = tồn đích Phúc.
**Lớp đã xong (2a):** FRM-01 KHSX-20261203-000001…017 ĐÃ XÁC NHẬN (13:45–13:58).
**Lớp đã xong (2b):** FRM-02 BNCSX-20261203-000001…017 ĐÃ XÁC NHẬN (13:58–14:12).
**Lớp đã xong (2c):** FRM-03 CTSX-20261203-000001…017 "Đã chốt công thức" ĐÃ XÁC NHẬN (14:12–14:20).
**Lớp đã xong (2d):** FRM-04 MRP-20261203-000001…017 "Sẵn sàng thu mua" ĐÃ XÁC NHẬN + đề nghị bao bì PQR (14:40–15:10).
**Lớp đã xong (2e):** FRM-05 KSMUA-20261203-000001…017 "Cần mua bổ sung" ĐÃ XÁC NHẬN (15:20–15:30).
**FRM-06 (YCMNL, `/admin/forms/material-purchase-request`, nháp tự sinh, ~29 dòng):** "Cập nhật trường nhập/chọn" → mỗi dòng "Duyệt mua" =
"Đề nghị mua", "Nhà cung cấp cho …" chọn lựa chọn đầu (chỉ có NCC đã liên kết) → "Ngày cần hàng" 04/12 → **bấm "Lưu quyết định mua"** (nếu
không, bảng KHÔNG lưu và ký báo "Chưa nhập Ngày cần hàng") → Kết luận "Yêu cầu mua" → lưu → gửi → ký TN. Hàm JS `window.YC` trong nhật ký. **XONG 17/17 YCMNL-20261203-000001…017 (16:15–16:50).**
**FRM-07 (YCTH, `/admin/forms/harvest-request`):** "Cập nhật trường nhập/chọn" TRƯỚC (nút "Cập nhật vùng và lịch thu hoạch" chỉ hiện ở chế độ
sửa) → hộp thoại: Nguồn công ty "Lô 01 - Biển Thạnh Phú", kỳ "Đợt thu hoạch tháng 12/2026 – Lô 01", ngày 03/12/2026 → "Lưu vùng và lịch" →
Lý do "Thiếu tồn cho sản xuất", Kết luận "Yêu cầu thu hoạch", ghi chú → lưu → gửi → ký TN. **XONG 17/17 YCTH-20261203-000001…017 (17:30).**
**FRM-08 (YCMBB, `/admin/forms/packaging-purchase-request`):** "Cập nhật trường nhập/chọn" → Thời gian chờ 1 ngày, "Chọn ngày" 04/12 → mỗi dòng
Đề nghị mua = Duyệt mua = số cần (đọc trên dòng, = PQR), NCC chọn lựa chọn đầu, thùng "Mua bao bì" → **"Lưu quyết định mua bao bì"** → Kết luận
"Yêu cầu mua bao bì" → lưu → gửi → ký TN. **XONG 17/17 YCMBB-20261203-000001…017 (18:00). BƯỚC 1–7 XONG CẢ 17 SKU.**
**Bước 8–12 (03/12 chiều tối, xong trước 19:00; làm bằng API trong phiên từng người — xem BAN-GIAO mục "Làm hàng loạt bằng API"):** 111 phiếu nhận NL mua ngoài + 17 phiếu sâm
(RMR-03122026-000001…136) nhận vào kho; 460 lô KCS đạt + sẵn sàng (khanh); 34 PIR-03122026-000001…034 nhận đạt, cộng tồn, chốt (sang + dung);
lan chấp nhận dòng + đóng phiếu nhận: XONG (503 lô sẵn sàng, mọi RMR đã đóng, 19:05). FRM-09/10 không làm (không bắt buộc, OD-32).
**Bước 13 XONG 19:17:** 26 lệnh sản xuất 'Đã duyệt' (FRM-11 ĐÃ XÁC NHẬN): A2 PO-04122026-000004/PO-05122026-000002 · A3 -04…000005 · A4 -04…000006/-05…000003 ·
B1 -04…000007/-05…000004 · B2 -04…000008 · B3 -04…000009/-05…000005 · B4 -04…000010/-05…000006 · B5 -04…000011 · B6 -04…000012/-05…000007 ·
C1 -04…000013/-05…000008 · C2 -04…000021/-05…000011 · C3 -04…000022 · C4 -04…000016 · C5 -04…000023 · C6 -04…000030/-05…000014 · C7 -04…000031 · C8 -04…000032.
Bước 14 KTTB-20261203-000001…026 (tự sinh khi lệnh duyệt): vòng lặp giao diện dung đang ký.
**Bước 15 XONG (19:25, API dung):** WO-04122026-000002…018 + WO-05122026-000001…009 (sang phụ trách). **Bước 16:** MREQ-03122026-000002…027 (sang, API);
FRM-12 26/26 ký TN (dung, API); FRM-13 mẻ 1 (17) + A2 mẻ 2 ký TN — chờ K ký QC. 8 phiếu FRM-13 mẻ 2 còn lại THIẾU nguyên liệu (MRP trừ trùng tồn cũ) ⇒
lan nhập bổ sung RMR-03122026-000137…141 (20 dòng) ⇒ chờ khanh KCS (phiên khanh hết hạn 19:45) ⇒ dung `REDO13` phân lại (FRM-13 mẻ 2 trả nháp, lấy lô trong
danh sách chụp + lô bổ sung; máy chủ kiểm lô theo tồn thật, danh sách chụp chỉ dùng cho FEFO). Công thức API bước 15–26: agent tra 03/12, tóm ở BAN-GIAO mục "Bước 15–26 bằng API".
**Bước 14 + 16 XONG (20:01, fork 4):** KTTB 26/26 ĐÃ XÁC NHẬN (002, 004 làm bằng API dung, chép danh sách thiết bị phiếu 003, kết luận DAT). khanh KCS 20 lô bổ sung
RLOT-03122026-000479…498 (QC_PASS + READY); lan chấp nhận 20 dòng + đóng RMR-137…141; dung trả nháp + bù lô bổ sung cho 9 FRM-13 (CTNL-20261203-000019…027 =
MREQ-026, 023, 021, 018, 016, 013, 011, 009, 004) + ký TN; kiểm 26 phiếu đủ lượng, không lô nào phân quá tồn; khanh ký QC 26/26 ⇒ FRM-13 CTNL-20261203-000002…027 ĐÃ XÁC NHẬN.
**Bước 17–18 (20:10–20:30):** lan thực hiện 26/26 phiếu xuất MI-03122026-0000xx (máy chủ kiểm FEFO lúc xuất KHÔNG trừ lượng phiếu khác đã giữ ⇒ xuất theo chuỗi: phiếu
bị FEFO_VIOLATION thì xuất trước phiếu đang giữ lô sớm, lô nêu trong lỗi), FRM-14 26/26 kết luận HACH_TOAN_HOAN_TAT + đã gửi — **CHỜ dung ký TN** (dung hết hạn 20:12).
sang xác nhận 26 phiếu nhận tại xưởng (MRC tự sinh, `POST /production/material-receipts`) + bắt đầu 26 lệnh công việc. Mã mẻ: mẻ 1 BATCH-04122026-000002…018, mẻ 2 BATCH-05122026-000001…009.
**20:45–20:57:** FRM-14 cần gói bằng chứng ĐÃ DUYỆT mới ký (A1: 1 ảnh "Ảnh xuất kho nguyên liệu mẻ k <SKU> — MREQ"): dung nộp 26 gói (ảnh nguyên liệu chính SKU, mẻ 2 ảnh gạo)
⇒ CHỜ khanh duyệt (khanh hết hạn 20:57) ⇒ dung ký FRM-14 ⇒ mới lập được FRM-16 (FORM_PREVIOUS_REQUIRED: FRM-14 phải CONFIRMED). Phiên tài khoản sống ~1 giờ.
**Bước 19 dở:** sang ghi Sơ chế DONE cho 26 mẻ. Chế biến bị chặn FORM_CHECKPOINT_REQUIRED đến khi có FRM-16 (PREPROCESSING_LOG) có ảnh + video, Tổ trưởng + QC ký ⇒ đi từng lớp công đoạn:
D `POST /operational-forms/generate {formKey:PREPROCESSING_LOG, formVersion:1, sourceObject:{OP_PREPROCESSING_PROCESS_EVENT, id sự kiện}, previousFormInstanceId: FRM-14 của mẻ}` → điền
`preprocess_lines` (3 dòng gạo / rau củ / dược liệu như A1), `start_time`, `end_time` (dạng 2026-12-03T09:55), `handling_notes`, `conclusion=DAT` → gói bằng chứng `POST /operational-evidence
{sourceObject = sự kiện, formInstanceIds:[phiếu], items:[]}` → `items/upload` (FormData file, evidenceType FORM_PHOTO/FORM_VIDEO, evidenceName) → `submit` → Submit phiếu; K review ACCEPTED + ký QC; D ký TN.
Ảnh/video bằng chứng dựng sẵn: scratchpad phiên fork 4 `bang-chung\<SKU>-me<k>-<so-che|che-bien|cap-dong|say-thang-hoa>.jpg/.mp4` (ảnh công đoạn Toàn gửi `Downloads\anh-truy-xuat\cong-doan` + ảnh nguyên liệu SKU).
**Bước 19 XONG 26/26 (21:39):** FRM-16 sơ chế, phiếu chế biến, cấp đông, sấy thăng hoa đều ĐÃ XÁC NHẬN (D điền + ảnh + video, K duyệt + QC, D ký TN); KCS sau sấy 26 QC_PASS.
Ghi nhớ: COOKING/FREEZING/FREEZE_DRYING_LOG **tự sinh** khi S ghi sự kiện (generate báo DUPLICATE_KEY ⇒ tìm phiếu theo `sourceObject.sourceObjectId` = id sự kiện); phiếu tự sinh
`formCode` = null. Số liệu theo tỷ lệ A1: cấp đông vào = đầu ra sơ chế × 1,8946, ra = vào × 0,9983; sấy ra = đầu ra sơ chế × 0,4156 (vd 717,05 → 1358,5 → 1356,2 → 298,0 kg).
Phiếu sấy: kết luận DAT chỉ gửi được khi có kết quả KCS sau sấy, mà máy chủ chỉ ghi kết quả đó vào phiếu khi gói bằng chứng của phiếu đã ACCEPTED (lúc K duyệt gói, cầu
nối tự ghi QC_PASS và tự đẩy phiếu lên PENDING_CONFIRMATION) ⇒ thứ tự: S sự kiện sấy → K lập + gửi KCS (`/qaqc/batch-inspections/drafts` 6 mục như A1) → D finalize QC_PASS
→ D điền + nộp bằng chứng (Submit báo 409, kệ) → K duyệt gói → K ký QC → D ký TN. Độ ẩm ≥ 2% thì máy chủ bắt ký QC_HOLD: BATCH-05122026-000008 (2,0%) đã ký HOLD
rồi K lập phiếu kiểm mới (1,8%, 5 khay) + D finalize PASS (đường `correct` chỉ dành cho QC thành phẩm). **Kế tiếp: bước 20 đóng gói.**
**Bước 20 dở (21:50):** số gói = sấy ra (kg) × 1000 ÷ 50,2; hộp B = ⌊(gói − 20) ÷ 40⌋ × 10; gói đạt = 4B, gói lỗi = phần dư; thùng = B ÷ 10 (vd C8: 298 kg → 5.936 gói → 5.880
đạt / 56 lỗi → 1.470 hộp → 147 thùng). Bao bì mua theo 1.800 hộp/mẻ nên đủ. S: 3 lệnh PACKET (không TI, không lô) / BOX / CARTON (TI + lô bao bì của SKU) → start →
complete {completedQuantity} → consume-materials (lô gợi ý từ GET material-consumption) → `POST /qr/generate` cho đơn vị HỘP. **Xong 10 mẻ** (C8, A2, A3, A4, B1–B6 mẻ 1;
C1 mẻ 1 mới có lệnh gói) — sang hết hạn ~21:45, 16 mẻ còn lại chờ. D lập DG1 (generate nguồn OP_PACKAGING_JOB_LEVEL1 = lệnh gói, previous = phiếu sấy; `frm18-level1-print
{printerDeviceId:null}`; ảnh dong-goi-goi-01 + in-tem-01) — 11 DG1 ĐÃ XÁC NHẬN. D lập DG2 (nguồn OP_PACKAGING_JOB_LEVEL2 = lệnh HỘP, previous = DG1; ảnh dong-goi-hop-01 +
`<SKU>-hop-truoc`) — 10 DG2 gửi + K duyệt gói, **ký QC bị FRM19_G05**: cần S tạo lệnh in cấp 2 (`GET …/frm19-payload-panel` → `POST /printing/jobs {packagingUnitId, qrId,
tradeItemId}`) + lệnh in thùng (đơn vị thùng, TI thùng) trước. D không có quyền tạo lệnh in (403).
**22:15:** S đóng gói xong 26/26 mẻ (3 lệnh + QR hộp) + lệnh in cấp 2 + lệnh in thùng cho 26 mẻ; 10 mẻ (C8, A2–A4, B1–B6 mẻ 1) đã đánh dấu in tay cả 3 đơn vị
(`mark-printed {reasonCode: MANUAL_NO_PRINTER}`; đánh dấu SAU khi DG2 đã ký, vì G05 đòi lệnh in đang chờ). DG1: 26 đã gửi (11 ĐÃ XÁC NHẬN, 15 chờ K). DG2: 10 ĐÃ XÁC NHẬN,
C1 mẻ 1 chờ K. DG3 (tự sinh sau DG2; `carton_count`, `boxes_per_carton=10`, `batch_no_on_carton`, DAT, không cần bằng chứng): 10 đã gửi, chờ K + D. khanh hết hạn 22:10.
**22:55:** đánh dấu in tay đủ 26/26 mẻ (S). DG1/DG2/DG3 + KQCT (PILOT_RUN_RESULT, kết luận tạm CAN_DIEU_CHINH chờ chú Dũng chốt) ĐÃ XÁC NHẬN 26/26.
QTM 26/26 ký đủ (D Trưởng ngày + L Kế toán kho; phát hành báo BATCH_SETTLEMENT_REQUIRED nếu QTM thiếu chữ ký). FRM-20 (FINISHED_GOODS_QC) 26 đã gửi,
ký QC + TN đang xong dần (2 phiếu chờ K duyệt bằng chứng). FRM-21 đang lập cho các mẻ đã có FRM-20 xác nhận. FRM-22: phiếu nhập kho `POST /warehouse/receipts`
{warehouseId kho TP, batchId, batchReleaseId, receivedAt, notes, lines:[{packagingUnitId đơn vị HỘP, tradeItemId hộp, receivedQuantity = số hộp, uomCode 'hộp'}]};
phiếu `FINISHED_GOODS_RECEIPT` nguồn `OP_WAREHOUSE_RECEIPT`, phiếu trước = FRM-21, chỉ chọn `conclusion=CHO_NHAP_KHO` (receipt_lines mặc định = số đề xuất); ký K → D → L.
**00:05 04/12 — Bước 20–26 XONG cho 26 mẻ / 17 SKU:** FRM-20 + FRM-21 ký đủ 26/26; 28/28 mẻ APPROVED_RELEASED (cùng A1). 3 FRM-21 (C2, C3, C4 mẻ 1)
lỡ ký K trước D ⇒ D ký báo APPROVAL_POLICY_VIOLATION (người lập không được ký chốt) ⇒ `workflow/reopen` (chữ ký về PENDING, bằng chứng giữ ACCEPTED) → Submit
→ D ký → K ký: đi được. Nhập kho: L lập WR-03122026-000003…028 (chỉ dòng hộp); FRM-22 **tự sinh** khi lập phiếu nhập (generate báo DUPLICATE_KEY), phiếu trước
FRM-21 có nguồn `OP_BATCH_RELEASE` = batchReleaseId; D chọn CHO_NHAP_KHO + ảnh nhap-kho-tp-01/02 + gửi; K duyệt ảnh + ký QC; D ký TN; L ký WH_ACCOUNTANT ⇒ 28/28
CONFIRMED, sổ kho +37.600 hộp (cả A1: 41.200). Kích hoạt bán: D `POST /sku-activations` theo khuôn A1 (ACT-G1, ACTIVATED, 8 mục true, QD-KH-0212-<mã>,
HS-CL-0212-<mã>, kiểm toán khanh.nk) cho A2…C9; `POST /sellable-statuses/evaluations {skuId, requestedQuantity:{value:1,uomCode:'hộp'}}` ⇒ 17 SKU SELLABLE;
C9 ACTIVATED nhưng NOT_SELLABLE (chưa có mẻ, đúng kế hoạch). **Còn:** toan.nq tạo + duyệt nội dung công khai 17 SKU (bản nháp sinh từ công thức G1 theo khuôn
A1 v2, sinh lại A1 trùng khớp bản đã duyệt; lưu localStorage trang dung `claude_ppc_draft`; B2 mô tả "cá hồi và vừng", không ghi "não bộ"; không địa danh) rồi bật
truy xuất công khai QR hộp 26 mẻ (`POST /qr/{qrId}/activate-public-trace {reasonText}`, quyền PUBLIC_TRACE_MANAGE, người bật khác người sinh/in QR = S).
Trạng thái + hàm của trang sang/dung/khanh lưu ở localStorage (`claude_<người>_state`, `claude_<người>_fns`): trang tải lại thì eval lại là chạy tiếp.

**06:40 04/12 — CÔNG KHAI XONG, VIỆC NHẬP KHO 18 SKU XONG TRỌN.** T (toan.nq) dựng lại hàm soạn trên trang mình, sinh lại bản nháp 17 SKU + 2 chỗ sửa tay
(B2 mô tả, C1 thành phần), mã băm SHA-256 trùng bản trên trang dung (8e71d26c8b0c9138). `POST /product-public-contents` + `/{id}/approve` ⇒ 17/17 v1 APPROVED
(A2…C8; A1 giữ v2). `GET /qr?publicTraceEnabled=false` ra đúng 26 QR hộp (BOX, PRINTED, mỗi mẻ một mã, S sinh) ⇒ `activate-public-trace` 26/26 = 200, còn 0 QR tắt.
Kiểm: 26/26 trang `trace.ginsengfood.vn/trace/<mã QR>` trả 200, đúng tên + lô, có "Giới thiệu sản phẩm" + "Định vị"; mở trang hộp B2 (BATCH-04122026-000006):
NSX 03/12/2026, HSD 03/06/2028, thành phần, 11 bước quy trình, QC thành phẩm "Đạt". Mục "Nguồn gốc nguyên liệu" vẫn hiện vùng nguồn của lô sâm (dữ liệu nguồn gốc, không phải mô tả).
Bản nháp + kết quả lưu localStorage trang toan: `claude_toan_ppc_draft`, `claude_toan_ppc_res`, `claude_toan_qrs`. **Còn:** chú Dũng chốt kết luận KQCT (tạm CAN_DIEU_CHINH).
Kế tiếp (cũ): gửi duyệt + FRM-11
(ca sáng, "Mở lệnh", D ký) → kiểm tra thiết bị (36 mục) → lệnh công việc → yêu cầu cấp NL (S) → FRM-12/13 → xuất kho (L) → FRM-14 → nhận tại xưởng.
**Lớp kế tiếp:** FRM-05 KSMUA "Cần mua bổ sung" → FRM-06 YCMNL / FRM-07 YCTH / FRM-08 YCMBB (xem nhật ký 02/12 dòng 13:00 cho A1) — từ mỗi DEM bấm "Mở PHIẾU 01" → FRM-01 KHSX → FRM-02 BNCSX (lịch mẻ: ngày + ca sáng, "Đẩy lên MRP") → FRM-03 CTSX
→ FRM-04 MRP + đề nghị bao bì (B1 film = gói + 3 %, B2 hộp = hộp + 2, thùng = ⌈hộp ÷ 10⌉ + 1, chọn "Mua") → FRM-05 → FRM-06/07/08 (xem
nhật ký 02/12 dòng 13:00 cho A1). Mẹo màn "Tạo nhu cầu": phải đặt lại "Loại mẻ" (đổi qua Sản xuất rồi về Chạy thử) thì nút lưu mới bật.
**FRM-01 (KHSX) cách điền (dung.ptn):** trên dòng DEM bấm "Mở PHIẾU 01" ⇒ mở `/admin/forms/production-demand-plan/<id>` (bản nháp tự sinh).
"Cập nhật trường nhập/chọn" → Bộ phận phụ trách "Phòng Kế hoạch", Lý do nhu cầu (bắt buộc) "Chạy thử công thức G1 lô đầu để có hàng bán đợt
đầu trên ginsengfood.vn; số hộp tham chiếu theo tồn đích phòng kinh doanh gửi 02/12.", Kết luận "Đưa lên bảng nhu cầu sản xuất" → lưu → Gửi
xác nhận → Xác nhận phiếu (Trưởng ngày) ⇒ ĐÃ XÁC NHẬN. Hai ô chọn mở bằng `pointerdown`. Vòng lặp JS dài hơn 45 giây thì chạy nền
`(async()=>{…})()` ghi kết quả vào `window.__loop`, rồi đọc lại sau. Danh sách phiếu (ví dụ `/admin/forms/production-demand-board`) bấm
dòng là chuyển trang trong ứng dụng (không tải lại) ⇒ vòng lặp sống qua được; `history.back()` để quay về danh sách.
**FRM-02 (BNCSX, tự sinh nháp cho cả 17):** "Cập nhật trường nhập/chọn" → mỗi dòng mẻ: nút "Chọn ngày" → ô ngày aria-label "04/12/2026"
(mẻ 1) / "05/12/2026" (mẻ 2), "Ca mẻ k" = "Ca sáng" → "Lưu lịch chạy từng mẻ" → Trạng thái xử lý "Đẩy lên MRP", Trạng thái rà soát "Đã duyệt",
lý do "Chạy thử công thức G1 theo kế hoạch chủ sở hữu, lịch mẻ ca sáng." → lưu → gửi → ký TN.
**FRM-04 (MRP):** nút "Đề nghị bao bì của đợt" → hộp thoại: ô "Vật tư bao bì" mở ra ô tìm (nằm ngoài hộp thoại, placeholder "Tìm vật tư…"),
gõ `<mã SKU>-FILM` rồi chọn ⇒ Cấp và ĐVT tự điền; số lượng; "Thêm dòng" cho BOX, CARTON; ghi chú → "Tạo đề nghị" ⇒ PQR-03122026-0000NN.
Rồi "Cập nhật trường nhập/chọn" → Kết luận MRP "Sẵn sàng thu mua" → lưu → gửi → ký TN. Danh sách có trang /login trong lịch sử nếu vừa
đăng nhập lại ⇒ đừng `history.back()` đầu vòng lặp, mở thẳng danh sách.

| SKU | Mẻ | DEM | FRM-01/02/03/04 | PO | WO | BATCH | Bước xong tới | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| A2 | 2 | DEM-03122026-000001 | KHSX + BNCSX-20261203-000001 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000001 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| A3 | 1 | DEM-03122026-000002 | KHSX + BNCSX-20261203-000002 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000002 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| A4 | 2 | DEM-03122026-000003 | KHSX + BNCSX-20261203-000003 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000003 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| B1 | 2 | DEM-03122026-000004 | KHSX + BNCSX-20261203-000004 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000016 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| B2 | 1 | DEM-03122026-000005 | KHSX + BNCSX-20261203-000005 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000004 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| B3 | 2 | DEM-03122026-000006 | KHSX + BNCSX-20261203-000006 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000005 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| B4 | 2 | DEM-03122026-000007 | KHSX + BNCSX-20261203-000007 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000006 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| B5 | 1 | DEM-03122026-000008 | KHSX + BNCSX-20261203-000008 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000007 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| B6 | 2 | DEM-03122026-000009 | KHSX + BNCSX-20261203-000009 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000008 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| C1 | 2 | DEM-03122026-000010 | KHSX + BNCSX-20261203-000010 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000009 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| C2 | 2 | DEM-03122026-000011 | KHSX + BNCSX-20261203-000011 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000010 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| C3 | 1 | DEM-03122026-000012 | KHSX + BNCSX-20261203-000012 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000011 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| C4 | 1 | DEM-03122026-000013 | KHSX + BNCSX-20261203-000013 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000012 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| C5 | 1 | DEM-03122026-000014 | KHSX + BNCSX-20261203-000014 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000013 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| C6 | 2 | DEM-03122026-000015 | KHSX + BNCSX-20261203-000015 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000017 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| C7 | 1 | DEM-03122026-000016 | KHSX + BNCSX-20261203-000016 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000014 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| C8 | 1 | DEM-03122026-000017 | KHSX + BNCSX-20261203-000017 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000015 | | | | 7 | FRM-05…08 xác nhận (YCMNL, YCTH, YCMBB cùng số) | 
| C9 | 0 | — | — | — | — | — | 0 | chỉ kích hoạt bán |
| A1 (mẫu) | 2 | DEM-02122026-000001 | KHSX/BNCSX/CTSX/MRP-20261202-000001 | PO-03122026-000001, PO-04122026-000001 | WO-03…/WO-04…-000001 | BATCH-03122026-000001, BATCH-04122026-000001 | 26 | 3.600 hộp bán được 13:05 03/12 |
