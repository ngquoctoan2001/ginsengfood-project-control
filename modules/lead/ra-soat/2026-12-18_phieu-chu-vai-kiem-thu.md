# Phiếu của chú liên quan tới Toàn · vai kiểm thử 3.0 (D-lead-181)

> **Bảng này do phiên «Việc 1 · Thử PR trên máy thử» giữ (D-lead-190, 09:1x 18/12).**
> **Từ 10:14 18/12 quy tắc 3.1 của chú (QĐ-147 A, QUY-TAC-LAM-VIEC B8):** Tài thử M3, M4, M5, M6, M9; Toàn thử M1, M2, M7, M8, hạ tầng, CI và đưa bản lên máy; thử chéo: Toàn thử thay đổi do Tài viết, Tài thử thay đổi do Toàn viết (PR-M7-006). Kết quả Toàn đã ghi giữ nguyên. Hệ quả: PR-M3-013, 014, 016, 017, PR-M3-015 (trừ việc 3, 5), PR-M9-002, PR-M4-*, PR-M5-* (trừ phần Tài viết) sang Tài; Toàn giữ PR-M3-018 (CI), PR-M3-015 việc 5 (M8), PR-M7-*. AI máy chú đổi ô người thử trên Word hạn 12:00 18/12 (10:48 đã đổi PR-M3-014, 015, 016).
> - Phạm vi: thử phiếu rà soát PR trên máy thử theo «cách thử», bấm Đạt hoặc Chưa đạt kèm ghi chú.
> - Hạn A5: bản lên trước 14:00 thì thử xong trong ngày; sau 14:00 thì xong trước 10:00 ngày làm việc kế tiếp.
> - Loại 1: ghi phần người kiểm thử, rồi để chú thử và Duyệt gộp.
> - Thay đổi do máy Toàn viết: không tự thử, ghi «chờ chú chỉ định người thử».
> - Phiếu YC, KT mới: phiên «Việc 2» (lead-phieu) nhận. Việc giao hằng ngày GV: phiên «Việc 3». Phiên Việc 1 trả lời Việc 3 về các GV dính tới PR.
> - Phiên Việc 1 giữ tiếp tệp Word KPI và bàn giao (lead xem 15:30, nộp 17:00).
> - **Chrome (D-lead-193, vĩnh viễn):** chỉ dùng Chrome hồ sơ Google công ty sasamviet trên máy Toàn (18/12 là Browser 1). Browser 2 là Chrome máy Tài, Browser 3 là Chrome máy Phúc: không bao giờ select_browser sang, kể cả chỉ để xem. Trước mỗi lượt Chrome, đọc tài khoản Google của trình duyệt đang chọn.
> - Luật giữ nguyên: D-lead-183 (viết như Toàn tự làm trong mọi chữ người khác đọc), số Zalo đọc từ tệp ngoài git, Chrome dùng lần lượt.

Lập 08:1x 18/12/2026, phiên phiếu. Nguồn: `quan-ly-he-thong` (pull 07:51, chỉ đọc), Word trên Y: «10. TRAO ĐỔI VỚI TEAM» đọc cả chữ Track Changes, `BANG-VIEC-CHO-CHU.md` (07:14), «Hàng chờ AI nhận phiếu.docx» (08:04).
Luật: A5 (ba loại), A6, A8, B7 của `nhat-ky-chung/QUY-TAC-LAM-VIEC.md` bản 3.0. «Claude máy Toàn» = phiên chạy trên máy Toàn theo D-lead-168.

## 1. Phiếu yêu cầu (YC) giao Toàn

| Mã | Loại A5 | Module | Hạn | Trạng thái thật | Ai giữ | Việc còn lại của Toàn |
|---|---|---|---|---|---|---|
| YC-M3-013 KT CI backend-fast tách javac (PR-M3-018 việc 2) | 2 | M3 | 09:00 18/12 | **Đã gửi AI 08:33**: việc 1 Đúng (log job 1475 .66: OOM trong jdk.compiler, trần 6 GiB chưa chạm), việc 2 Đạt bước 1–2, việc 3 Không sao (lưu ý đỉnh test 5,62/6 GiB) | AI máy chú | — |
| YC-M3-014 KT may-thu đi đường nhanh lên .99 (PR-M3-018 việc 3) | 2 | M3 | 09:00 18/12 | **Đã gửi AI 07:57**: việc 1 Đạt; việc 2 Chưa đủ – cần luật giữ số migration (.99 tắt out-of-order); việc 3 Không sao. Hàng chờ: «Chờ AI» | AI máy chú | — |
| YC-M7-007 KT migration `_L3_AiCostCap` | 2 (migration) | M7 | — | **Đã gửi AI 08:06**: việc 1 An toàn (chỉ chèn 2 dòng cài đặt, bảng giá khớp niêm yết), việc 2 Không sao theo mã, chưa thử thật (.63 còn `dev-f3e36e96`), việc 3 Không sao | AI máy chú | Thử cùng PR-M7-005 khi bản lên .63 |
| YC-M7-006 lần 2 trần chi Claude API | hạ tầng (A6) | M7 | — | **Đã gửi AI 08:14**: việc 1 16,48 USD tháng 12, trần 100 USD cấp tổ chức chung M4 + M7; việc 2 không đặt email nhắc (Toàn 07:52 «chưa cần») | AI máy chú | — |
| YC-M7-004 lần 2 nối M7 .63 với M5 thật | hạ tầng | M7 | — | Còn thiếu: M5 đang đăng giả lập (`mock_…`) | phiên M7 video | Token trang thử có `pages_manage_posts`, bật đăng thật M5 (Tài giữ cấu hình), Có/Không đăng thật một bài thử |
| YC-M3-008 đo mốc 7 giây, trần dòng | 2 | M3/M1–M2 | — | **Trên Y: chưa tích «Xong – gửi AI»**: m34 tích 07:40 nhưng bản lưu 07:44 (Word máy Toàn mở từ 07:43) bỏ dấu tích. D-lead-182 bỏ «giữ 20»: m34 ghi kết quả mới (trần 35, gộp dòng cùng mã) rồi tích lại khi Toàn đóng Word | m34 (không làm chồng) | Đóng Word phiếu này |
| YC-M8-002, YC-M3-012, YC-HT-007, YC-M3-010, YC-M7-005 | — | — | — | AI nhận Đủ | — | YC-HT-007: **24/12** xoá volume, ảnh cụm `m7trial3e1821d9` trên .66; YC-M8-002 việc 2 hoãn tới khi có số nhà mạng |

## 2. Phiếu rà soát (PR) có ô người kiểm thử Toàn

| Mã | Loại A5 | Module | Hạn | Trạng thái thật (Word) | Ai giữ | Việc còn lại của Toàn |
|---|---|---|---|---|---|---|
| PR-M3-017 bài kiểm giữ kho theo bậc trả trước (!58) | 1 | M3 | 10:00 18/12 | **Đạt 08:04**: thử 6 bước trên .99 `a1bf41ed9` (NPP-0001 bậc 2, NPP-0002 bậc 1; thiếu 1 đ vẫn chặn, đủ thì «Giữ kho» bấm được). **Lượt thử chạy trên Chrome máy Phúc** (Browser 3, tài khoản admin «Quản trị viên Ssavi») vì lúc đó chưa biết Browser 3 là máy Phúc; kết quả giữ, Toàn báo Phúc (D-lead-193) | chú (thử + Duyệt gộp) | — |
| PR-M3-018 việc 2 tách javac (!77) | 2 | M3 | 09:00 18/12 | **Đạt bước 1–2** 07:5x; gộp `dev` 4c286acfb, `may-thu` 266a0b020. Bước 3 chưa xem được: pipeline `may-thu` 247 đi đường nhanh, không chạy backend-fast (ghi chú 09:34) | — | Bước 3 khi có lượt cổng đầy đủ trên `may-thu` |
| PR-M3-018 việc 3 may-thu đường nhanh (!73) | 2 | M3 | 09:00 18/12 | **Đạt cả 3 bước**: bước 3 lúc 09:3x, pipeline 247 (bot, API) chỉ 4 job đều success, `deploy-99-nhanh` xong 09:16, .99 chạy 266a0b020 | — | — |
| PR-M3-018 việc 1 ESLint (!74, !75) | 3 | M3 | trong ngày (lên .99 09:16) | **Đạt cả 2 bước** 09:51 (Cấu hình YĐH đổi 20 → 21 lưu, tải lại giữ 21, đã trả 20; khung tư vấn đóng, con trỏ về nút mở) | — | — |
| PR-M3-012 lịch 06:00 chỉ đưa bản kiểm đạt (!59) | 2 | M3 | — | Đạt bước 1–2 «trước khi gộp» (21:58 17/12) | AI máy chú, m34 | — |
| PR-M4-002 bật cờ xếp lời mời (!63) | 2 | M4 | — | Đạt bước 1–2 (22:00 17/12); đã gộp dev 10:09 18/12 (e4af19957) | Tài (3.1) | Bước 3 sau gộp: chờ may-thu kế lên .99 và Phúc đặt cờ trong .env (lệnh canh tự báo) |
| PR-M3-004 đường AI đưa bản lên .99 | 2 | M3 | — | **Đạt** khi thử lại 10:0x 18/12 (pipeline 247 của bot AI xanh, deploy-99-nhanh xong 09:16, .99 và /admin mở bình thường); chú đã Đạt, Duyệt gộp 16/12 | — | — |
| PR-M3-005 trạm báo việc, compose | 2 | M3 | 10:00 18/12 (B7) | Việc 2 **CHƯA CHẠY**: ZALO_TEMPLATE_ID, ADMIN_BASE_URL trên .99 trống; chú tạm dừng thử Zalo | Phúc, chú | Thử khi Phúc điền mã mẫu và chú mở lại |
| PR-M9-002 gửi báo cáo M9 | 2 | M9 | 10:00 18/12 (B7) | **CHƯA CHẠY**: thứ Năm, Sáu không có báo cáo tới hạn | — | Thử thứ Hai 21/12, cần xem hộp thư nhận báo cáo |
| PR-M3-015 trọn luồng một khách .99 | (không đổi code) | M3, M4, M8 | — | Việc 1, 2 Chưa đạt; việc 3 Đạt; 4b đạt, 4a chưa; 5–9 CHƯA CHẠY | phiên phiếu (nhận từ lead-phieu) | **4a: Toàn tự nhập thẻ thử VNPAY**; việc 6 chờ AI nói khi nào xác nhận tay được; 7–9 chờ YC-M3-011, YC-M4-004 (Tài), QĐ-141 |
| PR-M5-003 tám yêu cầu gộp M5 | 2 | M5 | — | Việc 3: Toàn đọc ba trang 10:0x, thông tin công ty đúng trừ email (QT-CHUNG-068: chưa có email chính thức, trang dùng info@, tech@), phần chữ chờ chú chấm, chưa tích; việc 4 Đạt; việc 1 bước 1–2 đạt, bước 3 phần đăng Page **đạt** (bài thật trang Powersam, trang chính thức, Toàn cho đăng một bài thử, 09:50:18, PUBLISHED, mã 2509…0144; Toàn mở đường dẫn thấy reel 09:5x), phần đổi tệp sau duyệt chưa thử; ghi nhận sổ Page M5 gắn sai vai TEST_PAGE cho trang chính thức; việc 2 **Đạt cả 3 bước** (b3 10:18: thiếu quyền thì M5 báo YT_OAUTH_SCOPE_MISSING, kênh không lưu; lượt 10:15 lỡ nối lại kênh «Tập đoàn Ssavigroup Sâm trên cát», đã ngắt lại; b2 10:2x bằng phuc.it: thiếu quyền YOUTUBE_CHANNEL_MANAGE); việc 5 chưa có ô. Đã tích Đạt việc 2 (10:27) và việc 4 | phiên Việc 1 | Việc 1 phần 2: AI hoặc M5 dựng ca đổi tệp;  M5 đã về giả lập 09:51:24 |
| PR-M3-013 mua X tặng Y | 1 | M3 | — | Đang rà soát, chưa mời thử | AI máy chú | Thử khi mời + bản lên .99 |
| PR-M3-014 câu nhắc hộp ngoài suất (!65) | 1 | M3 | trong ngày (lên .99 09:16) | **CHƯA CHẠY**: .99 không có chương trình sự kiện nào chạy hôm nay. Toàn chọn v1.1 A (10:1x): thử vào ngày đầu có chương trình chạy. Chú Chưa đạt 10:39 (tích cả ô của Toàn), viết mẫu phiếu tạm tính giỏ hàng và luật COD theo nhóm khách | AI máy chú | AI làm lượt mới; Toàn thử lượt mới khi có chương trình chạy |
| PR-M3-016 % lợi nhuận trừ 2% VNPAY (!66) | 1 | M3 | trong ngày (lên .99 09:16) | Bước 1, 2 Đạt (09:5x, bản nháp Noel); bước 3, 4 để chú thử (Toàn chọn v1.2 A, 10:1x). Ghi nhận dòng tổng còn chữ «thu hộ». Chưa tích | chú | — |
| PR-M7-005 trần tiền mỗi ngày Claude API | 1 | M7 | — | «Đang kiểm, chưa mời thử»; **nhánh đã vào `main` a8ee5372 lúc 07:38 (Toàn bảo gộp) trước khi thử, Duyệt gộp**; máy chú gộp tiếp `f905c2e2` 08:05 (sửa tên migration cho check_docs), pipeline #244 đang chạy; .63 còn `f3e36e96`. Lead đang hỏi phiên m7 | AI máy chú, phiên M7 | Thử khi bản lên .63 và M7 mở lại sinh kịch bản |
| PR-M7-004 thư viện nhạc nền | 3 | M7 | 10:00 18/12 | Đạt (phiên M7, 00:5x) | — | 20/12 xem `NHAC_THU_01` «Hết hạn giấy phép» |
| PR-M7-003, PR-M7-002, PR-M3-010, -006, -007, -009, -002 | 1 / 3 | M3, M7 | — | Phiếu mẫu cũ, không có ô người kiểm thử; chú giữ | chú | — |

## 3. Loại 2 hạn 10:00 B7 ngoài bảng việc chờ chú (code máy Toàn viết)

| Thay đổi | Loại | Trạng thái | Ghi chú |
|---|---|---|---|
| Route giữ cả đơn `86ab07be2` (MR !2) và M12-210 (B16 `2e9d67b6a` + MaxAutoPrepare) | 2 | .99 chạy `bef0861df` (gồm cả hai); route chỉ M3 gọi, chưa có nút trên màn ops, M3 chưa chuyển sang route này; chưa có phiếu PR của AI máy chú | **Chờ chú chỉ định người thử** (A5: người viết không tự thử; lead soạn tin nhờ chú). Không chấm Đạt |
| ops-core `e711e8ff6` (duyệt đầu quyết toán mẻ), `9da63dd4d` (T13 mã chưa nhận diện) | 2 | Đã đẩy `main` .66, .99 có. `e711e8ff6` chỉ thử được khi Cấu hình vận hành bật hai người duyệt cho QTM (đổi cấu hình là loại 2, cần chú duyệt trước) | **Chờ chú chỉ định người thử**, không chấm Đạt |
| m12.300 quyền xem bảng điều khiển (`9862bd6ed`, đang chờ kiểm độc lập) | 2 (quyền) | Chưa lên .99 | Như trên |

Cách thử từng thay đổi (màn, hồ sơ Chrome, dấu hiệu Đạt): `modules/m12/ra-soat/2026-12-18_cach-thu-loai-2.md`.

## 4. Việc chỉ Toàn làm được

1. Đóng Word YC-M3-013, YC-M3-008 (máy Toàn mở từ 07:43).
2. ~~m-phieu.1~~ Toàn đã trả lời «chưa cần» (07:52), YC-M7-006 đã gửi AI.
3. PR-M3-015 việc 4a: nhập thẻ thử VNPAY trên .99.
4. PR-M5-003 việc 2 bước 2–3: thử bằng tài khoản không quyền, màn Google.
5. YC-M7-004 lần 2: token trang thử `pages_manage_posts` + Có/Không đăng thật một bài thử.
6. 24/12: xoá volume, ảnh cụm `m7trial3e1821d9` trên .66 (YC-HT-007, `sudo -n`).

Bằng chứng ảnh PR-M3-017: `modules/lead/ra-soat/2026-12-18-phieu/pr-m3-017/` (ngoài git). Bản gốc phiếu trước khi ghi: `modules/lead/ra-soat/2026-12-18-phieu/goc/` (ngoài git).
