# Trạng thái — m7

Mốc: 02/12/2026 08:4x (Phiên M7 máy Lead [649e6e]) · **origin/main M7 = main .63 = `b7f463a`** (push 18:5x 01/12; D-m7-202) · .63 không tệp dở · CI GitLab M7 tắt, bộ đủ đêm tắt từ 21/11 (D-m7-150).
**Việc còn lại theo ưu tiên: [VIEC_CON_LAI.md](VIEC_CON_LAI.md)** (nhóm A làm được ngay → B chờ Toàn → C chờ người khác → D bị chặn; làm tới đâu sửa tới đó).
Ai làm gì: mã M7 sửa trên .63 bằng phiên `claude -p` (tài khoản Claude mới từ 01/12 09:21); phiên máy Lead [649e6e] mở lượt Studio, dựng stack (D-m7-199), giữ sổ; phiên [913c75] giữ sổ 30/11–01/12, đang nghỉ.
Đang chạy (02/12, giờ .63): **MUSE-KET** `d051e910` (C01 Muse kẹt + C05) và **KHUNG-2-NGUOI** `afe837e2` (C02 khung hình 2 người) từ 08:20, **DOI-THOAI** `f9a9f770` (C04 đối thoại Giờ Vàng + Tuyển CTV) từ 08:27; nhật ký `~/m7-drive/song2/`, khoá m7-MK/*, m7-K2/*, m7-DT/*. Hạn mức tuần tài khoản Claude .63: 54% (hồi 03:00 08/12).
Stack .63 `m7-m7-*`: api/worker/web `song1-b147bad8e968`, UI https://192.168.1.63:6700 (D-m7-200). Adapter thật: Claude, Muse, VieNeu, faster-whisper, ffmpeg; Codex tạo ảnh ở worker tạm `dev-character-images-63`.
Worker máy dựng `may-dung-63`: gói `3e014e7b8402` (cài 18:19 01/12 bằng lệnh hẹp `m7-worker-update`, D-m7-193).
Sẵn sàng 54% (chấm 30/11, trước sóng 1; cần chấm lại). Chạy thật: chưa có máy riêng (WP48 chờ Anh Tuấn), dùng tạm bản nội bộ .63 (D-m7-181).

## Video thật

- **Chặn: tài khoản Muse bị khoá (D-m7-203)**; **chuyển clip sang Google Flow (D-m7-204)**: mô hình Omni 1.2 Flash, cấu hình trên UI M7 (mô hình, 360p/720p, Khung hình hay Thành phần, x1), nối đoạn bằng "Kéo dài"; Muse giữ, chọn bằng cấu hình. **Flow đã bật trên .63 (C36, 14:5x)**, lượt Flow đầu tiên `01a235bd` (lần 4) **qua đăng nhập + tạo dự án, kẹt ở bảng cài đặt** (lượt 6 `01a239b7` 03/12, 0 tín dụng; `flow.ui_map` v5 dấu hiệu "Dự án mới"; phiên .63 FLOW-DOGIAODIEN đang thêm ghi khoá trượt + bộ khung trang; C37: phiên đăng nhập 14:41 không lưu vì bộ lọc chặn `accounts.google.com.vn` và Chrome bị đóng trước khi ghi cookie; script đã sửa; lần 3 hỏng vì `flow.ui_map` trống; 0 tín dụng). Kế hoạch + checklist `wp/2026-12-02-flow-tao-video.md`; D-m7-205/206: worker dùng tài khoản Pro công ty đang có (chạy chậm, dừng khi bất thường), thử 360p, chấp nhận rủi ro + watermark dev/test. Lượt làm lại `01a23486` (khung hình cảnh 6 đạt sau C02) tạm dừng.
- **Chờ Toàn xem/duyệt** (IN_QA): SV-20261130-001 (127 s, bộ ảnh sản phẩm chính thức), SV-20261201-002 (đối thoại, làm lại từ ASR ở lượt 01a23155), SV-20261201-004 (lượt sạch 01a230c9: ASR đạt, AUTO_CHECK 17/17), SV-20261128-003 lượt 14. Mốc 1 kỹ thuật xong 25/11, chưa ký (D-m7-087).
- **Tối 01/12 Toàn giao 2 video** (để xem "qua nay sửa sao rồi"):
  - SV-20261201-006 người kể (Mai Hạnh): kịch bản Xanh, lời đọc 155 s, 11/11 khung hình đạt lần đầu → hỏng Muse cảnh 1 (lượt 01a231f5).
  - SV-20261201-007 đối thoại (Mỹ Xuyến + Thanh Bình, SCRIPT_PRODUCT_INTRO_DIALOGUE): kịch bản Xanh, lời đọc 3 giọng 157 s → hỏng khung hình cảnh 6 `CHARACTER_MISMATCH` ×3, Thanh Bình bị vẽ quay lưng (lượt 01a231f6). Đang sửa: C02.
  - Chạy lại cả hai sau C01, C02: C03.

## Gói việc (SAN_SANG.md)

- Xong 01/12: WP42, WP43 (chờ verifier cổng), WP45, WP46, WP49 phần M7, WP51, WP52 mã, WP50 phần trước máy, WP44 phần không cần Toàn, Thư viện (D-m7-189…192), lệnh cập nhật worker hẹp.
- Còn: WP41 (Toàn duyệt, ký), WP44 phần sao lưu thật (chờ Toàn 4 ý), WP47 cổng cuối, WP48 (máy), WP50 phần máy; bản đối thoại cho Giờ Vàng và Tuyển CTV (C04).

## Kiểm, cổng

- Bộ đủ xanh lần cuối 17/11, chưa chạy lại (C06). Test lọc từng phiếu theo D-lead-064 mức Thường.
- Kiểm độc lập dồn về cổng cuối (D-m7-163), chưa chạy. Sổ cổng `docs/06-tracking/DANH_SACH_CONG.md`: ĐẠT 34, CẦN SỬA 6, CHỜ 57.

## Chờ Toàn (chi tiết: VIEC_CON_LAI.md nhóm B)

- Xem màn Muse qua noVNC (giúp C01 nhanh hơn, không bắt buộc).
- Duyệt 4 video đang chờ, ký Mốc 1, UAT đợt 2.
- Chạy lại lệnh sudo một lần `~/m7-drive/can-sudo-mot-lan-0112.sh` cho bước 2–3 (Codex vào worker chính, D-m7-194).
- Chọn hướng khi Muse vẽ sai sản phẩm người cầm; duyệt DL-397/398/400/401; 4 ý sao lưu thật (WP44); S3 một hay hai danh tính (WP50); cách lấy nguồn xu hướng (T108); đổi mật khẩu ssv/VNC .63.
- Câu đang chờ: **m7.307–311**; m7.316–318 đã trả lời (D-m7-205) (C11–C15 trong VIEC_CON_LAI.md); câu mới từ m7.319 (m7.306 đã dùng cho lệnh push 01/12).

Ranh giới: push chỉ theo lời Toàn từng lần; dữ liệu MẪU, không phát; không migration DB dùng chung, không production nếu Toàn chưa nói rõ; không dùng mật khẩu Toàn dán vào chat. Quyết định hiệu lực: `QUYET_DINH.md` tới D-m7-202.
