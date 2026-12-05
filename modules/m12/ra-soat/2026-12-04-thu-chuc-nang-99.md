# Thử chức năng ops.ginsengfood.vn (.99) theo vai, 04/12/2026 12:50–14:10

Bản đang chạy trên .99: `d93075b64` (trễ `main` 2 commit, chưa có `da9df69be`). Chỉ đọc, không ghi dữ liệu.

## Đã làm
- Dò tự động 67 trang danh sách × 4 vai trong Chrome đúng người: lan (kế toán kho), khanh (QC/QA), dung (quản đốc), sang (xưởng).
  Mỗi trang ghi lỗi API (≥ 400), lỗi JavaScript, chữ báo lỗi trên màn hình, rồi đối chiếu với menu của vai đó.
- Dò 19 trang chi tiết (bấm dòng đầu của từng danh sách, phiếu vận hành vào tới chi tiết phiếu) bằng lan.
- Kiểm sức khoẻ dữ liệu bằng API: đối soát sổ kho, cảnh báo, hàng đợi sự kiện, chuỗi kiểm toán, phê duyệt, giữ hàng, phiếu xuất, mẻ.
- Thử truy vết nội bộ một mẻ, ô tìm kiếm chung, mở ứng dụng xưởng (pwa.).

## Sạch
- Không trang nào lỗi 500, không lỗi JavaScript, ở cả 4 vai và 19 trang chi tiết.
- Menu của từng vai khớp quyền: trang báo "không có quyền" đều là trang không có trong menu của vai đó (trừ mục 4–5 dưới).
- Sổ kho khớp tồn 118/118 lô đối soát (78 lô còn hàng + 40 lô đã dùng hết). 560 dòng tồn: không âm, tồn thực = khả dụng + giữ + chặn.
- 28 phiếu xuất NL đều EXECUTED, 28 mẻ RELEASED, hàng đợi sự kiện không có dòng lỗi/chờ, chuỗi kiểm toán OK, không phê duyệt treo,
  3 dòng giữ hàng đều đã nhả.
- Ảnh bằng chứng từ 02/12 trở đi mở được.

## Lỗi và chỗ lệch (nặng trước)
1. **Truy vết nội bộ một mẻ kéo theo cả 28 mẻ.** `EfTraceService.BuildGraphAsync` với `direction=both` đi BFS vô hướng: mỗi bước
   vừa ngược vừa xuôi, nên từ mẻ đi ngược lên vùng nguồn rồi xuôi xuống mọi lô và mọi mẻ dùng chung vùng đó. Một mẻ trả 28 mẻ,
   519/524 lô NL, 28 phiếu xuất, khoảng 0,9 MB (`/trace/batches/{id}`, `/genealogy`, ô tra truy vết). Thu hồi không dùng đường này.
   Sửa: nút đi ngược thì chỉ đi ngược tiếp, nút đi xuôi thì chỉ đi xuôi (gốc đi cả hai), kèm test.
2. **khanh và sang đăng nhập vào là gặp trang báo không có quyền.** Sau đăng nhập luôn về `/admin/dashboard` (`ADMIN_HOME_ROUTE`), hai vai
   này không có `DASHBOARD_VIEW`. Sửa: không có quyền tổng quan thì về "Việc cần làm".
3. **MISA:** máy chủ cố ý chặn MISA ở môi trường production (CONT-004, trả 404), nhưng menu của lan vẫn hiện 3 mục MISA, mở ra đều
   "Đã xảy ra lỗi". Chuông có 28 cảnh báo "MISA sync failed … SYNC_BLOCKED" bằng tiếng Anh, mở từ 03/12. Sửa: ẩn mục MISA và không bắn
   cảnh báo khi MISA đang bị chặn (hoặc báo "MISA chưa bật").
4. **"Người dùng & Vai trò"** hiện theo `USER_VIEW` nhưng trang gọi `/admin/roles` cần `ROLE_VIEW` ⇒ 403 âm thầm ở cả 4 vai.
5. **khanh, trang Nhu cầu / MRP:** khung "Nhập bao bì" gọi `/packaging/intake-receipts` bị 403 ⇒ hiện "Đã xảy ra lỗi".
6. **Mất file ảnh:** vùng nguồn ORG-20112026-000001, ảnh "Ảnh Lô 01" (tải 20/11) trả 404; dòng dữ liệu còn, file không theo sang máy mới.
   Cần tải lại ảnh.
7. **Ứng dụng xưởng:** trang đăng nhập luôn báo "Các lệnh chưa gửi vẫn còn trên máy" sau khi hết phiên, kể cả khi máy không có lệnh nào chờ
   (`shopfloor-shell.tsx` luôn gắn `offlineWork=preserved`).
8. Trang bị chặn quyền vẫn gọi API trước (sinh 403 thừa), ví dụ trang nhận NL xưởng với khanh. Nhẹ.

## Đã sửa trong ops-core (13:38, M12-143; commit 4d927714c, push và lên .99 lúc 16:13)

Kiểm trên .99 sau khi lên (16:15–16:40, chỉ đọc), **6/6 ĐẠT**:
- Lỗi 1: truy vết `BATCH-04122026-000018` (direction=both) còn 59 nút, 35 KB: 1 mẻ, 1 phiếu xuất, 48 lô NL (cả 48 nối vào phiếu đó), 1 vùng nguồn, 3 lô bao bì, 3 đơn vị đóng gói, 1 QR, 1 phiếu nhập kho; không còn mẻ anh em (trước: 28 mẻ, ~0,9 MB).
- Lỗi 2: khanh mở `/admin/dashboard` → tự về `/admin/work-items`.
- Lỗi 3: lan, menu không còn mục MISA; nhóm Tích hợp chỉ còn Hàng đợi sự kiện. 16:5x toan.nq tắt luật `MISA_SYNC_FAILED` (INACTIVE, lý do CONT-004) và xác nhận 28/28 cảnh báo MISA (ACKNOWLEDGED); cảnh báo mở còn 0. Bật lại luật khi bỏ chặn MISA.
- Lỗi 4: khanh và lan, trang Người dùng & vai trò không gọi `/admin/roles`, 0 lỗi API, tab Vai trò ẩn.
- Lỗi 5: khanh, trang Nhu cầu/MRP không gọi `/packaging/intake-receipts`, 0 lỗi API, khung Nhập bao bì ẩn, không còn "Đã xảy ra lỗi".
- Lỗi 7: trang đăng nhập app xưởng có `offlineWork=preserved`, hàng đợi trên máy 0 lệnh → không hiện câu báo.
Toàn chọn "Sửa luôn" mục 1–5 và 7. Mục 6, 8 để nguyên.
1. **Truy vết:** `EfTraceService.BuildGraphAsync` đi có hướng. Gốc đi theo `direction`. Nút gặp khi đi xuôi chỉ đi xuôi tiếp, nút gặp khi đi
   ngược chỉ đi ngược tiếp. Riêng **mẻ** gặp khi đi ngược lúc `direction=both` thì đi cả hai chiều, để tra từ QR hay phiếu nhập kho vẫn ra
   trọn mẻ (phiếu nhập kho nối vào mẻ, không nối vào thùng; test cũ BUG-088 giữ ý này). Vùng nguồn, lô NL, phiếu xuất chỉ đi ngược,
   nên không còn kéo lô và mẻ anh em. Test DB mới `DbIntegration_Should_NotPullSiblingBatches_When_TracingABatchBothWays`.
2. **Trang về sau đăng nhập:** vai không có `DASHBOARD_VIEW` mở `/admin/dashboard` thì tự chuyển sang `/admin/work-items` (Việc cần làm).
3. **MISA:** ẩn 3 mục MISA khỏi menu (`HIDDEN_MENU_HREFS`, ghi chú CONT-004, gỡ khi bỏ chặn). Nhóm Tích hợp còn Hàng đợi sự kiện.
   Cảnh báo **không sửa mã**: vào Cảnh báo → tab "Luật cảnh báo", đặt `MISA_SYNC_FAILED` ngừng (INACTIVE) và xác nhận 28 cảnh báo đang mở.
   Đây là thao tác ghi trên .99, cần phiên quản trị (toan) hoặc Toàn đồng ý.
4. **Người dùng & Vai trò:** chỉ gọi `/admin/roles` khi có `ROLE_VIEW`. Không có quyền thì ẩn tab Vai trò. Trang chi tiết người dùng làm
   giống vậy.
5. **Nhu cầu / MRP:** khung "Nhập bao bì" chỉ tải và hiện khi có `PACKAGING_INTAKE_VIEW`. Nút "Làm mới" cũng không gọi khi thiếu quyền.
7. **App xưởng:** màn đăng nhập đọc hàng đợi trên máy (nạp động). Câu "lệnh chưa gửi vẫn còn" chỉ hiện khi còn lệnh chưa ở trạng thái
   SYNCED. Đọc lỗi thì vẫn hiện.

Kiểm:
- Integration nhóm Trace, Genealogy, Recall: 399/400. Ca đỏ `ResidualClose_RejectsApprovedGovernanceOverride…` là luật duyệt thiếu vai,
  có sẵn, không đụng truy vết.
- admin-web vitest (menu, hệ thống, MRP, tổng quan, MISA, giới hạn dòng): 756/758. Hai ca đỏ có sẵn: `RolesTab` render không có
  QueryClient; chữ "Phát hành lô" trong `public-media.ts`, tệp của phiên khác.
- shopfloor vitest 39/39. Typecheck cả hai app sạch.
- Guard backend đỏ 5 ca, đều ở tệp người khác. `EfTraceService` 798/800 dòng.

## Lượt 2, 04/12 20:00–20:45 (bản `4d927714c`, chỉ đọc)

Đã làm:
- khanh 36 trang và lan 51 trang theo đúng menu của vai. Mỗi trang mở dòng đầu vào chi tiết rồi bấm lần lượt từng tab. Ghi lại lỗi API,
  lỗi JavaScript, chữ báo lỗi, gọi chậm hơn 3 s và gói nặng hơn 400 KB.
- dung mở 33 loại phiếu vận hành, mỗi loại vào phiếu đầu.
- 28 QR công khai trên trace.: đủ 28/28 hợp lệ, đủ 11 bước, có ảnh, không có chữ rác, không lộ nhà cung cấp hay giá. Trang chặn nhúng
  iframe (`frame-ancestors 'none'`).
- Thử giá trị lạ:
  - 86 API danh sách: dấu nháy, %, trang âm, cỡ trang 100.000, ngày sai.
  - 82 API chi tiết: mã không có, mã toàn số 0, chữ lạ, chuỗi 300 ký tự.
  - Kết quả: 0 lỗi 500. Máy chủ tự giới hạn 100 dòng mỗi trang.
- Nhật ký API .99 trong 4 giờ: 0 lỗi, 9 cảnh báo đều là từ chối quyền, không có lệnh nào quá 1,5 s.
- Tồn thành phẩm 23 SKU khớp: thực = khả dụng + giữ + chặn, và số bán được không vượt số khả dụng.

Lỗi mới (nặng trước):
9. **Ghép phiếu trên máy với 100 phiếu đầu.** Ba trang lấy cả loại phiếu rồi tự ghép trên trình duyệt. Trang xin 200, nhưng máy chủ chỉ
   trả tối đa 100.
   - Chi tiết lệnh SX ghép phiếu FRM-13 theo yêu cầu cấp (`ProductionOrderDetailPage.tsx:138`).
   - Phiếu xuất NL ghép FRM-14 (`MaterialIssuesPage.tsx:190`).
   - Nhu cầu/MRP ghép FRM-01 (`DemandMrpStockAlertPage.tsx:252`).
   Hiện có 28 FRM-13 nên chưa sai. Quá 100 phiếu (chừng 4 ngày nếu chạy 26 mẻ/ngày) thì bắt đầu sai:
   - Lệnh cũ báo sai "phải tạo phiếu chấp thuận NL", nên không bấm hoàn tất được.
   - Cột FRM-14 của phiếu xuất cũ bị trống.
   - Nhu cầu cũ hiện "chưa có PHIẾU 01" và bấm thì tạo lại.
   Ngoài ra, mở chi tiết một lệnh SX đang tải 28 phiếu, khoảng 9,7 MB (nén còn 1 MB).
   Cách sửa: API danh sách nhận nhiều mã nguồn (`sourceObjectIds`), trang chỉ xin phiếu của đúng các mã nó cần.
10. **API danh sách phiếu trả nguyên dữ liệu phiếu.** Mỗi dòng mang theo `fields` và `generatedFields`; một phiếu FRM-13 nặng 80–390 KB.
    Danh sách FRM-13 20 dòng tải 773 KB nén. Cách sửa: danh sách chỉ trả phần tóm tắt, phải soát hết chỗ đang đọc `fields` từ danh sách.
    Việc này lớn hơn mục 9.
11. **khanh, chi tiết nhà cung cấp:** khung "Tài khoản đăng nhập cổng NCC" gọi `/suppliers/{id}/users`, cần `supplier.user.read`, nên bị 403
    và hiện "Đã xảy ra lỗi". Cùng kiểu mục 4–5. Cách sửa: chỉ hiện khung khi có `supplier.user.read` hoặc `supplier.user.manage`.
12. Nhẹ: chi tiết lệnh SX, ô "Kho nguyên liệu" hiện mã `WH-20112026-000001` thay vì tên "Kho Bình Phú".

Ghi nhận, không phải lỗi mã:
- 28 lệnh SX và 28 lệnh công việc vẫn "Đang sản xuất". Lệnh SX chặn "lệnh công việc chưa hoàn tất"; lệnh công việc do sang hoàn tất trên app
  xưởng, mà app của sang báo "máy chưa ghép".
- "Việc cần làm" chỉ có ký, duyệt bằng chứng, phê duyệt, nên không nhắc ai việc này. Hồ sơ lệnh còn thiếu phiếu check-in / check-out nhân sự.
- "Không có quyền xem lệnh công việc" ở trang Thực thi công đoạn (khanh) là khoá cố ý từ UAT 17/11.

### Đã sửa mục 9–12 trong ops-core (commit `215703e0e`, push và lên .99 lúc 00:09 05/12)
- **9:** API `GET /admin/operational-forms` nhận thêm `sourceObjectIds` (lặp khoá, tối đa 100 mã, quá thì 422). Hook mới
  `useOperationalFormInstancesBySource` chia lô 50 mã. Chi tiết lệnh SX chỉ hỏi FRM-13 của yêu cầu cấp đã nhận; phiếu xuất NL hỏi FRM-14
  của phiếu trên trang và phiếu đang mở; Nhu cầu/MRP hỏi FRM-01 của nhu cầu, cảnh báo đang hiện và nhu cầu đang chọn.
- **10:** `view=summary` bỏ snapshot nguồn (`sourceSnapshot`, field `generated_source_snapshot`) khỏi từng dòng, vẫn bỏ bản chép
  phiếu trước như cũ. Mặc định giữ nguyên dữ liệu đầy đủ, chỉ hook mới và trang danh sách phiếu bật bản tóm tắt.
- **11:** khung "Tài khoản đăng nhập cổng NCC" chỉ hiện khi có `supplier.user.read` hoặc `supplier.user.manage`.
- **12:** ô "Kho nguyên liệu" lấy tên từ danh mục kho, dạng "Tên (mã)"; không có quyền xem kho thì giữ cách hiện cũ.
- Kiểm: test đơn vị backend 94/94; typecheck admin-web sạch; vitest các trang đã sửa và test tĩnh 1469/1477. 8 test đỏ: 2 do hook mới
  (đã sửa, chạy lại đạt), 6 nằm ở tệp người khác (work-items, public-media, nhãn kiểm toán `INVENTORY_CARTON_OPENED`, MAT-11), không
  do lượt này. OpenAPI và types admin-web, shopfloor-pwa sinh lại khớp (`api:client:check` đạt). Test tích hợp (DB thật) nhóm danh sách phiếu + luồng phiếu: 238/238 đạt.
- Kiểm lại trên cây đã gộp 3 nhánh chú Dũng (`158aca679`, gộp lúc 21:49 sau lượt test trên): OpenAPI không đổi, typecheck sạch, vitest
  chỉ còn đúng 6 test đỏ có sẵn; test đơn vị đủ 11.279 đạt, 5 đỏ có sẵn (3 đăng ký DI "Việc cần làm" từ 03/12, `BatchPlanPolicy`,
  bộ đọc cấu hình), không do bản sửa hay bản gộp.
- Lên .99 kéo theo bản gộp chú Dũng và migration đổi nhãn `ingredient_composition` (giữ bật/tắt). Sao lưu trước khi lên
  `ops-pilot-daily-20261204T170827Z-d7c11cbb.dump` (53.918.542 byte); 5 ảnh dựng từ `git archive`, ID khớp 5/5; `trien-khai.sh` rc=0;
  6 container healthy; health live/ready 200; log API 0 lỗi; outbox 4.443 ACKNOWLEDGED + 203 DISPATCHED (203 có từ 16:13).
- **Dò lại trên .99 (05/12, sau khi Toàn đăng nhập lại; dựng xong thì mọi phiên đều hết):** cả 4 mục ĐẠT.
  - API (lan): 20 phiếu FRM-13 bản đầy đủ 7.229 KB, bản tóm tắt 1.160 KB, không còn `sourceSnapshot`, vẫn có mã phiếu; lọc 3 mã (thêm 1 mã
    trùng) trả đúng 3 phiếu; 101 mã trả 422 `VALIDATION_FAILED`.
  - Chi tiết lệnh SX PO-04122026-000023 (lan): FRM-13 hỏi 1 mã, bản tóm tắt, 8 KB (trước khoảng 1 MB); ô kho "Kho Bình Phú (WH-20112026-000001)".
  - Phiếu xuất NL (lan): FRM-14 hỏi đúng 20 mã của trang, 164 KB, 20 dòng có liên kết phiếu 14, không lỗi.
  - Nhu cầu/MRP (lan): FRM-01 hỏi 18 mã, 16 KB, không lỗi.
  - Danh sách FRM-13 (lan): bản tóm tắt 65 KB nén (trước 773 KB), 20 dòng đủ mã phiếu, nguồn, trạng thái.
  - Chi tiết NCC (khanh): không còn khung tài khoản cổng NCC, không gọi `/users`, không còn "Đã xảy ra lỗi".

## Lượt 3, cổng nhà cung cấp (05/12, bản `215703e0e`, chỉ đọc)

Toàn đăng nhập tài khoản NCC Ba Vì Sạch (SUP-02122026-000003) ở hồ sơ Chrome toan: 3 phiếu nguyên liệu (đều "Nhân viên xác nhận thay NCC",
"Đã đóng"), 0 phiếu bao bì, 4 nguyên liệu được phép.

Sạch: danh sách và chi tiết phiếu (dòng hàng, mã lô NCC, diễn biến phiếu), trang bao bì trống hiện "Chưa có phiếu bao bì", không còn chữ
tiếng Anh. Cách ly: đọc phiếu NCC khác (RMR-03122026-000141) trả 403 `SUPPLIER_SCOPE_VIOLATION`, không lộ dữ liệu; danh sách không lẫn
phiếu NCC khác; gọi API quản trị bằng phiên NCC trả 401.

Lỗi mới:
13. **Ảnh bằng chứng do nhân viên tải không mở được trên cổng NCC.** Chi tiết và trang bằng chứng liệt kê ảnh "Ảnh hiện trường" (bên tải
    `COMPANY`), nhưng ảnh trả 404. API chi tiết NCC trả mọi bằng chứng (`RawMaterialMappings.ToSupplierDetail`, `Evidence = receipt.Evidences`),
    còn endpoint tải tệp cho NCC chỉ phục vụ bằng chứng do NCC tải (`EvidenceFileAccess.OpenSupplierRawReceiptEvidenceFileAsync`,
    `UploadedByParty == SUPPLIER`, có từ 22/05). Phản hồi thì đã lọc theo bên tạo hoặc `VisibleToSupplier`, bằng chứng thì chưa.
    Đề xuất mặc định: NCC chỉ thấy bằng chứng do NCC tải (khớp cổng tải tệp sẵn có), số bằng chứng ở danh sách đếm theo đó. Nếu muốn cho
    NCC xem ảnh tiếp nhận của công ty thì là luật nghiệp vụ, hỏi chú Dũng.
14. **Form tải bằng chứng vẫn hiện trên phiếu đã đóng.** Trang bằng chứng của phiếu "Đã đóng" vẫn cho chọn loại, tên, tệp; nút "Tải lên" chỉ
    chờ đủ trường (`SupplierEvidencePage.tsx` `canUpload` không xét `allowedActions`). Máy chủ chặn sau khi nhận hàng (`EnsureBeforeReceive`),
    nên NCC điền xong mới bị báo lỗi. Cách sửa: chỉ hiện form khi có `SUPPLIER_EVIDENCE_UPLOAD`, không thì ghi rõ phiếu đã khoá.
15. Nhẹ: cột và ô "Ngày khai báo" hiện "-" với phiếu nhân viên lập thay NCC (không có ngày khai báo).

Chưa thử ở cổng NCC: xác nhận, từ chối, phản hồi, tải bằng chứng (để khỏi đổi dữ liệu thật), đặt lại mật khẩu, chi tiết phiếu bao bì (NCC này
chưa có phiếu).

### Đã sửa mục 13–15 trong ops-core (05/12, Toàn "Sửa hết đi"; commit `d64bcf049`, push và lên .99 lúc 08:46)

Lên .99: sao lưu `ops-pilot-daily-20261205T014529Z-d90215d5.dump` (PASS), ID ảnh khớp 5/5, không migration mới, 4 container healthy,
health 200/200, log API 0 lỗi. Lùi: `trien-khai.sh 215703e0e2ba6a55d938ddd8c8212ec808d42b98`.

Dò lại trên .99 (Toàn đăng nhập lại NCC Ba Vì Sạch, hồ sơ toan): **cả 3 ĐẠT.**
- 13: 3 ảnh công ty tải trên 3 phiếu của NCC mở được, qua proxy và API đều 200 `image/jpeg` (115–127 KB); ảnh hiện thật trên trang
  bằng chứng và chi tiết (rộng 1024 px). Mã bằng chứng lạ trả 404. Chiều chặn NCC khác chưa dò lại trên .99 (phiên lan hết hạn), dựa vào test tích hợp.
- 14: trang bằng chứng phiếu "Đã đóng" không còn form, không có ô chọn tệp hay nút "Tải lên", hiện câu "Phiếu đã qua bước nhận hàng hoặc
  đã đóng nên không tải thêm bằng chứng."
- 15: danh sách 3 phiếu và ô "Ngày khai báo" ở chi tiết ghi "Công ty lập phiếu".
- Bên lề: đăng nhập tài khoản NCC ở trang Quản trị `/login` báo "Đăng nhập thành công nhưng không xác minh được phiên quản trị", câu báo
  dễ hiểu nhầm (nên chỉ sang `/supplier/login`); chặn quyền vẫn đúng (401 ở `/admin/auth/me`).
  **Đã sửa (Toàn "Sửa câu báo"; commit `b35d2a37d`, push và lên .99 lúc 09:55):** đăng nhập trả vai trò `R-SUPPLIER` mà xác minh phiên quản trị hỏng ⇒ báo
  "Đây là tài khoản nhà cung cấp, không dùng được ở trang quản trị…" kèm liên kết "Mở cổng nhà cung cấp" (`AuthProvider.tsx`, `LoginPage.tsx`,
  hằng ở `lib/auth/routes.ts`); tài khoản khác giữ câu cũ. Test `useAuth.test.ts` thêm 1 ca; vitest auth + static guards 1178 qua, 6 đỏ có sẵn; typecheck qua.
  Không đổi máy chủ: đăng nhập quản trị vẫn cấp phiên cho tài khoản NCC rồi mọi API quản trị trả 401 (muốn chặn từ bước đăng nhập là việc phân quyền, mức Nguy hiểm).

- **13, đổi hướng so với đề xuất trên:** tra lại thì kịch bản UAT-SUP-036 đòi NCC thấy cả bằng chứng công ty tải trên phiếu của mình, nên
  không giấu mà **cho NCC mở mọi bằng chứng trên phiếu của chính NCC đó**: bỏ điều kiện `UploadedByParty == SUPPLIER` trong
  `EvidenceFileAccess.OpenSupplierRawReceiptEvidenceFileAsync`; chặn khác NCC giữ nguyên (`SupplierId` phiếu phải bằng NCC của phiên, không thì 403).
  Test tích hợp mới `Workflow_Should_SupplierOpensCompanyUploadedEvidenceOnOwnReceiptOnly_When_Executed` (NCC A mở được 200, NCC B 403).
  Muốn giấu ảnh công ty với NCC thì là luật nghiệp vụ, hỏi chú Dũng.
- **14:** `SupplierEvidencePage.tsx` chỉ hiện form và nút "Tải lên" khi phiếu còn `SUPPLIER_EVIDENCE_UPLOAD`; không thì ghi "Phiếu đã qua bước
  nhận hàng hoặc đã đóng nên không tải thêm bằng chứng."
- **15:** phiếu công ty lập không có ngày khai báo thì cột và ô "Ngày khai báo" ghi "Công ty lập phiếu" (`declaredAtText` trong `screens/shared.tsx`).
- Kiểm: vitest cổng NCC + static guards 977 qua, 6 đỏ có sẵn (work-items, audit, MAT-11, tiếng Việt, wp27, wp28), không dính tệp sửa; typecheck rc=0;
  thêm 2 test giao diện (phiếu khoá không có form; "Công ty lập phiếu"). Tích hợp `SupplierCollaborationWorkflowIntegrationTests` 10/10 (DB thật).
  Governance `EvidenceFileEndpointStaticGuardTests` + `ArchitectureBoundaryGuardTests` 34/36, 2 đỏ có sẵn ở vùng work-items. Sheet M12-143 "Đang làm".

## Chưa thử
- Hồ sơ toan (quản trị) hết phiên ⇒ chưa dò các trang chỉ quản trị thấy (màn hình, tài khoản dịch vụ, nhật ký kiểm toán đủ quyền).
  Hồ sơ sang (ops.) cũng hết phiên.
- App xưởng của sang chưa ghép máy (cần toan cấp mã ghép ở Thiết bị di động), nên chưa thử thao tác trên app.
- Luồng ghi (thu hồi thử, điều chỉnh tồn, giữ hàng) không chạy để khỏi đụng tồn thật đang cấp cho bán hàng.
