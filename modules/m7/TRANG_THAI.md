# Trạng thái — m7

**18/12/2026 · 00h5x · D-m7-256…266.** GitLab .66 `main` `f3e36e96` (gồm MR !8, !10, !9). .63 chạy `f3e36e96` (đường nhanh #236, 00:39). Checkout Windows ở `main`, tệp dở của phiên khác (GY-M7-013, M7-269), không phải của phiên này.

## Đã khác hôm nay

- **Bản `f3e36e96` đã lên .63, PR-M7-004 Đạt (D-m7-266):** đường nhanh #236 xong 00:39; hai công tắc dừng và vòng sự kiện vẫn tắt sau deploy; `flow.download_quality` trả về `UPSCALE_720P`. Màn Thư viện nhạc nền thử đạt bước 1–6, UI-AC 1; UI-AC 2 hiển thị thử bằng giả lập trong trình duyệt; bước 7 bằng dev-approver. Phiếu tích Đạt, bản lưu «Đã xong». Bản thử `NHAC_THU_01` hết hạn 19/12 23:59: ngày 20/12 xem lại trên dữ liệu thật.
- **Dừng tạo video, sinh kịch bản trên .63 (D-m7-265, D-lead-175), tới khi Toàn cho chạy lại:** `kill.ai_generation`, `kill.video_jobs` BẬT (EP-179 v2, 22:32); `M7_EVENTPROGRAM__LOOPENABLED=false` (m7-worker tạo lại 22:33). Cách bật lại: `~/m7-drive/dung-tao-video-1712/GHI-CHU.txt` trên .63. Sau deploy phải kiểm lại vẫn tắt.
- **YC-M7-004 xong (D-m7-264):** việc 1 (M3 → M7) và việc 2 (M7 → M5) đạt. Bài thử `chp_m7HgYCTVsFquIFoZeXyXvX` (video SV-20261203-004, 127 giây) M5 nhận 21:52, phiên M7 duyệt theo lời Toàn 22:12, M5 đăng lên trang thử «Sâm & Sức Khoẻ» bằng bộ đăng Facebook **giả lập** (chạy thật M5 tắt) và báo kết quả về M7 (`PUBLISHED`). Trần Reels M5 đã trả về 90 giây. Phiếu Word tích «Xong – gửi AI», số Zalo đã điền, bản lưu ở «Đã xong».
- **Sửa 720p đã vào `main` (D-m7-263):** [MR !9](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/9) gộp bằng `f3e36e96`. Cảnh quá 15 giây tạo thẳng 720p, tải bản gốc (DL-488). CHƯA CHẠY: Flow 720p thật. .63 đã trả về `UPSCALE_720P` (D-m7-266).
- **Cắt video 84 giây không gắn được (D-m7-260):** rào toàn vẹn M7 không cho đổi tệp của video đã duyệt. Bản cắt ở `~/m7-drive/cat-video-m5-1712/` trên .63.
- **Chặn Flow:** Google khoá tài khoản Flow lần 3 lúc 15:26, worker dừng Flow tới **18/12 15:26**. Toàn xem cảnh báo tài khoản trước khi chạy Flow lại.

## Cần Toàn quyết

- Còn mở từ trước: m7.307, m7.309, m7.310, m7.311, m7.324 (tài khoản Flow), m7.326, m7.328, m7.342.

## Việc kế

1. 20/12: mở `/cau-hinh/nhac` trên .63 xem `NHAC_THU_01` hiện «Hết hạn giấy phép», tắt đi thì không bật lại được (máy chủ 422); ghi thêm vào PR-M7-004 nếu lệch.
2. Sau 18/12 15:26 (Toàn đã xem cảnh báo tài khoản): chạy một cảnh dài thật xem 720p tạo thẳng.
3. Lệch để sửa về sau: M7 làm video Fanpage khoảng 2 phút, M5 Reels tối đa 90 giây (Tài: video dài đăng dạng bài video thường). Đăng Facebook thật: Tài bật bộ đăng thật, token trang thử có `pages_manage_posts`.
4. Khung hình sản phẩm mẫu `MOCK-SELLABLE` hay bị bộ kiểm từ chối: dùng mã sản phẩm thật có hồ sơ duyệt khi M7-269 vào main.
5. Phiếu KT trần chi Claude API theo ngày (DL-O87) chưa về thư mục Toàn: về thì báo phiên lead.

## Chờ người khác

- Tài: bộ đăng Facebook thật, quyền token trang thử. Anh Tuấn: máy chạy thật M7. Chú Dũng: ĐX-M7-01, luật duyệt video theo giây v1.3 (CHỜ DUYỆT).
- Chi tiết sổ cũ: git log của tệp này và [VIEC_CON_LAI.md](VIEC_CON_LAI.md).

Ranh giới: từ 22:0x 17/12 M7 làm trực tiếp trên `main` theo lời Toàn (D-m7-263, D-lead-173), không tạo nhánh `toan/*` mới; đẩy `main` golden-hour chạy pipeline theo push và huỷ lượt đang chạy, nên chạy `ci_dang_chay.sh` trước. Không đăng Facebook thật khi Toàn chưa cho, không đổi cờ production, không dùng `sudo` trên .63. Quyết định hiệu lực: `QUYET_DINH.md` tới D-m7-266.
