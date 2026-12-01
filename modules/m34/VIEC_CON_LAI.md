# m34 — Theo dõi việc còn lại (M3 bán hàng, M3 vận chuyển + thanh toán, M4, M3 → M8)

Cập nhật: **01/12/2026 00:3x** (đồng hồ máy) · phiên m34 · nguồn: `SAN_SANG.md`, `wp/LUOT-99.md`, `nghiem-thu/NT-99.md`, `wp/SO-THU-EMAIL-STAFF.md`, cổng Nguy hiểm 27–28/11, rà báo cáo tuần Phúc/Tài kỳ 14/11–29/11 (`C:\Projects\bao-cao-tuan\2026-11-14_2026-11-29\…-ra-soat.md`), sổ m8 (`../m8/VIEC_CON_LAI.md`, `../m8/TRANG_THAI.md`).
Luật tệp: việc xong chuyển lên khối **XONG** ở đầu bảng (giữ mã), ghi ngày xong và bằng chứng; mỗi lượt phiên m34 trả lời đều nhắc tệp này và đề xuất việc kế tiếp theo mã V; việc mới thêm mã kế.
Repo công khai: không ghi số điện thoại (kể cả băm số thử), email, mật khẩu, khoá vào tệp này. Băm số thử chỉ ở `ra-soat/so-thu-rieng/` (gitignored).
Lên .99 phía M3/M4 chỉ Phúc (D-lead-060). Hệ thống đang dev/test, chưa khách thật (D-lead-066).

**Trạng thái:** XONG · ĐANG LÀM · CHỜ (đợi người khác) · CHƯA LÀM · CHẶN (đợi việc khác xong)

## Bước kế tiếp đề xuất

1. **V13** — Toàn nhắn Phúc lên bản `dev` `aef4c27e5` (30/11 14:06: có sửa N6, cảnh báo trần 0 và nhánh M4/M9 chú Dũng Phúc đã gộp) trên .99 và gửi riêng dòng `OTP_TEST_PHONES` (đã ghép sẵn ở `ra-soat/so-thu-rieng/OTP_TEST_PHONES.txt`). Đây là nút thắt: V15–V19 đều chờ V13. M12 đã xong lượt chuyển Production 08:53, Phúc lên lúc nào cũng được.
2. **V38** — Toàn chọn thước chốt cổng chặn an toàn đường Page (m34.157, đề xuất T2) và các câu quyết còn treo.
3. m34 đã xong mọi việc tự làm được trên đường găng (V21, V24, V41, ca kiến trúc V42; 30/11). Việc tiếp chờ V13 (Phúc lên máy) và V38 (Toàn quyết); rảnh thì V37 rà task Phúc/Tài khi Toàn chọn.

## Bảng trạng thái

| Mã | Việc | Nhóm | Ai | Hạn | Trạng thái | Phụ thuộc | Ghi chú / bằng chứng |
|---|---|---|---|---|---|---|---|
| V01 | Chốt bản chạy 30/11 "mở hết" (COD + VNPAY sandbox, Giờ Vàng, chat AI hiện, hãng sandbox; huỷ tay, tồn thử, gỡ dữ liệu mẫu, nối M3 → M8 cách A) | Mốc 30/11 | Toàn | 28/11 | **XONG** 28/11 11:3x | — | D-m34-136; `wp/LUOT-99.md`, `nghiem-thu/NT-99.md` sửa theo |
| V02 | Bộ đủ BE/FE một lần trước lượt .99 | Cổng | m34 | 28/11 | **XONG** 28/11 00:19 | — | BE 96.072 ca, 68 lỗi, 0 ở tiền/migration/IVR; FE 12.854 ca, 10 đỏ; build đạt; `ra-soat/2026-11-28-bo-du-do.md` |
| V03 | Cổng Nguy hiểm luật gọi phía M3 + sửa T2 (gọi lại, kiểm hàng không trả lời được thì chờ nhân viên, không huỷ) | Nối M3 → M8 | m34 | 28/11 | **XONG** code 28/11 | — | `776ab3a8f`, `ra-soat/2026-11-27-cong-nguy-hiem-luat-goi.md`; lên máy ở V13 |
| V04 | Màn Tỉnh–Vùng hết 502; tên tiếng Việt 3 quyền điều kiện gửi đơn | Quản trị IVR | m34 | 28/11 | **XONG** code 28/11 | — | `a0cbd840d`, `cc91fc555`; lên máy ở V13 |
| V05 | Nút "Huỷ đơn" ở chi tiết đơn quản trị có chọn lý do (huỷ tay) | Đặt hàng | m34 | 27/11 | **XONG** code 27/11 | — | `ab106e2d9`; lên máy ở V13 |
| V06 | Nhập trần cuộc gọi mỗi ngày + soạn 2 bảng luật (24/7 3 cuộc, Giờ Vàng 2 cuộc) trên màn M3 | Nối M3 → M8 | Toàn | 28/11 | **XONG** 28/11 14:02 | — | Duyệt bằng tài khoản System Administrator (M8 cấm tự duyệt); trần 1.000 cuộc / 60.000 giây |
| V07 | Bật nối M3 → M8 + luật gọi mới trên .99 | Nối M3 → M8 | Phúc | 28/11 | **XONG** 28/11 14:24 | — | Trên ảnh cũ `4e5d26ae` (chưa có T2); m8 bật lịch giả lập 14:26 |
| V08 | Khách chỉ xác minh email không bị chặn (COD sang nhân viên) + số thử để M8 gọi thật + 2 nhãn chính sách M8 | Nối M3 → M8 | m34 | 28/11 | **XONG** code 28/11 | — | `19e984c6a`, `b92d17034`, `d89c6f6bd`; cổng Nguy hiểm ĐẠT 319/319; Sheet M3-227/228; lên máy ở V13 |
| V09 | M4 trả lời trên Page: khai chế độ adapter + chặn an toàn đường Page (thẻ/OTP, thuốc, sữa/hành, hộp hỏng) | M4 Page | m34 | 28/11 | **XONG** code 28/11 | V38 (thước) | `07f9a9903`, `083a0475f`…`96322590c`; verifier 10 vòng, T2 ĐẠT; Sheet M4-035 Đang làm tới khi Toàn chọn thước |
| V10 | Ghim hợp đồng M8 draft.52 + sửa test đếm quyền IVR sau V414 | Nối M3 → M8 | m34 | 29/11 | **XONG** 30/11 09:21 | — | `bcf862b5b`, `c557596c1`; test ghim 8/8, IvrAdminPostgresTest 36/36; Sheet M3-229; lên máy ở V13 |
| V11 | Rà báo cáo tuần Phúc/Tài kỳ 14/11–29/11 | Sổ | m34 | 29/11 | **XONG** 29/11 21:2x | — | 3 bản `…-ra-soat.md` trong thư mục kỳ; dữ kiện phần Toàn gửi m8 ghép báo cáo |
| V12 | Cất băm 2 số thử ở chỗ riêng | Nối M3 → M8 | m34 | 28/11 | **XONG** 28/11 | — | `ra-soat/so-thu-rieng/` (gitignored) |
| V24 | Cập nhật sổ chung luật gọi phần M3 (đang ghi "chưa lên .99") | Sổ | m34 | 30/11 | **XONG** 30/11 11:10 | — | hàng M3-07 + dòng nhật ký 30/11 trong `../lead/wp/theo-doi-luat-goi.md` (mã trên .99 từ 27/11, bật 28/11 14:24, bản sửa chờ V13) |
| V41 | Đóng phiếu cũ (`luat-goi-m3`, `GOI-LENH-NOI-M8-THAT`, `ivr-menu-kit-2711`, `ivr-admin-99`, `khung-e-1811`, …) | Sổ | m34 | 03/12 | **XONG** 30/11 11:1x | — | 15 phiếu có dòng ĐÓNG ở đầu (`wp/luat-goi-m3.md`, `ivr-*`, `khung-e-1811`, `M34-VH-*`, `NM3-*`, `chuyen-may-99`, `M3-181-phia-toan-99`, `deploy-m4-99-sep-test`, `M3M8-WP0910`, `kien-truc`, `cau-hinh`); giữ `GOI-LENH-NOI-M8-THAT` (hướng dẫn hiện hành), `SUA-SAU-RA-SOAT-NKB` (V27) |
| V21 | Trả nợ luật gọi phía M3: N2 đơn 24/7 COD chờ nhân viên quá 24 giờ bị job cũ huỷ; N3 trần = 0 làm mọi đơn tự xác nhận; N6 đọc lại khi mất kết quả cùng kiểu T2; nợ gọi lại (`LOCAL_CALLER_RESTRICTED`, đua lúc `settle`); ca Postgres hết giờ 5 giây | Nối M3 → M8 | m34 | 05/12 | **XONG** mã 30/11 12:0x | — | N6 `af0e68d16` (verifier ĐẠT, đột biến 4/4) + 3 nợ nhẹ verifier `23d1d336c` + N3 `d7fd5e4fe`; sóng chiều (`wp/SONG-3011-CHIEU.md`): nợ gọi lại M3-05 `4b66bd7aa` (verifier ĐẠT, Sheet M3-232), N1 không cần mã M3 (bộ đọc khớp draft.52); N2 giữ luật 24 giờ T-781 (D-lead-066); nợ còn lại dời sau 30/11; trên GitLab `aef4c27e5`, lên máy ở V13; Sheet M3-230; `wp/V21-NO-LUAT-GOI.md` |
| V40 | Đưa lớp `compose.cong-khai.yml` của .99 vào git (không bí mật) | Vận hành | m34 | 03/12 | **XONG** 30/11 16:0x | — | `b7e90136f`: `compose.cong-khai.yml` + `compose.ivr-noi-m8.yml` chép y nguyên .99, README mục 18, `test_lop_phu_99.py` 19/19; Sheet M3-233. `compose.guard-thu.yml` (quyền 600, của Phúc) Phúc tự đưa vào git |
| V22 | Điều kiện gửi đơn: sửa T1/T3, chốt bộ đếm "đã quay số" trong 30 ngày; số bị chặn + bằng chứng hết hạn nay đi nhân viên (xét lại) | Nối M3 → M8 | m34 | khi bật | **XONG** mã T1 + T3 30/11 20:0x | — | T3 `ccdb55332` (test Postgres V414–V416, 18 ca); T1 `dba56b590` (Giờ Vàng tuyến nhân viên quá hạn vẫn Xác nhận/Huỷ; trần 0 ghi `LIMIT_REACHED`); Sheet M3-235. CÒN trước khi bật điều kiện gửi đơn: verifier độc lập một lần; đơn Giờ Vàng đã thu tiền ở tuyến nhân viên cần đường huỷ kèm hoàn tiền; chốt bộ đếm "đã quay số" 30 ngày. `wp/SONG-3011-CHIEU.md` |
| V13 | Phúc lên bản `dev` `aef4c27e5`: thêm dòng `OTP_TEST_PHONES` (gửi riêng), giữ nguyên lớp nối + `M8_RULES`; cài cron cảnh báo; dọn hàng/dữ liệu/tài khoản mẫu; M4 Page: bật đường + khoá riêng (chế độ trả lời chỉ đặt sau V38) | Lên .99 | Phúc (Toàn nhắn) | 30/11 | CHỜ | — | m8 kiểm 30/11 09:10: .99 vẫn `4e5d26ae`. Dòng `OTP_TEST_PHONES` đã ghép đủ 30/11 09:5x (băm 2 số khớp m8, email Toàn) trong `ra-soat/so-thu-rieng/OTP_TEST_PHONES.txt` (gitignored) — Toàn gửi riêng Phúc. Tin nháp + phiếu: `ra-soat/2026-11-28-tin-nhap-phuc-tai.md`, `wp/LUOT-99.md`, `wp/SO-THU-EMAIL-STAFF.md` |
| V14 | Quyền trên .99: tạo tài khoản Phúc; người duyệt luật thứ hai khác người soạn; nhân viên hàng chờ có `ORDER.IVR_HOLD.STAFF_OVERRIDE` | Lên .99 | Phúc, Toàn | 30/11 | CHƯA LÀM | — | Hệ thống chặn tự cấp quyền |
| V15 | Đặt 2 đơn COD thử, kiểm trọn vòng M3 → M8 → gọi giả lập → kết quả về M3 → hàng chờ nhân viên | Nối M3 → M8 | Toàn đặt, m8 kiểm | 30/11 | CHẶN | V13 | = m8 V11. 0 đơn vào M8 trên .99 từ 14/11 |
| V16 | Phiếu nghiệm thu .99 NT-99 (mục A–H: khách mua COD/VNPAY sandbox/Giờ Vàng, hãng báo phí, hàng chờ nhân viên, huỷ tay, chat, quản trị IVR) | Mốc 30/11 | Toàn, Phúc | 01/12 | CHẶN | V13 | `nghiem-thu/NT-99.md`; chưa ô nào có kết quả |
| V17 | Chạy lại bộ tình huống nối M3 → M8 (đang 8/10 trên bản cũ): E01–E10, không nghe, sai phím, gọi lại; Toàn ký E02/E03 | Nối M3 → M8 | Toàn, Phúc, m8 | 01/12 | CHẶN | V15 | = m8 V13; `../m8/wp/K99-E99-tren-99.md` |
| V18 | Gọi thật vào 2 số thử qua tổng đài .64 | Nối M3 → M8 | Toàn cho từng lượt | 01/12 | CHẶN | V13, m8 V14–V16 | = m8 V17; phía M3 chỉ cần V13 |
| V19 | m34 đọc lại cờ `be` trên .99 sau lượt Phúc (chỉ đọc, lọc tên) | Lên .99 | m34 | sau V13 | CHẶN | V13 | NT-99 mục A2; D-m34-121 cần Toàn cho lại quyền ssh đọc |
| V20 | Ký hợp đồng nối M3 – M8 (đang ở dạng nháp, M3 chưa ký) | Nối M3 → M8 | Toàn | 05/12 | CHƯA LÀM | V17 | Điều kiện để cổng liên module (G2) đạt; `docs/api-changelog.md` repo ivr |
| V23 | Quản trị IVR: thử trình duyệt Giọng đọc + Trần gọi với M8 thật; thử Cước gọi đầu-cuối; nút tạm dừng/mở lại hàng đợi (chưa đặt tài khoản chủ hệ thống) | Quản trị IVR | Toàn, m34 | 03/12 | CHƯA LÀM | V13 | D-m34-115; giọng mới do m8 V25 |
| V25 | Mở M4 trả lời trên Page: Phúc đặt chế độ trả lời `DEV`; Tài bật biến AI riêng ở M5 (.98) + cắm khoá; Meta duyệt app | M4 Page | Phúc, Tài | 01/12 | CHỜ | V38, V13 | Tới khi Meta duyệt chỉ tài khoản có vai trò nhận trả lời |
| V26 | Nối kho M1-2 ↔ M3: giữ/nhả hàng thật, báo tin kho, tách thùng ra hộp, bộ 18 tình huống | Nối kho | Toàn, Phúc, m12 | 07/12 | CHẶN | kho có tồn thật | M3 đã hỏi tồn 13.661 lượt/48 giờ (m12, 29/11). 30/11 09:56 M12 `d804d4449` (D-m12-151): hỏi tồn theo "hộp" đã tính cả thùng × số hộp/thùng (M3 không sửa mã); nhưng lệnh GIỮ theo hộp chưa tự mở thùng — kho chỉ có thùng thì giữ hộp 409 → làm cùng NK-b trước khi bật giữ hàng |
| V27 | Gói NK-b | Nối kho | m34 | — | CHỜ | Toàn lệnh | Tạm dừng (`wp/SUA-SAU-RA-SOAT-NKB.md`) |
| V28 | Khách tự huỷ đơn; quyền huỷ đơn chưa gán vai; việc tự huỷ đơn hết hạn đang tắt (M3-110) | Đặt hàng | Phúc | 02/12 | CHƯA LÀM | — | D-m34-125; cần thu hồi việc gọi M8 khi đơn đang chờ gọi |
| V29 | Đăng nhập quản trị: bỏ 404/423 với email lạ (D-m34-098); sửa bộ test đăng nhập đỏ; cổng Nguy hiểm đăng nhập/phân quyền; nhóm XII 0/16 Đạt | Đăng nhập | Phúc | 03/12 | CHƯA LÀM | — | `…-M3-ban-hang-ra-soat.md` |
| V30 | Migration điểm theo hạng đổi số trước khi commit: nay phải ≥ V422 (V417–V421 đã dùng cho M4 chú Dũng, vào dev 30/11) | Hội viên | Phúc | 30/11 | CHƯA LÀM | — | Tin nháp 28/11 ghi V417, đã cũ |
| V31 | Giờ Vàng: giữ hàng tới khi có kết quả (bỏ mốc 48 giờ cho đơn chờ xác nhận) | Giờ Vàng | Phúc | chờ chốt | CHỜ | m8.164 | Đảo D-m34-111 cho nhóm đơn này khi Toàn chốt |
| V32 | Phúc nộp báo cáo tuần 22–29/11; sửa 3 lệch lặp; ghi SHA vào Sheet | Sổ | Phúc | 01/12 | CHƯA LÀM | — | `…-M3-ban-hang-ra-soat.md` |
| V33 | VNPAY thật + đối soát giao dịch treo (M3-018/019); so chữ ký thời gian hằng định; khoá riêng mã truy cập đơn | Thanh toán | Tài | trước VNPAY thật | CHƯA LÀM | — | 0 commit tới 29/11 |
| V34 | Vận chuyển: phí vận đơn qua bước chặn phí bất thường; GHN đọc "30.000" thành 30 đồng; SPX thử; một vận đơn sandbox (T-99); dự phòng phí nội bộ khi hãng lỗi (chờ V38) | Vận chuyển | Tài | 01/12 | CHƯA LÀM | — | `…-M3-van-chuyen-thanh-toan-ra-soat.md` |
| V35 | M4: bằng chứng khoá Claude chạy (log `status=OK`); chạy lại 20 kịch bản trên .99; vá 5 câu hộp hỏng ở chat web; lưu trạng thái hội thoại; verifier trước khi bật AI tự soạn câu | M4 | Tài | 03/12 | CHƯA LÀM | — | `…-M4-tu-van-ai-ra-soat.md`, `ra-soat/2026-11-28-gui-tai.md` §6 |
| V36 | Tài nộp báo cáo tuần 22–29/11; sửa Sheet M3-166, M3-017, M4-029, M4-030 | Sổ | Tài | 01/12 | CHƯA LÀM | — | Hai bản rà Tài |
| V37 | Chạy `/ra-soat` đủ task chờ rà trên Sheet (M3 81, M4 4) | Sổ | m34 | sau 30/11 | CHỜ | Toàn quyết | Đếm 29/11 |
| V38 | Toàn quyết: thước cổng Page (m34.157); mật khẩu 4 ký tự; xoá 183 tệp test đầu-cuối; V412 cổng hồi tố; hạn Sheet quá 30/11; dự phòng phí nội bộ; OWN-456 thay Chú duyệt câu công dụng; ~~thứ tự gộp nhánh M4 chú Dũng / `dev015`~~ (hết cần: Phúc gộp vào dev 30/11); m8.164 | Quyết định | Toàn | 01/12 | CHỜ | — | Chi tiết ở 3 bản rà và `TRANG_THAI.md` |
| V39 | Sao lưu .99 ra ngoài máy (dữ liệu M3) | Vận hành | Anh Tuấn, Toàn | 05/12 | CHỜ | — | Phiên lead theo dõi |
| V42 | CI GitLab: mỗi lần đẩy chạy 2 pipeline (nhánh `dev` + `toandeptrai`, ~1 giờ 15 trên máy .63); hết phút máy GitLab nên `build-images` không chạy; `backend-fast` đỏ 4 ca: kiến trúc `OrderIvrDispatchRuleOpenApiContractTest` dùng cấu hình module IVR (M3-023, m34), `StagingDataNoProductionLeakBootTesterTest` ×2 (câu báo khởi động đổi), `AdminProgram247RecordOpenApiContractTest` (ảnh chụp lệch) | CI | m34 (ca kiến trúc), Phúc (cấu hình CI, 3 ca còn lại) | 03/12 | CHỜ | — | D-m34-143: chỉ Phúc chạy CI bấm tay + dựng ảnh. Ca kiến trúc (phần m34) **XONG** 30/11 `07444a542`, đã đẩy (`aef4c27e5`, Sheet M3-231). Phúc sửa một phần `342adc7dc` (đẩy `toandeptrai` không tự chạy, dựng ảnh trên .63). **D-m34-144 (14:47): m34 tắt hẳn tự chạy** — huỷ 2 pipeline đang chạy/chờ, `workflow.rules` chỉ còn bấm tay + lịch (`b26bbcc16`, test khuôn 35/35, đẩy không ra pipeline). Còn của Phúc: 3 ca đỏ, dọn rule push/MR thừa trong nhóm luật job; tin + chi tiết `ra-soat/2026-11-30-gui-phuc-ci.md` ĐÃ GỬI 30/11 10:5x. Pipeline #3130118345 / #3130118484 (30/11, `c557596c`) |
| V43 | 4 thực phẩm chức năng nhập ngoài (BojoSAM, NeuroSAM, PowerSAM, BeautySAM; D-m12-152): M12 .99 có loại hàng từ 30/11 16:02 (`623a7f51b`); Toàn nạp số thử ra UUID; Phúc thêm sản phẩm, nạp liên kết, nguồn tồn M2 (KHÔNG đặt MANUAL), đơn vị Hộp, giá web cũ | Nối kho | Toàn, Phúc (m12 soạn tệp) | 03/12 | CHỜ | UUID từ Toàn | m34 đối chiếu 30/11 16:1x: M3 KHÔNG cần sửa mã (nguồn tồn theo SKU, mặc định M2, không gieo MANUAL; `sellable_uoms` đọc lỏng; kho không đọc `dietary_type`). QT-CHUNG-007/M3-QT-022 không áp cho 4 mã này. Sau khi Phúc nạp: m34 đọc .99 kiểm liên kết + nguồn M2 |
| V44 | Chặn an toàn chat web bị nới: "người già có kỵ món nào không" nay tự gợi ý món thay vì chuyển người tư vấn (`DietAvoidPhrasesChatTest` 6 đỏ, bộ đủ 01/12) | M4 | Tài (có thể chú Dũng) | trước khi lên .99 | CHỜ | Tài sửa + verifier | `ra-soat/2026-12-01-bo-du-do.md`, tin nháp `ra-soat/2026-12-01-tin-nhap-phuc-tai.md` (CHƯA GỬI) |
| V45 | Migration V430 của Phúc hở thang V422–V429 (`GoldenHourRulesPolicyGuardMigrationContractTest`); 4 tệp test giao diện đỏ sẵn | CI | Phúc | 02/12 | CHỜ | — | như V44 |

## Hướng dẫn từng việc

### V13 · Phúc lên bản mới trên .99
1. ~~Toàn báo m34 email nhận mã thử~~ XONG 30/11: dòng `OTP_TEST_PHONES` đầy đủ ở `ra-soat/so-thu-rieng/OTP_TEST_PHONES.txt` (gitignored, băm đã đối chiếu khớp m8). Toàn chép dòng đó gửi riêng cho Phúc (không dán nhóm).
2. Toàn gửi tin nhờ Phúc (tin nháp cuối `ra-soat/2026-11-28-tin-nhap-phuc-tai.md`) kèm phần "Lên .99" của `wp/SO-THU-EMAIL-STAFF.md` và `wp/LUOT-99.md`.
3. Phúc trên .99, thư mục `/data/ginsengfood-business-platform`: sao lưu `.env` → lên `dev` `aef4c27e5` → thêm `OTP_TEST_PHONES` → **giữ nguyên** `APP_IVR_INTEGRATION_ENABLED=true`, `IVR_RULES_MODE_24_7=M8_RULES`, `IVR_RULES_MODE_GOLDEN_HOUR=M8_RULES` → cài cron cảnh báo, dọn dữ liệu mẫu theo `wp/LUOT-99.md` → khởi động lại backend, chờ khoẻ.
4. M4 Page cùng lượt: `AUTH_M4_CHANNEL_ADVISE_ENABLED=true` + khoá riêng `M4_CHANNEL_SERVICE_TOKEN` (sinh trên máy, nhắn riêng Tài); `AI_CHANNEL_ADAPTER_MODE` để TRỐNG tới khi V38 chốt thước.
5. **Kiểm đạt:** ảnh backend = `aef4c27e5`, Flyway lên V421 (V417–V421 là M4 chú Dũng; bộ gửi chăm sóc tắt mặc định, cờ `ai.care-notices.enabled`), 3 cờ nối còn, health 200; m34 đọc lại cờ (V19), m8 kiểm phía M8.
6. **Lùi:** Phúc về ảnh `4e5d26ae` và `.env` đã sao lưu. Báo m8 giờ lên.

### V14 · Quyền trên .99
1. Tạo tài khoản cho Phúc (hoặc người duyệt thứ hai) trên quản trị .99.
2. Gán `IVR.RULE.APPROVE`, `IVR.DISPATCH_RULE.APPROVE` cho người duyệt (khác người soạn); gán `ORDER.IVR_HOLD.STAFF_OVERRIDE` cho nhân viên làm hàng chờ.
3. **Kiểm đạt:** người duyệt thấy nút Duyệt ở màn Luật gọi; nhân viên thấy nút Xác nhận / Không xác nhận ở hàng chờ.

### V15 · Hai đơn thử trọn vòng
1. Toàn đặt 1 đơn COD bằng số MobiFone thử (mã về email ghép) và 1 đơn COD khách mới chỉ có email.
2. **Kỳ vọng:** đơn số thử sang M8, gọi giả lập 3 cuộc "không nghe máy" (phút 0 / 7,5 / 14,5), khoảng 17 phút sau về M3 và vào hàng chờ nhân viên; đơn chỉ có email không sang M8, vào thẳng hàng chờ nhân viên (tuyến STAFF_MANUAL).
3. Nhân viên (Toàn đóng vai) bấm Xác nhận ở hàng chờ: đơn sang "Đã xác nhận", nhật ký đơn ghi người bấm.
4. Ghi kết quả vào `nghiem-thu/NT-99.md` mục C2 và `../m8/wp/K99-E99-tren-99.md`, không ghi số.

### V16 · Phiếu nghiệm thu .99
Theo `nghiem-thu/NT-99.md`, mỗi mục ghi ĐẠT / KHÔNG / CHƯA CHẠY kèm giờ; lỗi chặn thì sửa và lên lại (D-m34-136). VNPAY sandbox không thu tiền thật: đơn "Đã thanh toán" phải đối chiếu trước khi giao.

### V20 · Ký hợp đồng nối
1. Sau V17, m34 soạn biên bản: draft.52 (`f47bac93…`) + callback 1.1.0-draft (`323ba1d2…`) khớp hai phía, các ca E đạt trên bản mới.
2. Toàn ký phía M3; m8 đổi trạng thái hợp đồng khỏi `DRAFT` theo luật repo ivr.

### V21 · Nợ luật gọi phía M3 (XONG mã 30/11: N6 + N3; chi tiết `wp/V21-NO-LUAT-GOI.md`)
1. Ưu tiên N2 (đơn 24/7 COD chờ nhân viên quá 24 giờ bị job huỷ cũ huỷ) và N3 (trần = 0 làm mọi đơn tự xác nhận) vì đụng đơn thật khi chạy lâu.
2. Mỗi nợ: test đỏ trước, sửa, test lọc; vùng Nguy hiểm (huỷ/hoàn tiền) → verifier một vòng trước khi lên.

### V23 · Quản trị IVR
1. Sau V13: mở từng màn `/admin/ivr/voices`, `/regions`, `/configuration`, `/reports` (Cước gọi) với M8 thật trên .99, ghi lỗi.
2. Nút tạm dừng / mở lại hàng đợi: cần đặt `app.ivr-admin.privileged-user-id` (D-m34-115) — Toàn quyết có đặt trên .99 không.

### V24 · Sổ chung luật gọi (XONG 30/11 11:10)
Sửa các hàng M3-02…M3-07 trong `../lead/wp/theo-doi-luat-goi.md`: mã trên .99 từ 27/11 (`4e5d26ae`), bật 28/11 14:24, T2 + ghim draft.52 chờ V13; thêm dòng nhật ký. (Phiên lead giữ tệp; m34 chỉ sửa hàng M3.)

### V25 · M4 trên Page
1. V38 chốt thước → Sheet M4-035 Hoàn thành.
2. Phúc đặt `AI_CHANNEL_ADAPTER_MODE=DEV` trên .99; Tài bật biến AI riêng ở M5 (.98), cắm khoá Phúc gửi, nhắn thử Page bằng tài khoản có vai trò.
3. **Kiểm đạt:** câu thường có trả lời; câu báo hộp hỏng / thuốc / thẻ chuyển người.

### V38 · Quyết định chờ Toàn
Mỗi câu một dòng trong `TRANG_THAI.md` mục Câu hỏi mở; trả lời xong ghi `QUYET_DINH.md` (`/quyet`) và sửa việc liên quan trong tệp này.
