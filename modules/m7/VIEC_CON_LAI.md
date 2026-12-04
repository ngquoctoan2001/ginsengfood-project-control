# M7 — Theo dõi việc còn lại

Cập nhật: **03/12/2026 09:3x** (đồng hồ máy) · phiên m7 (máy Lead [649e6e]) · sau sóng 1 (01/12). M7 sẵn sàng 54% (`SAN_SANG.md`, chấm 30/11, trước sóng 1).
Luật tệp: việc **mở ở trên**, chia nhóm A (m7 làm được ngay) → B (chờ Toàn) → C (chờ người khác, việc ngoài) → D (chặn bởi việc khác), trong nhóm xếp theo ưu tiên;
việc **xong xuống cuối**, mỗi việc một dòng. Mỗi lượt phiên m7 trả lời đều nhắc tệp này và đề xuất việc kế tiếp. Mã mới lấy số kế tiếp (từ C40). Câu hỏi mới cho Toàn từ m7.319 (m7.316–318 đã trả lời).
Repo công khai: không ghi số điện thoại, email, mật khẩu vào tệp này.

## Bước kế tiếp đề xuất

1. **XONG video Flow đầu tiên (C37, 14:01 03/12):** SV-20261203-002 (lượt `01a23aa9`) chạy trọn 10 cảnh Flow → ghép → ASR → AUTO_CHECK, **IN_QA chờ Toàn duyệt**: 122,5 giây 1080x1920, ASR 0,91. Clip 154 tín dụng (26/22/16/0/21/18/16/7/10/18); **cả ngày 194** (40 thử + 154). Đã tắt `studio.review_pause_after_keyframes` (v5). Còn của C37: menu tải 720p hết giờ (đang lấy bản 360p gốc), so kiểu Thành phần, một lượt 720p.
2. Kế: Toàn xem video; rồi một lượt kiểu Thành phần để so và một lượt 720p (C37); sửa tải 720p (C40).
3. Sửa nhỏ sau đó (C40): compose dev chưa truyền `M7_VIDEO__ENABLEDADAPTERS` vào container nên chọn Muse trên giao diện chưa có tác dụng; hạn mức tuần .63 ~80% → làm gọn.

## A. m7 làm được ngay (không chờ ai)

| # | Mã | Việc | Hạn | Ghi chú |
|---|---|---|---|---|
| 0a | C42 | Flow: mỗi lần tạo đoạn đầu mở dự án Flow mới, chọn đúng ảnh vừa tải, không dùng video lỗi làm đầu vào → hết hình mờ chồng đôi (D-m7-208) | 04/12 | **XONG mã, đã cài** `35c94a1` (DL-429): dự án mới mọi lần chạy cảnh, ảnh tên `m7-<khoá8>-c<cảnh>-l<lần>`, chọn đúng tên, đếm ô Bắt đầu = 1 trước bấm; gói worker cài 17:10. chạy thật 17:4x: dự án mới + chọn đúng tên CHẠY, nhưng clip vẫn **2 hình mờ** (nghi do tải bằng luồng xem trước, menu tải trượt → `flow.ui_map` v21); **Flow báo "hoạt động bất thường" ở cảnh 2, hàng dừng tới 04/12 17:47** |
| 0b | C41 | Bật/tắt phụ đề và chữ trên hình khi tạo video, mặc định TẮT, cả Muse + Flow (D-m7-207) | 04/12 | **XONG mã** `2f6d012` (DL-430): 2 ô trên màn tạo + chi tiết video, khoá `render.show_subtitles`/`render.show_on_screen_text` = false, migration `_L11_ShortVideoTextDisplay`; dựng stack .63 17:09 (sao lưu dev-db-20261203-1709). CHƯA chạy video thật |
| 0c | C43 | Cỡ tô cháo thật + shot chỉ có sản phẩm thành ảnh Codex dàn cảnh 9:16 (D-m7-209), cả Muse + Flow | 05/12 | **XONG mã, đã lên .63 18:1x** `0151088` (DL-431): khoá `product.serving_vessel` (câu cỡ chén mặc định), vào 8 mẫu prompt + KEYFRAME_CHECK (khoá vessel); cảnh chỉ sản phẩm: Codex vẽ dàn cảnh không hộp, máy chủ ghép ảnh bao bì thật; gói worker `0151088` cài 18:0x; migration `_L11_ServingVessel`. Luật `docs/quy-tac/hinh-san-pham.md` CHỜ chú Dũng duyệt. CHƯA chạy Codex thật |
| 0d | C45 | Tạo hàng loạt nhân vật bằng Claude (6–12 đặc tả, không trùng) rồi Codex; thư viện bối cảnh tạo một + hàng loạt (D-m7-211) | 05/12 | **XONG mã, đã lên .63 18:1x** `96ae36d` `994aa7f` + sửa lược đồ `2ac8f72` (DL-432): bỏ mảng cứng, Claude soạn 6–12 đặc tả (EP-310/311), máy chủ lọc trùng với thư viện, Codex 12 ảnh/nhân vật như cũ; màn mới Tạo bối cảnh một/hàng loạt (EP-312, bộ 4 ảnh 9:16); migration `_L10_LibrarySpecSuggest`. CHƯA chạy Claude/Codex thật |
| 0e | C44 | Kịch bản ghi bối cảnh từng cảnh; Codex tạo ảnh bối cảnh mỗi video làm tham chiếu khung hình + clip (D-m7-210), cả Muse + Flow | 06/12 | **XONG mã, đang lên .63** `ce4874b` (DL-433): 6 mẫu kịch bản trả `settings` + `setting_code` mỗi cảnh; IDENTITY_KIT tạo bộ 4 ảnh bối cảnh Codex 9:16 cho video (dùng lại khi đặc tả không đổi), vào KEYFRAME/Muse/Flow Thành phần, KEYFRAME_CHECK khoá setting; không còn lấy bộ bếp/căn tin; migration `_L11_SceneSetting`. Toàn chọn m7.320 A (D-m7-213): ảnh bối cảnh của video dùng thẳng → việc 0g. Còn: mẫu GOLDEN_HOUR_INTRO một người kể (chỉ ở DB) chưa có bối cảnh. Luật `docs/quy-tac/boi-canh-video.md` CHỜ chú Dũng |
| 0f | C46 | Gộp Bảng luồng vào tab Lượt: một màn danh sách + sơ đồ Mạch theo cảnh dùng chung, sửa tràn/chồng thẻ, đẹp lại (D-m7-212) | 04/12 | **XONG mã, đang lên .63** `bab731e` (DL-434): `/studio` một màn: trái danh sách lượt cuộn riêng (chip lọc, tìm, phím), phải đầu lượt + đúng sơ đồ Mạch theo cảnh + khung chi tiết bước nổi; xoá Bảng luồng/sơ đồ thứ hai/Lưới (−2.939/+1.115 dòng); `/studio/bang-luong?luot=` chuyển `/studio?luot=`; tạm dừng màu tím riêng. Đợt soát `GOP-LUOT2` `3f89544`: sơ đồ tự vừa bề ngang, thanh tiến độ theo màu trạng thái, một dòng tình hình, bỏ nút Hàng việc trùng; ĐÃ LÊN .63 20:4x, chụp màn đạt (sơ đồ vừa khung, chip một hàng, tiến độ theo màu) |
| 0g | C44b + C43b | Ảnh bối cảnh của video dùng thẳng không chờ duyệt (D-m7-213, ngoại lệ hẹp, không giả người duyệt); đoạn chỉ bao bì trong cảnh có người: Codex vẽ ảnh dàn cảnh 9:16 riêng rồi ghép bao bì thật (D-m7-209) | 04/12 | **XONG mã, ĐÃ LÊN .63 20:4x** `e6f82d6` (DL-435, DL-436): ảnh DRAFT của bộ bối cảnh đúng video gửi thẳng Codex/Claude/Muse/Flow (video khác, thư viện thường, RETIRED vẫn chặn); mỗi đoạn chỉ bao bì có ảnh Codex dàn cảnh riêng ghép bao bì thật, kiểm như khung hình; gói worker `e6f82d6` cài 20:34. CHƯA chạy thật |
| 0h | C47 | Bộ bối cảnh/nhà máy: 7 góc mặc định (A toàn cảnh, B phải, C trái, D ngược vuông góc nhau + cận chi tiết + trên xuống + trên xuống phía đối diện), ảnh 16:9, thẻ 16:9 (D-m7-214) | 04/12 | **XONG mã, ĐÃ LÊN .63 20:4x** `9bfec23` `93291a5` (DL-437): 7 góc mặc định (A/B/C/D vuông góc + cận + trên xuống + trên xuống đối diện `OVERHEAD_REVERSE`), lời góc tả hình học phòng 4 cạnh, ảnh 16:9, thẻ bối cảnh/nhà máy 16:9; migration `_L11_LocationViews`. Bộ cũ giữ nguyên. CHƯA tạo bộ thật |
| 0i | C48 | Tạo bối cảnh/nhân vật bấm một lần: khoá nút, popup đã gửi, chống gửi trùng theo nội dung (D-m7-215); 18:39 đã có 6 bộ bị tạo trùng | 04/12 | **XONG, ĐÃ LÊN .63 21:2x** `38591f4` (DL-438): máy chủ vốn tôn trọng Idempotency-Key, lỗi ở web (xong là xoá khoá + mở nút) → nút khoá khi gửi, hộp 'Đã gửi tạo N bối cảnh/nhân vật' có tên + liên kết, biểu mẫu 'đã gửi' tới khi 'Tạo thêm', toast lỗi; áp màn bối cảnh + nhân vật (một, hàng loạt, Claude soạn). Chỉ dựng web |
| 1 | C06 | Bộ đủ ở một SHA cố định + sửa 2 test web đỏ sẵn + 14 ca Architecture đỏ sẵn (đầu WP47) | 03/12 | Mở sau khi xong chuỗi Flow C33–C35 (bộ đủ chỉ có giá trị khi không ai sửa mã); hạn mức tuần Claude .63 đã 61% |
| 2 | C07 | `/ke-hoach` chấm lại `SAN_SANG.md` (54% chấm 30/11, trước sóng 1), tính cả việc mất Muse | 03/12 | Sau m7.312 |

## B. Chờ Toàn (một lời hoặc một buổi của Toàn)

| # | Mã | Việc | Toàn cần làm | Hạn | Ghi chú |
|---|---|---|---|---|---|
| 1 | C09 | Duyệt 4 video đang chờ + ký Mốc 1 + UAT đợt 2 (WP41) | xem và bấm duyệt ở Kiểm duyệt | 05/12 | SV-20261130-001, SV-20261201-002, SV-20261201-004, SV-20261128-003 lượt 14 |
| 2 | C10 | Đưa Codex vào worker chính (bước 2–3 của lệnh sudo một lần, D-m7-194) | chạy lại `~/m7-drive/can-sudo-mot-lan-0112.sh` trên .63 | 03/12 | Bước 2 đã sửa lỗi PATH node; xong thì C23 |
| 3 | C11 | Clip vẽ sai sản phẩm người cầm (túi kraft trơn, viên tròn thay viên vuông; gặp ở Muse, mô hình mới cũng có thể bị) | trả lời m7.307 | sau C38 | Đề xuất A |
| 4 | C12 | Duyệt 4 DL đang ĐỀ XUẤT: DL-397 (tín hiệu M6), DL-398 (xem ProductPublicView, claim M1), DL-400 (danh mục claim M1), DL-401 (đo ráp master) | trả lời m7.308 | 05/12 | Đề xuất duyệt cả 4 |
| 5 | C13 | Sao lưu thật trên .63 (WP44), 4 ý | trả lời m7.309 | 05/12 | Thiếu ý (a) thì sao lưu đêm trượt |
| 6 | C14 | Tầng phủ production: một danh tính S3 chung cho api + worker hay mỗi dịch vụ một danh tính | trả lời m7.310 | trước WP48 | Đề xuất mỗi dịch vụ một danh tính |
| 7 | C15 | Cách lấy tự động từng nguồn xu hướng (T108, DL-045) | trả lời m7.311 | khi cần | Nhập tay vẫn chạy |
| 8 | C16 | Đổi mật khẩu ssv và VNC của .63 | đổi trên .63 | 05/12 | Đã lộ trong chat 28/11; không ghi mật khẩu mới vào sổ |

## C. Chờ người khác, việc ngoài

| # | Mã | Việc | Ai | Hạn | Trạng thái |
|---|---|---|---|---|---|
| 1 | C17 | Máy chạy thật M7 → WP48 (deploy contract, `video.` trên edge, chứng chỉ, registry/CD, T171–T174) + phần máy của WP50 | Anh Tuấn | chưa có ngày | CHỜ; dùng tạm bản nội bộ .63 (D-m7-181) |
| 2 | C18 | Chốt tên sự kiện M7 → M6 (DL-O17) | Tài | trước bật tín hiệu | CHỜ; phía M7 đã có bộ gửi, tắt mặc định |
| 3 | C19 | Tài khoản máy của M7 ở ops-core + danh mục claim M1 | phiên m12 | trước chạy thật | CHỜ; chưa có thì mọi claim sản phẩm thật bị chặn (đúng thiết kế) |
| 4 | C20 | Xoay token Sheet lộ trong lịch sử git, chung 6 repo (D-m7-196) | phiên lead | 05/12 | CHƯA LÀM |

## D. Chặn bởi việc khác

| Mã | Việc | Chờ | Ghi chú |
|---|---|---|---|
| C37 | P6 chạy thật: SV-20261201-007 FRAMES rồi INGREDIENTS ở 360p, SV-20261201-006, một lượt 720p | — | **Khung hình 360p XONG**: SV-20261203-002 (thay SV-007 đã hết lượt job) đủ 10 cảnh, IN_QA 14:01 (lượt `01a23aa9`), 154 tín dụng clip, 194 cả ngày; worker 1f7bd7e, `flow.ui_map` v20; còn Thành phần + 720p |
| C40 | Migration `_L10_FlowAdapter` seed `flow.ui_map` = `{}` thay vì bản `deploy/worker-ubuntu/flow-ui-map.default.json` (máy mới sẽ hỏng y như lần 3; .63 đã nạp tay qua EP-177); compose dev truyền `M7_VIDEO__ENABLEDADAPTERS` vào api + worker (hiện trống nên chỉ `M7_ADAPTERS__VIDEO=flow-browser` có tác dụng; chọn Muse ở Cấu hình › Nhà cung cấp clip chưa đổi được); bổ sung `accounts.google.com.vn`, `accounts.youtube.com` vào bộ lọc nếu phiên đăng nhập Flow bị rớt | sau C37 | Sửa nhỏ một phiên .63; bộ lọc cần sudo Toàn; bài học: sửa `flow.ui_map` bằng tay thì `:text-matches` phải viết `\\s` (một `\` bị bộ đọc CSS bỏ) — nên sửa bằng tệp mặc định rồi nạp, không gõ tay |
| C03 | Chạy lại SV-20261201-006 và SV-20261201-007 tới AUTO_CHECK (khung hình cảnh 6 lượt `01a23486` đã ĐẠT 09:14) | C37 | Gộp vào C37; lượt `01a23486` tạm dừng 09:4x |
| C38 | Để sau (nhắc Toàn): tạo ảnh bằng Nano Banana trong Flow cạnh Codex (khảo sát thấy báo 0 tín dụng); chức năng Nhân vật của Flow; Ultra nếu cần không watermark | khi Flow chạy ổn | D-m7-204 mục 10 |
| C21 | Đo số lặp hành động trong clip Muse (DL-405/406) | Muse mở cho VN | Gác cùng luồng Muse |
| C22 | Cổng cuối WP47: verifier vùng Nguy hiểm cho 6 dòng CẦN SỬA + 57 dòng CHỜ của `DANH_SACH_CONG.md` | C06, mã đóng băng | Kiểm độc lập dồn về cổng cuối (D-m7-163) |
| C23 | Tắt worker tạm `dev-character-images-63` | C10 | Worker chính chưa có năng lực tạo ảnh |
| C24 | Lên chạy thật M7 | C17, C22, C13, C19, C09 | Toàn quyết riêng |

## Hướng dẫn việc mở

**C04 · Đối thoại 2 loại.** Phiên DOI-THOAI (phiếu `~/m7-drive/p-DOI-THOAI-3LOAI-0212.txt`). Xong thì phiên m7 dựng lại stack + chạy migrate dưới `@dung-stack`, mở trang kịch bản một video Giờ Vàng / Tuyển CTV xem ô "Kiểu kể" có mẫu đối thoại.

**C06 · Bộ đủ.** Khi không phiên nào sửa mã: giữ `@bo-kiem-du`, chạy `~/m7-drive/bo-du-tai-cho.sh` ở một SHA cố định; sửa 2 test web + 14 ca Architecture đỏ sẵn; ca đỏ của vùng khác báo chủ vùng.

**C09 · Duyệt video + ký Mốc 1.** https://192.168.1.63:6700 → Kiểm duyệt: xem từng video, bấm duyệt hay ghi lý do trả lại. Ký Mốc 1 theo D-m7-087; UAT đợt 2 theo T163.

**C10 · Codex vào worker chính.** Trên .63 chạy lại đúng lệnh cũ `bash ~/m7-drive/can-sudo-mot-lan-0112.sh` (bước 1 đã đạt 18:12 01/12, bước 2 lỗi PATH node đã sửa). Xong thì worker `may-dung-63` có thêm năng lực tạo ảnh và ráp master; phiên m7 tắt worker tạm (C23).

**C11 · Sản phẩm người cầm (m7.307).** A: shot có người cầm hộp/túi thì ghép ảnh sản phẩm thật đã duyệt vào clip như cách đang làm với shot chỉ có sản phẩm (still_motion). B: chỉ cảnh báo trên trang lượt, người làm lại tay. Đề xuất A: sản phẩm sai là lỗi khó chấp nhận nhất khi phát. Xem lại sau khi có mô hình clip mới (mô hình có ảnh tham chiếu có thể giữ bao bì tốt hơn).

**C12 · 4 DL đề xuất (m7.308).** Đọc 4 dòng DL-397, DL-398, DL-400, DL-401 trong `docs/00-overview/DECISION_LOG.md` (phiên C viết 30/11–01/12, mọi đường thật đều tắt mặc định). Đề xuất duyệt cả 4 để chuyển HIỆU LỰC.

**C13 · Sao lưu thật (m7.309).** (a) Cho migration cấp quyền đọc sequence `gh_data_protection_key_id_seq` cho `m7_backup` (vùng Nguy hiểm: quyền, chỉ đọc); (b) khoá công khai sao lưu + người giữ khoá riêng, nơi lưu ngoài máy trên .99 (D-m7-185); (c) bật lịch sao lưu trên .63; (d) kênh cảnh báo + người trực. Đề xuất: (a) có, (b) Toàn giữ khoá, (c) bật, (d) cùng kênh M8 chọn (V27 của m8).

**C14 · Danh tính S3 (m7.310).** Phiên B soạn tầng phủ production với một danh tính S3 chung cho api và worker; SAD §13.3 muốn mỗi dịch vụ một danh tính. Đề xuất mỗi dịch vụ một danh tính (đúng SAD, sửa nhỏ).

**C15 · Nguồn xu hướng (m7.311).** Chốt cho từng nguồn (Google Trends, TikTok…): lấy tự động hay giữ nhập tay. Đề xuất giữ nhập tay tới khi có máy chạy thật.

**C16 · Mật khẩu .63.** Toàn đổi mật khẩu user ssv và mật khẩu VNC trên .63; không gửi mật khẩu mới vào chat hay sổ.

**C17, C18, C19, C20:** người nêu ở bảng C gỡ; phiên m7 chỉ ghi khi có bằng chứng.

## XONG (mỗi việc một dòng, mới nhất ở trên)

| Mã | Việc | Xong | Bằng chứng |
|---|---|---|---|
| C33 | Máy chủ Flow: adapter `flow-browser`, cài đặt `video.adapter_kind` + 14 cài đặt `flow.*` (migration `_L10_FlowAdapter`), chọn adapter theo cài đặt + danh sách bật, hợp đồng `flow-request-1` (chia đoạn đầu + kéo dài theo mốc lời, guard từng đoạn), ước tín dụng ở EP-119, chặn tỉ lệ không 9:16/16:9 (422) | 02/12 13:1x | `da9b342` `f2e13c7` `cba8d55` `7d96917` `ec8a688`, DL-417…419; test lọc đạt; stack chưa dựng |
| C36 | Flow lên .63: stack dựng lại `d477224` (migration `_L10_FlowAdapter` + `_L10_FlowSessionInfo`, sao lưu `dev-db-20261202-1422`), gói worker `def3ec3` cài, Toàn chạy `can-sudo-flow-0212.sh` (worker.env + bộ lọc mạng + hồ sơ Chrome Flow) và đăng nhập Flow qua noVNC, adapter `flow-browser` bản 2 ACTIVE (REAL), tài khoản `flow-01` ghim `may-dung-63`, `M7_ADAPTERS__VIDEO=flow-browser` | 02/12 14:5x | worker báo năng lực VISUAL_FLOW_BROWSER; trang-thai-task .63 |
| C35 | Giao diện Flow + máy chủ còn thiếu: Cấu hình › Nhà cung cấp clip (SCR-75), ước tín dụng ở hộp Chốt, khối clip Flow ở trang lượt, tài khoản Flow ở Phiên nhà cung cấp (CAPTCHA, số dư), tải 720p tăng độ phân giải, gói worker theo tên hằng mới | 02/12 14:21 | `ece92c8` `def3ec3` `d477224`, DL-421/422; migration `_L10_FlowSessionInfo`; vitest 186/186, tích hợp lọc đạt |
| m7.316 | Tài khoản cho worker Flow: dùng tài khoản Pro công ty đang có (không mua tài khoản riêng), chạy chậm và dừng khi có dấu hiệu bất thường | 02/12 12:4x | D-m7-206 |
| C34 | Worker `flow-browser`: tự động Flow theo hợp đồng (bảng cài đặt + x1, chặn theo dòng tín dụng, Khung hình/Thành phần, Kéo dài, tải 360p/720p tăng độ phân giải, tải dự phòng từ URL video, bằng chứng đã che, dừng hàng khi hết tín dụng/khoá/reCAPTCHA, lệnh `flow-probe`) | 02/12 12:23 | `9bcd0a9`, DL-420; test 357 + Chrome thật trên trang Flow giả 23/23; gói `~/m7-drive/worker-server/worker-pkg-9bcd0a9-flow` chưa cài |
| C31 | Quyết định cho Flow: tài khoản riêng + Pro riêng, thử ở 360p, chấp nhận rủi ro tự động hoá + watermark dev/test | 02/12 11:0x | D-m7-205 (m7.316–318) |
| C32 | Thử tay Flow (P1): Khung hình + Kéo dài + Thành phần ở 360p, < 1 phút/clip, giữ nhân vật tốt; tải 360p gốc miễn phí, 720p tăng độ phân giải 2 tín dụng | 02/12 11:21 | 20 tín dụng; mục 8 `wp/2026-12-02-flow-tao-video.md` |
| C04 | Kiểu kể đối thoại cho Giới thiệu Giờ Vàng và Tuyển CTV (khuôn DL-408), kích hoạt bằng migration | 02/12 09:41 | `cc36f3c` `2b6ef56`, DL-416; stack dựng lại `2b6ef56` 11:1x (migrate 0, ready 200) |
| C25 | Tìm ra vì sao Muse "kẹt RENDERING": tài khoản Muse bị khoá, Muse chỉ trả lời chữ ("The still-image offer still stands…"), không làm video | 02/12 09:33 | Log trạng thái trang của worker mới 09:18–09:33; Toàn xác nhận tài khoản bị quét (D-m7-203) |
| C01 | Muse kẹt "RENDERING": đã loại lời nhắc/kit, gói worker, bộ lọc tên miền — **chưa ra nguyên nhân phía Muse**; thêm bằng chứng trang Muse khi bước hỏng, log trạng thái trang mỗi 5 phút, lần thử lại bấm dừng việc treo + mở cuộc trò chuyện mới; gói worker `88a0871` đã cài 09:11 | 02/12 09:2x | `25fba6d` `88a0871`, DL-415; phần bằng chứng phía api cần dựng lại stack (gộp C04); kiểm thật ở C03/C25 |
| C05 | Thiếu PATH node ở `install-codex-user.sh` (bước `codex login`) | 02/12 09:2x | Gộp commit của C01 |
| C02 | Khung hình cảnh 2–3 nhân vật thấy mặt từng người (kể cả khi kịch bản ghi quay qua vai); lần vẽ lại mang lý do bị chê | 02/12 08:51 | `e48f1cb` `97d92a5`, DL-414, test lọc đạt; stack dựng lại `97d92a5` lúc 09:05 (sao lưu `~/m7-drive/luu/dev-db-20261202-0852.sql.gz`); kiểm trên lượt thật ở C03 |
| C07a | Ghi lại `TRANG_THAI.md` (đang dừng ở 30/11) | 02/12 08:5x | Sổ m7 |
| THU-VIEN | Thư viện theo góp ý Toàn: trang tạo nhân vật 2 cột, hồ sơ hiện lượt chưa duyệt, chip phiên bản, lưới ảnh 6 cột + popup Tải về, khung hình rời "Ảnh chưa phân nhóm" | 01/12 11:42 | `7474014` `9de32bd` `99f66c8`, D-m7-189…192 |
| ẢNH CŨ | Gỡ 9 ảnh hộp cũ khỏi bộ sản phẩm MOCK-SELLABLE (còn 16 ảnh chính thức) | 01/12 10:2x | D-m7-191, sao lưu `~/m7-drive/sao-luu/20261201-bo-san-pham-9-anh-cu.csv` |
| WP42 | Lượt sạch: mẫu prompt né cụm ngày giờ, kịch bản sai khuôn tự viết lại ≤ 2 lần, Muse chia phần ~8 s, câu tên công ty, ASR hết lặp ảo | 01/12 18:4x | `d0f2458` `0d7f794` `df87725` `cb7b68f` `b385150` `3e014e7` |
| WORKER | Lệnh cập nhật worker hẹp + sudoers; worker máy dựng lên gói `3e014e7` | 01/12 18:19 | `026fa1a`, Toàn chạy sudo 18:12 |
| WP50a | Phần trước máy: tầng phủ compose production + m7-objstore, kiểm tệp env trước khi chạy thật | 01/12 15:44 | `feb20fa` `e19f167` |
| WP46/49 | Phần M7: ops-core/M3 thật sau cờ LAN, tín hiệu M6, số bán hợp đồng nháp, fixture thu hồi | 01/12 14:3x | `3efb7c0` `0a38450` `fb67223` |
| WP52 | Video đối thoại nhiều người: người nói từng câu, giọng theo nhân vật, màn Mẫu giọng | 01/12 14:20 | `2a4a51d` `370af6f` `a0e2ba4` `7080deb` |
| WP43 | Khoá bảo mật khung: giới hạn tần suất, khoá bọc, gói worker ký | 01/12 13:29 | `3c55431` `b910bab` |
| WP44a | Phần không cần Toàn: diễn tập nâng migration + sao lưu/khôi phục (RTO DB 8 s) | 01/12 12:5x | `c35d1fd`, `docs/06-tracking/BIEN_BAN_DIEN_TAP.md` |
| WP51 | Chọn loại + tỉ lệ khi tạo video; bật GOLDEN_HOUR_INTRO, RECRUIT_CTV, TVC | 01/12 12:2x | `82619d0` `1e4935d` `e0dd376` |
| WP45 | Web Mốc 2 còn thiếu | 30/11 | trang-thai-task.md .63 |
