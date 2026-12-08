# Đối chiếu quy tắc chú Dũng (M1–M2) với code ops-core — 08/12/2026

- **Mốc luật:** `quan-ly-he-thong` `3cd9287` (pull 15:3x 08/12, không có quy tắc M12 mới sau 05/12) + 9 tệp `ops-core/docs/quy-tac/`.
- **Mốc code:** ops-core `main` @ `9ac20f9e3`. Cây đang có 61 tệp dở của phiên m12 khác (WP-NSX-TEM-QR, WP-CANH-BAO-THU-HOI, WP-KQCT-PILOT): chấm theo bản đã commit, cột "đang dở" ghi gói nào sắp che lỗ đó.
- **Cách làm:** 4 agent chỉ đọc (nhóm A kho/giá/MISA, B kế hoạch/Pilot/quyết toán, C đóng gói/QR/thu hồi/giữ hàng, D phiếu/thiết bị/KCS/vùng trồng). Phiên chính kiểm lại tận tay hai điểm nặng nhất (KCS qua app, hàng thu hồi về) và 13/13 commit nhánh `chudung/m12-*` đã nằm trong `main`.
- **Mức bằng chứng:** **CHƯA CHẠY** build/test/máy thật trong lượt này. "ĐỦ" = có code thật đọc được ở HEAD, chưa nghiệm thu trên `.99` hay mẻ thật.
- **Nguồn luật:** `quan-ly-he-thong/modules/m12/HO-SO.md` (M12-QT-001…026) · `SO-GOP-Y.md` (GY-M12-001…008) · `nhat-ky-chung/HO-SO-CHUNG.md` (QT-CHUNG-003, 006, 007, 008, 009, 013, 014, 016, 021, 025, 026, 027, 028, 029, 031) · `modules/m9/HO-SO.md` (M9-QT-025…027, 033, 035, 037 phần M1–M2) · `bao-cao-tien-do/2026-11-30-m12-doi-chieu-truoc-van-hanh.md` (E01–E20) · `2026-12-05-ra-soat-he-thong-va-gop-y-m12.md` · ops-core `docs/quy-tac/*.md`, `docs/plans/2026-12-05-theo-doi-yeu-cau-chu-dung.md` (TO-01…11).

## 1. Kết luận

Đếm theo số dòng của bảng mục 6 (một dòng có thể gộp vài ý con).

| Nhóm | ĐỦ (code) | MỘT PHẦN | CHƯA | CHẶN NGOÀI CODE / LỆCH LUẬT |
|---|---:|---:|---:|---:|
| A · Kho NL/BB, giá theo vai, MISA, app hiện trường | 11 | 3 | 2 | 1 |
| B · Kế hoạch, MRP, Pilot, cấp phát, trả dư, QTM | 17 | 7 | 5 | 1 |
| C · Đóng gói, combo, QR, thu hồi, giữ hàng | 11 | 7 | 7 | 1 |
| D · Phiếu FRM, thiết bị, KCS, vùng trồng, cấu hình | 7 | 6 | 4 | 0 |
| **Tổng (90 dòng)** | **46** | **23** | **18** | **3** |

- **Lõi đã đúng luật:** chỉ cộng tồn khi lô kiểm đạt; MISA ghi lúc kế toán đóng phiếu; che giá FRM-09/10/12/14 theo 4 vai tài chính ở cả API và màn; app hiện trường đủ 7 việc; kế hoạch SKU → mẻ → kg gạo; MRP theo ngày (loại hàng về trễ, lô hết hạn, mỗi nguồn dùng một lần, nhiều ngày nhiều lệnh); dung sai ±2% chỉnh trên màn; QTM cấp − hoàn = tiêu hao, phế nằm trong tiêu hao, chặn trả vượt; nhập kho theo hộp nguyên, gói lẻ sang lưu mẫu; quy cách thùng không tự điền, thùng cũ giữ quy cách chứng từ; giữ hộp dùng được tồn thùng; trang QR công khai lọc trường; thiết bị chọn khu vực trước trên web; số phiếu BD/VS riêng.
- **Trái luật chú đã duyệt (sửa ngay):** ký KCS qua app xưởng (sau sấy, thành phẩm) và ký KCS nguyên liệu **chỉ cần một người**, trái `ky-kcs-hai-nguoi.md` (chú duyệt 03/12: "mọi phiếu KCS… hai người khác nhau"). `OpQcInspection.Sign` (`Domain/Qc/OpQcInspection.cs:80-125`) tạo phiếu `FINALIZED` với người gửi = người ký; `SignMobileQcInspectionHandler.cs:194` ghi kết quả QC của mẻ ngay.
- **Rủi ro dữ liệu:** hàng thu hồi về đi phiếu nhận trả dạng đảo bút toán vào vị trí người nhập chọn (`CreateWarehouseReturnReceiptHandler.cs:119-135`), không ép vào cách ly. Hồ sơ thu hồi đóng là hàng về thành tồn bán được. Repo đã có `QUARANTINE_MOVE` (`InventoryConstants.cs:89`) để dùng lại.
- **Lệch giữa sổ chú và thực tế:** xem mục 4 (giữ hàng 48 giờ hay 7 ngày; HO-SO thiếu dòng cho 5 luật chú duyệt qua Zalo 03–05/12; GY-M12-001…008 vẫn "Đã giao" dù code đã vào `main`).
- **Ba luật sửa 08/12** (`ngay-san-xuat.md`, phần cảnh báo thu hồi của `truy-xuat-cong-khai.md`, phần KQCT của `san-xuat-theo-me.md`) mới ghi "Toàn duyệt triển khai". Theo `CLAUDE.md` §9 code được, **chưa vận hành trên `.99`** tới khi có dòng "Chú duyệt dd/mm".

## 2. Việc code được ngay (luật đã chốt, không chờ ai)

| # | Việc | Luật | Hiện trạng (HEAD) | Việc nhỏ nhất | Mức | Tệp chính |
|---|---|---|---|---|---|---|
| K1 | KCS hai người qua app xưởng | `ky-kcs-hai-nguoi.md` 1 | App ký là xong, người lập = người ký | App chỉ "Gửi" (phiếu SUBMITTED), hoàn tất qua bước Finalize sẵn có (`FinalizeQcInspectionHandler.cs:49-51` đã chặn cùng người); kết quả QC của mẻ chỉ ghi khi hoàn tất | Nguy hiểm (phân quyền, cổng phát hành) | `Domain/Qc/OpQcInspection.cs`, `SignMobileQcInspectionHandler.cs`, PWA màn KCS |
| K2 | KCS nguyên liệu hai người | như trên | `SignLotQcHandler.cs:37` không so người lập/ký | Thêm bước gửi → hoàn tất, hoặc chặn người nhập kiểm = người ký | Nguy hiểm | `SignLotQc/*`, `SyncMobileOperationalEventsHandler.Dispatch.cs:119-128` |
| K3 | Hàng thu hồi về vào cách ly, giữ khoá bán | E16, M12-QT-024 | Đảo bút toán về tồn thường | Phiếu nhận hàng thu hồi bắt buộc vị trí/trạng thái cách ly (dùng lại `QUARANTINE_MOVE`); nhả cách ly cần duyệt | Nguy hiểm (dữ liệu tồn) | `CreateWarehouseReturnReceipt/*`, `Recall/OpRecallRecoveryItem.cs` |
| K4 | Khoá toàn SKU là quyền riêng, bắt buộc căn cứ | M12-QT-024, QT-CHUNG-029, `van-hanh-04-12-phien-chieu.md` | Dùng chung quyền khoá lô; `ApplyRecallSaleLockHandler.cs:48` truyền `approvalReferences: null` | Quyền riêng cho phạm vi SKU + bắt buộc tham chiếu quyết định | Nguy hiểm (phân quyền) | `ApplyRecallSaleLock/*`, `OperationalPermissionCatalog.cs` (tệp nóng), seed 02 (tệp nóng) |
| K5 | Thu hồi cảnh báo người phụ trách | M12-QT-024 | `RecallNotificationJobPort.cs:6-20` chỉ tạo mã tham chiếu | Đẩy cảnh báo nội bộ tới vai phụ trách khi khoá bán | Thường | `Infrastructure/Integrations/Recall/*` |
| K6 | Phiếu trả dư: xưởng chọn mẻ rồi chọn dòng lô đã cấp | M12-QT-018, QĐ-7 | Kho gõ tay `sourceLedgerId` (`InventoryAdjustmentsPage.components.tsx:413-416`) | Hộp thoại chọn mẻ → danh sách dòng xuất của mẻ (API đọc dòng xuất đã có) | Thường | admin-web `warehouse-inventory/` |
| K7 | Ô thiết bị trên app xưởng là danh sách mã + tên | M12-QT-013 | Ô gõ chữ tự do (`shopfloor-…-production-fields.tsx:312-318, 583-590`) | Đổi thành ô chọn từ danh mục thiết bị; máy chủ kiểm mã thuộc danh mục | Thường | PWA, `ProcessEventCommandSupport.cs:429` |
| K8 | Gợi ý chữ nhạt còn thiếu + nhãn mã | M12-QT-011, 013 | 32/34 thư mục phiếu đạt; thiếu `BatchScheduleLinesEditor.tsx:167-171`, `MrpRunPackagingRequestBlock.tsx:230,251`; `IngredientCombobox.tsx:37-42` chưa chắc có mã | Thêm `formInputHint` cho 3 ô, ghép mã vào nhãn nguyên liệu, 1 ca kiểm "lưu phiếu rỗng không mang chữ gợi ý" | Thường | admin-web |
| K9 | Trần tổng giữ hàng chỉnh trên màn | QT-CHUNG-016 ("đổi trên giao diện"), D-lead-071 | Đọc từ biến môi trường (`deploy/m12/compose.yml:149-150`) | Đưa vào Cấu hình vận hành, có quyền + nhật ký, giữ trần cứng 30 ngày | Thường | `ExternalAllocationHoldLimits.cs`, OperationalConfig keys |
| K10 | Pilot theo máy: chọn máy theo SKU + Pilot đã duyệt, tự điền kg gạo, máy chưa duyệt hiện "chờ xác nhận" | M12-QT-017, 022; `van-hanh-lien-thong-04-12-2026.md` Pilot mục 3 | Không có mã máy trên kế hoạch/lệnh/công thức; sản lượng chuẩn gắn SKU×phiên bản | Lưu mã máy trên chốt Pilot, lọc khi lập kế hoạch/lệnh. **Làm sau khi WP-KQCT-PILOT commit** (phiếu đang thêm `pilot_machine_code`) | Thường | `Domain/Recipe/*Pilot*`, `DemandMrp/BatchPlanPolicy.cs`, lệnh SX |
| K11 | Vùng trồng: tổng hợp tuần–tháng–năm + phiếu bàn giao SSAVIMEFA/iCHM hai bên xác nhận | E01; `van-hanh-lien-thong-04-12-2026.md` Vùng trồng mục 1–2 | Có lô trồng + nhật ký chăm sóc (`OpSourceCultivationJournal.cs`); không có tổng hợp, không có bàn giao | Truy vấn tổng hợp + phiếu bàn giao (bên giao ký, bên nhận ký) nối lô trồng → thu hoạch → nhập kho | Thường (migration) | `Source*`, admin-web `source/` |
| K12 | Giá vốn tạm tính có đường đọc cho 4 vai | M12-QT-004 (3), M9-QT-033 | Tính và lưu (`ConfirmWarehouseReceiptHandler.cs:307-324`), không API/màn nào đọc | Một đường đọc che theo `COST_FIGURE_VIEW` | Nguy hiểm (số tiền, phân quyền) | Inventory query + admin-web |
| K13 | Dọn chú thích cũ | — | `RecipeStandardYield.cs:21` còn "±5%"; seed 02:1117 còn "Handler kiểm thêm vai" | Sửa chú thích | Thường | gộp vào K8 |

**Chờ MISA mở khoá (H7 hoãn D-m12-002), làm cùng đợt kết nối MISA:** tiền tố `M12-` trên số chứng từ gốc (QT-CHUNG-026; grep `"M12-` trong `services/` không ra); loại chứng từ xuất bao bì (M9-QT-027 U3); ánh xạ 1541–1544 (chờ kế toán đưa bảng định khoản); adapter thật còn `FailClosedMisaProductionAdapter.cs:17-19`.

**Đang làm ở phiên m12 khác (không làm trùng):** NSX theo mốc hoàn tất đóng gói cấp 1 (HEAD còn lấy ngày tạo mẻ, `PackagingLevel1FormShelfLifeSupport.cs:11`); màn cảnh báo thu hồi trên QR công khai (HEAD chỉ tắt trang, `EfPublicTraceProjectionReader.cs:147`) — **chưa phủ túi combo** vì túi combo chưa có QR; phiếu KQCT (QT-022 a/b: gia giảm theo dòng, cảm quan; cần đối chiếu đủ mỹ quan, hàm lượng, số viên, nước, giờ hoàn nguyên, dùng thử khi gói xong).

## 3. Cần chú quyết trước khi code (gộp một lượt hỏi)

Ưu tiên cao (chặn việc đang chạy hoặc vận hành):

| # | Câu hỏi | Vì sao | Đề xuất của phiên |
|---|---|---|---|
| CD-1 | Trần tổng giữ hàng một đơn: **48 giờ** (QT-CHUNG-016, 16/11) hay **7 ngày, trần cứng 30 ngày** (`giu-hang-7-ngay.md`, Zalo 03/12)? Mỗi lượt 24 giờ hay 26 giờ? | Code đang 7 ngày/26 giờ; sổ chú vẫn 48 giờ | Giữ 7 ngày/26 giờ, nhờ máy chú ghi dòng mới thay QT-CHUNG-016 |
| CD-2 | Duyệt 3 luật 08/12: NSX theo mốc hoàn tất đóng gói cấp 1; QR cảnh báo đúng lô thu hồi; phiếu KQCT hai vai ký + ba kết luận | §9: chưa "Chú duyệt" thì không vận hành `.99` | Gửi chú ba tệp luật, xin dòng duyệt |
| CD-3 | QR khách trên **thùng** và **túi combo**: bỏ D-m12-129 ("tem thùng không in mã")? Có GTIN và mẫu tem thùng mới chưa? | M12-QT-026 đòi QR ba cấp; code chỉ cho QR hộp (`PackagingPrintingQrHandlers.cs:50, 250`) | Làm QR thùng khi có mẫu tem; QR túi combo sau bước ký xuất combo |
| CD-4 | Combo lấy gói từ đâu (gói lẻ không lập tồn theo M12-QT-015)? Túi combo có thành tồn bán theo túi không? | Công thức cân đối gói của mẻ (`BatchPackBalance.cs:10`) không có số gói đi combo; combo đang dừng ở phiếu nháp | Thêm "gói cấp combo" vào cân đối mẻ; túi combo thành đơn vị bán có tồn |
| CD-5 | Khoá toàn SKU: ai giữ quyền, căn cứ là số quyết định hay tệp đính kèm? | Để làm K4 | Chú + BGĐ giữ quyền; bắt buộc số quyết định + lý do |
| CD-6 | Dung sai sản lượng: xác nhận **±2%** (HO-SO M12-QT-017 còn ghi ±5%); dung sai, hao hụt, khoảng kg gạo tính **theo máy** hay theo SKU×phiên bản? | Quyết định cấu trúc K10 | Theo SKU×máy×phiên bản Pilot đã duyệt |
| CD-7 | Ký KCS qua app: chặn hẳn đường một người (phiên đề xuất làm K1/K2 theo luật 03/12 đã duyệt)? | Chỉ cần chú biết, luật đã rõ | Làm luôn, báo chú |

Ưu tiên thường (hỏi cùng lượt, không chặn mốc):

| # | Câu hỏi | Nhóm |
|---|---|---|
| CD-8 | Tự bật QR đã in khi lô đủ điều kiện (M12-QT-019 "xem xét"; luật repo ghi "không tự bật"): điều kiện, người chịu trách nhiệm, cách mở lại? | C |
| CD-9 | QR nội bộ có in lên tem/phiếu lô không, hay chỉ trên màn quản trị? | C |
| CD-10 | Hộp 4 gói có khoá cứng = 4 không? | C |
| CD-11 | Hàng trả dư "cần kiểm" khi nào (loại vật tư, đã mở bao, nhiệt)? | B |
| CD-12 | Đơn ngoài kế hoạch: phân loại Nhà phân phối/Xuất khẩu đủ chưa, hay cần ô "mục đích" riêng? | B |
| CD-13 | "Số viên/gói" áp cho SKU nào, đo ở mẻ thử hay thành phẩm? | B |
| CD-14 | Đợt MRP bỏ dở tự nhả phần giữ sau 30 ngày được không, hay cần người đóng đợt? | B |
| CD-15 | Cao chiết xuất (QT-002): bán, làm nguyên liệu hay cả hai (câu P2 từ 14/11)? Code hiện chặn (công thức bắt 4 nhóm cháo + gạo gốc, bước cố định, kho chỉ NL/TP) | B |
| CD-16 | Ai công bố "đủ dữ liệu" để bật dự báo theo kỳ, tính từ ngày mở bán nào? | B |
| CD-17 | Quản trị toàn quyền có được đóng phiếu nhập NL (để gỡ phiếu kẹt) không? QT-008 ghi kế toán đóng | A |
| CD-18 | Điện: M1 không gửi gì, kế toán nhập tay trên MISA (M9-QT-027 U3)? | A |
| CD-19 | "Chất lượng đạt" kế toán/kế hoạch bấm trên app hiện trường có thay bước ký kiểm lô của QC không? (hiện không: app chỉ lập phiếu nháp) | A |
| CD-20 | Quản lý kinh doanh xem giá vốn (M9-QT-037) hay kinh doanh không xem (QT-CHUNG-013 (3))? | A |
| CD-21 | MISA nhập bao bì ghi lúc xác nhận FRM-10 hay lúc đóng phiếu nhập bao bì, ai đóng? | A |
| CD-22 | Tạo nhanh nhà cung cấp trên app có bắt buộc tài khoản cổng NCC không (mở từ 17/11)? | A |
| CD-23 | Phiếu kiểm tra thiết bị trước SX dùng chung danh mục 31 thiết bị/5 khu với phiếu BD/VS? | D |
| CD-24 | Tách bước "kiểm tra" và "bàn giao" thiết bị, có ô người nhận riêng? | D |
| CD-25 | QT-CHUNG-006 (số chính sách có phiên bản, chú duyệt, giờ hiệu lực) có áp cho số vận hành M1–M2 (ngưỡng ẩm, dung sai, bằng chứng) không? | D |
| CD-26 | Nhiệt độ mục tiêu cấp đông lấy từ giới hạn đã duyệt (hiện công nhân tự nhập)? | D |
| CD-27 | Cần phiếu kiểm tra/vệ sinh/bảo dưỡng thiết bị trên app xưởng không (M12-QT-012 chỉ nói web)? | D |
| CD-28 | Tần suất ảnh/video bằng chứng cấu hình theo công đoạn hay giữ "≥ 1 ảnh + ≥ 1 video" cố định? | D |
| CD-29 | Xưởng xác nhận tem gói in **sau** mốc hoàn tất đóng gói cấp 1 (phần NSX đang làm chặn in NSX khi chưa có mốc) | C |

## 4. Sổ của chú cần sửa (máy chú ghi, phiên này chỉ đọc)

1. **GY-M12-001…008** vẫn "Đã giao"/"Chờ chú duyệt". Cả 13 commit (`27e322c1f`, `ea8f8d5d2`, `13f4ecdd9`, `a10b59d9f`, `b49a97c8a`, `79c53d3bd`, `f6ceb4a9c`, `f543f5251`, `40d484836`, `cfabbabad`, `0d749cdc6`, `b617847ea`, `123d15b04`) đã ở `main`, nhánh trên .66 đã xoá. Chú chốt Xong hoặc ghi phần còn lại (GY-001: tồn thật sang M3 + phiếu xuất đơn NPP chờ U05/U06).
2. **HO-SO thiếu dòng** cho 5 luật đã duyệt: KCS hai người, phiếu thiết bị, sản xuất theo mẻ ±2% (03/12), giữ hàng 7 ngày (03/12), quy cách đóng gói (05/12).
3. **Dòng đã cũ:** M12-QT-017 ghi "±5% dự phòng" (code ±2%); M12-QT-020 ghi "còn phân bổ nhiều ngày/nhiều lệnh" (code đã có `MrpRawMaterialSupply.cs:64-153`, `OpenMrpRunStockClaims.cs:28-93`); QT-CHUNG-014/016 ghi 48 giờ.
4. Cột "Lần kiểm code gần nhất" của M12-QT-001…010 còn mốc 14–16/11; nay có thể ghi `9ac20f9e3` 08/12 theo bảng mục 6.

## 5. Chặn ngoài code

| Việc | Ai gỡ | Liên quan |
|---|---|---|
| Sửa 19 nguồn SKU, giới hạn kỹ thuật sơ chế/chế biến/cấp đông/sấy/đóng gói (E05, E07–E11), ngưỡng ẩm theo SKU | R&D/QC, chú Dũng | Sau đó Toàn thêm trường đo + so giới hạn |
| Số hộp/thùng sau Pilot, GTIN, mẫu tem từng cấp, mã máy, số Pilot thật | Xưởng, chú Dũng | M12-QT-025, 017 |
| U05/U06/U08/U10 trên `.99` (đơn NPP tự chuyển, giữ/nhả hai sổ, thu hồi, IVR), QĐ-4 bật từng SKU, M3 ghi lô thực giao (E17) | Phúc, Tài | QT-CHUNG-031, 003, 028 |
| Lịch sử bán đã xác minh cho dự báo/tồn mục tiêu (TO-09, U12) | Phúc, Tài | QT-CHUNG-027, M12-QT-016 |
| Thông báo thu hồi có bằng chứng gửi/nhận theo kênh (E18) | Tài (M5), Toàn | M12-QT-024 |
| ClientID/mã kết nối MISA, đường callback qua M9, bảng định khoản 1541–1544 | Kế toán, Tài, chú | QT-CHUNG-026, M9-QT-027 |
| Seed 02, 05c, 06, 21, 25 trên máy chủ; vai `R-QC-RAW`/`R-QC-PROD` của chú; 31 thiết bị đã nạp | Toàn (khi deploy), xưởng | GY-M12-003, KCS |
| Phiếu giao NCC in QR dạng `GFDN1` | Kế toán, NCC | M12-QT-010 |

## 6. Bảng chi tiết

Viết tắt: `S` = `services/operational-api/src/Ginsengfood.Operational.`; `App` = `S`+`Application`; `Dom` = `S`+`Domain`; `Inf` = `S`+`Infrastructure`; `AW` = `apps/admin-web/src/`; `PWA` = `apps/shopfloor-pwa/src/`. Dòng số theo HEAD `9ac20f9e3`.

### 6A. Kho nguyên liệu/bao bì, giá theo vai, MISA, app hiện trường

| Mã | Ý | Trạng thái | Bằng chứng | Còn thiếu |
|---|---|---|---|---|
| QT-004 (1) | Kiểm đạt mới cộng tồn/chấp nhận | ĐỦ | `App/Commands/RawMaterial/ReceiveIntake/ReceiveIntakeHandler.cs:198-201`; `SignLotQc/SignLotQcHandler.cs:46`; `Dom/RawMaterial/OpRawMaterialReceiptItem.cs:178-199` | — |
| QT-004 (2), GY-001 | MISA ghi khi đóng phiếu NL | ĐỦ | `AcceptLine/AcceptLineHandler.cs:97-98`; `CloseIntake/CloseIntakeHandler.cs:71-75` | Bao bì ghi lúc xác nhận FRM-10 (`OperationalFormConfirmedSideEffectOrchestrator.cs:63-68`) → CD-21 |
| QT-004 (3) | Phiếu xuất không lộ giá | ĐỦ | DTO Production/WarehouseInventory không có trường giá | — |
| QT-004 (3b) | Nhập kho tính được giá vốn | MỘT PHẦN | `ConfirmWarehouseReceiptHandler.cs:307-324` | Không có đường đọc → K12 |
| QT-005 (1) | FRM-12 QLSX/QLVH không thấy giá | ĐỦ | `App/OperationalForms/MaterialIssueRequestFormPricingRedaction.cs:54-55`; `FormPricingVisibility.cs:94-127`; `AW/…/materialIssueRequestForm.access.ts:19-23` | — |
| QT-005 (2), QT-006 | FRM-14 chỉ kế toán, kiểm toán, kế hoạch, BGĐ | ĐỦ | `MaterialAccountingFormPricingRedaction.cs:48-49`; `FinanceFigureVisibility.cs:40-41`; seed 02:1423-1426 | — |
| QT-005 (3), QT-CHUNG-013 (3) | Giá vốn chỉ 4 vai | ĐỦ (M1–M2) | `COST_FIGURE_VIEW` chỉ ở seed 02 | Lệch M9-QT-037 → CD-20 |
| QT-005 (4) | Giữ hàng đủ thời gian giữ đơn; hết hàng báo M3 | MỘT PHẦN | `ExternalAllocationHoldLimits.cs:11-29, 61, 92`; `INSUFFICIENT_STOCK` | Trần tổng lệch → CD-1 |
| QT-007 | Chỉ kế toán, kế hoạch nhập giá; thiếu giá không đóng | ĐỦ | `FinanceFigureVisibility.cs:50-51`; `AcceptLineHandler.cs:29-34`; `UpdateLinePriceHandler.cs:34-37`; `CloseIntakeHandler.cs:50-51`; `AW/features/raw-material/components/IntakeLinesTab.tsx:76-78` | Ô số lượng FRM-12 theo vai QLSX chưa rà |
| QT-008 | Kế toán đóng phiếu NL | ĐỦ | `RawIntakeClosePolicy.cs:30-34`; seed 02:866, 1118-1121 | Quản trị vẫn đóng được (seed 02:543) → CD-17 |
| QT-009 | Giá phiếu bao bì ẩn với kho, QLSX | ĐỦ | `PackagingIntakePurchasePricingRedaction.cs:41-86`; `IntakeFormPurchasePricingRedaction.cs:80-81`; `PackagingIntakeDetailPage.tsx:105-111` | — |
| QT-010 | App: quyền kế toán/kế hoạch, tạo NCC, quét phiếu, sửa có lý do, ảnh, ngoại tuyến, chọn kho, lô cũ về chờ kiểm, không lộ giá | ĐỦ (code) | `CaptureFieldIntakeHandler.cs:46-50, 97-104`; `CreateFieldSupplierCommand.cs:19`; `DeliveryNoteScan.cs:12, 81-82`; `FieldIntakeCorrections.cs:50-54`; `shopfloor-raw-intake-capture-client.tsx:292, 342-354`; `CreateRawLotQcPendingResetHandler.cs:169-187` | Mỗi lần quét một dòng; seed chưa chạy máy chủ; CD-19, CD-22 |
| QT-003, QT-CHUNG-009 | NL/BB tự động khi chốt, giá nhập một lần | MỘT PHẦN | `RawMaterialIntakeAccountingPayloadBuilder.cs`; `MisaIntegrationConstants.cs:7-14` | Chứng từ xuất bao bì |
| QT-003, M9-QT-027 | Ghi 1541–1544, không 611/631 | CHƯA | Không có mã tài khoản trong payload/seed | Chờ bảng định khoản |
| QT-CHUNG-026 | Tiền tố `M12-`, mỗi bên tự gửi | CHƯA / CHẶN | `ModuleInfrastructureServiceCollectionExtensions.cs:498-505` (FailClosed) | Tiền tố; ClientID; callback qua M9 |
| GY-002 | Quản trị không xem giá vốn | ĐỦ | seed 02:1008; `financeFigureVisibility.ts:16-31` | — |

### 6B. Kế hoạch, MRP, Pilot, cấp phát, trả dư, quyết toán

| Mã | Ý | Trạng thái | Bằng chứng | Còn thiếu |
|---|---|---|---|---|
| QT-014a | SKU → số mẻ → kg gạo, mỗi mẻ một lệnh | ĐỦ | `Dom/DemandMrp/BatchPlanPolicy.cs:11-16, 101-131`; `ProductionOrderBatchPlanSlot.cs:18-21` | Chạy dữ liệu xưởng |
| QT-014b | NL theo tỷ lệ phiên bản, neo gạo | ĐỦ | `MrpRecipeLineRequirementCalculator.cs:13-41`; `RecipePilotRatioCalculator.cs:18-50` | 19 nguồn SKU (E05) |
| QT-014c | Bao bì theo khoảng kg gạo đã duyệt | ĐỦ | `BatchPackagingRequirementCalculator.cs:17-28`; `BatchPlanPolicy.cs:78-87` | Không ép min=max khi mới thử một cỡ |
| QT-016a | Kế hoạch nhập tay trình ký | ĐỦ | `OperationalFormDemandGovernanceReadPort.cs:3-23` | Ký mẫu FRM-02 |
| QT-016b, GY-007 | Đơn NPP/xuất khẩu sửa/huỷ theo phiên bản | MỘT PHẦN | `DealerOrderDemandRevision.cs:7-12, 70, 108-123`; `EfDealerOrderDemandRevisionProcessor.cs:56-98` | M3 gửi trên `.99` (U05) |
| QT-021a | Đơn ngoài kế hoạch: mã đơn/dòng, ngày cần | MỘT PHẦN | `AW/features/demand-mrp-stock-alert/components/dialogs.tsx:203-243` | Ô mục đích → CD-12 |
| QT-021b | Lịch sử, duyệt đơn nhập tay | MỘT PHẦN | Lịch sử chỉ ở luồng tự động | Kiểm audit một ca sửa |
| QT-017a | Chọn máy theo SKU + Pilot | CHƯA | Không có mã máy trên kế hoạch/lệnh/công thức; `RecipeStandardYield.cs:11-19` | K10 |
| QT-017b | Dung sai ±2% chỉnh trên màn | ĐỦ | `BatchPlanOperationalConfigKeys.cs:32-46`; `RecipeStandardYield.cs:22`; `BatchSettlementFormSourceResolver.cs:113` | Chú thích ±5% (K13) |
| QT-017c | Định mức hao hụt theo SKU/máy | CHƯA | QTM chỉ so định mức công thức (`BatchSettlementFormGuards.cs:129-136, 189-193`) | Chờ số Pilot → CD-6 |
| QT-018a | Trả dư theo mẻ + dòng lô đã cấp | MỘT PHẦN | `CreateWarehouseReturnReceiptHandler.cs:119-135` | Chọn mẻ → dòng (K6) |
| QT-018b,c | Kho ký, hạch toán một lần, chặn trả vượt | ĐỦ | `InventoryAdjustmentCommandSupport.cs:181-182`; `ApplyInventoryAdjustmentHandler.cs:143-158` | — |
| QT-018d | QC khi vật tư trả cần kiểm | CHƯA | Không có bước QC hàng trả | CD-11 |
| QT-018e | QTM lấy lượng kho đã nhận, chặn ký khi kho đổi | ĐỦ | `AppliedMaterialReturnReceiptQuery.cs:8-31`; `BatchSettlementFormGuards.cs:138-154, 174-177` | Một mẫu Pilot + một đại trà có ký |
| E12 | Cấp − hoàn = tiêu hao, phế trong tiêu hao | ĐỦ | `BatchSettlementFormGuards.cs:179-188` | Đối chiếu M9 |
| QT-022f | Đại trà ghi lý do trả | ĐỦ | `WarehouseReceiptRequestValidators.cs:216` | — |
| QT-020a,b | MRP loại hàng về trễ, lô hết hạn | ĐỦ | `MrpRawMaterialSupply.cs:155-159`; `MrpRawMaterialSupplyReader.cs:49, 78` | — |
| QT-020c | Mỗi nguồn dùng một lần, nhiều ngày nhiều lệnh | ĐỦ | `MrpRawMaterialSupply.cs:64-153`; `OpenMrpRunStockClaims.cs:28-93` | Chỉ tính đợt mở 30 ngày (`:18`) → CD-14 |
| QT-020d | Giữ kho thật ở xác nhận cấp phát | ĐỦ | `ExecuteMaterialIssueHandler.cs:163`; `MaterialIssueExecutionGuards.cs:53-66` | Ký thực nhận chưa nghiệm thu |
| QT-022a | Pilot: tỷ lệ, gia giảm, công thức thực | MỘT PHẦN | `PilotRunResultFormFields.cs:35, 99-100` | Đang làm ở WP-KQCT-PILOT |
| QT-022b | Cảm quan, mỹ quan, hàm lượng, số viên, nước, giờ hoàn nguyên, dùng thử | MỘT PHẦN | `PilotRunResultFormFields.cs:37, 70-71, 112-121` | Đối chiếu khi WP-KQCT-PILOT xong; CD-13 |
| QT-022c | Người duyệt phiên bản chuẩn | ĐỦ | `OpProductionRecipe.Pilot.cs:148-192` | — |
| QT-022d | Đại trà tự sinh phiếu theo máy/phiên bản/kg | MỘT PHẦN | `CreateProductionOrderHandler.cs:116-174`; `ProcessStageFormAutoDraftSupport.cs:10-21` | Thiếu máy (K10) |
| QT-002 | Cao chiết xuất | CHƯA (code chặn) | `RecipeLineRules.cs:48-57`; `ProductionOrderConstants.cs:197-222`; `InventoryConstants.cs:8-15` | CD-15 |
| QT-001 | 19 SKU cháo, gia công nhập tay | ĐỦ | `InventoryConstants.cs:15` | — |
| QT-016c, QT-CHUNG-027 | Dự báo theo kỳ, hợp nhất đơn | CHƯA / CHẶN | Chỉ có cấu hình `OpStockAlertPolicy.cs:22-25` | Lịch sử bán (U12); CD-16 |
| QĐ-3, TO-09 | Tồn mục tiêu ≥ 7 ngày theo SKU/kho | ĐỦ | `OpStockAlertPolicy.cs:8-25`; `StockAlertPolicyRules.cs:68-70`; `FinishedGoodsStockAlertEvaluator.cs:91-96` | Ngưỡng thật chưa bật |
| E06 | Cấp phát kiểm QC/hạn/FEFO/tồn | ĐỦ | `MaterialIssueExecutionGuards.cs:53-97` | — |
| E07, E08, E09 | Số đo sơ chế/chế biến, ngưỡng ẩm theo SKU | CHƯA / MỘT PHẦN | `ProductionRequests.cs:135-160`; `ConfigurationMoistureThresholdResolver.cs:9-31` | Giới hạn R&D |

### 6C. Đóng gói, combo, QR, thu hồi, giữ hàng

| Mã | Ý | Trạng thái | Bằng chứng | Còn thiếu |
|---|---|---|---|---|
| QT-015a, E13 | Nhập kho hộp nguyên sau phát hành | ĐỦ | `ConfirmWarehouseReceiptHandler.cs:104-123`; `FinishedGoodsReceiptFormWarehouseReceiptConfirmGuards.cs:181`; `InventoryConstants.cs:162-168` | Mẻ thật |
| QT-015b | Gói lẻ sang lưu mẫu, không tồn gói | ĐỦ | `PackagingLevel2FormPackagingGuards.cs:183-242`; `BatchPackBalance.cs:10` | Mẫu QTM ký |
| QT-023a | Hộp 4 gói cùng SKU | MỘT PHẦN | `TradeItemsPage.constants.ts:48` điền sẵn 4; `OpTradeItem.cs:82-83` | Không khoá = 4 → CD-10 |
| QT-025, GY-008 | Số hộp/thùng không tự điền | ĐỦ | `123d15b04`; `TradeItemsPage.constants.ts:49`; `OpTradeItem.cs:86-89` | Số Pilot, GTIN |
| QT-025b | Thùng cũ giữ quy cách chứng từ | ĐỦ | `VerifiedCartonContentsReader.cs:23`; `5b21c8957`, `e936359b9` | Mở thùng 10 cũ trên `.99` |
| QT-023b, E11, E15 | Combo 4/6/9 khác SKU, lô từng gói, mã túi | MỘT PHẦN | `Dom/Trade/OpPackagingComboSlip.cs:21-36`; `CheckPackagingComboSources.cs:58-60, 92` | Chưa ký xuất, chưa trừ gói, chưa phả hệ → CD-4 |
| QT-023c | Bán, giá vốn theo quy cách lúc phát sinh | MỘT PHẦN | `OpInventoryLedger.cs:33-34` | Ca mở thùng cũ bán hộp đối chiếu giá vốn (M9) |
| QT-026a | QR khách trên hộp, không cần tài khoản | ĐỦ | `PackagingPrintingQrHandlers.cs:48-50`; `LabelTemplateOperationalConfigKeys.cs:20-24` | In, quét thật |
| QT-026b | QR khách trên thùng | CHƯA | `PackagingPrintingQrHandlers.cs:50, 250`; `LabelTemplateOperationalConfigKeys.cs:26-30` | CD-3 |
| QT-026c | QR khách trên túi combo | CHƯA | Phiếu combo không có QR | CD-3, CD-4 |
| QT-019a, GY-006 | Trang QR chỉ trường được phép | ĐỦ | `PublicTraceValueSafety.cs:44, 196`; `PublicTraceMediaSections.cs:124`; `PublicTraceMapper.cs:343` | Duyệt nội dung từng SKU |
| QT-024b | QR nội bộ có xác thực + quyền | MỘT PHẦN | `TraceEndpoints.cs:39`; `QrRegistryPage.dialogs.tsx:40-62` | Nghiệm thu hai vai; CD-9 |
| QT-019b | Tự bật mã đã in | CHƯA (cố ý) | `truy-xuat-cong-khai.md` luật 5 | CD-8 |
| QT-019c | Chặn khi khoá/thu hồi, có lịch sử | ĐỦ (bật tay) | `PackagingPrintingQrHandlers.cs:282, 298`; `EfPublicTraceProjectionReader.cs:59-147` | — |
| QT-CHUNG-029, D-m12-200 | QR cảnh báo đúng lô thu hồi | CHƯA ở HEAD | `EfPublicTraceProjectionReader.cs:147` | Đang làm (WP-CANH-BAO-THU-HOI), trừ combo |
| QT-024c, E14 | Thu hồi giữ đúng lô | ĐỦ | `RecallCaseLifecycleCommands.cs:310-330`; `RecallImpactScopeGuard.cs:36`; `RecallSaleLockActivationPolicy.cs:62-68` | Diễn tập |
| QT-024d | Cảnh báo người phụ trách | CHƯA | `RecallNotificationJobPort.cs:6-20` | K5 |
| QT-024e | Khoá toàn SKU có thẩm quyền | MỘT PHẦN | `ApplyRecallSaleLockCommand.cs:17`; `ApplyRecallSaleLockHandler.cs:48` | K4, CD-5 |
| E16 | Hàng thu hồi về vào cách ly | MỘT PHẦN | `CreateWarehouseReturnReceiptHandler.cs:119-135`; `OpRecallRecoveryItem.cs:12, 48` | K3 |
| E17 | Lô thực giao gắn đơn/vận đơn | MỘT PHẦN | `LinkTraceShipmentReferenceHandler.cs:59`; `ReserveExternalInventoryAllocationHandler.cs:161-193` | M3 tự ghi |
| E18 | Thông báo thu hồi có bằng chứng | CHƯA | `RecallNotificationJobPort.cs` | Đầu nhận M5 |
| E19 | Giữ hộp dùng tồn thùng | ĐỦ | `ReserveExternalInventoryAllocationHandler.cs:195-199`; `071489977` | Ca S01–S18 cùng Phúc |
| QT-005 (4), QT-CHUNG-013 (2) | Giữ 24 giờ/lượt | ĐỦ (M12) | `ExternalAllocationHoldLimits.cs:92` (26 giờ) | CD-1 |
| QT-CHUNG-016 | Trần tổng 48 giờ, đổi trên giao diện | LỆCH / MỘT PHẦN | `ExternalAllocationHoldLimits.cs:28, 101` (7 ngày); `deploy/m12/compose.yml:149-150` | CD-1, K9 |
| QT-CHUNG-013 (1), 031 | Hết hàng báo M3, thiếu tồn chặn | ĐỦ (M12) | `ReserveExternalInventoryAllocationHandler.cs:208-236` | Cờ M3, U06 |
| D-m12-199 | NSX theo mốc hoàn tất đóng gói cấp 1 | CHƯA ở HEAD | `PackagingLevel1FormShelfLifeSupport.cs:11` | Đang làm (WP-NSX-TEM-QR); CD-29 |

### 6D. Phiếu FRM, thiết bị, KCS, vùng trồng, cấu hình

| Mã | Ý | Trạng thái | Bằng chứng | Còn thiếu |
|---|---|---|---|---|
| QT-011a | Gợi ý chữ nhạt, web | MỘT PHẦN (32/34) | `packages/ui/src/formInputHint.ts:2-16`; 26 tệp gọi | 3 ô (K8) |
| QT-011b | Gợi ý, app xưởng | ĐỦ | `shopfloor-task-detail-field-inputs.tsx:81` | — |
| QT-011c | Gợi ý không lưu thành dữ liệu | ĐỦ (cách làm) | chỉ ở `placeholder` | Thiếu ca kiểm (K8) |
| QT-011d | Ô thông số nhắc giới hạn đã duyệt | MỘT PHẦN | `formInputHint.ts:4-6`; cấp đông tự nhập mục tiêu (`ProcessEventCommandSupport.cs:427-439`) | CD-26 + giới hạn R&D |
| QT-012a | Web: chọn khu trước, đổi khu xoá thiết bị | ĐỦ (3/3) | `EquipmentAreaDevicePicker.tsx:30-39`; `EquipmentMaintenancePage.tsx:317-319`; `EquipmentReadinessFormLinesEditor.tsx:169-171`; `EquipmentMaintenanceRequests.cs:126` | Phiếu kiểm tra lọc theo nhóm của lệnh → CD-23 |
| QT-012b | App: chọn khu trước | CHƯA | App không có phiếu thiết bị | CD-27 |
| QT-013a | Thiết bị là danh sách mã + tên | MỘT PHẦN | Web `EquipmentAreaDevicePicker.tsx:38`; app gõ tự do | K7 |
| QT-013b | SKU/NL/BB hiện mã + tên | MỘT PHẦN | `MasterDataCombobox.tsx:143-144`; `MrpRunPackagingRequestBlock.tsx:118`; `IngredientCombobox.tsx:37-42` | K8 |
| GY-004a | Báo sự cố → duyệt → xử lý → kiểm tra → bàn giao | ĐỦ (theo luật repo) | `EquipmentMaintenanceWorkflow.cs:23-31` | Kiểm tra gộp bàn giao → CD-24 |
| GY-004b,c,d | Số phiếu BD/VS riêng; Sang ghi xử lý; 31 thiết bị/5 khu trên màn, có nhật ký | ĐỦ | `EquipmentMaintenanceBusinessCode.cs:12-19`; `EquipmentMaintenanceEndpoints.cs:28-100`; migration `20261130140500_EquipmentMaintenanceTickets.cs:23-58` | Gán vai đúng người |
| KCS web | Người lập ≠ người hoàn tất | ĐỦ | `FinalizeQcInspectionHandler.cs:49-51`; `OpQcInspection.cs:191-192` | — |
| KCS app | Sau sấy, thành phẩm hai người | **CHƯA (trái luật)** | `OpQcInspection.cs:80-125`; `SignMobileQcInspectionHandler.cs:194` | K1 |
| KCS NL | Nguyên liệu hai người | **CHƯA (trái luật)** | `SignLotQcHandler.cs:37` | K2 |
| QT-CHUNG-006 | Số vận hành có phiên bản, chú duyệt, giờ hiệu lực | MỘT PHẦN | `OperationalConfigTab.parts.tsx`; `ReasonConfigRegistryCommands.cs:301`; `OpConfig.cs:43-53` không có phiên bản | CD-25; còn số cứng `MoistureThresholdPolicy.cs:37`, `ProcessStageEvidenceMediaRule.cs:24-37` (CD-28) |
| QT-CHUNG-021 | Không ghi cháo là thực phẩm bảo vệ sức khoẻ | ĐỦ (không thấy sai) | trang công khai + seed không có chữ đó | Rà lại khi phần dở trang công khai gộp |
| E01 | Nhật ký vùng trồng, tổng hợp, bàn giao | MỘT PHẦN | `OpSourceCultivationJournal.cs:7-8`; `SourceEndpoints.cs:140-143` | K11 |
| E07, E08, E10, E11 | Đo sơ chế, chế biến, vệ sinh từng mục, đóng gói (túi, hàn, nhiệt/ẩm), hoàn bao bì dư | CHƯA | `PreprocessingLogFormPreprocessGuards.cs:42-80`; phiếu VS chỉ Đạt/Chưa đạt | Giới hạn R&D; danh mục kiểm VS |

## 7. Đề xuất gói triển khai

| WP | Gồm | Mức | Tệp nóng / phụ thuộc |
|---|---|---|---|
| **WP-QT-RAO** · rào QC và thu hồi | K1, K2, K3, K4, K5 | Nguy hiểm (phân quyền, tồn): verifier độc lập một lần trước khi lên `.99` | `OperationalPermissionCatalog.cs`, seed 02 (tệp nóng, một WP/sóng). Né tệp `Recall*` đang khoá của WP-CANH-BAO-THU-HOI; K4/K5 làm sau khi gói đó commit nếu chạm chung tệp |
| **WP-QT-NHAP** · xưởng nhập đúng | K6, K7, K8, K9, K13 | Thường | admin-web, PWA, OperationalConfig keys; K9 có seed cấu hình |
| **WP-QT-NGUON** · Pilot theo máy + vùng trồng | K10, K11 | Thường; có migration (một WP chạm migration/sóng) | K10 sau WP-KQCT-PILOT commit |
| **WP-QT-HOI** · tài liệu | Gói CD-1…29 thành tệp gửi chú (CD-1…7 trước), soạn `docs/quy-tac/` đề xuất cho CD-3/4/5/6, nhờ máy chú sửa sổ mục 4 | Tài liệu | — |

K12 (giá vốn đọc) và các mục MISA làm cùng đợt mở MISA hoặc khi chú cần xem giá vốn tạm tính.
