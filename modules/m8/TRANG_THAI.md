# Trạng thái — m8

**23/12 10:26** · Mốc: `main` ivr .66 = máy = `dab973b2`; **.99 M8 `dab973b2` từ 18:52 23/12** (pipeline 337, toan.it, web); .99 M8 `07a10eca`, M3 `8b817ba62`, M1–M2 `9e3e08c2`.

**Điểm máy chú 69,2, code 95%** (bản chấm 08:03): M8-T01 70 · M8-T02 60 · M8-T03 77,5. Kế hoạch [SAN_SANG.md](SAN_SANG.md) (65 năng lực, 23 màn, F1–F10, bảng nghiệm thu G1).
- **5% còn lại không phải viết mã:** chỉ là «1p» của M8-T03. Bài kiểm CHT-47 đã có (`fa961e9db`, 1/1 đạt 23/12); máy chú ghi nhận thì M8 lên 71,7.
- Toàn thử G1 lượt 1 (10:05–10:15 23/12, [kết quả](SAN_SANG.md) cột cuối G1): Đạt T01-3, T01-4, T01-5 (xem lại), T02-1, T02-3; T01-2 Đạt phần chặn, chưa thử xác nhận đơn còn giữ; T01-1 Chưa đạt phần giữ (trần 48 giờ); T02-2 chưa thử đúng bước; E08-1, E08-3 chưa thử được (F9). Máy thử M8-T02 lên 20 khi đường báo quà chạy (F9) → 85.

**Báo quà (D-m8-222, 08:43 23/12):** cờ M8 `Ivr:GiftNotice:Enabled` BẬT ở api và worker .99 (lớp phủ `noi-m3/compose.bao-qua.yml`). Gọi thật vẫn NO, chỉ 2 số thử. Yêu cầu giả: COD bị từ chối đúng luật; trả online dừng ở «chưa có kịch bản báo quà». Cờ M3 tắt (Phúc). Luật báo quà vẫn chờ chú. [Kết quả](ra-soat/2026-12-23-bao-qua/ket-qua.md) (ngoài git).

**Chú duyệt cả sáu tệp luật 23/12** (D-m8-224; ivr `b73bb8ce` đã đẩy .66). Cấu hình .99: 24/7 bản 3 đã đúng luật; Giờ Vàng bản 3 (mẫu V62) gửi duyệt 10:35, chờ người thứ hai duyệt rồi Toàn áp dụng. Phần chú muốn cấu hình được trên màn mà còn ở cấu hình máy hoặc cứng trong mã: công tắc đơn đã trả bấm 0 hai lần, mốc 48 giờ và 6 ngày (M3); đơn biếu thu tiền khi giao, lịch và chặn trả trước của báo quà (M3, M8); màn tạo, duyệt kịch bản và bộ tiếng (M8). Ghi ở mục «Ảnh hưởng» từng tệp luật.

## Máy thử

- .99 M8 `07a10eca` từ 21/12 10:08; api, worker tạo lại 08:43 23/12 cùng bản. `REAL_CUSTOMER_CALL_ALLOWED=NO`, trần 5.000 lượt / 300.000 giây. Khôi phục thử CSDL 23/12 đạt (13 giây).
- Đơn thử: khối chờ nhân viên còn 3 đơn, không đơn nào còn hàng giữ (`GFPJJ8HZNLRNWJW8K22W`, `GFW48FQGVGBDCJBG4EKR` kho tự nhả vì trần 48 giờ; `E8894…` trước khi nối kho). Toàn huỷ `GF9GSVCAS8GJ8PXQ82HM`, `GFS5TSSTEN9J6JW2CXSQ` lúc 10:09. Đơn biếu trả online `GFEFLSEAUNU6VRH8G2SR` 10:12.
- **Trần giữ 48 giờ chạm cả đơn đã trả:** `GFLMVM9KQCRDBQR4DC9X`, `GF6GKXCYECHCLNPY2ZYU` (trả online, đã xác nhận 18/12) kho tự nhả 20/12; ba đơn trả online 22–23/12 còn «Đã giữ hàng», hết hạn 08:19–10:03 24/12 nếu kho chưa xác nhận phiếu. Thuộc m12 và bán hàng, báo lead 23/12.
- .64 ghi gần nhất `8060f491`. Chứng chỉ ARI tới 08/03/2027.
- Gọi thật, thêm số thử: hoãn tới khi có giấy định danh và hợp đồng Viettel, VNPT (D-m8-217, D-m8-221).

## Đang dở

- **Tối 23/12 sau mất điện chiều:** pipeline 335 hỏng vì mất điện (runner .63 `gitlab-runner-63` không tự lên, đã bật lại 18:30); pipeline 337 deploy `dab973b2` đạt. .99: migration GiftNoticePolicy, FourEyesSettingInCode đã chạy; `Ivr__FourEyes__SecondPersonRequired=false` (lớp phủ `noi-m3/compose.mot-nguoi-duyet.yml`); `REAL_CUSTOMER_CALL_ALLOWED=NO`. Giờ Vàng bản 3 (V62) ACTIVE 19:0x (toan.it duyệt và áp dụng qua API, bản 2 ngừng). Bán hàng .99: F4 `APP_IVRADMIN_PRIVILEGEDUSERID=390` (toan.it), F10 `IVR_PAID_FIRST_ZERO_REVIEW=true` (lớp phủ `compose.ivr-dac-quyen.yml`, `compose.ivr-luat-chu.yml`). F9 quay lui, chờ làm cùng .64. F6 chờ Toàn quyết ảnh có 7 HIGH. Bộ điều khiển ARI `AwaitingIsolation` chờ Toàn kiểm kênh .64.

- **Một phiên M8** (D-m8-227, 12:5x): phiên «kiểm ivr lên .99…» đã bàn giao 13:5x (ghi chú chung `m8-ban-giao-F3-F5-F10.md`). Xong task thì commit tại máy; đẩy, gộp, deploy khi Toàn kêu. Kế hoạch việc còn lại: [ke-hoach/2026-12-23-viec-con-lai.md](ke-hoach/2026-12-23-viec-con-lai.md).
- **F3** xong tại máy: nhánh hẹp BP `toan/m8-f3-tong-dai` `47804c97d` (8 commit trên `dev` `e00df9b2e`; bốn bản sửa tổng đài, ghim M8-080, chứng cứ gửi quà V535_1, sửa màn F5). Kiểm 301/301 lớp đỏ do máy chạy lại đạt, giao diện 2173 bài, gitleaks sạch, ghép `dev` không xung đột. `toandeptrai` `e6dd2d824` (giữ kho cả đơn V535_2). Chưa đẩy.
- **F6** xong tại máy (ivr `17de244a`): lớp phủ cảnh báo `deploy/m8/canh-bao/`, chưa bật trên .99; gửi thư khi có người nhận. Bộ kiểm 116 thao tác xanh lại (`7f30b555`).
- **F7** (Toàn 10:5x, D-m8-225): M8 `3135dacb` đã đẩy .66, chưa lên .99 (có migration bảng mới `ivr_gift_notice_policy`, triển khai khi Toàn kêu). Chính sách báo quà sửa qua `GET/PUT /v1/ivr/order-confirmation/gift-notice-policy`; báo cáo lọc tuần, năm. Phía bán hàng: phiên m34 làm tám mục (mục 1–2 viết xong 11:22). Rủi ro: bước oasdiff breaking trên CI có thể đỏ vì thêm giá trị enum; bộ hành vi API đủ 116 thao tác chưa chạy.

- **Kịch bản nghiệm thu M8-T01 cho chú** (D-m8-223): liên kết mở thử 11:07, đặt lên Y 11:07:58 (mã băm khớp); AI máy chú nhận 11:46, chờ chú chọn tự thử hay giao AI.
- **F9 báo quà:** kịch bản `SCRIPT-GIFT-NOTICE` và bộ tiếng có ba đoạn báo quà chưa có trên .99; cần Toàn duyệt kịch bản, Phúc bật cờ M3.
- **Bốn bản sửa M3 cho M8** (V31, V59, V89, V73) chỉ ở `toandeptrai`, chưa vào `dev` (F3, AI máy chú gộp).
- **V62 Giờ Vàng bản 3** nháp trên .99, chưa gửi duyệt; chờ chú duyệt tệp gọi xác nhận.
- **M8-080** bộ đọc kết quả hai kiểu, chờ cặp .99 để kiểm liên thông.
- **V53** M8 và CDR .64 khớp 2/2, chờ Toàn so bảng kê MobiFone.
- **V82** nhiều nhà mạng: phần M8 đã chạy, chia tuyến tắt; chờ Viettel, VNPT.
- `main` `6531de55` (CI, khoá gói vá krb5) lên .99 khi Toàn kêu triển khai.

## Cần Toàn

- Báo máy chú bài kiểm CHT-47 đã có (M8-T03 «1p» → «1»): ghi chú trên Y hoặc lượt mới phiếu M8.
- G1: chọn T01-2 tính bằng chứng `GFN5W7CASL9TGPG2NH8T` (08:14) hay thử lại bằng đơn mới; xem trang đơn của khách cho T02-2. Chưa ghi Word.
- Giờ Vàng bản 3: nhờ Phúc duyệt hoặc đăng nhập tài khoản Phúc IT, rồi bấm Áp dụng. Nhắn Phúc bật công tắc bấm 0 hai lần (M3) và cờ báo quà M3.
- F9: chú đã chốt câu báo quà; bảo phiên dựng kịch bản và bộ tiếng trên .99. F7: duyệt làm phần cấu hình trên màn còn thiếu.
- V53: điền phiếu so bảng kê MobiFone. B7: xác nhận thời điểm nhận mã và người thử chéo.

[Việc còn lại](VIEC_CON_LAI.md) · [Nhật ký 23/12](nhat-ky/2026-12-23.md) · [Quyết định](QUYET_DINH.md)
