# Bàn giao: nhập kho thật 18 SKU còn lại trên `.99` (dán vào phiên mới)

Soạn 03/12/2026 13:20 · phiên m12 fork-3 (A1 xong trọn) · dán nguyên khối dưới đây làm tin đầu của phiên mới.

---

Phiên này là luồng **m12** (M1–M2 Operational Core), mở tại `C:\Projects\Project Control`. Việc: làm tiếp **nhập kho thật 17 SKU sản xuất
+ kích hoạt bán C9** trên `.99` (ops.ginsengfood.vn) qua **Claude in Chrome**, đi trọn luồng nguyên liệu → sản xuất → nhập kho thành phẩm →
kích hoạt bán, **làm gộp theo lớp cho cả 18 SKU một lượt** (không đi từng SKU một như A1).

## Đọc trước (đọc đoạn cần, đừng đọc trọn tệp lớn)
1. `modules/m12/wp/NHAP-KHO-19-SKU.md`: §4 bảng số mẻ (theo tồn đích Phúc gửi 02/12), §5 mua nguyên liệu/bao bì, §6 chuỗi 26 bước một mẻ +
   ai làm/ai ký, §7 nội dung ghi như thật, phụ lục C (nhà cung cấp + lượng mua từng nguyên liệu).
2. `modules/m12/nhat-ky/2026-12-03.md`: A1 làm trọn từ 07:54 tới 13:15, ghi từng màn, từng nút, từng chỗ kẹt. Mẻ 2 (dòng 12:44 trở đi) là bản
   gọn nhất của bước 20–26. Bước 1–12 (kế hoạch, MRP, mua, nhận nguyên liệu/bao bì) ở nhật ký `modules/m12/nhat-ky/2026-12-02.md`.
3. Đuôi `modules/m12/QUYET_DINH.md` (mới nhất D-m12-183), để đánh số quyết định mới cho đúng.

## Tiến độ thật: xem `modules/m12/wp/NHAP-KHO-18-SKU-TIEN-DO.md` trước tiên
(03/12 14:22: XONG cho cả 17 SKU: DEM (bước 1), FRM-01 KHSX, FRM-02 BNCSX (lịch mẻ 1 04/12, mẻ 2 05/12, ca sáng), FRM-03 CTSX, đều
ĐÃ XÁC NHẬN, số `-20261203-000001…017` theo thứ tự A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8.
**18:00: BƯỚC 1–7 XONG CẢ 17 SKU** (FRM-01…08 đều ĐÃ XÁC NHẬN; cách làm từng phiếu ở đầu bảng tiến độ). **Làm tiếp từ bước 8** (L nhận nguyên liệu) và bước 12 (D tạo phiếu nhập bao bì). Phần dưới là
ghi chú cũ về FRM-04, giữ để tham khảo: **Làm tiếp từ FRM-04**
MRP-20261203-000001…017 (`/admin/forms/mrp-run`, nháp tự sinh, đã có 30 dòng nguyên liệu, 0 dòng bao bì). Mỗi phiếu bấm "Đề nghị bao bì của
đợt" (bấm bằng `computer` theo ref) → hộp thoại "Đề nghị bao bì cho mẻ chạy thử": Vật tư bao bì (ô tìm), Cấp bao bì (Gói/túi…), Số lượng,
Đơn vị đo (ô tìm), "Thêm dòng", Ghi chú → "Tạo đề nghị". 3 dòng mỗi SKU: `B1-<SKU>-FILM` = ⌈7.200 × số mẻ × 1,03⌉ gói (1 mẻ 7.416, 2 mẻ 14.832);
`B2-<SKU>-BOX` = 1.800 × số mẻ + 2 hộp (1.802 / 3.602); `B2-<SKU>-CARTON` = 180 × số mẻ + 1 thùng (181 / 361). Rồi lưu, gửi, ký FRM-04 →
FRM-05 "Cần mua bổ sung" → FRM-06/07/08 như A1 (nhật ký 02/12 dòng 13:00). Cách chạy vòng lặp JS nền: xem đầu bảng tiến độ.)

## Hiện trạng
- **A1 xong:** 2 mẻ, 3.600 hộp có thể bán (13:05 03/12). Dữ liệu nền xong hết: ca, vị trí kho, 10 nhà cung cấp, 110 liên kết nhà cung cấp –
  vật tư, vùng trồng + nguồn gốc sâm, 38 mẫu in hộp/thùng, 19 thương phẩm thùng = 10 hộp/thùng.
- **Còn lại:** 17 SKU = **26 mẻ**. Hai mẻ: A2, A4, B1, B3, B4, B6, C1, C2, C6. Một mẻ: A3, B2, B5, C3, C4, C5, C7, C8. **C9 không sản xuất**,
  chỉ kích hoạt bán (tồn 0 = hết hàng). Mỗi mẻ 195 kg gạo ⇒ khoảng 7.200 gói / 1.800 hộp / 180 thùng.
- **D-m12-183:** tồn bán được = đúng số nhập kho. Không giữ hàng nội bộ, không điều chỉnh giảm về số Phúc.

## Tài khoản và Chrome (KHÔNG BAO GIỜ gõ mật khẩu)
- 5 hồ sơ Chrome, mỗi hồ sơ đăng nhập sẵn một tài khoản ops: T = toan.nq (quản trị), D = dung.ptn (chú Dũng: Trưởng ngày + R-QC-PROD/RAW),
  K = khanh.nk (KCS/QA), L = lan.vnm (kế toán kho, KHÔNG tải bằng chứng), S = sang.pv (xưởng, đóng gói, in; KHÔNG lập phiếu, KHÔNG tải bằng chứng).
- Hồ sơ hiện ra là "Browser 1..5". Đầu phiên: `list_connected_browsers` → `select_browser` từng cái → mở ops → đọc
  `document.querySelector('[aria-label="Mở tài khoản"]').textContent` để biết tài khoản nào (ánh xạ 03/12: 1 = lan, 2 = khanh, 3 = dung,
  4 = sang, 5 = toan; deviceId đổi thì dò lại).
- Lựa chọn trình duyệt hay tự quay về Browser 5. Trước MỖI thao tác: `select_browser`, rồi `tabs_context_mcp` (gọi riêng, không trong batch),
  rồi mới làm. Mọi lệnh JS kiểm tên tài khoản trước, sai thì dừng.
- Phiên ops hết hạn nếu một hồ sơ để không khoảng 30 phút (lan bị 12:25 03/12) ⇒ sẽ hiện trang `/login`. Khi đó dừng tài khoản đó, nhắn Toàn
  "đăng nhập lại hồ sơ X", làm việc của tài khoản khác trong lúc chờ. Không gõ mật khẩu, không bấm tự điền của Chrome.

## Cách làm gộp (đổi tài khoản ít nhất)
- Đi **theo lớp**: một bước của §6 làm cho TẤT CẢ mẻ đang tới bước đó bằng một tài khoản, xong mới đổi tài khoản. Ví dụ: S ghi Sơ chế 26 mẻ →
  D điền + tải ảnh/video 26 phiếu sơ chế → K duyệt + ký KCS 26 phiếu → D ký 26 phiếu → S ghi Chế biến 26 mẻ…
- Bước 1–12 (kế hoạch, FRM-01…08, nhận nguyên liệu theo nhà cung cấp, nhận bao bì): gom mọi SKU vào ít đợt nhất có thể. Thử trước xem màn
  "Tạo nhu cầu" / MRP có nhận nhiều SKU một đợt không; được thì một đợt MRP cho cả 17 SKU ⇒ phiếu nhận nguyên liệu theo nhà cung cấp, đỡ
  hàng trăm thao tác.
- **Giữ bảng tiến độ** `modules/m12/wp/NHAP-KHO-18-SKU-TIEN-DO.md`: mỗi mẻ một dòng (SKU, mẻ, PO, WO, BATCH, mã từng phiếu, bước đã xong).
  Cập nhật sau mỗi lớp. Ngữ cảnh sẽ bị nén nhiều lần, bảng này là chỗ nối lại. Nhật ký ngày `modules/m12/nhat-ky/<ngày>.md` ghi mỗi lớp một dòng.
- Video bằng chứng: không dùng video cá nhân. Tự dựng bằng ffmpeg từ ảnh nguyên liệu `C:\Users\Administrator\Downloads\ingredients-pilot-19sku`
  (1280×720, 8–10 giây, khoảng 0,2 MB; mẫu A1 ở `modules/m12/ra-soat/nhap-kho-video/`, thư mục đã gitignore). Mỗi mẻ 4 video: sơ chế / chế biến /
  cấp đông / sấy thăng hoa. Viết một script dựng hết một lần. Ảnh hộp/gói: `C:\Users\Administrator\Downloads\anh-san-pham`.

## Bẫy đã gặp ở A1 (làm đúng ngay từ đầu)
- Tải bằng chứng: phải bấm "Cập nhật trường nhập/chọn" (vào chế độ sửa) mới hiện "+ Tải bằng chứng". Ô tên tự điền tên tệp ⇒ thay hẳn bằng
  tên thật. Video chọn loại "Video biểu mẫu" và kiểm giá trị chọn là FORM_VIDEO trước "Tải lên". Rồi "Gửi duyệt bằng chứng" → "Gửi xác nhận".
- Người tải bằng chứng không tự duyệt. Ký phiếu = "Xác nhận phiếu" → "Xác nhận và áp dụng".
- Ô chọn kiểu Radix: `click()` bằng JS không mở ⇒ dùng `computer` bấm theo ref, hoặc phát `pointerdown`. Có ô chọn có `<select>` ẩn đi kèm:
  đặt giá trị bằng setter gốc + sự kiện `change` là được.
- **KCS sau sấy và KCS thành phẩm:** K lập phiếu kiểm nghiệm ở `/admin/qc-release/inspections` + gửi; D bấm "Hoàn tất KCS". Phiếu FRM-29
  (sấy) chỉ chọn được kết luận sau khi KCS sau sấy đã hoàn tất. Hộp thoại KCS: chọn loại, đợi đủ dòng hạng mục rồi mới điền.
- **Đóng gói:** S tạo 3 lệnh (gói / hộp / thùng) → Bắt đầu → Hoàn tất → Tiêu hao bao bì. DG1 lập từ chi tiết lệnh Gói, "Gửi in cấp 1" chọn
  "Xếp hàng chờ máy in". Có hộp lỗi thì phải ghi lý do. S "Sinh QR" ở Sổ QR cho đơn vị HỘP trước khi lập DG2. DG2 lập từ chi tiết lệnh Hộp
  ("Lập phiếu theo dõi đóng gói cấp 2"), "Gửi in cấp 2", đầu vào ghi theo GÓI (7.200 → 1.800 hộp, hao hụt phải ra 0), gói lẻ lưu mẫu ghi 0.
  DG3 tự sinh sau DG2: kết luận chọn "Đạt — đã đóng thùng". QTM tự sinh sau DG3: mẫu KCS 0, huỷ 0 ⇒ "Khớp — chênh 0 gói" → "Đồng ý quyết toán"
  → D ký TN, L ký Kế toán kho.
- QCTP (FRM-20) lập từ nút trên DG3 đã xác nhận. KQCT lập từ trang lệnh sản xuất "Lập phiếu kết quả chạy thử": thực dùng = định mức, cảm quan
  mỗi tài khoản chấm dòng của mình. **Kết luận ghi tạm "Cần điều chỉnh – chạy lại"** kèm đề nghị chú chốt; "Đạt – đề nghị chốt chính thức" là
  việc chú Dũng quyết, không tự chọn.
- **In tem:** máy thử chưa có máy in ⇒ ở Hàng đợi in, mọi lệnh in của mẻ đánh dấu tay "Đã in" (mã lý do `MANUAL_NO_PRINTER`, lý do "Mẻ chạy
  thử — chưa đăng ký máy in, tem in/dán tay tại xưởng, đánh dấu tay để phát hành"). Đơn vị THÙNG cần lệnh in riêng: "Đưa vào hàng đợi in"
  → chọn đơn vị thùng → "Xếp hàng chờ máy in", rồi mới đánh dấu đã in. Thiếu là phát hành báo PRINT_JOB_MISSING.
- **Phát hành FRM-21:** D bấm "Lập phiếu phát hành mẻ" ở `/admin/qc-release/batches` → kết luận "Phát hành mẻ" + ghi chú + ảnh → gửi duyệt
  bằng chứng → gửi xác nhận. **K duyệt bằng chứng TRƯỚC** (chưa duyệt thì ký báo 409 RELEASE_REQUIRES_5_OF_5). **D ký Trưởng ngày TRƯỚC, K ký
  "Duyệt phát hành mẻ" SAU CÙNG**, vì người lập yêu cầu phát hành (D) không được ký chốt (422 APPROVAL_POLICY_VIOLATION). Phát hành còn cần
  QTM đã đủ hai chữ ký.
- **Nhập kho FRM-22:** L lập ở `/admin/warehouse/receipts/new`, **chỉ dòng đơn vị HỘP**. Không nhập thêm dòng thùng: kho tự quy đổi thùng ra
  hộp (D-m12-151), nhập cả hai là đếm đôi. "Mở phiếu nhập kho thành phẩm" → kết luận "Cho nhập kho". D tải ảnh + gửi; K duyệt + ký KCS;
  D ký TN; L ký Kế toán kho sau cùng (lúc đó mới ghi tăng sổ kho).
- **Kích hoạt bán** (`/admin/sellable` → chọn SKU → "Tạo kích hoạt", bằng D): trạng thái "Đã kích hoạt", bật đủ 8 mục sẵn sàng, mã chủ sở hữu
  `QD-KH-0212-<mã ngắn>`, mã bằng chứng `HS-CL-0212-<mã ngắn>`, người kiểm toán `khanh.nk`. Rồi chọn đơn vị "hộp" → "Chạy kiểm tra" ⇒ phải ra
  "Có thể bán". C9 cũng kích hoạt.
- Cảnh báo "Đồng bộ MISA bị lỗi" sau mỗi FRM-14 là do máy thử chưa nối MISA: ghi nhận, không đụng.
- Lệnh JS trả chữ có `= & ?` hoặc URL hay bị chặn "Cookie/query string data" ⇒ lọc các ký tự đó khỏi kết quả trước khi trả.

## Thêm sau khi nhập kho mỗi SKU (fork 2, 03/12 15:15)
Muốn quét QR hộp ra trang công khai: toan.nq tạo + duyệt một bản "Nội dung công khai" của SKU (`/admin/traceability/public-preview`, tab
"Nội dung công khai"; A1 đã có v2), rồi bật truy xuất công khai từng QR hộp ở Sổ QR (người bật khác người sinh/in QR). Mô tả KHÔNG ghi địa danh
vùng sâm (dữ liệu nguồn gốc lô đang là Biển Thạnh Phú, Vĩnh Long, không phải Măng Đen).

## Luật giữ
- Thư mục Project Control là repo git CÔNG KHAI: không ghi mật khẩu, số điện thoại, dữ liệu khách vào sổ.
- Dữ liệu ghi như thật, không chữ "mẫu/test/thử nghiệm" (sẽ dọn trước khi công khai, §9).
- Câu hỏi luật nghiệp vụ (kết luận chạy thử, ai ký, trần số…) dành cho chú Dũng; phạm vi, mốc dành cho Toàn; kỹ thuật thì tự chọn rồi ghi.
- Không commit nếu Toàn chưa bảo; commit thì theo đường dẫn. Không push, không deploy, không đổi cờ.
- Xong mỗi SKU: tồn bán được đã đổi thì nhắn phiên m12 gốc một dòng kèm giờ (theo dõi webhook tồn kho M12 → M3).
  **Xong cả 18 SKU: báo phiên m34 một dòng** (wp §8 bước 7).

Bắt đầu: dò 5 hồ sơ Chrome, lập bảng tiến độ, trình Toàn kế hoạch lớp (thứ tự lớp + ước lượng số lần đổi tài khoản) rồi làm luôn, không chờ duyệt.
