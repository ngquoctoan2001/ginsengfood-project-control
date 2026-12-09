# Trạng thái: m12

Cập nhật 08/12/2026 21:4x. Phiên M1–M2 Operational Core. **Cổng bán thật M12–M3 chưa đạt.**
Sẵn sàng **53%** (chấm 07/12, chưa chấm lại). Chạy thật 30/11: ĐỎ (trễ, xưởng chưa nghiệm thu).
[Nhật ký 08/12](nhat-ky/2026-12-08.md) · [Đối chiếu quy tắc chú 08/12](ra-soat/2026-12-08-doi-chieu-quy-tac-chu-dung.md) · [Đường găng](SAN_SANG.md)

## Mốc dữ liệu 08/12 21:4x
- **Git:** ops-core `main` = `origin` = `3c543edeb` (08/12 16:25). Từ 07/12 thêm luật 08/12 `9ac20f9e3` và ba gói NSX, cảnh báo thu hồi, phiếu KQCT
  (`4a64cfe4b`, `2b1010481`, `88cb0f4d2`, `3c543edeb`). Tệp dở giữ nguyên: icon PWA trang truy xuất (D-m12-166), sổ tuần Toàn.
- **`.99` chạy `2352b16b4`** (07/12 21:26, deploy đầu tiên từ .66). Ba gói 08/12 **chưa deploy**.
- **CI bộ đủ XANH trên .66 #46 `cf3c277ee`** (08/12 03:49, 13/13 job). Lịch đêm trên .66 chưa tạo (API 403, form đã điền sẵn trong Chrome).
- Hồ sơ chú `quan-ly-he-thong` ở `3cd9287` (08/12 12:51). Sổ HO-SO dừng ở M12-QT-026 (05/12).

## Đối chiếu quy tắc chú 08/12 (D-m12-202)
- 90 dòng luật: 46 đủ, 23 một phần, 18 chưa, 3 chặn/lệch. Trái luật: KCS qua app và KCS nguyên liệu chỉ một người; hàng thu hồi trả về không vào cách ly.
- Toàn trả lời CD-1…29 lúc 21:3x. Đổi lớn:
  - Giữ hàng về **24 giờ mỗi lượt, 48 giờ tổng**, chỉnh trên màn (theo QT-CHUNG-016, thay 7 ngày). Phúc phải đổi mốc "Chờ lâu" ở M3.
  - Thêm công tắc tự bật QR, mặc định bật.
  - Số vận hành có phiên bản và người duyệt.
  - Phiếu thiết bị lên app xưởng.
  - Quản lý kinh doanh được xem giá vốn.
- Phiên tra lại hồ sơ chú, kể cả các bản Word chú sửa trên ổ chung, và đề xuất cho CD-3, 4, 11, 12, 14, 15, 16, 18, 21, 22 (mục 3b của bản đối chiếu). Chờ Toàn duyệt m12.296.
- Kế hoạch 3 sóng, 8 gói (mục 7): RAO, NHAP, HOI → QR, THIETBI → CAUHINH, NGUON, GIAVON. Luật đổi hoặc mới chỉ vận hành `.99` khi có dòng "Chú duyệt".
- Sổ chú cần máy chú sửa: GY-M12-001…008 code đã ở `main`; HO-SO thiếu 5 dòng luật 03–05/12; M12-QT-017 còn ±5%.

## Kho và nối M3
- Kho thành phẩm: 28 mẻ chạy thử, 41.200 hộp cháo / 18 mã bán được; C9 0 hộp; 4 TPCN 3.380 hộp.
- M3 trên `.99` vẫn `d8fdd64b3e9`. Phúc đưa bản M3 mới lên rồi ghép U05, U06, U08, U10. Bản chiếu website phía M3 lệch 23/23 mã (đọc 04/12).
  [Hồ sơ nghiệm thu](ra-soat/2026-12-04-m12-m3-nghiem-thu.md) · [WP-NKB](wp/WP-NKB.md)
- Webhook M12 → M3 bật từ 03/12 (D-m12-179). Allowlist `/v1` còn `172.24.2.0/24`, siết `/32` khi được duyệt.

## Dashboard mẫu A (D-m12-204)
- [WP-DASH-A](wp/WP-DASH-A.md) **ĐẠT** (verifier, đột biến 3/3): `da1924e8d` + `830fcb198`. Trang Tổng quan mới theo mẫu A, API `/dashboard/factory-overview`, khối tiền chỉ có khi giữ COST_FIGURE_VIEW. Sheet M12-171.
  Còn: openapi/types vào commit khi gói MRP commit; chưa deploy `.99` (m12.299); m12.300 cấp DASHBOARD_VIEW cho R-BOD/R-PLAN/R-SALES-MGR.

## Đang chờ
- **Toàn:** m12.296 (chạy sóng 1), m12.297 (gửi chú tệp luật + tin Zalo), m12.298 (chép bản đối chiếu vào ops-core); deploy ba gói 08/12 lên `.99`.
- **Chú Dũng:** dòng duyệt 3 luật 08/12 và các luật đổi theo D-m12-202; P2 cao chiết xuất; QĐ-1 tài khoản cổng NCC.
- **Phúc:** lên M3 + U05/U06/U08/U10; đổi mốc giữ đơn M3 theo 48 giờ; nhận trực + mail cảnh báo.
- **Xưởng / R&D:** số Pilot, GTIN, mẫu tem thùng và túi combo, mã máy, giới hạn kỹ thuật (E05, E07–E11), quy trình chiết cao.
- **Trưởng ngày:** xác nhận FRM-01 ca A1 `DEM-01012027-000001` (M12-145 Bị chặn). **Phúc/Tài:** lịch sử bán đã xác minh (TO-09, U12).

## UI và release 07/12
- Rà UI toàn diện tại `b569d24b6`: 13 Cao, 47 Vừa, 35 Thấp; UI1–UI6 xong phần mã, đã push. [Bản rà](ra-soat/2026-12-07-ra-soat-ui-toan-dien.md)
- WP-CI66 xong (D-m12-197): CI/CD chạy trên .66, runner `may-63-docker`, kho image `192.168.1.66:5050`.
- Seed 48 đã chạy trên `.99` (D-m12-196): 3 màn phiếu thiết bị + 3 mục menu Sản xuất.
- m12.292 · Cần người nhập hotline/Zalo/mail ở Cấu hình vận hành › Truy xuất công khai; chưa nhập thì khối liên hệ ẩn.
- 08/12–09/12 · Chip gợi ý ô lý do (`43c54cf5e`, D-m12-205) + WP-UX123 UX1–UX3 xong code (D-m12-206): app xưởng `1bcf49431`, `0774fa0ed` (sửa lỗi KCS sau sấy mặc định Đạt), admin `f452e41b4`, `a71bcfee2`, `d27e7b997`. Trọn bộ đã chạy, đỏ còn lại không thuộc gói. Chưa push, chưa xem trên trình duyệt.
- Còn: A10 thẻ việc app xưởng cần API thêm trường; HDSD + catalog UAT còn tên "Nhu cầu / MRP"; dọn chỗ cũ gitlab.com 14/12; ApiContract 84 phút.

## Còn lại theo SAN_SANG
- Cổng bán M12–M3 (đơn giữ thật + đối chiếu sổ) — chờ Phúc lên M3.
- WP-NT2 tập huấn + nghiệm thu M12-010 (0/11, 0/3 chữ ký) kèm mẻ chạy thử (D-m12-178); 5 ca camera Android.
- WP-UAT-ME: 16 UI đạt, 1 UI lỗi, 7 API đạt, 19 API một phần, 16 bị chặn, 50 chưa chạy. [WP-UAT-ME](wp/WP-UAT-ME.md)
- WP-SO2: còn WP12g, WP24, WP27, WP30–33 theo [WP-SO2](wp/WP-SO2.md).

## Nợ đã biết (không chặn bản tối thiểu)
- QTM: duyệt hai lá bỏ kiểm tách người ở lá đầu (cổng vẫn chặn); PRODUCTION thiếu F ⇒ không xét lệch; đề nghị ghi đè trùng băm làm mẻ kẹt.
- Fixture còn đơn vị COUNT/WEIGHT (DemandMrp, C37, ExternalFinishedGoods). Giám sát: nhóm sao lưu không tách bản deploy với bản đêm.
- 3 nợ S3 (D-m12-145), SEC-11, cổng 80/HSTS, quét image. TO-08 combo + TO-09 tồn mục tiêu vướng dữ liệu.
