# Trạng thái — m7

Mốc: 30/11/2026 13:0x (UTC+7, thứ Hai; bản fork máy Lead) · **origin/main M7 = main .63 = máy Windows = `5c30432`** (push 12:5x theo D-m7-180 tới `b7ed294`; push 13:5x theo m7.283 4 commit UI-A) · CI GitLab M7 giữ tắt.
Ai làm gì: mã M7 do phiên Claude trên .63 sửa (phiên A `ada148db`, phiên B `2b1619a8`, phiên UI-A `5002a188` chạy nền `claude -p`); bản fork máy Lead là bên DUY NHẤT mở lượt Studio (từ 30/11 12:4x qua API web bằng phiên dev-idp `~/m7-drive/lam_lai_luot.py` vì Chrome chưa nối tài khoản mới), giữ sổ ở đây (D-m7-083/110).
Stack `m7-m7-*` .63: api/worker `sualuong-33cde98998da` (lỗi 22 + lỗi 23 + UI-A), web `ui1b-5c30432f4c09` (UI-A xong 13:2x). Adapter THẬT: AI `claude-subscription`, VIDEO `muse-browser`, TTS `vieneu`, ASR `faster-whisper`, RENDER `ffmpeg`. UI `https://192.168.1.63:6700` (dev-idp).
Worker `may-dung-63` (systemd): gói `bae693854704` (lỗi 23, Toàn sudo 12:3x), kiểm sau cài ĐẠT hết, ONLINE; Muse đăng nhập giữ được từ 29/11 21:10; trần ảnh Muse 4 + ghép bảng chạy đúng.
Sẵn sàng **54%** (`/ke-hoach` 30/11, `SAN_SANG.md`; 11/11: 15). Chạy thật 30/11: ĐỎ (chưa máy riêng, G3–G8 chưa đạt). Toàn quyết m7.284–289 → D-m7-181…186 (bản nội bộ .63, ASR 0,90 cả hai, KHÔNG dời việc, M3 chỉ đọc phiên, sao lưu ra .99, edge 127.0.0.1 + hầm). **Sóng 1 đang chạy** (16:1x, 4 phiên nền trên .63): A WP42, B WP43, UI-A WP45, C `e6dadb29` WP46 + WP49.

## Video thật

- **Mốc 1: kỹ thuật xong 25/11, CHƯA ĐÓNG** (chữ ký Toàn, D-m7-087). Video 2 lượt 6 ASR 0,9341, AUTO_CHECK 17/17; tệp `~/m7-drive/video/`.
- **SV-20261128-003** (100 s, 2 nhân vật Thư viện): lượt 12 (29/11) 9/9 clip, trượt kiểm lời 0,8877. Sáng 30/11: "Sinh bằng AI" từ trạng thái lỗi (D-m7-176) → v6 bị chặn `BANNED_SPECIFIC_DATETIME` ("Sáng nay,", FR-CLM-013) → bản fork sửa tay "Buổi sớm," → **v7** GREEN, 7 shot hai nhân vật.
- **Lượt 13 `01a22a49-68d6-70dd-bc5a-d9c7f7b00ddf`** (09:29–10:40): 9/9 clip Muse thật, kit D-m7-173 đúng (hai nhân vật cần 5 ảnh → ghép bảng nhân vật, gửi 3); RENDER 116,3 s 1080x1920 −13,4 LUFS; **trượt Kiểm lời đọc**: điểm chung 0,919 ≥ 0,90 nhưng câu bắt buộc tên công ty nghe "công **thi**" 0,8888 < 0,98. Toàn chưa xem; bản fork xem tờ ảnh: **nhân vật đồng bộ hơn hẳn lượt 12**; **cảnh chỉ có sản phẩm (4, 7, 8, cuối 9) Muse ra thùng giấy trơn**, cảnh có người cầm hộp thì đúng. Video `ra-soat/2026-11-30-video/` (ngoài git), `~/m7-drive/video/SV-20261128-003-luot13.mp4`.
- **Lượt 14 `01a22af9-434a-70cf-a3f4-45e3cc65b149` (12:41–12:53) XONG 34/34**: làm lại từ Clip cảnh 4 + Clip 7, 8 của lượt 13; clip 4/7/8 dựng ở worker từ ảnh hộp đã duyệt (`still_motion`, D-m7-177), **hộp in đúng**; **Kiểm lời đọc ĐẠT 0,921**, 0 câu bắt buộc dưới 0,98 (lỗi 22, D-m7-179); **AUTO_CHECK 17/17**; 116,3 s. Video `ra-soat/2026-11-30-video/SV-20261128-003-luot14.mp4` (ngoài git). **Chờ Toàn xem và duyệt** (chưa duyệt). Cảnh 9 có người nên vẫn Muse: đoạn cuối có thể còn hộp trơn.

- **SV-20261130-001** (30/11 19:1x, Toàn giao, bộ ảnh sản phẩm chính thức, 2 nhân vật): lượt 1 `01a22c66` trượt AUTO_CHECK `GH_RENDER_FREEZE` (Muse cảnh 9 vẽ tĩnh vật hộp đứng yên 1,7 s) → **lượt 2 `01a22c8a-e0d7-7f52-bcb5-1db4a7511f3f` XONG 20:14: 34/34, ASR 0,9555, AUTO_CHECK 17/17, 127,1 s**. Hộp/túi chính thức đúng ở cảnh 3, 4, 7, 8; **sai**: cảnh 9 Muse vẽ hộp chữ Trung Quốc + hộp be tự bịa, cảnh 6 gói kraft trơn, ~80 s viên tròn. Sửa cảnh 9: `527be7c` phiên A (WP42) chưa lên stack → chạy lại từ IMAGE_PROMPT sau khi lên. Video `ra-soat/2026-11-30-video/SV-20261130-001-luot2.mp4`. **Chờ Toàn xem.**

## Giao diện trang lượt (Toàn 30/11 10:1x)

- Lỗi trang lăn vô hạn: SỬA XONG `8e97b89` (main `relative` trong AppShell), bản fork đo trên stack: chiều cao trang = cửa sổ.
- Làm lại trang `/studio/luot/[id]` trừ Sơ đồ, popup xem nhanh ảnh/clip có nút tải: **3 mẫu HTML** (A Bảng cảnh, B Dải phim + trình xem, C Bàn duyệt đồng bộ) trên dữ liệu lượt 13 thật, trang riêng tư https://claude.ai/artifact/XiFAEpkVL1SsYYAzcXQAXg (nguồn `ra-soat/2026-11-30-ui-luot/`, ngoài git). **Toàn chốt mẫu A 11:1x (D-m7-178)** → phiên UI-A mới trên .63 (`5002a188`, chạy nền `claude -p`, phiếu `~/m7-drive/p-UI-A-3011.txt`, nhật ký `~/m7-drive/ui-a/claude-ui-a.jsonl`) đã lên web (`33cde98` → `a0d696c`, ảnh chụp 1440/400 khớp mẫu; lỗi chip sản phẩm tràn chữ và thiếu chip nhân vật đã sửa), **phiên UI-A XONG 13:2x** (`5c30432`, test lọc 176/178 với 2 đỏ sẵn, ảnh 1440/400 + popup `~/m7-drive/ui-a/20261130-5c30432-*`).

## Kiểm, test, cổng

- Bộ đủ: xanh lần cuối 17/11; **25→30/11 CHƯA CHẠY**. Test lọc của từng phiếu (D-lead-064 Thường): gộp A+W 283 đạt (29/11), D-m7-176 test lọc service + web (phiên B).
- Kiểm độc lập dồn về cổng cuối (D-m7-163), CHƯA chạy. Sổ cổng `docs/06-tracking/DANH_SACH_CONG.md`: ĐẠT 34, CẦN SỬA 6, CHỜ 57.
- Mốc 2: code L2–L9, L12 với adapter giả; GĐ3 + GĐ4 chưa có; còn 57 task / 401 giờ ước.

## Việc của Toàn / cần quyết

1. **Xem và duyệt video lượt 14** (SV-20261128-003): `ra-soat/2026-11-30-video/SV-20261128-003-luot14.mp4` hay trang lượt https://192.168.1.63:6700/studio/luot/01a22af9-434a-70cf-a3f4-45e3cc65b149.
2. Xem trang lượt mới (mẫu A) trên máy dev; góp ý thì giao phiên .63 sửa tiếp.
3. Chữ ký Mốc 1 (D-m7-087) và UAT đợt 2 (T163).
- **Ảnh sản phẩm chính thức** (30/11 17:1x): 16 ảnh hộp/túi/viên/tô của SKU MOCK-SELLABLE đã duyệt trong Thư viện, 9 ảnh hộp cũ ngừng dùng; hết thiếu ảnh túi/viên/tô.
5. `m7-claude-01` hết phiên OAuth; đổi mật khẩu ssv và VNC .63 (đề nghị 28/11).
6. Câu cũ: `~/m7-drive/bao-08.md` câu 16 (ngưỡng ASR), câu 17 (RSK-26).
- Toàn gõ trả lời trong các tab phiên .63 mà nhiều lần KHÔNG gửi được (Enter không tới): bản fork chuyển lời khi mở lại phiên. Câu mới từ **m7.282**.

## Nợ (chưa làm)

- Mẫu prompt kịch bản chưa dặn Claude tránh cụm ngày giờ bị cấm (v6 dính "Sáng nay").
- Ảnh hộp #6 (dùng làm product_ref) có cả tô cháo nhưng nhãn nền trơn; khung hình tự vào thư viện với cờ "không có người" (phiên B ghi 29/11).
- Cổng Claude không nhận "OAuth session expired"; `M7_MUSE__EXTRAHOSTS` theo tên đầy đủ.
- Sheet chưa ghi từ 21/11; `SAN_SANG.md` chấm 11/11, cần `/ke-hoach` chấm lại.

Ranh giới: push chỉ theo lời Toàn từng lần; dữ liệu MẪU, không phát; không migration DB dùng chung, không UAT/production nếu Lead chưa nói rõ; không dùng mật khẩu Toàn dán vào chat. D-m7-067, 069…097, 099…177 vẫn hiệu lực.
