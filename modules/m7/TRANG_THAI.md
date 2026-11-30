# Trạng thái — m7

Mốc: 30/11/2026 11:1x (UTC+7, thứ Hai; bản fork máy Lead) · origin/main M7 = `edafd53` (push 07:18 từ checkout .63) · main .63 thêm `8e97b89` (lỗi lăn trang, phiên A) + `aa84474` (D-m7-176, phiên B), CHƯA push (m7.281: Toàn ok push SAU khi lượt mới qua Kiểm lời đọc) · CI GitLab M7 giữ tắt.
Ai làm gì: mã M7 do phiên Claude trên .63 sửa (phiên A `ada148db` tab c15, phiên B `2b1619a8` tab c16, mở qua ssh); bản fork máy Lead là bên DUY NHẤT mở lượt Studio, giữ sổ ở đây (D-m7-083/110).
Stack `m7-m7-*` .63: api/worker/web `sualuong-aa84474e607c` (dựng 09:19 từ cây sạch, migrate 0). Adapter THẬT: AI `claude-subscription`, VIDEO `muse-browser`, TTS `vieneu`, ASR `faster-whisper`, RENDER `ffmpeg`. UI `https://192.168.1.63:6700` (dev-idp).
Worker `may-dung-63` (systemd): gói `25887ca29464` (lỗi 21 + D-m7-173), kiểm sau cài ĐẠT hết 07:18, ONLINE; Muse đăng nhập giữ được từ 29/11 21:10. Đo trần ảnh Muse: CHƯA RÕ (`attach_cap=unknown reason=alert`), trần 4 + ghép bảng vẫn chạy đúng.
Sẵn sàng **15%** (chấm 11/11, CHƯA chấm lại). Mốc 30/11: ĐỎ.

## Video thật

- **Mốc 1: kỹ thuật xong 25/11, CHƯA ĐÓNG** (chữ ký Toàn, D-m7-087). Video 2 lượt 6 ASR 0,9341, AUTO_CHECK 17/17; tệp `~/m7-drive/video/`.
- **SV-20261128-003** (100 s, 2 nhân vật Thư viện): lượt 12 (29/11) 9/9 clip, trượt kiểm lời 0,8877. Sáng 30/11: "Sinh bằng AI" từ trạng thái lỗi (D-m7-176) → v6 bị chặn `BANNED_SPECIFIC_DATETIME` ("Sáng nay,", FR-CLM-013) → bản fork sửa tay "Buổi sớm," → **v7** GREEN, 7 shot hai nhân vật.
- **Lượt 13 `01a22a49-68d6-70dd-bc5a-d9c7f7b00ddf`** (09:29–10:40): 9/9 clip Muse thật, kit D-m7-173 đúng (hai nhân vật cần 5 ảnh → ghép bảng nhân vật, gửi 3); RENDER 116,3 s 1080x1920 −13,4 LUFS; **trượt Kiểm lời đọc**: điểm chung 0,919 ≥ 0,90 nhưng câu bắt buộc tên công ty nghe "công **thi**" 0,8888 < 0,98. Toàn chưa xem; bản fork xem tờ ảnh: **nhân vật đồng bộ hơn hẳn lượt 12**; **cảnh chỉ có sản phẩm (4, 7, 8, cuối 9) Muse ra thùng giấy trơn**, cảnh có người cầm hộp thì đúng. Video `ra-soat/2026-11-30-video/` (ngoài git), `~/m7-drive/video/SV-20261128-003-luot13.mp4`.
- **Đang sửa trên .63 (gộp MỘT gói worker + MỘT lệnh sudo)**, phiếu `~/m7-drive/p-SUA-LUONG-loi22-23-3011.txt`: phiên A lỗi 22 (đưa nguyên văn câu bắt buộc vào gợi ý faster-whisper, KHÔNG hạ ngưỡng); phiên B lỗi 23 (**D-m7-177**: cảnh chỉ có sản phẩm không gửi Muse, dựng từ ảnh hộp đã duyệt bằng chuyển động nhẹ). Sau đó bản fork làm lại từ Clip cảnh 4 (hay từ Lời đọc nếu A yêu cầu).

## Giao diện trang lượt (Toàn 30/11 10:1x)

- Lỗi trang lăn vô hạn: SỬA XONG `8e97b89` (main `relative` trong AppShell), bản fork đo trên stack: chiều cao trang = cửa sổ.
- Làm lại trang `/studio/luot/[id]` trừ Sơ đồ, popup xem nhanh ảnh/clip có nút tải: **3 mẫu HTML** (A Bảng cảnh, B Dải phim + trình xem, C Bàn duyệt đồng bộ) trên dữ liệu lượt 13 thật, trang riêng tư https://claude.ai/artifact/XiFAEpkVL1SsYYAzcXQAXg (nguồn `ra-soat/2026-11-30-ui-luot/`, ngoài git). **Toàn chốt mẫu A 11:1x (D-m7-178)** → phiên UI-A mới trên .63 (`5002a188`, chạy nền `claude -p`, phiếu `~/m7-drive/p-UI-A-3011.txt`, nhật ký `~/m7-drive/ui-a/claude-ui-a.jsonl`) đang làm; xong dựng lại m7-web, bản fork kiểm trang.

## Kiểm, test, cổng

- Bộ đủ: xanh lần cuối 17/11; **25→30/11 CHƯA CHẠY**. Test lọc của từng phiếu (D-lead-064 Thường): gộp A+W 283 đạt (29/11), D-m7-176 test lọc service + web (phiên B).
- Kiểm độc lập dồn về cổng cuối (D-m7-163), CHƯA chạy. Sổ cổng `docs/06-tracking/DANH_SACH_CONG.md`: ĐẠT 34, CẦN SỬA 6, CHỜ 57.
- Mốc 2: code L2–L9, L12 với adapter giả; GĐ3 + GĐ4 chưa có; còn 57 task / 401 giờ ước.

## Việc của Toàn / cần quyết

1. Xem trang lượt mới (mẫu A) khi phiên UI-A xong.
2. Một lệnh sudo cho gói worker lỗi 22 + 23 khi phiên A/B ghi xong (`~/m7-drive/VIEC-TOAN-WORKER.md` mục mới).
3. Chữ ký Mốc 1 (D-m7-087) và UAT đợt 2 (T163).
4. Ảnh thật túi cháo, viên cháo, tô cháo đã nấu (D-m7-173/175) vào `ra-soat/anh-san-pham/<dạng>/`.
5. `m7-claude-01` hết phiên OAuth; đổi mật khẩu ssv và VNC .63 (đề nghị 28/11).
6. Câu cũ: `~/m7-drive/bao-08.md` câu 16 (ngưỡng ASR), câu 17 (RSK-26).
- Toàn gõ trả lời trong các tab phiên .63 mà nhiều lần KHÔNG gửi được (Enter không tới): bản fork chuyển lời khi mở lại phiên. Câu mới từ **m7.282**.

## Nợ (chưa làm)

- Mẫu prompt kịch bản chưa dặn Claude tránh cụm ngày giờ bị cấm (v6 dính "Sáng nay").
- Ảnh hộp #6 (dùng làm product_ref) có cả tô cháo nhưng nhãn nền trơn; khung hình tự vào thư viện với cờ "không có người" (phiên B ghi 29/11).
- Cổng Claude không nhận "OAuth session expired"; `M7_MUSE__EXTRAHOSTS` theo tên đầy đủ.
- Sheet chưa ghi từ 21/11; `SAN_SANG.md` chấm 11/11, cần `/ke-hoach` chấm lại.

Ranh giới: push chỉ theo lời Toàn từng lần; dữ liệu MẪU, không phát; không migration DB dùng chung, không UAT/production nếu Lead chưa nói rõ; không dùng mật khẩu Toàn dán vào chat. D-m7-067, 069…097, 099…177 vẫn hiệu lực.
