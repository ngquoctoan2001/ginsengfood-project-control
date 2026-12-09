# Trạng thái: m12

Cập nhật 09/12/2026 10:1x. Phiên M1–M2 Operational Core. **Cổng bán thật M12–M3 chưa đạt.**
Sẵn sàng **53%** (chấm 07/12, chưa chấm lại). Chạy thật 30/11: ĐỎ (trễ, xưởng chưa nghiệm thu).
[Nhật ký 09/12](nhat-ky/2026-12-09.md) · [Đối chiếu quy tắc chú](ra-soat/2026-12-08-doi-chieu-quy-tac-chu-dung.md) (mục 8: sau sóng) · [Cổng QT](wp/WP-QT-CONG.md) · [Đường găng](SAN_SANG.md)

## Mốc dữ liệu 09/12 10:1x
- **Git:** ops-core `main` = `196453cd0`, `origin` = `bfe21aeb8` (phiên m12 kia push 07:41, D-m12-209). **9 commit chưa push** (`51d7893f2`…`196453cd0`: sửa sau cổng, dọn đỏ, bản đối chiếu, nợ nhẹ).
- **`.99` chạy `bfe21aeb8`** (pipeline .66 [#75](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/75), 7 migration 08–09/12, seed 01, 02, 18, 20, 21, 25 lúc 07:4x). Bản sửa sau cổng **chưa lên `.99`** (có migration `20261209083000`, seed 02 đổi).
- CI bộ đủ xanh .66 #46 `cf3c277ee` (08/12); lịch đêm .66 chưa tạo. Hồ sơ chú `quan-ly-he-thong` `3cd9287`; HO-SO dừng ở M12-QT-026.
- Tệp dở không thuộc sóng: icon PWA + manifest trang truy xuất (3 vitest public-trace đỏ vì chúng), sổ tuần Toàn.

## Sóng QT theo luật chú (D-m12-202/203/207/208) — XONG, cổng ĐẠT
- 14 gói XONG: RAO, NHAP, GIAVON, HOI, QR, THIETBI, MRP, PHIENBAN, NGUON, BS1, BS2, TAILIEU, CHOT, CONG. Migration mới: 20261208220000, 20261208233000, 20261209020000, 20261209030000, 20261209040000, 20261209060000, 20261209070000, 20261209083000.
- Cổng Nguy hiểm: V1–V3 tại `bfe21aeb8` ra 6 lỗi trung bình (người hoàn tất KCS thành phẩm tự đổi kết quả; luật chéo số vận hành chỉ kiểm một thời điểm; Down hai migration không rào; điều kiện QR túi chưa có test…) → sửa → **V4 tại `08b399267` ĐẠT cả 5 gói**, integration 426/426, đột biến 10/10. Nợ nhẹ (1)(3)(5) xong `a54db3e75`.
- Kiểm toàn bộ (CHOT B + C): build 0 lỗi; governance 1137/1137; unit 11673/11675 (2 ca đã sửa ở phần C); schema-smoke 452/452; vitest admin 7058/7058, app xưởng 1670/1670, public-trace 426/429; tsc 3 app và test 0.
- Chưa chạy: Up/Down/Up trên PostgreSQL thật ngoài Testcontainers; màn thật trên `.99` bằng tài khoản từng vai.
- Tự quyết đã ghi (D-m12-207/208): quyền khoá SKU và duyệt số vận hành seed chỉ R-BOD (gán chú trên màn Vai/Quyền); hoàn tất KCS phải trùng kết quả gửi; quản lý kinh doanh đọc tồn thành phẩm; mốc 48 giờ theo dòng đơn M3.

## Cần bạn quyết
- **m12.302** · Push 9 commit ops-core `main` (.66 + GitHub) ngay, hay chờ lượt push cuối ngày? Đề xuất: push ngay; push không kích pipeline (workflow chỉ chạy web/lịch). Trả lời: "ok m12.302".
- **m12.303** · Deploy bản sửa sau cổng lên `.99` (pipeline rút gọn, migration `20261209083000`, sao lưu trước, chạy lại seed 02)? Phiếu KCS thành phẩm đang chờ hoàn tất trên `.99` phải Trả lại rồi gửi lại. Đề xuất: có, sau m12.302. Trả lời: "ok m12.303".
- m12.300 (phiên kia) · cấp DASHBOARD_VIEW cho R-BOD/R-PLAN/R-SALES-MGR.

## Đang chờ
- **Toàn:** m12.297 gửi chú tệp `ra-soat/2026-12-08_luat-cho-duyet_chu-Dung.md` (18 tệp luật, 12 câu) kèm tin Zalo (bản nháp ở nhật ký 09/12); gán quyền khoá SKU + duyệt số vận hành cho tài khoản chú trên màn Vai/Quyền.
- **Chú Dũng:** duyệt 15 tệp luật CHỜ DUYỆT + 12 câu; P2 cao chiết; QĐ-1 tài khoản cổng NCC; HO-SO thêm ngoại lệ quản lý kinh doanh xem giá vốn.
- **Phúc** (qua hộp thư lead `hop-thu/lead-2026-12-09-m12-giu-hang-48-gio.md`): M3 giữ ≤ 24 giờ mỗi lượt, tổng 48 giờ tính từ lần giữ đầu; khoá SKU qua `/v1` cần `OwnerDecisionId`; lên M3 + U05/U06/U08/U10.
- **Lead** (`ginsengfood-contracts`): `inventory.v1.yaml` 7 ngày → 24/48 giờ, mã lý do trần tổng, loại sổ túi combo.
- **Xưởng / R&D:** số Pilot theo máy sấy, giới hạn cấp đông theo SKU × máy, GTIN, mẫu tem thùng/túi combo, quy trình chiết cao.

## Kho và nối M3
- Kho thành phẩm: 28 mẻ chạy thử, 41.200 hộp cháo / 18 mã bán được; 4 TPCN 3.380 hộp. M3 trên `.99` vẫn `d8fdd64b3e9`.
- Webhook M12 → M3 bật từ 03/12. Allowlist `/v1` còn `172.24.2.0/24`. [Hồ sơ nghiệm thu](ra-soat/2026-12-04-m12-m3-nghiem-thu.md)

## Dashboard, UI
- [WP-DASH-A](wp/WP-DASH-A.md) lên `.99` 09/12 (verifier ĐẠT); chưa xem bằng tài khoản (hồ sơ Chrome hết phiên ops). WP-UX123 UX1–UX3 xong code (D-m12-206), nằm trong `bfe21aeb8`.
- Còn: A10 thẻ việc app xưởng cần API thêm trường; dọn chỗ cũ gitlab.com 14/12; m12.292 nhập hotline/Zalo/mail trang truy xuất.

## Còn lại theo SAN_SANG
- Cổng bán M12–M3 — chờ Phúc lên M3. WP-NT2 tập huấn + nghiệm thu M12-010 (0/11, 0/3 chữ ký); 5 ca camera Android.
- WP-UAT-ME: 16 UI đạt, 1 UI lỗi, 7 API đạt, 19 API một phần, 16 bị chặn, 50 chưa chạy. WP-SO2: WP12g, WP24, WP27, WP30–33.

## Nợ đã biết (không chặn bản tối thiểu)
- `decimal?` của C# xuất ra openapi thành `number` (không null): kiểu sinh chặt hơn máy chủ; test ép kiểu ở 3 chỗ.
- Nhắc duyệt số vận hành quá 2 ngày chỉ hiện khi đọc chuông, chưa đẩy tin; ADMIN_FULL huỷ được phiếu combo nháp.
- QTM: duyệt hai lá bỏ kiểm tách người ở lá đầu (cổng vẫn chặn). Fixture còn COUNT/WEIGHT. 3 nợ S3, SEC-11, cổng 80/HSTS, quét image.
