# Trạng thái: m12
**23/12/2026 07:5x · Rà cách chia nhóm nguyên liệu, chỉ đọc** ([báo cáo](ra-soat/2026-12-23-ra-soat-nhom-nguyen-lieu.md)). Các số khác bên dưới là của 22/12.
**22/12/2026 10:4x · Rà toàn bộ M1–M2 (chỉ đọc, chưa chạy build/test).** Nội dung cũ của tệp này xem lịch sử git trước 22/12 và [nhật ký](nhat-ky/).

## Mức sẵn sàng
- **58,1/100** theo điểm chính thức của chú (báo cáo 21/12), ngưỡng 85. Xây dựng 43,1/50 · máy thử 15/20 · chủ hệ thống thử 0/15 · nghiệm thu thật 0/15.
- **53%** theo thang nội bộ H1–H10. Rà lại điều kiện từng hạng mục 22/12: chưa hạng mục nào đủ căn cứ lên bậc.
- Làm hết phần mã và máy thử thì tối đa 70. Muốn tới 85 bắt buộc có phần chú thử. **Chưa đủ điều kiện mở bán.**
- Tiến độ quy trình (không phải % sẵn sàng): Sheet 232 dòng, 111 Hoàn thành, 61 Chờ review, 36 Đang làm, 11 Chưa bắt đầu, 8 Bị chặn, 5 Hủy. Lead duyệt Đạt mới 20 dòng.

## Mốc dữ liệu
- 23/12 08:0x: ops-core `main` = .66 = `0a5de2a1e`; `.99` vẫn `9e3e08c22`. M12-239 in đậm nhãn, thêm dấu hai chấm ở các trang chi tiết: đã đẩy, **chưa lên .99**, chưa xem trên màn thật. Phiên `m12/kpi2312-dubao` đang sửa dự báo. Hai nhánh mới của chú: `chudung/m12-22122026-nhat-ky-cham-soc-theo-chau`, `chudung/m12-22122026-tach-nhom-chau` (2 migration), thử gộp với `main` không xung đột, chưa rà.
- ops-core `main` = .66 = `d6b85bca1` (22/12, chỉ đổi CI: hạn job dựng 120 phút, M12-237; ảnh nền .NET lấy từ kho .66, M12-238; lượt kiểm #321 đạt, `build-images` 53 phút, không đưa lên .99). `.99` chạy `9e3e08c22` từ 14:49 22/12 (pipeline #316 đường nhanh, `toan.it`, `deploy-99` tự chạy), 4 container healthy, ops.ginsengfood.vn trả 200. Gồm M1-07, M1-08, M1-09, PHIẾU 03, ô SKU, 16 phiếu PL, M12-236; không migration, CI bộ đủ chưa chạy. Đã xem trên màn đủ 33 loại phiếu ở `c1b79e856`; hai sửa mã ở phiếu 11 và phiếu chạy thử (`28487abe4`, `6632a9639`) chưa xem lại trên màn. `build-images` #316 mất 83 phút, hạn job 90.
- CI bộ đủ xanh gần nhất là #133 `00156babd` (15/12). Từ đó 159 commit chỉ qua đường nhanh 4 bước (#297 xanh).
- M3 `.99` = `426add084`. MR !80 của kho bán hàng (kiểm từng dòng, từng lô) còn mở.
- **M12-236** `6542d31aa` (12:3x): sửa 8 lỗi làm kẹt hoặc sai số khi chạy mẻ thật, bán thật (đóng thiếu, hộp lẻ, nhiều lô bao bì, nhập trùng hộp và thùng, trả dư, hạn dùng theo giờ Việt Nam, hộp cuối, khách trả). Sửa nốt ca hộp cuối còn sót `9612fd2a9`. **Lên .99 lúc 14:49 22/12 (#316) theo lời Toàn**, chưa thử trên màn. Không migration.
- M12-233 `b6ecdcf56` (ô SKU mọi phiếu, bỏ mã nguyên liệu, liên kết mã lô, bảng 4 nhóm) đã lên .99 lúc 12:25; khoá đã trả; `6ef4ffadc` thêm 16 phiếu PL vào trang Phiếu vận hành. Phiên lead `kpi1912-02` giữ sổ M2-T01.
- Hai commit WP14 `b36442402`, `1b2edfbc5` từng dặn chỉ giữ tại máy (19/12) **đã nằm trên main .66 và trong bản .99** `edfe61279`.

## Phiếu kiểm thử trên Y (lượt 2)
- M1: đủ Xong 9/9. Đạt 03, 07. Chưa đạt 01, 02, 04, 05, 06, 08, 09. Mã của 08, 09 đã sửa trên main, chờ lên .99 rồi thử lại.
- M2: Đạt 02, 03, 07, 08. Chưa thử được 01, 04, 05, 06, 09. Mới mục 07 tích Xong.
- Chú chưa chấm mục nào ở cả hai phiếu. Sổ thử chung M1–M2 (375 việc, D-m12-247) chưa có ai thử hết.

## Việc chặn
- **Chú Dũng:** chấm hai phiếu; trả lời M12-159 hạn lô cũ, M12-161 cỡ gạo, M12-169 lúc mở QR túi, M12-219 người nhả cách ly, M2-T03 thu hồi theo lô; nghiệm thu M1-T01, M2-T01; duyệt 16 tệp luật còn CHỜ DUYỆT (mới: `hang-khach-tra-ve-kho.md`, công tắc đang tắt) và luật 5 của truy xuất công khai.
- **Khánh (KCS):** ký phiếu 16 của hai mẻ thử thiết bị và lô `RLOT-22122026-000002`.
- **Xưởng:** Pilot thật có máy sấy và công thức duyệt chính thức (`.99` chưa có bản nào), GTIN, quy cách thùng và túi combo, tem in thật, thiết bị Android.
- **Kho bán hàng:** yêu cầu gộp số 98 (nhánh của chú, gồm cả !80) chặn giao đơn giữ mẻ bị thu hồi, đang chờ gộp. Tự báo kho khi khách trả: chưa viết, chờ chú chốt luật.
- **Phúc:** !80 lên .99, mã ba đơn thử hai lô cho M2-09. **Kế toán, Tài:** ánh xạ 28 nguồn và thử MISA AMIS.
- **AI máy chú:** chạy thu hồi thử GV-1712-TOAN-03, hạn 22/12 17:30, chưa thấy biên bản.

## Cần bạn quyết
- **m12.325** · Tên nhóm A1: A «Dược liệu, thành phần riêng» (đề xuất) · B giữ «Thành phần riêng của SKU» · C «Quân – Thần – Tá – Sứ».
- **m12.326** · Sửa tên và màn hình: A đợt 1 và 2 (đề xuất) · B chỉ đợt 1.
- **m12.327** · Tỏi nướng, rễ cần tây về A3 theo V1.2, gộp bốn chỗ tính làm một, sửa dữ liệu `.99`: A có (đề xuất) · B giữ A2.
- **m12.328** · Tên cho khách xem: A giữ «Quân thần tá sứ», hỏi chú (đề xuất) · B đổi theo tên nội bộ.
- **m12.329** · Đưa bản có nhãn mới lên .99: A chờ gộp chung với phần M12 đang làm (đề xuất, mỗi lượt dựng gần 1 giờ) · B đưa lên ngay.
- **m12.323** · Chạy CI bộ đủ một lần trên bản sắp lên (thay phần hoãn của m12.306)? A có, tối khi máy rảnh (đề xuất) · B tiếp tục hoãn.
- **m12.324** · WP14 đã lên .66 và .99: A chấp nhận, bỏ dòng «giữ tại máy» (đề xuất) · B lập commit gỡ.
- Còn mở từ trước: m12.297 gửi chú tệp luật; m12.309 tin đính chính cho Tài; m12.316 tách người bảo dưỡng (chú quyết); m12.317 xem lại L1-01, L1-04 trên màn; m12.318 nhà cung cấp thử UAT-1212.

## Việc còn lại theo thứ tự
1. Lên .99 bản mới (có M12-236), tạo vị trí chờ KCS kho nguyên liệu, chạy một mẻ số lẻ từ đầu tới cuối; thử lại M1-08, M1-09, PHIẾU 03; Tài thử chéo.
2. Sửa M1-02 (nối thu hoạch → bàn giao → phiếu nhập), M1-04 (nhắc mức gạo chưa duyệt), M1-05 (liệt kê lô đang về), M1-06 (cột chờ kiểm, lời báo ký KCS). M1-01 sổ vùng trồng theo chậu mới có mẫu, chờ chú OK sửa.
3. M2-07: ba góp ý lời báo và lỗi 404 khi nhả giữ. Tạo dữ liệu thử cho M2-01, 04, 05, 06, 09.
4. QT-CHUNG-086 (chú 21/12): bỏ bột ngọt khỏi công thức cháo. Chưa thấy ghi nhận trong sổ m12.
5. Các phiếu khác tự điền kết luận «đạt» khi để trống: chưa kiểm.
6. Bằng chứng xưởng BC01–BC12: cả 12 dòng còn Cần sửa, thiếu 63 lượt trên Android thật.
7. UAT 109 ca: 23 ca ghi đạt (07/12), chưa chạy lại. M12-010: 0/11 dòng, 0/3 chữ ký.
8. MISA thật, dự báo theo số bán thật, in tem thật, diễn tập quay lui cả bản, người trực.
9. Dọn Sheet: 61 dòng Chờ review và các dòng cũ còn ghi `.61`.

## Nợ đã biết
- Governance 1138/1141 lúc 09:4x: 3 ca đỏ `TypeSizeBudget`, `OpenApiStatusEnum`, `ArchitectureBoundary`.
- SEC-11 token Sheet, cổng 80/HSTS, quét ảnh/SBOM/DAST, ADMIN_FULL huỷ được phiếu combo nháp.
