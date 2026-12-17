# Trạng thái — m7

**17/12/2026 · 21h5x · YC-M7-004 việc 2 (video thử M7 → M5) · D-m7-256, D-m7-258…261.** GitLab .66 `main` `f3e36e96` (gồm MR !8, !10, !9). .63 chạy `d331459c`. Checkout Windows ở `main`, tệp dở của phiên khác (GY-M7-013, M7-269), không phải của phiên này.

## Đã khác hôm nay

- **M5 đã nhận video thử (21:52, D-m7-261).** Yêu cầu thử `01a282d5-3862-…` trỏ video Flow có sẵn SV-20261203-004 (127 giây). Toàn chọn «Nới tạm trần M5»: trần Reels Facebook của M5 nới 90 → 150 giây (ghi chú TẠM trên màn Cấu trúc bài đăng). M5 `ACCEPTED`, bài `chp_m7HgYCTVsFquIFoZeXyXvX` `PENDING_APPROVAL` trên trang thử «Sâm & Sức Khoẻ» (`TEST_PAGE`). Duyệt ở M5 là đăng ngay; M5 kiểm lại trần lúc duyệt và lúc đăng.
- **Cắt video 84 giây không gắn được (D-m7-260):** rào toàn vẹn M7 không cho đổi tệp của video đã duyệt. Bản cắt còn ở `~/m7-drive/cat-video-m5-1712/` trên .63.
- **Sửa 720p đã vào `main` (D-m7-263):** [MR !9](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/9) gộp bằng commit `f3e36e96` (Toàn «Gộp và đẩy main» 22:0x), pipeline #234 chạy theo push. Cảnh quá 15 giây tạo thẳng 720p, tải bản gốc (DL-488). CHƯA CHẠY: Flow 720p thật. Trên .63 tạm `flow.download_quality=ORIGINAL` tới khi bản lên máy.
- **Chặn Flow:** Google khoá tài khoản Flow lần 3 lúc 15:26, worker dừng Flow tới **18/12 15:26**; lượt `01a2831d-…` tự chạy tiếp lúc đó nếu không ai huỷ. Toàn xem cảnh báo tài khoản trước khi chạy Flow lại.
- **Phiếu YC-M7-004** (ổ Y, thư mục 17/12): máy chú sinh lại lúc 16:33, gộp chữ đã ghi; đã thêm hai đoạn cập nhật ô việc 2 (chữ đỏ, Track Changes). Ô Zalo đã điền (D-lead-171). **Chưa tích «Xong – gửi AI»:** «Xong khi» của phiếu còn đăng trên trang thử và M5 báo kết quả về M7.

## Cần Toàn quyết

- **m7.355 ĐÃ TRẢ LỜI «Cho đăng» (D-m7-262):** chờ Tài duyệt bài ở M5 (22:00 bài còn `PENDING_APPROVAL`). Bài lên trang và kết quả về M7 thì trả trần Reels về 90, xoá ghi chú TẠM, điền ô việc 2, tích «Xong – gửi AI».
- **m7.356 · Đưa bản `main` `27f04faa` (có màn Thư viện nhạc nền !10) lên .63 bằng đường nhanh `M7_FAST_DEPLOY=true` để thử PR-M7-004 trước 10:00 18/12?** Pipeline #227 đỏ ở ba job (hai lỗi có sẵn từ trước !10) nên chưa deploy; .63, .66 RẢNH lúc 22:0x. Đề xuất có: deploy khởi động lại M7 trên .63, không đụng M5. Không thì phiếu ghi chưa thử được (đã ghi lý do).
- Còn mở từ trước: m7.307, m7.309, m7.310, m7.311, m7.324 (tài khoản Flow), m7.326, m7.328, m7.342.

## Việc kế

1. Sau khi bài lên trang thử: kiểm M7 nhận kết quả từ M5, cập nhật ô việc 2, tích «Xong – gửi AI», lưu bản bằng `tools/phieu_ban_luu.py`; trả trần Reels M5 về 90 (nếu Tài chưa trả).
2. !9 gộp và lên .63: trả `flow.download_quality=UPSCALE_720P`, chạy một cảnh dài thật xem 720p tạo thẳng.
3. Lệch để sửa về sau: M7 làm video Fanpage khoảng 2 phút, M5 Reels tối đa 90 giây (Tài: video dài đăng dạng bài video thường).
4. Khung hình sản phẩm mẫu `MOCK-SELLABLE` hay bị bộ kiểm từ chối: dùng mã sản phẩm thật có hồ sơ duyệt khi M7-269 vào main.

## Chờ người khác

- AI máy chú gộp MR !9. Tài: duyệt bài thử ở M5 (khi Toàn cho), quyền đăng bài của token trang thử. Anh Tuấn: máy chạy thật M7. Chú Dũng: ĐX-M7-01, luật duyệt video theo giây v1.3 (CHỜ DUYỆT).
- Chi tiết sổ cũ: git log của tệp này và [VIEC_CON_LAI.md](VIEC_CON_LAI.md).

Ranh giới: từ 22:0x 17/12 M7 làm trực tiếp trên `main` theo lời Toàn (D-m7-263; phiên lead sửa luật), không tạo nhánh `toan/*` mới; đẩy `main` golden-hour chạy pipeline theo push và huỷ lượt đang chạy, nên chạy `ci_dang_chay.sh` trước. Không đăng thật lên Page khi Toàn chưa cho, không đổi cờ production, không dùng `sudo` trên .63. Quyết định hiệu lực: `QUYET_DINH.md` tới D-m7-262.
