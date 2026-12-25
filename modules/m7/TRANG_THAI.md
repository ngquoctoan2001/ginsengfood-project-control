# Trạng thái — m7

**25/12 16:00 · .63 chạy `a5f5954d`: đăng nhập bằng tài khoản, đầu trang còn một hàng (D-m7-304, D-m7-306, D-m7-307, DL-506, DL-508)** · Lượt nhanh #383 (15:48–16:00) đạt, không migration, phiên đăng nhập giữ nguyên · Lượt nhanh #380 (`toan.it`) dừng giữa chừng: `Caddyfile` vừa kéo về mang quyền 600 vì script lên máy đặt `umask 077`, cửa vào khởi động lại liên tục, M7 không vào được khoảng 14:59–15:08. Đã mở quyền đọc, chạy nốt các bước của quy trình (máy dựng, kiểm khói 15/15), gỡ mốc dở; sửa tận gốc ở `dev-up.ps1`. Migration thêm bảng tài khoản đã chạy, sao lưu DB 14:42. **Máy thư bật từ 16:21** (Toàn tự nạp mật khẩu hộp gửi mã): có đăng nhập bằng mail và «Quên mật khẩu?»; Toàn xác nhận mã về mail và đăng nhập được. Việc đăng nhập (M7-WP64) xong. Tài khoản: `may-kiem` (máy), `toan.it` (Toàn đã đặt mật khẩu và vào thử được, báo 15:22). Không tạo tài khoản cho chú Dũng (lời Toàn); người khác chưa có. Quay lui: `dev.env.truoc-tai-khoan-20261225-143941`, ảnh `dev-d57e9a78`. Còn lại: [M7-WP64](wp/M7-WP64.md) mục 7.

**25/12 05:1x · Bốn việc sửa giao diện và rút bước duyệt đã vào `main` và lên .63 bản `d57e9a78` (D-m7-302, DL-502…DL-505)** · Lượt đủ #365 (`489d1546`): 11/13 nhóm tích hợp, năm nhóm đơn vị, định dạng, bảo mật đạt; sáu bài đỏ (bốn giao diện, hai tích hợp) đã sửa, chạy lại đạt, trong đó một lỗi thật: hộp chọn ảnh nhân vật mất điều kiện không có người thật. Web 3555/3555. Deploy nhanh #367 (`535b53c5`, 04:40), #368 (`d57e9a78`). Không migration, cờ và công tắc giữ nguyên, `kill.video_jobs` vẫn BẬT. Mở 130 đường trên .63: 0 lỗi API. Chưa chạy lại trọn bộ trên đúng bản cuối. Báo cáo có ô đánh dấu: `ra-soat/2026-12-24-ui/2026-12-24_ra-giao-dien-m7.html`. **Giữ ngoài:** nhãn «Bản thử» (đảo lại commit `5b350f72` khi chú ký), lịch tự cất bảng (tắt).

**24/12 10:57 · .63 chạy `1932705a` (D-m7-298): cháo sâm chỉ nêu công dụng, số liệu có trong thư viện câu đã duyệt (D-m7-297, DL-501)** · Pipeline #344 đường nhanh 13 phút 38 giây, `root` trên Chrome, Nguyễn Quốc Toàn kêu. Sao lưu `m7-db-pre-tu-dong-20261224-104437-…dump`. Ba dịch vụ healthy, web 200, API 0 lỗi; `kill.video_jobs` BẬT v14, cờ khác giữ nguyên, lượt `01a29e41` vẫn PAUSED. Đi thử T03 trên màn: 5 câu phải chặn bị chặn, 2 câu đời thường qua. Bốn lượt kiểm độc lập, lượt cuối đạt; câu mẫu 2275, quy tắc 9778, kiến trúc 1678, tích hợp liên quan 1004; 1.234 câu thật không bị chặn oan. Không migration. Sheet M7-285 REVIEW. Toàn chốt T03 Đạt 11:02; ghi chú xin máy chú chấm lại, nhắc chú thử lại đã đặt trên Y. Còn G1: HM-M7-01. Cần hỏi chú «bổ dưỡng», «giàu dinh dưỡng» có tính là công dụng không (đang cho qua). Lượt `01a29e41` Tạm dừng từ 24/12 (23 bước xong, 11 chờ): tắt `kill.video_jobs` rồi bấm «Tiếp tục» để chạy tiếp. T01 Toàn thử Đạt 08:09–08:11, chờ máy chú chấm. m7.364 còn chờ Toàn.

**23/12 18:42 · Phần code còn lại của kế hoạch 23/12 đã xong, đã lên .66** (D-m7-289…295) · `main` .66 = `5e4f4d35` (code tới `40a80760`): `a3bb92c9` (DL-497, DL-498), `5173ed01` (DL-499, M6 tắt), `40a80760` (DL-500, sửa theo lượt kiểm cuối). Thử chéo bằng agent kiểm thử: T01 ĐẠT; lượt kiểm cuối Domain 9767, kiến trúc 1678, hợp đồng 184, bộ câu mẫu 2192 đạt; 6 đột biến sống đã có ca bắt, còn 2 nhẹ; bộ tích hợp đủ CHƯA CHẠY XONG (mất điện giờ thứ ba), nhóm liên quan đạt. Ghi chú nhờ máy chú chấm lại đã đặt trên Y 18:42 (chưa thấy máy chú nhận). **Chưa lên .63** (máy vẫn `ad53615e`); chờ Toàn kêu deploy và trả lời m7.364. `kill.video_jobs` BẬT (đọc sáng 23/12). Đã có một video thử bằng Blender (Cháo Sâm, 36 giây), chờ Toàn xem.

**23/12 15:36 · Đã gộp nhánh cuối của chú vào `main`, đã lên .66** (`main` = .66 = `3ec396ef`, gộp ở `e01d8e98`: nút «Yêu cầu sửa video» trên trang phim mẫu và bộ nhận tại máy, từ `1a732b6f`). **Chưa lên .63.** Không còn nhánh `chudung/*` nào của M7 chưa gộp. Không migration, không đụng máy chủ. Gửi sửa bằng Codex thật CHƯA CHẠY, máy chú chờ hạn mức 27/12. Sheet M7-284.

**22/12 22:31 · Muse hết lượt video trong tuần** (câu Muse trả lời, đọc trong nhật ký máy dựng). Đã sửa và đưa lên .63 `ad53615e` (DL-494, pipeline 330): hết lượt ảnh chỉ làm cảnh đó chờ. Lượt đang giữ `01a29e41`: có clip cảnh 1–3; cảnh 4 còn 1–2 lần thử, cảnh 5–8 xếp hàng, cảnh 9 chờ lượt ảnh. `kill.video_jobs` BẬT (phiên bản 14). Chờ Toàn đăng nhập tài khoản Muse khác rồi tắt khoá chạy tiếp.

**22/12 14:06 · .63 chạy `3019f155` (D-m7-286)** · Gồm Flow mỗi clip một lượt tạo, ba nhánh chú (lời pha cháo, thư viện Drive, trần 25 USD/tuần) và CI chỉ chạy khi bấm Run pipeline. Kiểm tại máy: Domain 9733, Contract 184, Architecture 1678, tích hợp liên quan 537, web 3341 đạt. Kiểm .63: ba dịch vụ healthy, `kill.video_jobs` bật, trần 2500. CHƯA CHẠY tạo video trên Flow thật; phần đã gộp chưa có người thử chéo trên màn.

**22/12 · Flow dùng được (D-m7-285)** · Tạo tay trên tài khoản công ty một clip 5 giây 9:16 720p, 15 tín dụng, chỉ kèm ảnh khung Codex `m7-c9719571-c3-l1.png` (dự án «Tháng 12 17 - 15:25»): ra clip, không bị từ chối, chưa tải tệp. Worker M7 chưa thử lại, `kill.video_jobs` vẫn bật. M7-281 `927e5907` đã sửa: cảnh dài ghép từ các lượt tạo riêng, tạo thẳng 720p. Domain 1591, Contract 184, Architecture 1678, web 3335 đạt; worker 255/256, một bài bộ chọn ảnh đỏ trên Windows. CHƯA CHẠY trên Flow thật.

**21/12 · 01:48 · [M7-273, M7-274 và M7-278](ra-soat/2026-12-20-dong-bo.md) · D-m7-284** · Máy Toàn, GitLab .66 và .63 cùng `ab883d9e`. Đã gộp Cháo Sâm Savigin, sửa bộ lọc giá và kiểm liên kết M3. #291 triển khai đạt, 6/6 dịch vụ khỏe. #290 đạt 22/22 công việc, gồm 820/820 ca T00–T02. !13 vẫn nháp, đã xử lý xung đột tại máy, giữ trần chi cũ. Không chạy Flow.

**!14 và M7-272** · Đã có thay đổi trong `main` và bản chạy trước lượt này `dc362e5c`. !14 còn nháp. Chờ Tài xác nhận theo D-m7-282 trước khi đổi hotline và soạn lại 22 bài.

**19/12 · 08:00 · [M7-272](ra-soat/2026-12-19-m7-272.md) · D-m7-280** · Đã commit tại máy `a045c0d4` và `c77d636d`. Giữ DL-065, M3 trả mã kho đã ký. Hai quyền đọc riêng, số bán theo quy tắc thử. Chờ kiểm chéo, quyền môi trường chung và đối chiếu nghiệp vụ ở C62. Đã có trên .63 theo đối chiếu ngày 20/12.

**18/12 · 17h17 · [Đợt 1 M7](ra-soat/2026-12-18-dot-1-bon-san-pham.md) · D-m7-277 đến 279** · Đã giao [!14](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/14) cho AI bên chú trên GitLab .66. Nhánh `toan/m7-hotline-tai-lai` có đúng hai bản sửa, đầu nhánh `6b12eff7`. CI [#275](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/pipelines/275) đạt 8/8 nhóm tự chạy, 13 nhóm tích hợp chưa bấm chạy. MR nháp chờ AI bên chú gộp. M7-265, 267 và 268 REVIEW. `main` và .63 ở `5f7d4936`, đủ 44 nháp chờ người duyệt gồm 8/12 nháp ưu tiên. 22 bài xem trước chỉ ở máy. Đã có quyền dựng sau khi gộp, lưu số công ty qua EP-177 và soạn lại 22 bài theo M3. Flow chờ Nguyễn Quốc Toàn kiểm tra tài khoản.

**18/12 · 15h05 · [Rà sản phẩm M7-271](ra-soat/2026-12-18-san-pham-m7.md)** · [53,8/100 ước tính](SAN_SANG.md), chỉ đề nghị soạn và xem nháp nội bộ. Chrome và API .63 xác nhận 66 nháp trên 352 việc. Có 11 yêu cầu đã lỗi nhưng còn báo đang làm, mất ghi chú sau khi làm mới và 22 bài còn hotline thử. Chưa nối duyệt sự kiện tới thành phẩm và đăng năm kênh. [1.367 ca lọc đạt, giới hạn và điều kiện kiểm lại](ra-soat/2026-12-18-san-pham-m7-kiem.md). Mốc 25/12 cần kiểm đề xuất khi chưa có chương trình và chống trùng khi đã có bản 1. Không đổi cờ hay phiên bản.

## Các mốc trước D-m7-284

- **.63 mở lại sinh kịch bản, bật lịch M7-T02 (D-m7-275, D-m7-276):** trần tuần 2400 có trong DB trước khi mở; tạo video vẫn tắt. PR-M7-005 thử trên khoá tuần (Tài), Toàn thử bảng đơn giá; chú thử lại PR-M7-003 từ 14:15.
- **Bài thật đã lên trang Powersam 09:50:18 (D-m7-270):** M7 gửi M5 video có sẵn SV-20261203-004, M5 đăng thật, mã bài 2509…0144, M7 nhận kết quả. Sổ trang M5 ghi nhầm trang thử (Tài sửa). Bài còn hotline giả và #MOCKSELLABLE (Toàn cho). YC-M7-004 xong.
- **main có M7-T01 và trần tiền 24 USD/tuần (D-m7-271, D-m7-272):** `5c8ade00`, `9b1b1f37`; chờ #262 lên .63. DL-491 loại 1 chờ chú Duyệt gộp; Tài thử chéo việc máy Toàn viết.
- **Khoá Claude API riêng M7 đã nạp (D-m7-273):** workspace M7 100 USD/tháng; sinh kịch bản vẫn tắt tới khi trần tuần chạy trên .63 (D-lead-195).
- **Quy tắc 3.1 (D-lead-197):** m7 không gộp nhánh chudung/*; Chrome chỉ Browser 1 (D-lead-193); phiếu ghi «— Ý kiến:» (D-lead-199).
- **Bản `f3e36e96` đã lên .63, PR-M7-004 Đạt (D-m7-266):** đường nhanh #236 xong 00:39; hai công tắc dừng và vòng sự kiện vẫn tắt sau deploy; `flow.download_quality` trả về `UPSCALE_720P`. Màn Thư viện nhạc nền thử đạt bước 1–6, UI-AC 1; UI-AC 2 hiển thị thử bằng giả lập trong trình duyệt; bước 7 bằng dev-approver. Phiếu tích Đạt, bản lưu «Đã xong». Bản thử `NHAC_THU_01` hết hạn 19/12 23:59: ngày 20/12 xem lại trên dữ liệu thật.
- **Dừng tạo video, sinh kịch bản trên .63 (D-m7-265, D-lead-175), tới khi Toàn cho chạy lại:** `kill.ai_generation`, `kill.video_jobs` BẬT (EP-179 v2, 22:32); `M7_EVENTPROGRAM__LOOPENABLED=false` (m7-worker tạo lại 22:33). Cách bật lại: `~/m7-drive/dung-tao-video-1712/GHI-CHU.txt` trên .63. Sau deploy phải kiểm lại vẫn tắt.
- **YC-M7-004 xong (D-m7-264):** việc 1 (M3 → M7) và việc 2 (M7 → M5) đạt. Bài thử `chp_m7HgYCTVsFquIFoZeXyXvX` (video SV-20261203-004, 127 giây) M5 nhận 21:52, phiên M7 duyệt theo lời Toàn 22:12, M5 đăng lên trang thử «Sâm & Sức Khoẻ» bằng bộ đăng Facebook **giả lập** (chạy thật M5 tắt) và báo kết quả về M7 (`PUBLISHED`). Trần Reels M5 đã trả về 90 giây. Phiếu Word tích «Xong – gửi AI», số Zalo đã điền, bản lưu ở «Đã xong».
- **Sửa 720p đã vào `main` (D-m7-263):** [MR !9](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/9) gộp bằng `f3e36e96`. Cảnh quá 15 giây tạo thẳng 720p, tải bản gốc (DL-488). CHƯA CHẠY: Flow 720p thật. .63 đã trả về `UPSCALE_720P` (D-m7-266).

## Cần Toàn quyết

- **Lên .63 bản đăng nhập** (đã duyệt, chờ Toàn hai việc): (1) nạp hộp thư gửi mã, lúc nào cũng được: `pwsh -NoProfile -File "C:\Projects\Project Control\modules\m7\wp\chuan-bi-mail-63.ps1"`; (2) nói «lên .63» khi Toàn ngồi máy, khoảng 20 phút.
- **m7.366** bật lịch tự cất bảng của phiên đã qua trên .63 (`M7_BOARD__SCHEDULEENABLED`; hai việc quét cũ chạy theo). Đề xuất: bật. **m7.367** xin chú ký nhãn «Bản thử» và báo chú M7 tạm một vai, ai có tài khoản cũng duyệt được (thay phần quyền mới, vai «Pháp chế, KCS»). **m7.368** làm lát L7 Biến thể. **m7.369** cho gắn ảnh vào mã kho thật (chữ thường), cần migration.
- Còn mở từ trước: m7.307, m7.309, m7.310, m7.311, m7.324 (tài khoản Flow), m7.326, m7.342.

## Việc kế

1. 20/12: mở `/cau-hinh/nhac` trên .63 xem `NHAC_THU_01` hiện «Hết hạn giấy phép», tắt đi thì không bật lại được (máy chủ 422); ghi thêm vào PR-M7-004 nếu lệch.
2. Sau 18/12 15:26 (Toàn đã xem cảnh báo tài khoản): chạy một cảnh dài thật xem 720p tạo thẳng.
3. Lệch để sửa về sau: M7 làm video Fanpage khoảng 2 phút, M5 Reels tối đa 90 giây (Tài: video dài đăng dạng bài video thường). Đăng Facebook thật: Tài bật bộ đăng thật, token trang thử có `pages_manage_posts`.
4. Khung hình sản phẩm mẫu `MOCK-SELLABLE` hay bị bộ kiểm từ chối: dùng mã sản phẩm thật có hồ sơ duyệt khi M7-269 vào main.
5. M7-T02 thử thật cần một lần phát đã duyệt. M7-T01 cần M3 trả `maxProductsPerSession` (Phúc).

## Chờ người khác

- Tài: bộ đăng Facebook thật, quyền token trang thử. Anh Tuấn: máy chạy thật M7. Chú Dũng: ĐX-M7-01, luật duyệt video theo giây v1.3 (CHỜ DUYỆT).
- Chi tiết sổ cũ: git log của tệp này và [VIEC_CON_LAI.md](VIEC_CON_LAI.md).

Từ tối 17/12, M7 làm trực tiếp trên `main` theo D-m7-263, D-lead-173. Không tạo nhánh `toan/*` mới. Chạy `ci_dang_chay.sh` trước vì đẩy `main` có thể huỷ việc đang chạy. Không đăng Facebook thật khi Toàn chưa cho, không đổi cờ production, không dùng `sudo` trên .63. Xem `QUYET_DINH.md` đến D-m7-304.
