# WP-TRUY-XUAT-DOT-3 — trang truy xuất: thêm công đoạn, ảnh thu nhỏ, giới hạn tần suất, thiết kế lại

Lập 03/12/2026 · phiên m12 fork 2 · Toàn 03/12: "làm tiếp 1 2 3, đồng thời thiết kế lại giao diện của trang trace … quá xấu … album ảnh …
thêm thử video … croll ngang rất là xưa … hiện đại sang trọng hơn … bố trí lại layout … các ảnh thì cứ show ra hết … ảnh nhỏ khi click vào ra popup
… bấm sang trái sang phải … màu sắc". Repo `C:\Projects\ginsengfood-ops-core`, nhánh `main`, đang chạy `.99` bản `d7bab4354`. Mức kiểm: Thường.
Trước đó: `WP-TRUY-XUAT-DAY-DU.md` (commit 32849edc9, 554b71ad5, d7bab4354).

## Hợp đồng chung (cả hai coder theo đúng, không tự đổi)
- **Công đoạn**: mở rộng danh sách công đoạn có ảnh + dòng thời gian, theo thứ tự xưởng:
  `PREPROCESSING` Sơ chế · `COOKING` Chế biến · `FREEZING` Cấp đông · `FREEZE_DRYING` Sấy thăng hoa · `PACKING_SACHET` Đóng gói ·
  `PACKING_BOX` Đóng hộp · `CARTONING` Đóng thùng · `LABEL_PRINTING` In tem · `FG_QC` Kiểm tra thành phẩm · `BATCH_RELEASE` Phát hành lô ·
  `FG_RECEIPT` Nhập kho thành phẩm. DTO công khai giữ nguyên hình dạng: `productionStageMedia [{stageName, media[]}]` và hành trình
  (`productionJourney` tên + ngày) — chỉ thêm phần tử.
- **Ảnh thu nhỏ**: API công khai `GET /api/v1/public/trace-media/{id}?variant=thumb|medium` (bỏ trống = bản gốc). thumb ≈ 480px cạnh dài,
  medium ≈ 1280px, WebP; video không có biến thể (bỏ qua variant). Route trang `GET /trace-media/{id}?v=thumb|medium` chuyển tiếp đúng tham số.
  Biến thể sinh lúc tải lên, và có lệnh/endpoint admin chạy bù cho ảnh đã có (132 ảnh trên `.99`).
- **Giới hạn tần suất**: ở route `/trace-media/[id]` của app public-trace (API chỉ thấy một IP là container public-trace), theo IP khách
  lấy từ `X-Forwarded-For` (Caddy đặt `{client_ip}`), token bucket trong bộ nhớ, ví dụ 120 yêu cầu/phút/IP, quá thì 429 + `Retry-After`;
  ghi `shortcut:` vì một tiến trình, nhiều bản chạy thì phải dời ra Caddy/Redis.

## Coder 1 — máy chủ (`services/`, `db/`, `packages/api-contracts`, `tests/backend`, sinh lại OpenAPI + types 3 app)
1. Thêm 7 công đoạn mới vào `OpPublicMedia` (stage codes + tên tiếng Việt) và vào hành trình sản xuất: ngày lấy từ dữ liệu thật của lô
   (DG1 xác nhận → Đóng gói; DG2 → Đóng hộp; DG3 → Đóng thùng; lệnh in đã in/đánh dấu đã in → In tem; KCS thành phẩm đạt → Kiểm tra thành phẩm;
   phát hành đã duyệt → Phát hành lô; phiếu nhập kho thành phẩm xác nhận → Nhập kho thành phẩm). Thiếu dữ liệu thì bỏ bước đó, không bịa ngày.
2. Ảnh thu nhỏ: sinh 2 biến thể WebP khi tải ảnh lên (giữ tỉ lệ, không phóng to), lưu cùng kho tệp; API công khai + API xem trước admin nhận
   `variant`; endpoint admin chạy bù biến thể cho ảnh cũ (idempotent). Thư viện ảnh: ưu tiên thứ đã có trong solution; nếu phải thêm thì
   chọn giấy phép MIT/Apache (vd SkiaSharp), ghi lý do.
3. Test lọc + OpenAPI export + gen types 3 app + `verify-openapi-client-sync` + `sync-api-doc-catalog`.

## Coder 2 — giao diện (`apps/public-trace`, `apps/admin-web` phần danh sách công đoạn, `tests/frontend`)
1. **Thiết kế lại trang truy xuất** (dùng skill `ui-ux-pro-max` để lấy hướng dẫn thiết kế): hiện đại, sang trọng, nhiều khoảng thở; bỏ hẳn
   cuộn ngang. Ảnh **hiện hết** dạng lưới/bento co giãn (ảnh nhỏ dùng `?v=thumb`), bấm vào mở **lightbox** toàn màn hình: ảnh `?v=medium`,
   nút trái/phải, phím ←/→/Esc, vuốt trên điện thoại, chú thích + nhãn "Ảnh minh hoạ", đếm "3/12", khoá cuộn nền, focus trap, đóng bằng
   nút/nền. Video: ô video có poster, phát trong lightbox (`controls playsInline preload="metadata"`). Bố cục lại toàn trang: đầu trang (ảnh
   sản phẩm lớn + tên + lô/NSX/HSD + trạng thái), "Từ vùng trồng" (ảnh lưới), "Thành phần" (tab 4 nhóm, lưới thẻ ảnh + % gọn đẹp),
   "Hành trình sản xuất" (dòng thời gian dọc 11 bước, mỗi bước ngày + ảnh nhỏ bấm mở lightbox), "Kiểm tra thành phẩm", "Hướng dẫn sử dụng".
   Bảng màu tinh tế lấy cảm hứng từ bao bì (navy sâu, vàng đồng, kem) nhưng sáng sủa, chữ dễ đọc, hỗ trợ chế độ tối; di động trước.
   Giữ mọi guard (CSP không style nội tuyến, không HTML thô, allowlist dữ liệu, trạng thái lỗi/thu hồi).
2. Route `/trace-media/[id]`: nhận `?v=thumb|medium`, chuyển `variant`, giới hạn tần suất như hợp đồng.
3. Admin: tab "Công đoạn" của màn Ảnh/video hiện đủ 11 công đoạn (lấy từ hằng sinh từ OpenAPI nếu có, không thì danh sách cứng theo hợp đồng).
4. Test: lightbox (mở/đóng, trái/phải, phím), lưới ảnh, route (`v`, 429), trang (mục ẩn khi trống). Typecheck + test 2 app.

## Sau khi xong (phiên chính)
Ghép, commit theo đường dẫn, xin Toàn lên `.99`; chạy bù ảnh thu nhỏ; tải 8 ảnh công đoạn mới (cho-phat-hanh→BATCH_RELEASE,
dong-goi-goi→PACKING_SACHET, dong-goi-hop→PACKING_BOX, dong-thung→CARTONING, in-tem + tem-thung→LABEL_PRINTING, nhap-kho-tp ×2→FG_RECEIPT);
tải thử 1–2 video (video trình chiếu đã dựng `modules/m12/ra-soat/nhap-kho-video/*.mp4`) để xem ô video.

## Kết quả (04/12 00:30, phiên chính)
- Commit ops-core `024455170` (62 tệp), đã push `main`. **Chưa lên `.99`** (chờ Toàn duyệt); `.99` vẫn chạy `d7bab4354`.
- Kiểm: integration Postgres thật 15/15 (PublicTraceFieldPolicyWp33P9, gồm test mới MediaVariants: PNG thật → WebP qua `?variant`,
  `PACKING_BOX` qua CHECK, migration Up/Down/Up) + 48/48 (in tem/QR/công khai); unit lọc của coder 67/67 + 1022/1022; typecheck 3 app sạch;
  public-trace 407/410 (3 đỏ cũ do `manifest.ts` + `pwa-icon.png/` dở của phiên khác); admin public-media 10/10.
- Ảnh chụp giao diện (dữ liệu mẫu, ngoài git): `modules/m12/ra-soat/2026-12-03-trace-dot3-anh/` (390px, 1280px, tối, lightbox, video).
- Lên `.99` khi duyệt: dựng ảnh từ `024455170` → `trien-khai.sh` (migration 20261203220000, chỉ mở rộng) → `POST /api/v1/admin/public-media/variants`
  tới khi `remaining = failed` → tải 8 ảnh công đoạn mới + 1–2 video thử → "Làm mới" 2 QR A1 (hành trình là ảnh chụp lúc làm mới) → kiểm
  bước Đóng gói/Đóng hộp/Đóng thùng có ngày (DG nối lệnh đóng gói qua mã chữ, cần nhìn trên lô thật). Đường lui: `trien-khai.sh d7bab4354…`.
- Lệch phiếu (chấp nhận): giới hạn tần suất dồn tối đa 240 (một lần mở trang ~50 ảnh); không đọc được IP khách thì không giới hạn.
- Chưa làm: chạy bù biến thể không ghi audit (dev/test); Caddy/Redis cho giới hạn khi chạy nhiều bản.
