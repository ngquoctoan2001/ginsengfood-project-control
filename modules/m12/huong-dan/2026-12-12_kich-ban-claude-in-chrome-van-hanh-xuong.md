# Kịch bản Claude in Chrome: chạy thử toàn bộ app xưởng trên .99 như vận hành thật

Soạn 12/12/2026 (phiên m12). Đích: `ops.ginsengfood.vn` (admin-web), `pwa.ginsengfood.vn` (PWA xưởng), `trace.ginsengfood.vn` (tra cứu công khai). Tất cả đang dev/test (D-lead-066), dữ liệu thử sẽ clean sau.

**Tệp này không chép lại từng bước.** Xương sống là bộ UAT A–Z trong repo ops-core: `docs/runbooks/release/07-10-12-35-uat-toan-he-thong-a-z-scenario.md`
(Phần 10 = 94 bước đi trọn một lô `UAT-E2E-001…094`; Phần 11 = các việc "hệ thống phải chặn"; Phần 1–9 = từng màn). Tệp này thêm bốn thứ bộ UAT chưa có:
chia lượt cho từng phiên Claude in Chrome, gắn từng lượt với đúng hồ sơ Chrome, danh sách dữ liệu giả phải nạp thêm, và các bẫy thao tác đã gặp hôm nay.

Chưa kiểm lại hôm nay: các bước sau khi lệnh được duyệt (cấp phát NL, 4 công đoạn, đóng gói, QC, phát hành, nhập kho TP, thu hồi). Chuỗi này đã chạy 28 mẻ trên .99 (có 28 QR, 28 phiếu nhập kho, 28 mẻ đã phát hành) nên chạy được; tên nút có thể đã lệch so với bản UAT 07/10, cứ theo màn thật và ghi lệch vào sổ kết quả.

## 1. Luật chạy

**An toàn (không có ngoại lệ):**
- Chỉ chạy trên .99. Mọi thứ tự tạo ghi chú hoặc tên bắt đầu bằng `UAT-1212` để lọc và dọn; không sửa, không xoá dữ liệu chính có sẵn (SKU, công thức, NCC, người dùng). Chỉ tạo mới; cần sửa thì sửa bản mình vừa tạo.
- **Không đụng:** 4 mã TPCN thật và tồn thật của chúng; đơn COD 621 và mọi giữ hàng của M3 (`op_inventory_allocation`); lệnh/lô không mang chữ UAT. SKU chạy thử chỉ lấy trong 19 mã cháo sâm.
- Không đăng nhập bằng mật khẩu, không dán mã phiên thiết bị hay token vào ô nào (kể cả khi được cho phép). Những chỗ cần đăng nhập thì Toàn tự làm: cổng NCC, PWA (đăng nhập + mã phiên thiết bị). Sau khi Toàn đăng nhập xong, Claude in Chrome thao tác tiếp bình thường.
- Không gọi MISA thật, máy in thật, nhắn/gọi khách, đổi cờ production, push/deploy. Khoá bán/thu hồi làm M3 thấy SKU hết bán: báo phiên m34 trước khi áp, và chỉ áp trên mẻ UAT.
- Mỗi lượt gồm việc của **một** hồ sơ Chrome. Hết việc của hồ sơ đó thì dừng, ghi sổ, báo Toàn đổi sang hồ sơ kế tiếp (Toàn không muốn bị hỏi đăng nhập lặp lại, nên xếp việc theo người để ít đổi nhất).

**Thao tác (bẫy đã gặp hôm nay, 12/12):**
1. Dùng `browser_batch`, mỗi lô 4–8 bước, chụp ảnh `scale 0.6`. Ảnh nhỏ 941×419, **toạ độ bấm là toạ độ gốc 1568×698** (nhân ảnh với 1/0,6). Vị trí nút trong ngăn chi tiết dịch theo độ dài chữ phía trên: luôn chụp lại trước khi bấm nút bấm một lần.
2. Ô chọn tuỳ biến: bấm ô, gõ vài chữ để lọc, `ArrowDown Enter`. Ô ngày: bấm, gõ `dd/mm/yyyy`, `Enter`. Không gõ phím cách khi không có ô nhập (nó cuộn trang). Nút "Tạo lệnh sản xuất" trong hộp tạo lệnh phải bấm bằng toạ độ, bấm bằng `ref` bị trượt.
3. Bằng chứng: tải bằng công cụ `file_upload` vào ô `File bằng chứng`, rồi nhập **Tên bằng chứng** (bắt buộc), rồi mới bấm Tải. Ảnh thử: một tệp PNG nhỏ có chữ "UAT-1212 KHONG PHAI CHUNG TU THAT".
4. Phiếu nhập NL mua ngoài: "Xác nhận hộ NCC" đòi có bằng chứng trước (`SUPPLIER_EVIDENCE_REQUIRED`); "Tiếp nhận" đòi chọn **vị trí kho** (chọn kho khô hoặc kho mát, đừng để Khu tiếp nhận: có vị trí là điều kiện để nguyên liệu được tính vào tồn cấp được); "Xử lý KCS → Chấp nhận" từng dòng đòi lô đã KCS trước (`RAW_MATERIAL_LOT_QC_NOT_PASSED`).
5. **KCS lô nguyên liệu bắt buộc hai người khác nhau**: người gửi ≠ người ký (trang `Lô nguyên liệu` → ngăn chi tiết → Gửi / Ký KCS; rồi "Đánh dấu sẵn sàng"). Gom nhiều lô cho người thứ nhất gửi một lượt, rồi đổi sang người thứ hai ký cả lượt. Phiếu vận hành thường chỉ đòi đúng vai ký (hôm nay Toàn ký PHIẾU 01–06 và 08, chú Dũng ký PHIẾU 07 và 11, đều một mình); chỗ UAT ghi "người khác duyệt" thì vẫn theo UAT.
6. **Nhập đúng mã nguyên liệu theo công thức**, không theo tên gần giống: "Rong biển" (`ING_RONG_BIEN`) khác "Rong biển kombu / wakame" (`ING_RONG_BIEN_KOMBU_WAKAME`); nhập nhầm thì cổng mở lệnh báo thiếu. Nguyên liệu chọn được bị giới hạn theo danh sách được phép của NCC: gõ tên để lọc.
7. Mẻ chạy thử không sinh dòng bao bì ở PHIẾU 05 nên nút lập phiếu 08 (mua bao bì) bị ẩn. Cách đi: ở PHIẾU 04 bấm "Đề nghị bao bì của đợt", rồi sinh phiếu 08 bằng chính chức năng của app: từ tab đang đăng nhập, `fetch POST /api/v1/admin/operational-forms/templates/PACKAGING_PURCHASE_REQUEST/resolve`, body `{"previousFormInstanceId":"<id PHIẾU 05>"}`, header `X-Idempotency-Key` (uuid mới), `X-CSRF-Token` (giá trị cookie `gf_admin_csrf`, không in ra). Mở phiếu 08 → nhập ngày cần, lượng, NCC → "Lưu quyết định mua bao bì" → kết luận "Yêu cầu mua bao bì" → Gửi xác nhận → Xác nhận. Sau đó: Phiếu nhập bao bì, quyết định dòng, **Nhận hàng vào kho**, **Chốt phiếu** (ra "Sẵn sàng đóng gói": đây mới là điều kiện để tạo lệnh).
8. Phiếu Lệnh sản xuất (PHIẾU 11) hiện "5/7 đạt" theo bản chụp lúc sinh phiếu và không tự cập nhật; hệ thống tính lại lúc xác nhận. Cứ chọn Ca + "Mở lệnh sản xuất", Gửi xác nhận, Xác nhận; không dựa vào con số 5/7 để dừng.
9. Gọi API từ trang chỉ để tạo dữ liệu thử cho nhanh và chỉ bằng đúng cơ chế của app (cookie phiên, CSRF). Chỉ GET khi kiểm. Mọi thứ khác đi bằng giao diện, vì mục tiêu là thử giao diện.

**Ghi kết quả:** mỗi bước một dòng trong sổ (mẫu §7): mã bước, hồ sơ, mã chứng từ thật sinh ra, Đạt / Lỗi / Bị chặn, một câu thấy gì. **Chỉ ghi Đạt khi thấy đủ mọi ý của "Kết quả mong đợi"**; thiếu bằng chứng thì Bị chặn, không suy ra Đạt. Lỗi ghi mức S1–S4 theo UAT 0.7 (S1 = lọt khoá cứng, sai tồn/truy xuất/chữ ký, lộ dữ liệu cấm). Bằng chứng ảnh để trong `modules/m12/ra-soat/uat-chrome-1212/` (đã loại khỏi git); sổ tóm tắt vào `modules/m12/nhat-ky/<ngày>.md`.

**Ba điểm tồn phải soi ở mọi lượt** (UAT 0.9): chỉ "Thực hiện xuất nguyên liệu" làm giảm tồn NL; chỉ "Nhập kho thành phẩm" (từ mẻ đã phát hành) làm tăng tồn TP; chỉ "Áp dụng" điều chỉnh đã duyệt mới ghi giảm. QC đạt, phát hành, gửi in, ký phiếu kế toán **không** được làm đổi số tồn. Đối chiếu bằng Sổ kho trước và sau từng bước.

## 2. Ai làm việc gì (5 hồ sơ Chrome)

| Hồ sơ | Vai trên .99 | Phụ trách trong kịch bản |
|---|---|---|
| Toàn | R-ADMIN, R-DEVOPS | Dữ liệu chính, cấu hình, người dùng/vai trò, ghi đè quyền, nhật ký kiểm toán, outbox, tài khoản dịch vụ, thiết bị xưởng; người gửi KCS lô |
| chú Dũng | R-OPS-MGR, R-PROD-MGR, R-RECALL-MGR, R-QA-REL (+ QC) | Kế hoạch (PHIẾU 01–07), ký "Trưởng ngày", mở lệnh, duyệt, thu hồi; người ký KCS lô thứ hai |
| Khánh | R-QC-RAW, R-QC-PROD, R-QA-REL, R-TRACE | KCS, QC thành phẩm, phát hành lô, truy xuất; người gửi KCS lô |
| Sang | R-PROD-OP, R-PACK-OP, R-PRINT-OP | Lệnh công việc, thực thi 4 công đoạn, đóng gói, in tem, PWA |
| Lan | R-ACC-INT, R-AUDITOR, R-WH-RAW, R-WH-FG | Kho NL và kho TP, nhập/xuất/nhận, điều chỉnh tồn, MISA (chế độ khô), kiểm toán chỉ đọc |

Ghép tên UAT cũ → người thật: `hai.tt`/`quan.dm`/`dat.lv` → chú Dũng; `trang.ntq`/`vinh.hq`/`huong.ltt`/`thao.pt`/`yen.tth` → Khánh; `tuan.pv`/`linh.vt`/`khoa.dq` → Sang; `nam.lh`/`mai.ntt`/`ngoc.btb`/`ha.ntn` → Lan; `admin`/`phuc.tm` → Toàn. Chỗ UAT đòi hai người khác nhau mà cả hai cùng quy về một người thật: người thứ hai là người còn lại có vai đó (KCS lô: Khánh gửi, chú Dũng ký, tương tự D-m12-180; hôm nay là Toàn gửi, chú Dũng ký). Chỗ vẫn không tìm được người thứ hai thì ghi Bị chặn kèm lý do, không dùng một người ký hai ô.

## 3. Hiện trạng .99 lúc 10:5x 12/12 (đọc DB, chỉ đọc)

- 23 SKU (19 cháo sâm + 4 TPCN), 121 nguyên liệu/bao bì, 10 NCC (10 tài khoản cổng NCC), 2 kho / 7 vị trí, 36 thiết bị, 4 ca, 42 trade item (38 hồ sơ GTIN), 20 vai, 16 người dùng.
- Đã đi trọn chuỗi 28 mẻ: 28 lệnh, 28 lệnh công việc, 28 QR, 84 lệnh đóng gói, 84 lệnh in, 28 phát hành, 28 phiếu nhập kho TP. **Tồn nguyên liệu lõi của cả 18 mã cháo sâm đã hết** (xem hướng dẫn tạo lệnh): mỗi mẻ mới phải nhập NL.
- **Chưa bao giờ chạy** (0 dòng): sự cố, hồ sơ thu hồi, khoá bán, phiếu bảo dưỡng/sửa chữa thiết bị, ghi đè quyền, phê duyệt, máy in đăng ký, phiên thiết bị PWA, ánh xạ MISA; vùng trồng và nguồn gốc mới có 1 dòng mỗi loại.
- 1 lệnh đã duyệt đang dùng cho Phúc kiểm M3: `PO-14122026-000003` (B1/CS/RM/ĐX), mốc 17/12 × 50 hộp. Toàn chưa chốt lệnh này huỷ hay chạy tiếp (câu m12.313).

## 4. Dữ liệu giả phải nạp thêm

| Thiếu | Bổ sung thế nào | Ai |
|---|---|---|
| Tồn NL cho mẻ mới | Nhập "tồn nền" một lần: mỗi NCC một phiếu nhập mua ngoài nhiều dòng (nút Thêm dòng), lượng lớn (ví dụ 20 kg mỗi NL cần cho 2–3 SKU), ghi chú `UAT-1212`. KCS hai người cho từng lô, rồi đánh dấu sẵn sàng. Một lần nạp đủ chạy nhiều mẻ | Lan nhập; Khánh gửi KCS; chú Dũng ký |
| Bao bì cấp gói/hộp/thùng | Đã có 54 lô đạt kiểm (đủ); riêng phiếu 08 đi đường API ở bẫy 7. Hộp/thùng in sẵn đòi trade item có artwork đã duyệt (`PACKAGING_ARTWORK_NOT_APPROVED`): kiểm trade item của SKU chạy trước | Toàn kiểm; Sang quét/nhận |
| Máy in | Chưa có máy nào: đăng ký một máy giả `PRN-UAT-01` ở màn tình trạng máy in để thử vòng đời hàng đợi in; "Đã in" thật là Bị chặn có chủ đích (máy in hoãn) | Toàn, Sang |
| Sự cố / thu hồi | Tạo trên mẻ UAT ở lượt L9 (đủ vòng: sự cố → hồ sơ → tác động → tạm giữ, khoá bán → thu về → xử lý → CAPA → đóng) | Khánh, chú Dũng, Lan |
| Phiếu bảo dưỡng, vệ sinh thiết bị | Tạo 3–4 phiếu thử trên thiết bị có sẵn (bảo dưỡng, sửa chữa, vệ sinh). Phiếu vệ sinh **gắn mẻ + công đoạn** chưa làm (M12-QT-027): đừng ghi lỗi chỗ đó | Sang, Toàn |
| Ghi đè quyền, phê duyệt | Tạo theo UAT 1.10–1.11 với hai tài khoản thật (người yêu cầu ≠ người duyệt) | Toàn + chú Dũng |
| Phiên thiết bị PWA | Toàn cấp ở màn Thiết bị xưởng; **Toàn tự** dán mã vào PWA và đăng nhập | Toàn |
| Cổng NCC | Toàn tự đăng nhập một tài khoản NCC ở cửa sổ riêng; không có thì ghi Bị chặn cả nhóm UAT 4.17–4.20 | Toàn |
| MISA | Máy chủ đang chặn route MISA (404, CONT-004), ánh xạ 0 dòng: bước bàn giao chỉ ghi chỉ báo, đồng bộ thật là Bị chặn có chủ đích | Lan |

## 5. Các lượt

Lô xuyên suốt dùng SKU `B1/CS/RM/ĐX`. Nếu Toàn chọn chạy tiếp lệnh `PO-14122026-000003` (m12.313) thì L2–L4 gần như đã xong; nếu không thì làm một lô mới theo UAT-E2E-008 trở đi, sau khi nạp tồn nền. Mỗi lượt tự đủ để một phiên Claude in Chrome làm trọn.

| Lượt | Hồ sơ | Việc (mã UAT) | Đạt khi |
|---|---|---|---|
| **L0** Quét menu và khung | từng hồ sơ một lần | Mở mọi mục của thanh bên (khoảng 60 mục, danh sách trong `apps/admin-web/src/lib/navigation/admin-menu.tsx`) và ghi: có hiện không, tải được không, lỗi console, nút nào bật/khoá. Đối chiếu ma trận vai × màn UAT 1.19. Thử mở thẳng đường dẫn một màn không có quyền, xem màn 403/404 (UAT 1.6) | Mọi màn trong quyền mở được, không lỗi console; màn ngoài quyền không hiện trong menu và mở thẳng thì bị chặn |
| **L1** Dữ liệu chính | Toàn | UAT Phần 2: UOM, kho + vị trí, lý do và cấu hình, tồn min/max B3, NCC (+ allowlist NL), danh mục NL/bao bì, vùng trồng + nguồn gốc (+ bằng chứng, vòng đời xác minh), thiết bị, bước sơ chế, ca, SKU, công thức (nháp, vòng đời bản), trade item/GTIN, điều kiện bán. Tạo bản thử mang tiền tố UAT; **màn cấu hình đổi được và có nhật ký đổi** (D-m12-177) | Tạo, sửa, đổi trạng thái đều được; nhật ký kiểm toán có dòng cho từng thay đổi |
| **L2** Kế hoạch → mua | chú Dũng (Toàn cũng ký được các phiếu kế hoạch) | E2E-008…015 (nhu cầu → PHIẾU 01–07). Bẫy 7 cho bao bì | Mỗi phiếu "Đã xác nhận", phiếu kế tiếp tự sinh; không sinh đơn mua; có cả nhánh thu hoạch Sâm Savigin |
| **L3** Nhập NL và bao bì | Lan (nhập) → Khánh (gửi KCS) → chú Dũng (ký KCS, sẵn sàng) | E2E-016…029. Gồm Xác nhận hộ NCC, Tiếp nhận có vị trí, Xử lý KCS từng dòng, Đóng phiếu, "Đánh dấu sẵn sàng", Phiếu nhập kho NL (3 vai ký), nhập bao bì (checklist, quét GTIN), tồn nền ở §4 | Lô "Sẵn sàng sản xuất"; tồn NL tăng đúng một lần (ký phiếu không tăng lần hai); lô bao bì có tồn khả dụng |
| **L4** Lệnh → cấp phát → xuất | chú Dũng, Sang, Lan | E2E-030…040. Tạo lệnh, Gửi duyệt, ký PHIẾU 11, phiếu kiểm tra thiết bị, lệnh công việc (1 lệnh = 1 mẻ), yêu cầu cấp, chấp thuận lô (2 chữ ký, FEFO), **thực hiện xuất NL**, phiếu kế toán xuất, nhận tại xưởng. Đặt mốc hàng cho bán hàng (nếu lệnh mới) | Lệnh "Đã duyệt"; tồn NL **chỉ** giảm ở "Thực hiện xuất", đúng một lần |
| **L5** Thực thi 4 công đoạn | Sang, chú Dũng, Khánh | E2E-041…049. Sơ chế → chế biến → cấp đông → sấy thăng hoa + QC sau sấy; chấm công vào/ra (qua PWA nếu Toàn mở được, không thì qua phiếu chấm công trên admin-web và ghi Bị chặn phần PWA) | Mỗi công đoạn hoàn thành mở khoá công đoạn sau; phiếu theo dõi "Đã xác nhận" |
| **L6** Đóng gói, QR, in | Sang, chú Dũng, Khánh | E2E-050…058. Lệnh Gói/Hộp/Thùng, tiêu hao bao bì theo lô, QR hộp, phiếu đóng gói cấp 1/2/3, hàng đợi in với máy giả | Tồn lô bao bì giảm đúng lượng tiêu hao; "Gửi in" không làm nhập kho; không tạo lệnh in trùng |
| **L7** QC → phát hành → nhập kho TP | Khánh, chú Dũng, Lan | E2E-059…068. QC thành phẩm (người tạo ≠ người hoàn tất), phát hành lô (bằng chứng duyệt độc lập; ký ô cuối sau), nhập kho TP, điều kiện bán. Làm cả bước chặn: nhập kho mẻ chưa phát hành (E2E-063) | Mẻ RELEASED; 1 thùng = 1 bút toán tăng, đúng một lần; điều kiện bán chuyển Đạt |
| **L8** Truy xuất | Khánh; tab ẩn danh cho khách | E2E-069…073. Tìm theo mẻ, phả hệ xuôi/ngược, xem trước công khai, khách quét QR ở `trace.` (không đăng nhập). Ctrl+F trang công khai tìm tên NCC, nhân sự, giá, lỗi QC, hao hụt, MISA: phải không có | Phả hệ không khoảng hở; trang công khai không lộ trường nội bộ |
| **L9** Thu hồi | chú Dũng (RECALL-MGR), Khánh, Lan | E2E-074…081, Phần 8.8–8.22. **Báo m34 trước** khi áp khoá bán | Mỗi giai đoạn đóng đúng thứ tự; người tạo không tự duyệt; khoá bán thắng điều kiện bán; trang công khai báo chưa công khai, không nêu lý do |
| **L10** Huỷ, điều chỉnh, giữ hàng, kế toán | Lan, chú Dũng, Khánh | E2E-082…088, Phần 7.9–7.15. Yêu cầu huỷ → duyệt → áp dụng ghi giảm; điều chỉnh tồn (tạo, duyệt, từ chối, áp dụng, đảo bút toán); giữ hàng **chỉ ở mẻ UAT** (không đụng giữ hàng M3); bàn giao MISA (khô); gói bằng chứng, kiểm thử khói | Tồn chỉ đổi ở "Áp dụng", đúng một lần |
| **L11** Đối soát cuối | Lan (AUDITOR), Toàn | E2E-089…094. Sổ cái NL, lô bao bì, sổ kho TP; nhật ký kiểm toán lọc theo ngày; Toàn vẹn kiểm toán; hồ sơ sản xuất của lệnh | Tồn cuối = nhập − xuất − ghi giảm ở cả ba kho; mọi thao tác ghi có dòng audit đúng người, đúng giờ |
| **L12** Hệ thống | Toàn + chú Dũng | UAT Phần 1: đổi mật khẩu tự phục vụ chỉ khi Toàn đồng ý (động tài khoản thật), người dùng & vai trò (gán/gỡ quyền trên **tài khoản thử**, không phải 5 tài khoản thật), đăng ký màn hình/menu, phê duyệt, ghi đè quyền, trung tâm cảnh báo, hàng đợi sự kiện (xem, thử lại), tài khoản dịch vụ (xem; không tạo khoá mới), thiết bị xưởng | Thao tác ghi đều có nhật ký; không làm mất quyền của 5 tài khoản thật |
| **L13** Cổng NCC và PWA | Toàn đăng nhập tay; Claude in Chrome thao tác tiếp | UAT 4.17–4.20 (NCC: xác nhận phiếu, tự khai báo, từ chối, cô lập dữ liệu giữa hai NCC); UAT Phần 9 (PWA: danh sách việc, quét, ngoại tuyến, xuất/nhận NL, ghi công đoạn, QC, đóng gói, khoá bán) | NCC chỉ thấy phiếu của mình; PWA và admin-web khớp số liệu từng phiếu |
| **L14** Thử phá | từng vai | UAT Phần 11 (65 việc cố tình làm sai): làm tồn sai, ký thiếu vai, bấm đúp gửi trùng, vượt quyền (mở thẳng URL của vai khác), mở lệnh khi thiếu NL/bao bì, nhập kho mẻ chưa phát hành | **Mọi thao tác phải bị chặn.** Lọt qua = S1, dừng lượt, ghi ngay |
| **L15** Hiển thị | Toàn | UAT Phần 12: màn hẹp (`resize_window` mobile/tablet), nền sáng/tối, bản in, mạng chậm, hết phiên | Không vỡ bố cục, không mất dữ liệu đã nhập |

Thứ tự gợi ý để ít đổi hồ sơ nhất: L0 (mỗi hồ sơ một lần, gộp với việc của lượt đang chạy) → L1 (Toàn) → nạp tồn nền (Lan, Khánh/chú Dũng ký) → L2 → L3 → L4 → L5 → L6 → L7 → L8 → L9 → L10 → L11 → L12 → L13 → L14 → L15. Lượt nào cần hai hồ sơ thì chia việc: hồ sơ thứ nhất làm hết phần của mình rồi dừng.

## 6. Lệnh mở đầu cho mỗi phiên Claude in Chrome (dán nguyên, điền chỗ trong ngoặc)

> Bạn chạy lượt **[Lx]** trong kịch bản `modules/m12/huong-dan/2026-12-12_kich-ban-claude-in-chrome-van-hanh-xuong.md` trên `ops.ginsengfood.vn` (dev/test). Đọc §1 (luật chạy) và dòng của lượt này ở §5 trước. Dùng hồ sơ Chrome **[tên]**; kiểm bằng "Mở tài khoản" đúng người rồi mới làm. Không đăng nhập bằng mật khẩu, không dán mã/token, không đụng dữ liệu không mang chữ `UAT-1212`. Chi tiết từng bước theo mã UAT **[mã]** trong bộ UAT A–Z. Ghi mỗi bước vào sổ kết quả: mã bước, mã chứng từ thật, Đạt/Lỗi/Bị chặn, một câu thấy gì; chỉ Đạt khi thấy đủ ý. Lỗi S1/S2 thì dừng và báo. Hết việc của hồ sơ này thì dừng, tóm tắt "đã làm / lỗi / Bị chặn / hồ sơ kế tiếp cần đổi".

## 7. Mẫu sổ kết quả

| Mã bước | Hồ sơ | Mã chứng từ thật | Kết quả (Đạt / Lỗi S1–S4 / Bị chặn) | Thấy gì, bằng chứng |
|---|---|---|---|---|
| UAT-E2E-0xx | | | | |

Kết thúc bộ chạy theo UAT 0.8: 100% Phần 10 Đạt (trừ máy in thật và MISA thật, ghi riêng), 100% Phần 11 Đạt, không còn lỗi S1/S2 mở.

## 8. Việc cần Toàn quyết

Trả lời dán sẵn nằm trong `TRANG_THAI.md` (m12.313 đến m12.315).
