# M8 · Kế hoạch việc còn lại · 23/12/2026

Toàn giao 23/12 13:0x: lập kế hoạch rồi làm tới xong. Việc không phải chờ ai làm trước; việc phải chờ để sau, ghi rõ chờ gì và cần Toàn làm gì.
Cách làm (D-m8-227): M8 chỉ còn một phiên; xong mỗi task thì commit tại máy; đẩy, gộp, triển khai chỉ khi Toàn kêu; không chờ AI máy chú.
Gốc: [SAN_SANG.md](../SAN_SANG.md) (gói F1–F10), [TRANG_THAI.md](../TRANG_THAI.md).

## A. Làm ngay (không chờ ai)

| # | Task | Làm gì | Xong khi | Kho |
|---|---|---|---|---|
| A1 | Kiểm đủ F7 phía tổng đài | Chạy bộ kiểm hành vi API đủ 116 thao tác trên `3135dacb` | Ghi số đạt / đỏ; đỏ thì sửa, commit | ivr |
| A2 | F1 · Báo máy chú ghi nhận bằng chứng | Đặt ghi chú lên Y: M8-T03 «1p» đã có bài kiểm CHT-47 (`fa961e9db`, 1/1 đạt 23/12), nên lên mức «1»; khôi phục thử CSDL M8 23/12 đạt; gửi kết quả lặp 86/86 | Tệp trên Y, mã băm khớp; máy chú nhận | Y |
| A3 | F6 · Cảnh báo có số đo | Nạp 10 luật SLO (`deploy/observability/alerts/ivr-slo.rules.yml`) vào Prometheus của M8 trên khuôn .99, thêm Alertmanager với người nhận để trống (chưa gửi đi đâu), bài kiểm khuôn đạt | Đã commit, `deploy/m8/tests` đạt | ivr |
| A4 | F9 · Chuẩn bị báo quà | Kiểm bộ tiếng 531 đoạn đã duyệt có đủ ba đoạn cố định của câu báo quà; soạn sẵn từng lệnh tạo kịch bản `SCRIPT-GIFT-NOTICE` `v1-gift-notice` (câu chú chốt) và đưa bộ tiếng lên .99 | Lệnh sẵn trong ghi chú, chỉ còn chạy | ivr |
| A5 | F3 · Bốn bản sửa tổng đài phía bán hàng | Nhận bàn giao từ phiên m8 cũ: thư mục mã về đúng HEAD, nhánh hẹp `9a6528a0d`; chạy lại các bài đỏ do máy (lỗi kết nối nội bộ), sửa nếu đỏ thật, commit | Bài kiểm đạt trên đúng SHA nhánh hẹp, đã commit | bán hàng |
| A6 | Ghi sổ | Cập nhật SAN_SANG, TRANG_THAI, VIEC_CON_LAI, nhật ký; commit sổ `modules/m8` | Commit tại máy | Project Control |

## B. Chờ Toàn kêu (đẩy, triển khai)

| # | Task | Làm gì khi Toàn kêu | Cần Toàn |
|---|---|---|---|
| B1 | Đẩy code | Đẩy nhánh F3 bán hàng lên .66 kèm yêu cầu gộp vào `dev`; đẩy các commit ivr mới (A1, A3) | Kêu «đẩy» |
| B2 | Đưa lên .99 | M8 `3135dacb` và các commit sau (bảng mới `ivr_gift_notice_policy`, chạy migration); khuôn Prometheus F6; nhánh F3 và F7 bán hàng; tạo kịch bản báo quà và đưa bộ tiếng (F9) | Kêu «deploy» |
| B3 | F10 · Luật chú duyệt chạy thật | Sau B2: bật công tắc «đơn đã trả bấm 0 hai lần», kiểm mốc 48 giờ / 6 ngày, báo quà đi hết đường, kiểm Giờ Vàng V62 | Không thêm |
| B4 | F5 · Đi lại mọi màn, phần còn dở | Sau B2: thử thu hồi, kết quả đến trễ | Cho phép tải tệp CSV trên .99 |
| B5 | Kiểm oasdiff cho draft.56 | Tải ảnh `oasdiff` về máy rồi chạy, hoặc chạy pipeline tài liệu trên .66 | Cho phép tải ảnh hoặc chạy pipeline |

## C. Chờ người khác hoặc quyết định

| # | Task | Chờ gì | Cần Toàn |
|---|---|---|---|
| C1 | Giờ Vàng bản 3 (V62) | Người thứ hai duyệt bản đã gửi duyệt 10:35, rồi bấm Áp dụng | Nhờ Phúc duyệt, hoặc đăng nhập tài khoản Phúc IT; rồi bấm Áp dụng |
| C2 | F4 · Nút đặc quyền trên .99 | Chọn tài khoản giữ quyền | Chọn một tài khoản |
| C3 | F8 · Diễn tập vận hành | Dừng khẩn: mở lại cần người thứ hai duyệt; mở lô: Phúc duyệt phiếu; lùi bản: khi B2 | Chọn giờ diễn tập và người duyệt mở lại |
| C4 | F6 · Gửi cảnh báo tới người trực | Địa chỉ người nhận | Chọn ai nhận cảnh báo |
| C5 | F2 · Toàn thử lượt 2 | Đơn A: hôm nay T01-1 phần 1, T02-2; sáng 24/12 T01-1 phần 2, T01-2, T03 ([hướng dẫn](../ra-soat/2026-12-23-kich-ban-m8-t01/huong-dan-thu-lai-luot-2.md), ngoài git) | Đặt đơn A, thử |
| C6 | F7 phía bán hàng (phiên m34) | Mục 4, mục 3, màn 6–8, khoá nút «Gọi lại bằng IVR» khi quá mốc; mục 3 cần chú ghi một dòng cho đơn biếu thu tiền khi giao | Kêu đẩy khi m34 xong |
| C7 | Chú nghiệm thu M8-T01 | Chú chọn tự thử hay giao AI | Không |
| C8 | Nhánh máy chú gọi xác minh số | Máy chú gộp `main` ivr mới rồi đẩy; phiên rà an toàn kỹ thuật | Không |
| C9 | Trần giữ 48 giờ nhả cả đơn đã trả | Lead giao m12 và bán hàng; ba đơn trả online hết hạn giữ 08:19–10:03 sáng 24/12 | Quyết cách giữ cho đơn đã trả |
| C10 | V53 · So bảng kê MobiFone | Bảng kê tháng của MobiFone | Gửi bảng kê |
| C11 | Gọi thật, mở Viettel, VNPT | Giấy định danh tên công ty, hợp đồng | Báo khi có |

## Tiến độ

(phiên ghi dưới đây khi xong từng task: giờ, SHA, kết quả)

- 13:03 · A1 bắt đầu: bộ kiểm hành vi API đủ 116 thao tác trên ivr `3135dacb`, chạy nền.
- 13:04 · A3 bắt đầu: coder F6 (khuôn Prometheus, Alertmanager), chỉ đụng `deploy/`.
- 13:07 · **A2 xong:** ghi chú «Gửi AI máy chú – M8-T03 đã có bài kiểm CHT-47, xin ghi đủ mức 1 – 23-12-2026.md» lên Y lúc 13:07:15, mã băm khớp. Bảng chấm 23/12 còn `["1","1p"]` cho M8-T03.
- 13:1x · **A4 xong phần chuẩn bị:** trên .99 có `du-lieu/bank-v78-20261217` (531 đoạn: 522 trùng bank đang chạy, 9 đoạn báo quà; Toàn nghe duyệt 17/12, manifest sau duyệt `121df5a7…`, V78). Bank đang chạy `du-lieu/bank/` 522 đoạn. Khi Toàn kêu deploy (B2), các bước là:
  1. sao lưu cấu hình;
  2. trỏ api, worker, asterisk sang bank mới và ghim mã băm manifest mới;
  3. tạo lại ba dịch vụ;
  4. tạo kịch bản `SCRIPT-GIFT-NOTICE` `v1-gift-notice` bằng API quản trị (soạn, gửi duyệt, duyệt; thử nội bộ một người đủ hai vai, D-m8-181);
  5. chạy `bank-check`, `registry-check`;
  6. gửi một yêu cầu báo quà giả, phải qua được bước kịch bản. Không gọi số ngoài danh sách thử.
- A5 chờ phiên m8 cũ trả thư mục bán hàng (13:1x vẫn còn 135 tệp của bản hẹp, khoá `m8-f3/F3`).
- 13:4x · **A1 xong:** bộ kiểm hành vi API đủ 116 thao tác lượt đầu 115/116, chỉ đỏ ở `recordResult`, ca báo quà. Lỗi có từ 18/12, không do F7: draft.55 (`d1f88f8f`) bắt bên gọi xin kiểu `application/vnd.ginsengfood.ivr.result+json`, còn bộ kiểm chưa đổi theo. Đã sửa bộ kiểm và bộ chấm. Lượt sau: **116/116 PASS**, bài tự kiểm bộ chấm 62 ca PASS. Commit ivr `7f30b555` tại máy, chưa đẩy.
- 13:5x · **A5 xong:** phiên m8 cũ bàn giao (`m8-ban-giao-F3-F5-F10.md` trong ghi chú chung). Nhánh hẹp BP `toan/m8-f3-tong-dai` `47804c97d` đã kiểm: chạy lại 26 lớp trên đúng SHA đạt 301/301; các lớp còn lại trước đó chỉ đỏ vì lỗi loopback của Java trên máy này; giao diện 2173 bài; gitleaks sạch; ghép `dev` không xung đột. Nội dung yêu cầu gộp soạn sẵn (`m8-mr-f3-noi-dung.md`). Thư mục mã đã trả lại, không còn khoá. Chờ Toàn kêu đẩy (B1).
- 14:2x · **A3 xong:** F6 lớp phủ `deploy/m8/canh-bao/` (Prometheus nạp thêm 10 luật SLO, nhận OTLP từ api, worker; Alertmanager `127.0.0.1:19093`, route `chua-gui`; lớp email riêng, mật khẩu SMTP chỉ qua `.env`). Bản chạy mặc định không đổi tới khi `LOP_PHU` có lớp này. promtool 7 tệp test SUCCESS, check config 5 + 10 luật, `test_canh_bao` 11/11. Commit ivr `17de244a`. Sheet M8-112.
- 14:3x · Sửa thêm lỗi do F7: sáu bài kiểm tài liệu trích mã đỏ vì `3135dacb` làm lệch số dòng; dời 84 chỗ trích theo ánh xạ dòng, 93/93 OK. Commit ivr `930b444f`. `kiem-doc-lap/test_e_tai_lieu` còn 3 lỗi cũ ở hai tệp F7 không đụng. Sheet M8-113 (cùng `7f30b555`).
- **Nhóm A xong hết.** Commit tại máy, chưa đẩy: ivr `7f30b555`, `17de244a`, `930b444f` (trên .66 mới tới `3135dacb`); BP nhánh `toan/m8-f3-tong-dai` `47804c97d`, `toandeptrai` `e6dd2d824`; Project Control `a2dbe68` và commit sổ cuối ngày.
- 15:0x · Toàn trả lời 16 việc (D-m8-228). Đẩy F3 BP `cb154560c` (gộp dev 8b817ba62, gỡ xung đột IvrTaskStatusQueryAdapter theo phía dev) = **!122**; ghi chú thứ tự V535 vào !122. ivr `419498dc` một người duyệt, `dab973b2` oasdiff (17 cảnh báo enum phản hồi khai đích danh; oasdiff v1.26.1 ghim trong CI chạy tại máy: 4 lệnh breaking rc=0, changelog khớp).
- 16:20 pipeline 335 → mất điện, hỏng. 18:30 bật lại runner .63; 18:52 **pipeline 337 deploy `dab973b2` lên .99 đạt**. 19:0x Giờ Vàng bản 3 ACTIVE; F4, F10 bật phía bán hàng. F9 đổi bộ tiếng rồi quay lui (phải làm cùng .64). F6 chưa bật (7 HIGH). ARI AwaitingIsolation chờ Toàn.
- 19:3x · m34: env `IVR_PAID_FIRST_ZERO_REVIEW` trên .99 phải giữ khi !120 lên máy (là mặc định khi chưa có bản duyệt trên màn). Gỡ theo thứ tự: duyệt trên màn Cài đặt Giờ Vàng → chờ qua 00:00 → mới gỡ lớp phủ `compose.ivr-luat-chu.yml`. F7 mục 3 xong (BP `8551d25ca`, chưa đẩy); mục 4 m34 đề xuất bỏ vì trùng công tắc mục 6, chờ Toàn.
- 24/12 08:0x · F9 soạn xong phần .64: `~/m8-v78/doi_bank_64.py` trên .64 (`kiem`, `doi`, `lui`; bản gốc `ra-soat/2026-12-17-v78-bank/`, ngoài git), bộ tiếng 531 đoạn đã chép sang, đủ mã băm. Thử bằng bộ nhận giả: đổi, lùi, hỏng giữa chừng rồi lùi đều đạt; **CHƯA CHẠY thật trên .64**, chờ Toàn gõ sudo. Sau `DOI_64=XONG`: đổi .99 bằng `doi_bank_v78.sh`, tạo kịch bản `SCRIPT-GIFT-NOTICE`, bật cờ M3 (Toàn quyết ai bật), rồi Toàn thử E08-1. Lệnh này cũng in số kênh Asterisk, đủ điều còn thiếu để gỡ ARI AwaitingIsolation.
- 24/12 08:15 · **F9 đổi bộ tiếng xong hai máy.** .64: Toàn gõ sudo 08:10:57, `DOI_64=XONG` 08:11:29 (tổng đài bản `a1ee1ee7`, 0 kênh). .99: đổi 08:12 sau khi lượt đưa bản bán hàng `ada6e4c2` xong; 0 `MEDIA_TARGET_MISMATCH`, chép đủ 3322/3322 tệp, ready 200. Kịch bản `SCRIPT-GIFT-NOTICE` `v1-gift-notice` đã soạn, gửi duyệt (IN_REVIEW), khớp nguyên văn mã M8. Toàn giao phiên bật cờ báo quà bán hàng («Bạn bật luôn»); lệnh `bat_co_qua_m3.sh` đã kiểm, **chưa bật** vì kịch bản chưa đủ hai chữ ký (CONTENT, PRIVACY_LEGAL): bật trước thì bán hàng gửi ngay đơn biếu trong 24 giờ và bị M8 từ chối hẳn. Đã đủ ba điều kiểm để gỡ ARI AwaitingIsolation (0 kênh trên .64, 0 lượt dở, worker cũ mất từ 16:36 23/12), chờ Toàn đồng ý ghi tên.
- 24/12 08:25 · **F9 xong phần máy (D-m8-230).** Kịch bản báo quà APPROVED (2 duyệt). ARI `Held` generation 19 sau cô lập và đối chiếu. Cờ `APP_IVR_GIFT_NOTICE_ENABLED=true` trong `.env` bán hàng (sao lưu `.env.truoc-bao-qua-20261224T012030Z`, chỉ đổi một biến). Bán hàng tự gửi đơn biếu `GFEFLSEAUNU6VRH8G2SR` (id 643) lúc 08:21, M8 nhận, tạo việc gọi.
- 24/12 08:21 · **Lỗi do bước đổi bộ tiếng:** chỉ tạo lại api, worker nên `phrase-tts` (chung mạng với worker) mất kết nối, hai đoạn tiếng người tặng và sản phẩm hỏng ba lần, đơn 643 dừng `TTS_PHRASE_NOT_READY`, việc gọi nằm ở chờ nhân viên xem, không chạy lại được theo luật. Đã tạo lại `phrase-tts`, đặt lại hai dòng về PENDING trong CSDL thử, tạo xong 4 giây, chép 3323/3323. Lệnh `doi_bank_v78.sh` đã thêm `phrase-tts`. Cần một đơn biếu mới để thử E08-1.
- **Lỗi mã M8 mới thấy (đã sửa ở `7817f14c`):** đoạn báo quà hỏng đủ ba lần thì treo hẳn, nút thử lại (`speech-phrases:request`) chỉ áp cho đoạn địa chỉ; đơn sau cùng tên hoặc cùng sản phẩm cũng hỏng theo.
- 24/12 08:3x · Toàn «Sửa luôn»: ivr `7817f14c` (tại máy, chưa đẩy, chưa lên .99). Bộ tạo giọng từ chối kết nối thì không tính vào ba lần thử, đoạn tiếng tự tạo lại khi bộ tạo giọng chạy lại; đã nhận chữ mà hỏng thì vẫn dừng sau ba lần. Màn quản trị vẫn không thấy đoạn có tên người (cố ý). Đơn vị 281/281, tích hợp 17/17, bỏ phần sửa thì bài mới đỏ. Sheet M8-115.
- 24/12 10:39 · **ivr `c9979f87` (gồm `7817f14c`) chạy trên .99.** Pipeline 342 dừng ở bước đối chiếu khoá gói vì Ubuntu ra `libc6` 2.39-0ubuntu8.14; cập nhật khoá một dòng, 343 đạt cả bốn ảnh và bước quét. Kiểm sau khi lên: ready 200; `phrase-tts` chung mạng với worker mới; ARI `HELD` generation 20, không cần đối chiếu; 3323/3323 đoạn tiếng READY; kịch bản `v1-gift-notice` APPROVED đủ hai duyệt; cờ báo quà M8 và M3 bật; `REAL_CUSTOMER_CALL_ALLOWED=NO`; nhật ký api, worker không có lỗi. Khoá gói ảnh Asterisk còn `libc6` 8.13, dựng được; lần dựng Asterisk kế tiếp nên nâng.
- 24/12 10:46 · **F9: E08-1 Đạt** với đơn `GFFHRE7VYVVLDBJAAP7C`. Chi tiết ở `SAN_SANG.md` dòng E08-1. Còn E08-3, T02-2 và ghi kết quả vào phiếu Word M8 để máy chú chấm lại.
