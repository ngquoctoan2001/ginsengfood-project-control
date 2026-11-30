# Trạng thái — m7

Mốc: 29/11/2026 21:3x (UTC+7, Chủ nhật; bản fork máy Lead, đồng bộ từ sổ .63 `~/dev/project-control/modules/m7/TRANG_THAI.md` mốc 28/11 23:05 + kiểm .63 chỉ đọc) · main .63 = origin/main = máy Windows `2aec477` (push 29/11 21:3x, m7.277) · 250 commit 25→28/11 (25/11: 169, 26/11: 57, 27/11: 3, 28/11: 21), 0 commit 29/11 · CI GitLab M7 giữ tắt.
Ai làm gì: mã M7 do phiên Claude trên .63 sửa (phiên A, tab c10 máy Lead qua ssh; Codex chung checkout); bản fork máy Lead là bên DUY NHẤT mở lượt Studio, giữ sổ ở đây (D-m7-083/110).
Stack `m7-m7-*` .63: api/worker ảnh `sualuong-8ca11ad01e58`, web `ui1b-28d1b2da18f7` (UI-1B, D-m7-168), migration tới `20261127120000_L7_ReuseVariant`. Adapter THẬT: AI `claude-subscription`, VIDEO `muse-browser`, TTS `vieneu`, ASR `faster-whisper`, RENDER `ffmpeg`; pipeline `SHORT_VIDEO_KEYFRAME` v3 (TTS 1800 s). UI `https://192.168.1.63:6700` (dev-idp).
Worker `may-dung-63` (systemd, `m7worker`): gói `2aec477f731f`, kiểm sau cài ĐẠT hết, đăng ký RENDER, ASR, TTS, VISUAL_MUSE_BROWSER. **Muse đăng nhập GIỮ ĐƯỢC từ 29/11 21:10** (`~/m7-drive/muse-dang-nhap-mot-lenh.sh`, probe `logged_in_marker:1 prompt_input:1`); máy dựng vào Facebook/Instagram/Meta lâu dài (D-m7-170).
Sẵn sàng **15%** (chấm 11/11, CHƯA chấm lại). Mốc 30/11: ĐỎ.

## Video thật

- **Mốc 1: kỹ thuật xong 25/11 13:50, CHƯA ĐÓNG** vì chưa có chữ ký Toàn (D-m7-087). Video 2 lượt 6 `SV-20261123-001-1348.mp4` (101,3 s, 1080x1920) duyệt T084 bằng `dev-approver` (tác nhân, chấm theo số đo); gói T085 READY 13:48; ASR 0,9341 (ngưỡng dev 0,90), AUTO_CHECK 17/17. Lượt 4 (túi Kraft) và 5 (gói in logo) bị từ chối. DB dev sạch từ 27/11: bản ghi duyệt, gói không còn trong DB; tệp còn ở `~/m7-drive/video/`, sao lưu `~/m7-drive/luu/dev-db-1125-1606.sql.gz`.
- **Luồng AI mới SV-20261128-003** (100 s, 2 nhân vật Thư viện): lượt 1–11 FAILED ngày 28/11 (khung hình, bao bì, nhân vật đã sửa; lượt 4–11 hỏng clip Muse, lỗi 14–20). **Lượt 12 `01a227a5-76fa-759b-afd9-85ed272cde3d`** (29/11 21:11, làm lại từ Clip cảnh 1 của lượt 11, 22/34 bước tái dùng): 9/9 clip Muse thật XONG 21:16–21:44, dựng 115,2 s, rồi **trượt kiểm lời** `GH_TRANSCRIPT_SCRIPT_MISMATCH` (máy nghe nhầm tên riêng; nghi đọc tiếng "Mẫu"); bản xem `ra-soat/2026-11-29-video/` (ngoài git). Toàn xem: nhân vật, sản phẩm không đồng bộ giữa các cảnh.
- **Đang sửa trên .63 (song song, khoá tệp, gộp MỘT gói worker + MỘT lệnh sudo):** phiên A lỗi 21 kiểm lời (`~/m7-drive/p-SUA-LUONG-loi21-2911.txt`, không hạ ngưỡng); phiên B đồng bộ nhân vật + sản phẩm **D-m7-173** (`~/m7-drive/p-DONG-BO-NV-SP-2911.txt`: mỗi cảnh khai đủ nhân vật và dạng sản phẩm hộp/túi/viên/tô cháo, khung hình và clip Muse bắt buộc đính đủ ảnh; Thư viện: hộp 9 ảnh đã duyệt; túi cháo, viên cháo, tô cháo CHƯA có ảnh dùng được → Toàn đưa ảnh vào `ra-soat/anh-san-pham/`; m7.278 = A, D-m7-175). Phiên A đo lượt 12: 0,8877 < 0,90 (D-m7-174).

## Phiếu sửa luồng 27–28/11 (phiên A, kiểm = test lọc, không verifier)

| Lỗi | Kết quả |
|---|---|
| 1, 5, 9 / 6, 7 | adapter thật + Claude thuê bao, hạn 280 s `3d4d02c` / gói worker có `studio-python` `1ea371f` |
| 2, 4 / 3 / 8 | kịch bản AI `acf0cbf` / kịch bản tay có storyboard `826c361` / bộ chọn ảnh Thư viện `e3f50bf`, "Sinh bằng AI" `9e628f0` |
| 10, 12 / 11 / 13 | bao bì hướng C `9cc9ab8` (D-m7-166) / nút làm lại bước `fc9fa0a` / nhân vật theo ảnh gốc `8ca11ad` (D-m7-167) |
| 14 / 18 | driver Playwright quyền 0744 `9b1a5db` (D-m7-169) / chỉ hỏng khi khung chính tới host lạ, danh sách Facebook/Meta vào gói `37c1049` (D-m7-170) |
| 19 / 20 | chờ hết chuỗi đăng nhập Facebook, `WAITFORLOGIN` `b0f3d9b` (D-m7-171) / cửa sổ đăng nhập cùng kho cookie với Playwright, tự chẩn đoán `2aec477` (D-m7-172) |
| UI | giao diện 1B "Mạch theo cảnh" `9f43260` `986bc71` `28d1b2d` (D-m7-168), vitest lọc 159/159 |

## Kiểm, test, cổng

- Bộ đủ: xanh lần cuối 17/11 (`68c9100`); đêm 21/11 (`17f165e`) 2 ĐỎ; **25→29/11 CHƯA CHẠY**. Gần nhất KIEMHEAD 26/11 `3f89b6b`: Domain 7682/7682, Contract 122/122, Architecture 1536/1542, StudioWorker 2232/2358 (126 bỏ qua), Integration lọc 1781/1789. Architecture còn 14 ca đỏ có sẵn ở HEAD.
- Kiểm độc lập: 7 lượt verifier sáng 25/11 (0 lỗi CAO); từ 25/11 11:06 dồn về cổng cuối (D-m7-163), CHƯA chạy. Sổ cổng `docs/06-tracking/DANH_SACH_CONG.md` (`85c0593`): ĐẠT 34, CẦN SỬA 6, CHỜ 57; từ 27/11 chưa có dòng. Kiểm bù 10 task (D-m7-125) chưa làm.
- Mốc 2: có code L2–L9, L12 nhưng adapter giả (M3 `94392a0`, M6 outbox sink giả `91bf778`); GĐ3 (8 task) + GĐ4 (2 task) chưa có; ráp master 70 phút 24:17 (ngưỡng 15:00); UAT đợt 2 T163 v0.5 bản nháp (2/9 tiêu chí BRD đạt hẳn). Còn 57 task / 401 giờ ước (25/11: 110 / 784).

## Việc của Toàn / cần quyết

1. m7.277 XONG 29/11 21:3x: push `37c1049..2aec477`, máy Windows đã pull.
2. Chữ ký Mốc 1 (video 2 lượt 6, D-m7-087) và UAT đợt 2 (T163).
3. `m7-claude-01` hết phiên OAuth: `dev-ai.ps1 -Login -Alias m7-claude-01`; `m7-claude-03` chạm trần tuần tới 30/11 20:00 UTC.
4. Đổi mật khẩu tài khoản ssv và VNC trên .63 (việc an toàn, đề nghị 28/11, chưa xác nhận).
5. **Ảnh thật túi cháo, viên cháo, tô cháo đã nấu** (D-m7-173/175): bỏ vào `modules/m7/ra-soat/anh-san-pham/<dạng>/`, bản fork đưa lên .63 cho phiên B nhập Thư viện.
6. Câu cũ chưa trả lời: `~/m7-drive/bao-08.md` câu 16 (ngưỡng ASR 0,95 hay giữ 0,90 có nhãn), câu 17 (RSK-26 cắt phạm vi hay dời ngày).
- Mã câu hỏi: **m7.275 bị dùng hai lần** (DL-388 ngày 27/11 phiên Codex; câu bao bì 28/11, D-m7-165): gọi câu 28/11 là m7.275b; câu mới từ **m7.278**.

## Nợ (chưa làm)

- Shot nhiều nhân vật (storyboard một `character_ref`); Muse có thể méo chữ hộp ở shot chỉ sản phẩm; EP-255 chưa trả `library_frame_image_id`.
- Cổng Claude không nhận "OAuth session expired"; guard bắt nhầm "còn một gói", "ngày mai".
- `M7_MUSE__EXTRAHOSTS` theo tên đầy đủ: CDN Facebook đổi tên máy thì điều hướng khung chính vẫn hỏng (đọc `GH_MUSE_NAVIGATION_BLOCKED host=` rồi thêm).
- UI-1B: EP-081 thiếu bước cũ và `queued_at` nên sơ đồ không đếm số lần vẽ lại.
- Sheet: cập nhật lần cuối 19/11, chưa ghi từ 21/11 (ghi ở máy Lead theo `trang-thai-task.md` khi Toàn bảo). `SAN_SANG.md` chấm 11/11: cần `/ke-hoach` chấm lại.
- DL-385 (27/11, bỏ Kho Media của ops-core khỏi M7) là thay đổi liên module: đã báo phiên lead (`hop-thu/lead-2026-11-29-m7-dl385.md`).

Ranh giới: push chỉ theo lời Toàn từng lần; dữ liệu MẪU, không phát; không migration DB dùng chung, không UAT/production nếu Lead chưa nói rõ; không dùng mật khẩu Toàn dán vào chat. D-m7-067, 069…097, 099…172 vẫn hiệu lực.
