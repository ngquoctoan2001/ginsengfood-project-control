# Trạng thái — m8

**24/12 23:58** · Mốc: `main` ivr .66 = máy = **.99 M8 `a2ae15a1`** từ 23:55 24/12 (pipeline 364, toan.it, đường nhanh; lùi về `c9979f87`), gồm gọi xác minh chủ số (!2), công tắc TẮT (D-m8-237). .99 M3 `b964fc1e` từ 23:36 (máy chú, có V535). BP `dev` = `toandeptrai` = `d6041cd7e` (!133), chưa lên .99; chỉ dùng `dev`, bỏ `may-thu` (D-m8-235).

**M8-T01 Toàn chốt Đạt 24/12 (D-m8-236)**, đã ghi phiếu và nhờ máy chú chấm lại 22:11; tính được thì M8-T01 85, M8 khoảng 80 (M8-T02 còn bước 8 ngày 25/12). **Điểm máy chú 71,7, code 100%** (bản 18:24 23/12): M8-T01 70 · M8-T02 60 · M8-T03 85. Lên 80 khi máy chú tính phần báo quà vừa thử. Kế hoạch [SAN_SANG.md](SAN_SANG.md) (65 năng lực, 23 màn, F1–F10, bảng nghiệm thu G1).
- Toàn thử G1 lượt 1 (10:05–10:15 23/12, [kết quả](SAN_SANG.md) cột cuối G1): Đạt T01-3, T01-4, T01-5 (xem lại), T02-1, T02-3; T01-2 Đạt phần chặn, chưa thử xác nhận đơn còn giữ; T01-1 Chưa đạt phần giữ (trần 48 giờ); T02-2 Đạt 24/12; E08-1, E08-3 chưa thử được (F9). Máy thử M8-T02 lên 20 khi đường báo quà chạy (F9) → 85.

**Báo quà (D-m8-222, D-m8-230):** cờ M8 và cờ M3 đều BẬT trên .99, kịch bản `v1-gift-notice` đã duyệt, bộ tiếng 531 đoạn ở .64 và .99. Gọi thật vẫn NO, chỉ 2 số thử. **E08-1 Đạt 24/12** (`GFFHRE7VYVVLDBJAAP7C`); phiếu kho đã xác nhận 10:51; E08-3 Đạt 25/12, phiếu M8 đủ bước 4–8. [Kết quả](ra-soat/2026-12-23-bao-qua/ket-qua.md) (ngoài git).

**Chú duyệt cả sáu tệp luật 23/12** (D-m8-224; ivr `b73bb8ce` đã đẩy .66). Cấu hình .99: 24/7 bản 3 và Giờ Vàng bản 3 (V62, ACTIVE từ 23/12) đúng luật. Phần chú muốn cấu hình được trên màn mà còn ở cấu hình máy hoặc cứng trong mã: công tắc đơn đã trả bấm 0 hai lần, mốc 48 giờ và 6 ngày (M3); đơn biếu thu tiền khi giao, lịch và chặn trả trước của báo quà (M3, M8); màn tạo, duyệt kịch bản và bộ tiếng (M8). Ghi ở mục «Ảnh hưởng» từng tệp luật.

## Máy thử

- .99 M8 `c9979f87`. `REAL_CUSTOMER_CALL_ALLOWED=NO`, trần 5.000 lượt / 300.000 giây. Khôi phục thử CSDL 23/12 đạt (13 giây).
- Đơn thử: khối chờ nhân viên còn 3 đơn, không đơn nào còn hàng giữ (`GFPJJ8HZNLRNWJW8K22W`, `GFW48FQGVGBDCJBG4EKR` kho tự nhả vì trần 48 giờ; `E8894…` trước khi nối kho). Toàn huỷ `GF9GSVCAS8GJ8PXQ82HM`, `GFS5TSSTEN9J6JW2CXSQ` lúc 10:09. Đơn biếu trả online `GFEFLSEAUNU6VRH8G2SR` 10:12.
- **Trần giữ 48 giờ chạm cả đơn đã trả:** `GFLMVM9KQCRDBQR4DC9X`, `GF6GKXCYECHCLNPY2ZYU` (trả online, đã xác nhận 18/12) kho tự nhả 20/12; ba đơn trả online 22–23/12 còn «Đã giữ hàng», hết hạn 08:19–10:03 24/12 nếu kho chưa xác nhận phiếu. Thuộc m12 và bán hàng, báo lead 23/12.
- .64 tổng đài bản `a1ee1ee7` (đổi bộ tiếng 08:11 24/12). Chứng chỉ ARI tới 08/03/2027.
- Gọi thật, thêm số thử: giấy định danh đã về 29/12; còn chờ hợp đồng Viettel, VNPT (D-m8-217, D-m8-221).

## Đang dở

- **Tối 23/12 sau mất điện chiều:** pipeline 335 hỏng vì mất điện (runner .63 `gitlab-runner-63` không tự lên, đã bật lại 18:30); pipeline 337 deploy `dab973b2` đạt. .99: migration GiftNoticePolicy, FourEyesSettingInCode đã chạy; `Ivr__FourEyes__SecondPersonRequired=false` (lớp phủ `noi-m3/compose.mot-nguoi-duyet.yml`); `REAL_CUSTOMER_CALL_ALLOWED=NO`. Giờ Vàng bản 3 (V62) ACTIVE 19:0x (toan.it duyệt và áp dụng qua API, bản 2 ngừng). Bán hàng .99: F4 `APP_IVRADMIN_PRIVILEGEDUSERID=390` (toan.it), F10 `IVR_PAID_FIRST_ZERO_REVIEW=true` (lớp phủ `compose.ivr-dac-quyen.yml`, `compose.ivr-luat-chu.yml`). F6 chờ Toàn quyết ảnh có 7 HIGH. F9 và khoá ARI xong 24/12.

- **Một phiên M8** (D-m8-227, 12:5x): phiên «kiểm ivr lên .99…» đã bàn giao 13:5x (ghi chú chung `m8-ban-giao-F3-F5-F10.md`). Xong task thì commit tại máy; đẩy, gộp, deploy khi Toàn kêu. Kế hoạch việc còn lại: [ke-hoach/2026-12-23-viec-con-lai.md](ke-hoach/2026-12-23-viec-con-lai.md).
- **F3** xong tại máy: nhánh hẹp BP `toan/m8-f3-tong-dai` `47804c97d` (8 commit trên `dev` `e00df9b2e`; bốn bản sửa tổng đài, ghim M8-080, chứng cứ gửi quà V535_1, sửa màn F5). Kiểm 301/301 lớp đỏ do máy chạy lại đạt, giao diện 2173 bài, gitleaks sạch, ghép `dev` không xung đột. `toandeptrai` `e6dd2d824` (giữ kho cả đơn V535_2). Chưa đẩy.
- **F6** xong tại máy (ivr `17de244a`): lớp phủ cảnh báo `deploy/m8/canh-bao/`, chưa bật trên .99; gửi thư khi có người nhận. Bộ kiểm 116 thao tác xanh lại (`7f30b555`).
- **F7** (Toàn 10:5x, D-m8-225): M8 `3135dacb` đã đẩy .66, chưa lên .99 (có migration bảng mới `ivr_gift_notice_policy`, triển khai khi Toàn kêu). Chính sách báo quà sửa qua `GET/PUT /v1/ivr/order-confirmation/gift-notice-policy`; báo cáo lọc tuần, năm. Phía bán hàng: phiên m34 làm tám mục (mục 1–2 viết xong 11:22). Rủi ro: bước oasdiff breaking trên CI có thể đỏ vì thêm giá trị enum; bộ hành vi API đủ 116 thao tác chưa chạy.

- **Kịch bản nghiệm thu M8-T01 cho chú** (D-m8-223): liên kết mở thử 11:07, đặt lên Y 11:07:58 (mã băm khớp); AI máy chú nhận 11:46, chờ chú chọn tự thử hay giao AI.
- **F9 báo quà:** E08-1 Đạt, phiếu M8 trên Y đã ghi 11:08 24/12; còn E08-3 (25/12).
- **Bốn bản sửa M3 cho M8** (V31, V59, V89, V73) chỉ ở `toandeptrai`, chưa vào `dev` (F3, AI máy chú gộp).
- **M8-080** bộ đọc kết quả hai kiểu, chờ cặp .99 để kiểm liên thông.
- **V53** M8 và CDR .64 khớp 2/2, chờ Toàn so bảng kê MobiFone.
- **V82** nhiều nhà mạng: phần M8 đã chạy, chia tuyến tắt; chờ Viettel, VNPT.

## Cần Toàn

- **m8.205 · Chọn hai nhà mạng nào (D-m8-250)?** Bản so sánh tính lại 30/12 (Word, HTML, có cả VNPT) ở `ra-soat/2026-12-29-so-sanh-cuoc/` (ngoài git, có nội dung hợp đồng). Đề xuất: MobiFone và Viettel, khách VinaPhone và mạng khác gọi qua Viettel. Viettel báo 29/12 qua điện thoại: muốn gọi liên mạng phải đăng ký cả hai gói (số cố định và số di động); tính đủ hai gói vẫn rẻ hơn VNPT. Chờ Viettel trả lời: gọi khách Viettel tính theo giá số nào. Nếu bắt dùng hai số gọi ra thì M8 phải sửa thêm mã, vì mỗi nhà mạng mới đặt được một số. VNPT chưa có báo giá; giá tìm trên mạng của SIP số cố định đắt hơn Viettel cả hai chiều, Voice Brandname số di động chỉ hiện tên cho khách VinaPhone và có thể tính tròn từng phút. Hỏi lại các câu ở mục 6 trước khi ký. Bản trình sếp ba trang (Word, so sáu phương án) xong 30/12, cùng thư mục, Toàn tự gửi. Viettel gửi nháp hợp đồng và công văn tên định danh 30/12: chưa ký được, mới có gói số di động, chưa có gói liên mạng, chưa ghi số được cấp và số cuộc gọi đồng thời. Bản định dạng lại có ghi chú từng chỗ sửa ở `ra-soat/2026-12-30-hop-dong-viettel/` (ngoài git).
- **m8.190 · Bật gọi đơn Giờ Vàng trên .99:** đang bị M8 từ chối vì bán hàng không gửi giờ kết thúc phiên (thiếu `IVR_DECEMBER_CONFIRMATION_POLICY=true`). **Đề xuất mới 26/12 10:4x: CHƯA bật**, chờ bản có sửa MC13: đơn Giờ Vàng quá hạn gọi lần đầu 60 phút vẫn bị tính là đang nợ một cuộc, nên với 1 kênh thì đơn 24/7 chờ khung không được mở (đã đọc mã `59f126c5`, chưa dựng ca thử).
- **Đẩy .66 đang khoá** từ 14:55 26/12 (QĐ-331 B của chú). Đợt sửa 150 mục giữ ở máy; .66 vẫn `b567d49ea`, .99 vẫn `9af59566`. Kiểm xong hết thì Toàn xin chú mở cho đúng lượt M8 (D-m8-248).
- **m8.204 · Lượt đầu giữ PostgreSQL 16, đổi 18 làm riêng?** Bên chú nêu là điều kiện; m8.197 đang gộp một lần dừng. Đề xuất: theo bên chú.
- **Gửi Phúc bộ thử chéo** T01–T03: `ra-soat/2026-12-26-bon-ca-thu/2026-12-26_task_Phuc.md` (ngoài git).

- **Gọi xác minh số** BẬT trên .99 từ 17:15 25/12 (D-m8-246), giả lập 20/20. Gọi vào điện thoại thật vẫn hoãn (D-m8-217, D-m8-221): số Toàn không có trong 2 số thử (kiểm lại 26/12), gọi sẽ bị chặn `DESTINATION_NOT_IN_PILOT`. Bản nhỏ `59f126c5` đã có trên .66, chưa lên .99, không gấp. QĐ-239 A: chú duyệt chữ «Quý khách» 18:57 25/12

- G1: chọn T01-2 tính bằng chứng `GFN5W7CASL9TGPG2NH8T` (08:14) hay thử lại bằng đơn mới. Chưa ghi Word.
- F9: đăng nhập quản trị bán hàng để xem màn báo quà trên .99. Nói với chú bỏ `may-thu` (QĐ-203 máy chú đang đề xuất giữ). `dev` lên .99: **chờ Toàn kêu**; trước đó kiểm thứ tự migration với máy chú (V534_1 đến V534_4 đã vào .99; V535 vào 23:04 24/12, không còn vướng số V535_1, V535_2, V538), sửa hai lỗi chat của !115, !127. F6: chọn chờ bản sửa hay bật luôn.
- V53: điền phiếu so bảng kê MobiFone. B7: xác nhận thời điểm nhận mã và người thử chéo.

[Việc còn lại](VIEC_CON_LAI.md) · [Nhật ký 24/12](nhat-ky/2026-12-24.md) · [Quyết định](QUYET_DINH.md)
