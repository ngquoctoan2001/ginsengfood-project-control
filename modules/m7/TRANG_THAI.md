# Trạng thái — m7

**19/12 · [Bổ sung !14](ra-soat/2026-12-19-mr14-bo-sung.md) · D-m7-282** · Đã đưa `f8364fd1` và `f4496f97` lên GitLab .66. Tài đã được mời kiểm chéo đúng bản. CI #279 đạt 8/8 nhóm tự động và 820/820 ca T00–T02, các nhóm tích hợp khác chưa hoàn tất. Đã đặt lịch kiểm phản hồi mỗi giờ trên máy Toàn. Chờ Tài xác nhận Đạt trước khi gộp. Đã có bản xem trước 22 bài ở máy Toàn với số mới và dữ liệu M3 bản 1. Chưa dựng .63 hoặc đổi cấu hình. Giữ dừng Flow.

**19/12 · 08:00 · [M7-272](ra-soat/2026-12-19-m7-272.md) · D-m7-280** · Đã commit tại máy `a045c0d4` và `c77d636d`. Giữ DL-065, M3 trả mã kho đã ký. Hai quyền đọc riêng, số bán theo quy tắc thử. Chờ kiểm chéo, quyền môi trường chung và đối chiếu nghiệp vụ ở C62. Chưa đẩy, chưa dựng. Giữ dừng Flow.

**18/12 · 17h17 · [Đợt 1 M7](ra-soat/2026-12-18-dot-1-bon-san-pham.md) · D-m7-277 đến 279** · Đã giao [!14](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/14) cho AI bên chú trên GitLab .66. Nhánh `toan/m7-hotline-tai-lai` có đúng hai bản sửa, đầu nhánh `6b12eff7`. CI [#275](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/pipelines/275) đạt 8/8 nhóm tự chạy, 13 nhóm tích hợp chưa bấm chạy. MR nháp chờ AI bên chú gộp. M7-265, 267 và 268 REVIEW. `main` và .63 ở `5f7d4936`, đủ 44 nháp chờ người duyệt gồm 8/12 nháp ưu tiên. 22 bài xem trước chỉ ở máy. Đã có quyền dựng sau khi gộp, lưu số công ty qua EP-177 và soạn lại 22 bài theo M3. Flow chờ Nguyễn Quốc Toàn kiểm tra tài khoản.

**18/12/2026 · 14h45 · D-m7-256…276.** GitLab .66 `main` `3a7aa9a2` (M7-T01, DL-491 trần 24 USD/tuần, MR !12, M7-T02 compose). .63 chạy `3a7aa9a2` (đường nhanh #268, 14:41): sinh kịch bản MỞ từ 14:15:44, tạo video và vòng sự kiện TẮT, lịch kiểm lại lần phát BẬT. Checkout Windows ở `main` `3a7aa9a2`.

**18/12 · 15h05 · [Rà sản phẩm M7-271](ra-soat/2026-12-18-san-pham-m7.md)** · [53,8/100 ước tính](SAN_SANG.md), chỉ đề nghị soạn và xem nháp nội bộ. Chrome và API .63 xác nhận 66 nháp trên 352 việc. Có 11 yêu cầu đã lỗi nhưng còn báo đang làm, mất ghi chú sau khi làm mới và 22 bài còn hotline thử. Chưa nối duyệt sự kiện tới thành phẩm và đăng năm kênh. [1.367 ca lọc đạt, giới hạn và điều kiện kiểm lại](ra-soat/2026-12-18-san-pham-m7-kiem.md). Mốc 25/12 cần kiểm đề xuất khi chưa có chương trình và chống trùng khi đã có bản 1. Không đổi cờ hay phiên bản.

## Đã khác hôm nay

- **.63 mở lại sinh kịch bản, bật lịch M7-T02 (D-m7-275, D-m7-276):** trần tuần 2400 có trong DB trước khi mở; tạo video vẫn tắt. PR-M7-005 thử trên khoá tuần (Tài), Toàn thử bảng đơn giá; chú thử lại PR-M7-003 từ 14:15.
- **Bài thật đã lên trang Powersam 09:50:18 (D-m7-270):** M7 gửi M5 video có sẵn SV-20261203-004, M5 đăng thật, mã bài 2509…0144, M7 nhận kết quả. Sổ trang M5 ghi nhầm trang thử (Tài sửa). Bài còn hotline giả và #MOCKSELLABLE (Toàn cho). YC-M7-004 xong.
- **main có M7-T01 và trần tiền 24 USD/tuần (D-m7-271, D-m7-272):** `5c8ade00`, `9b1b1f37`; chờ #262 lên .63. DL-491 loại 1 chờ chú Duyệt gộp; Tài thử chéo việc máy Toàn viết.
- **Khoá Claude API riêng M7 đã nạp (D-m7-273):** workspace M7 100 USD/tháng; sinh kịch bản vẫn tắt tới khi trần tuần chạy trên .63 (D-lead-195).
- **Quy tắc 3.1 (D-lead-197):** m7 không gộp nhánh chudung/*; Chrome chỉ Browser 1 (D-lead-193); phiếu ghi «— Ý kiến:» (D-lead-199).
- **Bản `f3e36e96` đã lên .63, PR-M7-004 Đạt (D-m7-266):** đường nhanh #236 xong 00:39; hai công tắc dừng và vòng sự kiện vẫn tắt sau deploy; `flow.download_quality` trả về `UPSCALE_720P`. Màn Thư viện nhạc nền thử đạt bước 1–6, UI-AC 1; UI-AC 2 hiển thị thử bằng giả lập trong trình duyệt; bước 7 bằng dev-approver. Phiếu tích Đạt, bản lưu «Đã xong». Bản thử `NHAC_THU_01` hết hạn 19/12 23:59: ngày 20/12 xem lại trên dữ liệu thật.
- **Dừng tạo video, sinh kịch bản trên .63 (D-m7-265, D-lead-175), tới khi Toàn cho chạy lại:** `kill.ai_generation`, `kill.video_jobs` BẬT (EP-179 v2, 22:32); `M7_EVENTPROGRAM__LOOPENABLED=false` (m7-worker tạo lại 22:33). Cách bật lại: `~/m7-drive/dung-tao-video-1712/GHI-CHU.txt` trên .63. Sau deploy phải kiểm lại vẫn tắt.
- **YC-M7-004 xong (D-m7-264):** việc 1 (M3 → M7) và việc 2 (M7 → M5) đạt. Bài thử `chp_m7HgYCTVsFquIFoZeXyXvX` (video SV-20261203-004, 127 giây) M5 nhận 21:52, phiên M7 duyệt theo lời Toàn 22:12, M5 đăng lên trang thử «Sâm & Sức Khoẻ» bằng bộ đăng Facebook **giả lập** (chạy thật M5 tắt) và báo kết quả về M7 (`PUBLISHED`). Trần Reels M5 đã trả về 90 giây. Phiếu Word tích «Xong – gửi AI», số Zalo đã điền, bản lưu ở «Đã xong».
- **Sửa 720p đã vào `main` (D-m7-263):** [MR !9](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/9) gộp bằng `f3e36e96`. Cảnh quá 15 giây tạo thẳng 720p, tải bản gốc (DL-488). CHƯA CHẠY: Flow 720p thật. .63 đã trả về `UPSCALE_720P` (D-m7-266).
- **Cắt video 84 giây không gắn được (D-m7-260):** rào toàn vẹn M7 không cho đổi tệp của video đã duyệt. Bản cắt ở `~/m7-drive/cat-video-m5-1712/` trên .63.
- **Chặn Flow:** Google khoá tài khoản Flow lần 3 lúc 15:26, worker dừng Flow tới **18/12 15:26**. Toàn xem cảnh báo tài khoản trước khi chạy Flow lại.

## Cần Toàn quyết

- Còn mở từ trước: m7.307, m7.309, m7.310, m7.311, m7.324 (tài khoản Flow), m7.326, m7.342.

## Việc kế

1. 20/12: mở `/cau-hinh/nhac` trên .63 xem `NHAC_THU_01` hiện «Hết hạn giấy phép», tắt đi thì không bật lại được (máy chủ 422); ghi thêm vào PR-M7-004 nếu lệch.
2. Sau 18/12 15:26 (Toàn đã xem cảnh báo tài khoản): chạy một cảnh dài thật xem 720p tạo thẳng.
3. Lệch để sửa về sau: M7 làm video Fanpage khoảng 2 phút, M5 Reels tối đa 90 giây (Tài: video dài đăng dạng bài video thường). Đăng Facebook thật: Tài bật bộ đăng thật, token trang thử có `pages_manage_posts`.
4. Khung hình sản phẩm mẫu `MOCK-SELLABLE` hay bị bộ kiểm từ chối: dùng mã sản phẩm thật có hồ sơ duyệt khi M7-269 vào main.
5. Lượt đẩy main kế: xem pipeline đủ cho `3a7aa9a2` (đi `ci.skip`). M7-T02 thử thật cần một lần phát đã duyệt; M7-T01 cần M3 trả `maxProductsPerSession` (Phúc).

## Chờ người khác

- Tài: bộ đăng Facebook thật, quyền token trang thử. Anh Tuấn: máy chạy thật M7. Chú Dũng: ĐX-M7-01, luật duyệt video theo giây v1.3 (CHỜ DUYỆT).
- Chi tiết sổ cũ: git log của tệp này và [VIEC_CON_LAI.md](VIEC_CON_LAI.md).

Ranh giới: từ 22:0x 17/12 M7 làm trực tiếp trên `main` theo lời Toàn (D-m7-263, D-lead-173), không tạo nhánh `toan/*` mới; đẩy `main` golden-hour chạy pipeline theo push và huỷ lượt đang chạy, nên chạy `ci_dang_chay.sh` trước. Không đăng Facebook thật khi Toàn chưa cho, không đổi cờ production, không dùng `sudo` trên .63. Quyết định hiệu lực: `QUYET_DINH.md` tới D-m7-276.
