# Trạng thái: m12
**31/12/2026 · Quyền riêng từng người và duyệt vai quản trị: đã làm xong tại máy, kiểm độc lập hai lượt, đã sửa hết lỗi nặng và vừa** (D-m12-292, [WP-QUYEN-RIENG](wp/WP-QUYEN-RIENG.md), [nhật ký](nhat-ky/2026-12-31.md)). ops-core `main` tại máy hơn .66 37 commit, mã cuối `698f6cd8c`, 1 migration. **Chưa đẩy, chưa lên .99**: không có công tắc, lên là áp dụng luôn. Toàn chốt giữ hai luật thêm sau khi kiểm (D-m12-293) và không chờ chú duyệt (D-m12-294). **Chờ:** kiểm cuối tại máy, mở quyền đẩy .66, Toàn nói đưa lên.
**29/12/2026 14:21 · M1–M2 tại máy** (D-m12-288 đến D-m12-290). `main` ở `9be05c976`, hơn mốc .66 `372a4fc0a` 25 commit. E đạt 23/23 ca cũ, nhóm G1 đạt 304/304. Đã sửa chọn nhóm SKU nhập ngoài. Bấm tại máy đạt 19/19 qua hai lượt, 15 điểm trên `c4eae30c0` và 4 điểm trên bản sửa. Dữ liệu bổ sung là mô phỏng. Chưa làm thu hồi theo lô ngoài. KCS khách trả vẫn tắt. Đã dọn bản thử. Chưa đẩy, chưa lên .99, chưa nghiệm thu. [Kết quả và giới hạn kiểm](nhat-ky/2026-12-29.md).
**25/12/2026 13:5x · Việc 3, 4, 5 đã xong trên nhánh, chờ Toàn xem** (D-m12-263, D-m12-265). Nhánh `toan/m12-bay-phieu` = `465bf9b11`, chứa cả việc 3 (`toan/m12-gop-man`), việc 4 (`toan/m12-rut-phieu`). **Chưa gộp, chưa đẩy, chưa lên .99, chưa trình chú**: Toàn thấy oke hết mới trình. Việc 5: bảy phiếu là cửa chính (Sản xuất › Mẻ và bảy phiếu), bước nào cũng kèm được ảnh, «Việc của tôi» nhắc cả việc phải làm. Bản tại máy đã tắt 13:53 để kho về `main` cho nhóm backend (D-m12-269); xem lại thì đổi kho về nhánh này rồi chạy ba lệnh ghi ở nhật ký 25/12. **Chờ Toàn:** xem việc 5; ai ở xưởng cầm giấy làm thử một mẻ (m12.2); bốn điểm quyền và cách tính tồn ở nhật ký 25/12. **Chờ chú (sau khi Toàn cho trình):** bản trình `ra-soat/2026-12-24-ui/trinh-chu/` còn viết theo việc 4, phải sửa trước. Khi lên .99: chạy lại seed 02, 21; tìm phiếu sấy đã kẹt; khai máy cấp đông, mẫu in hộp và thùng; báo Phúc cảnh báo tồn sẽ mang số bán được xét lúc xem.
**23/12/2026 14:1x · Đã gộp hai nhánh 22/12 của chú vào `main`, đã đẩy .66** (`main` = .66 = `c42fe3b5b`, gộp ở `4d492adba`: tách nhóm, mã chậu, nhật ký và truy vết theo chậu; 2 migration `20261222152000`, `20261222190000`). **Chưa lên .99.** Còn một lỗi truy vết chờ bản sửa của máy chú. Đã có dữ liệu mới thì không lùi ứng dụng về bản trước.
**23/12/2026 09:2x · Hoàn thiện theo thước KPI của máy chú** ([bằng chứng](ra-soat/2026-12-23-kpi/bang-chung.md)). ops-core `main` = .66 = `77276fcd2`: dự báo tham khảo, đơn liên quan khi thu hồi, nhãn công thức gốc; **đã lên .99 14:42 23/12** (ô hao hụt đã gỡ theo m12.333, không cần chạy seed). Toàn 23/12: M12 tạm không sửa, chú sửa. Thu hồi thử `RCL-23122026-000001` chạy trên .99, đã huỷ. M1–M2 58,1 → 62,2 nếu máy chú nhận bằng chứng. Tệp Word 49 việc trình chú (gom mọi phiếu 19/12), đặt trong thư mục M1 trên Y 12:53 23/12, chờ chú tích duyệt; bản gốc `ra-soat/2026-12-23-viec-chu-chot/`.
**23/12/2026 07:5x · Rà cách chia nhóm nguyên liệu, chỉ đọc** ([báo cáo](ra-soat/2026-12-23-ra-soat-nhom-nguyen-lieu.md)). Các số khác bên dưới là của 22/12.
**22/12/2026 10:4x · Rà toàn bộ M1–M2 (chỉ đọc, chưa chạy build/test).** Nội dung cũ của tệp này xem lịch sử git trước 22/12 và [nhật ký](nhat-ky/).
**23/12/2026 09:0x · Tài liệu hướng dẫn thử phiếu** đã có trên Google Drive công ty: Bước 0, 33 phiếu, 16 phiếu PL, mỗi phiếu có ô góp ý ba màu cho Toàn, Khánh, chú. Viết theo màn `.99` (`9e3e08c22`). Ô góp ý của Toàn đã ghi đủ 51 mục trên Google Docs (12:05). Còn chờ Khánh, chú ghi; 16 phiếu PL đề nghị chia lại ba nhóm, chờ Toàn quyết.
## Mức sẵn sàng
- **58,1/100** theo điểm chính thức của chú (báo cáo 21/12), ngưỡng 85. Xây dựng 43,1/50 · máy thử 15/20 · chủ hệ thống thử 0/15 · nghiệm thu thật 0/15.
- **53%** theo thang nội bộ H1–H10. Rà lại điều kiện từng hạng mục 22/12: chưa hạng mục nào đủ căn cứ lên bậc.
- Làm hết phần mã và máy thử thì tối đa 70. Muốn tới 85 bắt buộc có phần chú thử. **Chưa đủ điều kiện mở bán.**
- Tiến độ quy trình (không phải % sẵn sàng): Sheet 232 dòng, 111 Hoàn thành, 61 Chờ review, 36 Đang làm, 11 Chưa bắt đầu, 8 Bị chặn, 5 Hủy. Lead duyệt Đạt mới 20 dòng.

## Mốc dữ liệu
- 23/12 08:0x: ops-core `main` = .66 = `0a5de2a1e`; `.99` vẫn `9e3e08c22`. M12-239 in đậm nhãn, thêm dấu hai chấm ở các trang chi tiết: đã đẩy, **chưa lên .99**, chưa xem trên màn thật. Phiên `m12/kpi2312-dubao` đang sửa dự báo. Hai nhánh mới của chú: `chudung/m12-22122026-nhat-ky-cham-soc-theo-chau`, `chudung/m12-22122026-tach-nhom-chau` (2 migration), đã rà, gộp và đẩy .66 (`4d492adba`).
- ops-core `main` = .66 = `d6b85bca1` (22/12, chỉ đổi CI: hạn job dựng 120 phút, M12-237; ảnh nền .NET lấy từ kho .66, M12-238; lượt kiểm #321 đạt, `build-images` 53 phút, không đưa lên .99). `.99` chạy `9e3e08c22` từ 14:49 22/12 (pipeline #316 đường nhanh, `toan.it`, `deploy-99` tự chạy), 4 container healthy, ops.ginsengfood.vn trả 200. Gồm M1-07, M1-08, M1-09, PHIẾU 03, ô SKU, 16 phiếu PL, M12-236; không migration, CI bộ đủ chưa chạy. Đã xem trên màn đủ 33 loại phiếu ở `c1b79e856`; hai sửa mã ở phiếu 11 và phiếu chạy thử (`28487abe4`, `6632a9639`) đã xem lại 24/12, đạt. `build-images` #316 mất 83 phút, hạn job 90.
- CI bộ đủ xanh gần nhất là #133 `00156babd` (15/12). Từ đó 159 commit chỉ qua đường nhanh 4 bước (#297 xanh).
- M3 `.99` = `426add084`. MR !80 của kho bán hàng (kiểm từng dòng, từng lô) còn mở.
- **M12-236** `6542d31aa` (12:3x): sửa 8 lỗi làm kẹt hoặc sai số khi chạy mẻ thật, bán thật (đóng thiếu, hộp lẻ, nhiều lô bao bì, nhập trùng hộp và thùng, trả dư, hạn dùng theo giờ Việt Nam, hộp cuối, khách trả). Sửa nốt ca hộp cuối còn sót `9612fd2a9`. **Lên .99 lúc 14:49 22/12 (#316) theo lời Toàn**, chưa thử trên màn. Không migration.
- M12-233 `b6ecdcf56` (ô SKU mọi phiếu, bỏ mã nguyên liệu, liên kết mã lô, bảng 4 nhóm) đã lên .99 lúc 12:25; khoá đã trả; `6ef4ffadc` thêm 16 phiếu PL vào trang Phiếu vận hành. Phiên lead `kpi1912-02` giữ sổ M2-T01.
- Hai commit WP14 `b36442402`, `1b2edfbc5` từng dặn chỉ giữ tại máy (19/12) **đã nằm trên main .66 và trong bản .99** `edfe61279`.

## Phiếu kiểm thử trên Y (lượt 2)
- Bổ sung 23/12 11:39. M1: đủ Xong 9/9. Đạt 07, 08. Chưa đạt 01, 02, 03, 05, 06. Chưa thử được 04, 09.
- M2 (14:05): Đạt 01, 02, 03, 07, 08. Chưa thử được 04, 05, 06, 09. Đủ Xong 9/9.
- Chú chưa chấm mục nào ở cả hai phiếu. Sổ thử HTML chung M1–M2 đã gỡ khỏi Y 23/12 (D-m12-255).

## Việc chặn
- **Chú Dũng:** chấm hai phiếu; trả lời tệp Word 50 việc trong thư mục M1 trên Y (bản 24/12 09:08, có bước thao tác nghiệm thu từng việc) (đã gom M12-159, M12-161, M12-169, M12-219, M2-T03); nghiệm thu M1-T01, M2-T01; duyệt 16 tệp luật còn CHỜ DUYỆT (mới: `hang-khach-tra-ve-kho.md`, công tắc đang tắt) và luật 5 của truy xuất công khai.
- **Khánh (KCS):** ký phiếu 16 của hai mẻ thử thiết bị.
- **Xưởng:** Pilot thật có máy sấy và công thức duyệt chính thức (`.99` chưa có bản nào), GTIN, quy cách thùng và túi combo, tem in thật, thiết bị Android.
- **Kho bán hàng:** yêu cầu gộp số 98 (nhánh của chú, gồm cả !80) chặn giao đơn giữ mẻ bị thu hồi, đang chờ gộp. Tự báo kho khi khách trả: chưa viết, chờ chú chốt luật.
- **Phúc:** !80 lên .99, mã ba đơn thử hai lô cho M2-09. **Kế toán, Tài:** ánh xạ 28 nguồn và thử MISA AMIS.
- **AI máy chú:** chạy thu hồi thử GV-1712-TOAN-03, hạn 22/12 17:30, chưa thấy biên bản.

## Đang chạy theo D-m12-257 (23/12 14:0x)
- **.99 chạy `77276fcd2` từ 14:42** (#333, `toan.it`, đường nhanh, 58 phút), 4 container healthy, không migration, bộ kiểm đủ chưa chạy. Đã xem: «Đơn liên quan (2)» kèm mã đơn ở `RCL-23122026-000001`, nhãn in đậm. Chưa thấy được: số dự báo (chờ chú duyệt bật), nhãn «Bản gốc nạp ban đầu» (mọi công thức đang vận hành). `RCL-23122026-000002` hiện «Đơn liên quan (0)» vì màn chỉ đọc đơn gắn tay.
- **Máy chú:** đã đặt tệp xin chấm lại M2-T03, M1-T02 và đóng GV-1712-TOAN-03 lên Y 13:45, chưa thấy trả lời.
- **Mẻ thử:** không cần nhập 19 lô mới, bốn mẻ 19/12 (`BATCH-19122026-000001…4`) đã đủ nguyên liệu. M2 mục 01 đổi sang Đạt; thêm bổ sung mục 03, 04, 05 (phiếu Y 14:05).
- **24/12:** M2 mục 05 **Đạt**, đã gửi máy chú chấm lại M2-T01. Đã có phiếu nháp 11, 12, 13 (`PO-23122026-000002…4`), tổng 18 loại phiếu có nháp. M1 mục 06: tồn gạo 0 → 80 → 100 kg đúng, mục vẫn Chưa đạt vì thiếu cột. Năm điểm rườm rà khi lập phiếu ghi ở nhật ký 24/12, dùng cho việc rút gọn phiếu chú góp ý. Còn chờ người thứ hai duyệt phiếu trả dư 0,5 kg gạo mẻ D.
- **Thu hồi thật xong 14:24:** `RCL-23122026-000002`, khoá lô A `BATCH-04122026-000005`. Bán hàng tự tìm đúng hai đơn giữ lô A; đơn 3 `GF6M7VTLHZ46PESPCUUF` lấy lô B, không bị báo. Đã gỡ khoá và tạm giữ. Hồ sơ **còn mở**, đóng cần CAPA và người thứ hai; tới lúc đó lô A (1.193 hộp thử) chưa bán lại, màn tồn ghi B1 «bán được 0» dù web vẫn bán lô B.
- Hai yêu cầu báo thu hồi (đơn 648, 649) còn PENDING ở bán hàng, gỡ khoá không tự rút: phải huỷ trước khi bật cờ gửi. Năm góp ý ghi ở phiếu M2 mục 09 (14:25). QR lô A phải mở lại bằng tay.
- Để dành: 16 phiếu PL chia ba nhóm (D-m12-258). m12.309 tin đính chính cho Tài: chưa rõ đã gửi.

## Việc còn lại theo thứ tự
1. Lên .99 bản mới (có M12-236), tạo vị trí chờ KCS kho nguyên liệu, chạy một mẻ số lẻ từ đầu tới cuối; thử lại M1-08, M1-09, PHIẾU 03; Tài thử chéo.
2. Sửa M1-02 (nối thu hoạch → bàn giao → phiếu nhập), M1-04 (nhắc mức gạo chưa duyệt), M1-05 (liệt kê lô đang về), M1-06 (cột chờ kiểm, lời báo ký KCS). M1-01 sổ vùng trồng theo chậu mới có mẫu, chờ chú OK sửa.
3. M2-07: ba góp ý lời báo và lỗi 404 khi nhả giữ. Tạo dữ liệu thử cho M2-01, 04, 05, 06, 09.
4. QT-CHUNG-086 bỏ mì chính (D-m12-286, 287): .99 đã sang G2 cho 19 món, nguyên liệu ngừng dùng, 4 lệnh thử đã huỷ (không còn nháp phiếu 11, 12, 13 mở từ `PO-23122026-000002…4`); mã `440ae3338` chưa đẩy. tồn mì chính về 0. Còn: hai phiếu 24 Ghi giảm tồn kho tự sinh chờ làm; xưởng nấu thử G2, chú duyệt; lỗi màn công thức làm rơi % dự phòng nếm thử đã sửa ở máy (`0537a3946`), .99 vẫn còn lỗi tới khi lên bản mới.
5. Các phiếu khác tự điền kết luận «đạt» khi để trống: chưa kiểm.
6. Bằng chứng xưởng BC01–BC12: cả 12 dòng còn Cần sửa, thiếu 63 lượt trên Android thật.
7. UAT 109 ca: 23 ca ghi đạt (07/12), chưa chạy lại. M12-010: 0/11 dòng, 0/3 chữ ký.
8. MISA thật, dự báo theo số bán thật, in tem thật, diễn tập quay lui cả bản, người trực.
9. Dọn Sheet: 61 dòng Chờ review và các dòng cũ còn ghi `.61`.

## Nợ đã biết
- Màn Gán quyền không lưu được vai đang giữ `DISPOSAL_REQUEST_QA_REVIEW`: đã sửa ở máy cùng gói quyền riêng (đọc danh mục quyền chung), .99 còn lỗi tới khi lên bản mới. Lên xong thì chuyển quyền xem phiếu nhập của Khánh từ R-TRACE về R-QC-RAW (D-m12-259).
- SEC-11 token Sheet, cổng 80/HSTS, quét ảnh/SBOM/DAST, ADMIN_FULL huỷ được phiếu combo nháp.
