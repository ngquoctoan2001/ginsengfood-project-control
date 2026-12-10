# Trạng thái: m12

Cập nhật 09/12/2026 14:30. Phiên M1–M2 Operational Core. **Cổng bán thật M12–M3 chưa đạt.**
Sẵn sàng **53%** (chấm lại 09/12 11:2x bằng `/ke-hoach`: không hạng mục nào đổi bậc). Chạy thật 30/11: ĐỎ (trễ, xưởng chưa nghiệm thu).
[Nhật ký 09/12](nhat-ky/2026-12-09.md) · [Đối chiếu quy tắc chú](ra-soat/2026-12-08-doi-chieu-quy-tac-chu-dung.md) (mục 8: sau sóng) · [Cổng QT](wp/WP-QT-CONG.md) · [Đường găng](SAN_SANG.md)

## Sóng 1 (D-m12-212, 09/12 chiều) — XONG code, chưa push, không CI
- **WP-HD48:** contracts `8ca4e92` (24 giờ/lượt, tổng 48 giờ từ lần giữ đầu, `TOTAL_HOLD_CAP_REACHED`, sổ kho có `FINISHED_GOODS_COMBO_BAG`); ops-core `622622237` trả mã mới, ghim submodule `8ca4e92`. Tệp gửi Phúc: [giữ hàng 24/48 giờ](ra-soat/2026-12-09_giu-hang-24-48-gio_Phuc.md).
- **WP-YC6 (6 mục sửa ngay của chú):** `7210473a6` YC-38 % theo gạo, YC-42 Tổng quan theo ngày/tuần/tháng/năm, YC-43 việc duyệt số vận hành quá hạn; `17edefa40` YC-02 danh mục dược liệu (khoá `source.cultivation_crops`), YC-04 m³ + kỳ ngày, YC-07 lô trồng trong truy vết (migration `20261209130000`, seed 01 đổi).
- **Rà hai nhánh chú 09/12 (D-m12-214, A):** giữ `main`, Toàn đóng hai MR kèm lý do ([rà](ra-soat/2026-12-09-ra-nhanh-chu-yc6.md)); `1d95fc5d5` lấy phần tốt của chú: % theo gạo ra số trên công thức chạy thử (A1 4,615%), KCS theo kỳ cả kỳ Ngày, nút lô trồng có tên cây + phụ đề, tìm Lô trồng, hiện m³, test DB thật. `26151026b` vá guard ghim + TypeSizeBudget.
- Giới hạn: người không có quyền xem cấu hình thấy danh mục cây mặc định (máy chủ vẫn chặn theo cấu hình thật); `.99` chưa có đơn vị m3 tới khi lên bản và chạy lại seed 01.

## Mốc dữ liệu 09/12 14:30
- **Git (14:4x):** ops-core `origin/main` = `24a5a16aa` (.66 + GitHub khớp; gồm 5 commit sóng 1 + docs QĐ-6 của phiên fork). contracts `origin/main` = `339af49` (.66 + GitHub, gồm `8ca4e92`); cục bộ còn `52a95e1` của phiên fork, push một lần khi QĐ-6 xong. Push không chạy pipeline (chỉ web/lịch); `.99` vẫn `196453cd0`, lên bản một lần khi xong hết.
- **`.99` chạy `196453cd0`** (09/12 11:00, pipeline .66 [#77](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/77) rút gọn: build-images 1344 s, database-runtime 665 s, deploy-99 95 s; 4 container healthy, migration `20261209083000` đã áp, `factory-overview` 401). Seed 02 chạy lại 11:0x: R-SALES-MGR đủ 3 quyền đọc (cấp quyền ACTIVE 984 → 985, lượt 2 không đổi). Không có phiếu KCS nào đang chờ trên `.99`.
- CI bộ đủ xanh .66 #46 `cf3c277ee` (08/12); lịch đêm .66 chưa tạo. Hồ sơ chú `quan-ly-he-thong` `3cd9287`; HO-SO dừng ở M12-QT-026.
- Tệp dở không thuộc sóng: icon PWA + manifest trang truy xuất (3 vitest public-trace đỏ vì chúng), sổ tuần Toàn.

## Sóng QT theo luật chú (D-m12-202/203/207/208) — XONG, cổng ĐẠT
- 14 gói XONG: RAO, NHAP, GIAVON, HOI, QR, THIETBI, MRP, PHIENBAN, NGUON, BS1, BS2, TAILIEU, CHOT, CONG. Migration mới: 20261208220000, 20261208233000, 20261209020000, 20261209030000, 20261209040000, 20261209060000, 20261209070000, 20261209083000.
- Cổng Nguy hiểm: V1–V3 tại `bfe21aeb8` ra 6 lỗi trung bình (người hoàn tất KCS thành phẩm tự đổi kết quả; luật chéo số vận hành chỉ kiểm một thời điểm; Down hai migration không rào; điều kiện QR túi chưa có test…) → sửa → **V4 tại `08b399267` ĐẠT cả 5 gói**, integration 426/426, đột biến 10/10. Nợ nhẹ (1)(3)(5) xong `a54db3e75`.
- Kiểm toàn bộ (CHOT B + C): build 0 lỗi; governance 1137/1137; unit 11673/11675 (2 ca đã sửa ở phần C); schema-smoke 452/452; vitest admin 7058/7058, app xưởng 1670/1670, public-trace 426/429; tsc 3 app và test 0.
- Chưa chạy: Up/Down/Up trên PostgreSQL thật ngoài Testcontainers; màn thật trên `.99` bằng tài khoản từng vai.
- Tự quyết đã ghi (D-m12-207/208): quyền khoá SKU và duyệt số vận hành seed chỉ R-BOD (gán chú trên màn Vai/Quyền); hoàn tất KCS phải trùng kết quả gửi; quản lý kinh doanh đọc tồn thành phẩm; mốc 48 giờ theo dòng đơn M3.

## Cần bạn quyết
- m12.300 (phiên kia) · cấp DASHBOARD_VIEW cho R-BOD/R-PLAN/R-SALES-MGR.
- m12.304 · 18 tệp luật chưa chú duyệt mà mã đã lên `.99` (trái D-m12-203): A giữ bản, báo xưởng chưa dùng các màn luật mới tới khi chú duyệt (đề xuất) · B tắt quyền các màn đó · C lùi bản.
- m12.305 · đọc `.99` chỉ đọc: log API có 422 giữ hàng từ 11:00 không (M3 đặt PT26H, M12 nay trần 24 giờ).
- m12.306 · bộ đủ CI + lịch đêm .66: Toàn hoãn tới khi xong hết việc (D-m12-212).

## Đang chờ
- **QĐ-6 mốc hàng theo SKU (D-m12-213/215) — XONG code, chưa push:** contracts `339af49`+`52a95e1` (`GET /v1/skus/{skuId}/production-availability`); ops-core `24a5a16aa` luật, `153a9c2ad` mốc theo lệnh + màn + quyền `PRODUCTION_AVAILABILITY_MILESTONE_SET` + migration `20261209150000`, `94ee7bb7d` luật Toàn chốt; `107780dd6` sửa 2 kiểm tĩnh dashboard. Test lọc + governance xanh. Chờ Toàn: push contracts `52a95e1` rồi ops-core, lên .99 (migration + seed 02). Tệp gửi Phúc/Tài: [mốc hàng theo SKU](ra-soat/2026-12-09_moc-hang-theo-sku_Phuc-Tai.md).
- **Toàn:** đóng hai MR `chudung/m12-09122026-*` trên .66, dán lý do trong tệp rà.
- **Toàn:** m12.297 gửi chú tệp `ra-soat/2026-12-08_luat-cho-duyet_chu-Dung.md` (18 tệp luật, 12 câu) kèm tin Zalo (bản nháp ở nhật ký 09/12); gán quyền khoá SKU + duyệt số vận hành cho tài khoản chú trên màn Vai/Quyền.
- **Chú Dũng:** duyệt 15 tệp luật CHỜ DUYỆT + 12 câu; P2 cao chiết; QĐ-1 tài khoản cổng NCC; HO-SO thêm ngoại lệ quản lý kinh doanh xem giá vốn.
- **Toàn → Phúc:** gửi tin + [tệp giữ hàng 24/48 giờ](ra-soat/2026-12-09_giu-hang-24-48-gio_Phuc.md) (hạ hạn giữ ≤ 23 giờ 50 phút, xử lý `TOTAL_HOLD_CAP_REACHED`, nhắc giờ 24/đỏ giờ 40 làm cấu hình, ID phân bổ khi chạy thử); lên M3 + U05/U06/U08/U10.
- **Xưởng / R&D:** số Pilot theo máy sấy, giới hạn cấp đông theo SKU × máy, GTIN, mẫu tem thùng/túi combo, quy trình chiết cao.

## Kho và nối M3
- Kho thành phẩm: 28 mẻ chạy thử, 41.200 hộp cháo / 18 mã bán được; 4 TPCN 3.380 hộp. M3 trên `.99`: sổ ghi `d8fdd64b3e9` (đọc 07/12 07:43), nhiều khả năng đã `de1f7ae1d` (M3-025); Phúc tự chạy A1 giữ → huỷ 07/12, thiếu ID.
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
