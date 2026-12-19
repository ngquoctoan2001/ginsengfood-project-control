# M7 — Theo dõi việc còn lại

Cập nhật: **09/12/2026 14:3x** · phiên m7 máy Lead · sau `/ke-hoach` 09/12 ([SAN_SANG.md](SAN_SANG.md), 55,3%).
Rà riêng ngày 19/12/2026 cho C59 và C62 theo [M7-272](ra-soat/2026-12-19-m7-272.md). Các dòng khác giữ mốc cũ.
Luật tệp: việc **mở ở trên**, chia nhóm A (m7 làm được ngay) → B (chờ Toàn) → C (chờ người khác, việc ngoài) → D (bị chặn bởi việc khác), trong nhóm xếp theo ưu tiên; việc **xong xuống cuối**, mỗi việc một dòng. Mã mới từ C64. Câu mới cho Toàn từ m7.340 (m7.327–m7.329 và m7.330–m7.339 đã nêu). Mỗi lượt phiên m7 trả lời đều nhắc tệp này và đề xuất việc kế tiếp. Không ghi ước lượng ngày.
**Phạm vi từ 10/12 (D-lead-100/104, D-m7-231/232):** Mốc 2 và chương trình 70 phút (H7, WP49, phần master của WP45) HOÃN: giữ mã, không làm thêm, bỏ khỏi việc chặn; sao lưu ngoài máy GÁC (D-lead-099), sao lưu đêm trên máy vẫn phải sửa (C52). M7 chỉ làm video ngắn dưới 3 phút nhiều tỉ lệ khung bằng Flow Pro và Muse (không API trả tiền theo giây, không phần cứng AI). Chờ chú quyết ĐX-M7-01 (lead.155); trong lúc chờ không code phần ghép chuỗi clip cho phiên Giờ Vàng.
Repo công khai: không ghi số điện thoại, email, mật khẩu vào tệp này. Ranh giới còn hiệu lực: không chạy gì trên .63 khi Toàn chưa cho; không thử Muse (bị khoá, chỉ Google Flow); dữ liệu MẪU.

## Bước kế tiếp đề xuất

1. **WP53 (m7.327 đã trả lời: có):** mã biên nhận m7.325 đã commit `32a47260`, đã đẩy 10/12 (`cbcdcbf9`) và .63 đã đồng bộ cùng ngày (cây dở sao lưu ở `~/m7-drive/luu/m7-wp54-pre-pull-20261210.*`). Còn: xem CI .66 của lần push.
2. **Toàn xem sáu video IN_QA hoặc chọn ca mới (m7.326):** cả sáu có trước D-m7-217, chưa cái nào qua luật mới.
3. **WP54 thư viện nhóm, địa điểm (C64) và WP55 tạo theo mô tả:** xong mã, đã qua cổng Nguy hiểm, chạy trên .63 ở `163d0aa3` (10/12); chờ Toàn bấm thử 5 ca nghiệm thu và nút tạo theo mô tả (Sheet M7-262), kế hoạch ở `wp/M7-THU-VIEN-NHOM-DIA-DIEM-phan-tich-ke-hoach.md`.
4. **Video ngắn nhiều tỉ lệ khung (đề xuất sau D-m7-231/232, chờ Toàn ok, mỗi gói có phiếu khi bắt đầu):** (1) xuất 9:16, 1:1, 16:9, 4:5 từ một bản dựng (Flow chỉ ra 16:9 hoặc 9:16, 1:1 và 4:5 cắt từ bản dựng; hiện mới chạy 9:16; kiểm Muse ra khung nào); (2) mẫu brief cho giới thiệu Giờ Vàng, affiliate, TVC, tuyển CTV, ngày lễ; (3) lịch ngày lễ đổi được trên màn quản trị (D-m12-177); (4) một lượt sạch 17/17 để Toàn ký Mốc 1; worker dùng nhiều tài khoản Muse qua proxy Mỹ (D-m7-230).
5. **Phiên m7 làm phần không cần .63:** dòng cổng cho gói 01–05/12, dọn Sheet và sổ cũ, migration quyền đọc sequence cho sao lưu (kèm verifier), bọc `timeout` cho fixture T179.

## A. m7 làm được ngay (không cần .63)

| # | Mã | Việc | Ai | Xong khi | Ghi chú |
|---|---|---|---|---|---|
| 1 | C49 | Thêm dòng cổng (v1.71) cho gói 01–05/12: WP43 (T176, T180, T181, T059), WP42 guard, WP46/49, WP50, WP52, Flow adapter, ảnh bối cảnh D-m7-213, TO-11, T178; ghi CI #21 đến #24 | m7 | mỗi gói có dòng và SHA | WP47; hiện grep T176, T180, T181, WP43 trong tệp ra 0 |
| 2 | C50 | Sửa chữ cũ cho khớp D-m7-221: câu "255 endpoint" ở `api-catalog.md` §1 (nay 300 hàng EP, 298 `.Map*`, chênh 2 chưa dò), `CLAUDE.md` §10 và `PHIEN.md` nếu còn ghi golden-hour chưa có CI (CLAUDE.md do phiên lead sửa) | m7 | sổ khớp | |
| 3 | C51 | Dọn Sheet: khoảng 93 đến 105 task có mã trong git còn Chưa bắt đầu, M7-009 (T003 CI) còn Bị chặn "CI chưa chạy", M7-260 evidence cũ (video đã ARCHIVED), ghi "chờ Toàn" cho M7-110, M7-111, M7-169 | m7 | mỗi dòng có SHA | WP47 |
| 4 | C52 | Migration cấp quyền đọc sequence `gh_data_protection_key_id_seq` cho `m7_backup` (hiện chỉ cấp `m7_app`; sao lưu đêm trượt; CI không bắt vì fixture cấp tay). Test cấp quyền không nằm trong fixture | m7 viết, verifier chấm (vùng Nguy hiểm: quyền) | migration + test + verifier đạt | WP44; làm trước được, chỉ cấp chỉ-đọc |
| 5 | C53 | T178: migration `NOT EXISTS` cho `retention_preview` và `purge_studio_runs` với ba khoá (`gh_master.measurement_evidence_id`, `gh_broadcast_record.evidence_id`, `gh_master.assembly_run_id`), cộng nợ `_L7_ReuseVariant` | m7, verifier | migration + test + verifier | Nguy hiểm: xoá dữ liệu; nhật ký 08/12 dòng 66, 69 |
| 6 | C54 | Bọc `timeout -s INT 21600` cho `T179BackupFixture` (Postgres và container `sleep infinity`) như T005, health, T161, T175 | m7 | container tự xoá, T179 đạt | `[R]tests/.../T179/T179BackupFixture.cs` |
| 7 | C55 | Ghi số ca web xu hướng từ trx pipeline #24 vào sổ (artifact hết hạn sau 2 tuần) | m7 | số ca có trong sổ | H6 |
| 8 | C56 | Nối `deploy/compose/tests` (50 ca python) và `test_package_signature.sh` vào CI; theo dõi Architecture sập testhost #18 (nếu tái phát thêm `--blame-crash`); chưa có lịch đêm | m7 | job có trong `.gitlab-ci.yml` | CI hiện không gọi các bộ này |
| 9a | C65 | Sửa chữ "D-m7-231" thành "D-m7-233" ở 5 chỗ docs repo nói về DL-453 (`DECISION_LOG.md` dòng 824, 826, 1121; `L3-thiet-ke.md` 491; `api-catalog.md` 876), vì D-m7-231 là dòng hoãn 70 phút của lead | m7 (lần chạm docs kế tiếp) | 5 chỗ khớp sổ | Chỉ docs, không đổi mã |
| 9b | C66 | Đã lên .63 bản `8febe392` (11/12 07:20). Việc còn lại: (1) Toàn chạy `deploy/worker-ubuntu/can-sudo-chrome-co-dinh.sh`, đăng nhập Gmail và cài VPN trong Chrome cố định qua noVNC, đặt `M7_MUSE__CDPURL`, `M7_MUSE__TABSPERACCOUNT`, trần song song VISUAL_MUSE_BROWSER (env và EP-092) và `M7_STUDIO__MUSEPARALLELSHOTS=true`; (2) đo thật: Muse nhiều tab một tài khoản, VPN không làm mất phiên, tải clip qua CDP, trần ảnh Muse 10 và Codex 8, độ dài prompt 9 ảnh, và hạn mức Codex khi 3 khung hình chạy cùng lúc (đang đặt 3, nâng tới 8 khi đo xong); CVE-2026-128145 còn nêu runtime .NET ≤ 10.0.15 và `System.Text.Json`, `System.Formats.Cbor`: ảnh nền Docker và runtime của gói worker đang ở bản nào CHƯA KIỂM (dev, không gấp); (3) sửa `worker.env` còn `M7_MUSE__MAXATTACHMENTS=4` nếu có; (4) ca `FlowBrowserToolTests.ImagePickerWaitsUntilTheNewImageHasFinishedUploadingBeforePickingItAsync` ĐỎ sẵn trên `09c270b8` (đo 11/12 trên Windows và trên .63), chưa rõ nguyên nhân | m7 + Toàn | đo xong có số, ca Flow xanh hoặc được ghi lý do | Không do WP56–WP59 gây ra |
| 9c | C73 | Phân loại riêng lỗi "Claude hết phiên đăng nhập" (hiện `CLI_EXIT`) để xoay sang tài khoản kế và báo trên màn vận hành; nay một tài khoản hết phiên chặn mọi lượt sinh kịch bản, KEYFRAME_CHECK, v.v. | m7 | lỗi đó xoay tài khoản, có test và dòng cảnh báo | phát hiện 12/12 lúc thử luồng câu lệnh (D-m7-241) |
| 9d | C74 | Bài đăng của luồng câu lệnh: (a) tiêu đề đang là nguyên câu lệnh, cho AI viết tiêu đề và hashtag trong lượt sinh kịch bản hoặc cho người duyệt sửa trước khi duyệt; (b) thêm vào mô tả tên sản phẩm, tên và địa chỉ tổ chức chịu trách nhiệm (VN-FOOD-01: `FOOD-LABEL-NAME`, `FOOD-ORG-NAME`, `FOOD-ORG-ADDRESS`) nếu không bài nào cũng `NEEDS_REVIEW`; (c) hashtag SKU thô như `#MOCKSELLABLE` | m7 (cần chú duyệt chữ bắt buộc nếu thêm câu) | bài của SKU thật qua guard `PASS` | phát hiện 12/12 (D-m7-242); chữ bắt buộc là luật nghiệp vụ: qua Toàn hỏi chú |
| 9e | C75 | Yêu cầu câu lệnh không tự chuyển trạng thái khi vòng nền tắt: việc sinh kịch bản `FAILED_FINAL` mà yêu cầu vẫn `SCRIPTING`; bật `M7_SENTENCEVIDEO__LOOPENABLED=true` trong worker .63, hoặc cho `GET` chi tiết gọi xét lại | m7 + Toàn (cờ vận hành) | yêu cầu hỏng hiện `FAILED` trên màn | phát hiện 12/12 (D-m7-242) |
| 9f | C76 | Lên .63 bản `b9f4b99a` (migration `_L10_KeyframeKitImagesCap`, trần ảnh KEYFRAME_CHECK 12, câu miễn trừ «Thực phẩm này…»; DB .63 đã nới tay ck_gh_studio_keyframe_07 từ 15:27) rồi chạy lại video câu lệnh tới bước Muse đầu tiên (worker đã trỏ vào Chrome cố định, `M7_MUSE__CDPURL`, 1 tab); nếu Muse chặn IP hay đòi đăng nhập thì huỷ lượt | m7 + Toàn (lời deploy) | video qua bước Muse đầu tiên có kết quả | D-m7-243; lượt 12/12 hỏng ở KEYFRAME_CHECK |
| 9g | C78 | Bước Muse (VISUAL) của video câu lệnh 16:42 lỗi `UI_CHANGED`: worker đã nối Chrome cố định qua CDP và mở muse.ai, gắn 10 ảnh nhưng `shown=0`, rồi gửi lệnh thất bại, trang có 1 cảnh báo (`alerts=1`); lượt `FAILED`, 8 bước `CANCELLED`, yêu cầu vẫn `PRODUCING` (C75). Cần xem trang Muse trong Chrome cố định (cảnh báo nói gì: vùng, đăng nhập, giới hạn ảnh) và đối chiếu bản đồ giao diện Muse + trần `M7_MUSE__MAXATTACHMENTS` (đã nâng 4→10 sáng 12/12) | m7 + Toàn (xem màn VNC) | một lượt qua được bước Muse đầu tiên | D-m7-247 |
| 9 | C57 | Tệp dở `docs/weekly-tracking/nguyen-quoc-toan.md` (+55 dòng; dòng 2393 có dãy ≥ 10 chữ số làm job `source` đỏ nếu commit) | chủ phiên Codex | commit đã quét hay bỏ | |
| 10 | C64 | **WP54** thư viện nhóm, địa điểm, tạo là duyệt: sóng 1 web T248–T250, backend T251, T252, T256; sóng 2 T253–T255, T257–T260; sóng 3 T261; verifier cổng cho T251, T252, T256, T261 | m7 (coder) | Toàn chạy đủ 5 ca nghiệm thu | D-m7-224…227; luật mới CHỜ chú Dũng |

## B. Chờ Toàn (một lời hoặc một buổi của Toàn)

| # | Mã | Việc | Toàn cần làm | Ghi chú |
|---|---|---|---|---|
| 1 | C58 | m7.327 cho chạm .63: ĐÃ TRẢ LỜI 09/12, có (D-m7-223) | lần chạm thứ hai đã làm 10/12 theo lời Toàn "push và dựng lên .63" | Xong: đẩy `cbcdcbf9`, .63 đồng bộ |
| 3 | C60 | ~~**m7.329** kênh M7 → M6~~ ĐÃ TRẢ LỜI 12/12: phương án (a), M6 kéo từ EP-235 (D-m7-245) | — | Phía M7 không làm thêm; phần M6 ở C77 |
| 4 | C09 | Xem sáu IN_QA hoặc chọn ca mới (m7.326), duyệt, ký Mốc 1, UAT đợt 2 (WP41; T163 0/9 TC-UAT ký) | xem và duyệt ở Kiểm duyệt | Cả sáu có trước D-m7-217 |
| 5 | C12 | ~~**m7.308** duyệt DL-397…DL-401~~ ĐÃ TRẢ LỜI 12/12: duyệt cả 5, `DECISION_LOG` v2.108 (D-m7-245) | — | DL-401: nâng cpus worker chỉ khi WP49 chạy lại |
| 6 | C13 | **m7.309** sao lưu thật, 4 ý (migration quyền sequence, khoá công khai và người giữ, nơi chép ngoài máy, lịch và cảnh báo); từ 10/12 ý nơi chép ngoài máy GÁC (D-lead-099), ý migration quyền vẫn làm ở C52 | trả lời | Đề xuất: (a) có, (b) Toàn giữ khoá, (c) bật, (d) cùng kênh M8; quá hạn 05/12 |
| 7 | C14 | **m7.310** danh tính S3: một chung hay mỗi dịch vụ một | trả lời | Đề xuất mỗi dịch vụ một danh tính (đúng SAD §13.3) |
| 8 | C11, C15 | **m7.307** sản phẩm người cầm; **m7.311** nguồn xu hướng tự động | trả lời | Đề xuất A và giữ nhập tay |
| 9 | C61 | **m7.324** kiểm tài khoản Flow rồi báo trước khi thử một cảnh 360p | kiểm và báo | D-m7-220; không có tin mới |
| 10 | C10 | Lệnh sudo một lần đưa Codex vào worker chính | chạy trên .63 | Xong thì C23 |
| 11 | C16 | Đổi mật khẩu ssv và VNC của .63 | đổi trên .63 | Quá hạn 05/12; không ghi mật khẩu mới vào sổ |
| 12 | C64 | ~~m7.330–m7.339~~ ĐÃ TRẢ LỜI 09/12 (D-m7-224…227) | — | WP54 đang làm, xem nhóm A mục 10 |
| 13 | C70 | Sau khi có DL-457 trên .63: loại `PRODUCT_INTRO` v4 đã bật sẵn trên .63 (bản MẪU); hai trần `sentence_video.ad_max_*` đã đặt 500.000 và 2.000.000 cho ca thử 12/12 (đổi ở màn Cấu hình); cân nhắc ngưỡng thời lượng 91–240 giây (câu có "30 giây" bị đổi về 150 giây) và ra bản `GUARD_RULES` có "ưu đãi", "độc quyền", "ngăn ngừa ung thư" | làm ở màn Cấu hình | DL-457 mục (5); máy mới cài sạch vẫn phải bật loại |
| 14 | C72 | Đăng nhập lại tài khoản Claude `m7-claude-02` (tech@…) trên .63: lệnh `ssh -t ssv@192.168.1.63 "docker exec -it -e CLAUDE_CONFIG_DIR=/var/lib/m7/ai-profiles/m7-claude-02 m7-m7-worker-1 /usr/local/bin/claude auth login --claudeai"`, rồi chạy lại `tools/dev/dev-ai.ps1 -Enable` (export `M7_IMAGE_TAG=dev-5521b0c2 M7_GIT_COMMIT=5521b0c2 M7_VERSION=0.0.0-dev.5521b0c2`) để 02 vào vòng xoay | Toàn tự đăng nhập (không đưa mật khẩu vào chat hay sổ) | từ 12/12 .63 chạy chỉ với `m7-claude-03` (D-m7-242); `m7-claude-01` cũng hết phiên từ 28/11 nhưng không gắn vào worker |

## C. Chờ người khác, việc ngoài

| # | Mã | Việc | Ai | Trạng thái |
|---|---|---|---|---|
| 1 | C17 | Máy chạy thật M7 → WP48 và phần máy của WP50 | Anh Tuấn | CHỜ, chưa có ngày; dùng tạm bản nội bộ .63 (D-m7-181) |
| 2 | C18 | Tên sự kiện M7 → M6 và bên nhận (DL-O21 của M6) | Tài, Toàn | Chưa thấy trả lời |
| 3 | C19 | Tài khoản máy `SVC-M7` ở ops-core và danh mục claim M1 | m12 (Toàn) | Chưa xác nhận; claim sản phẩm thật bị chặn (đúng thiết kế) |
| 4 | C62 | Cấp riêng quyền đọc bản chụp và số bán, kiểm với M3 trên môi trường chung | Trương Công Phúc và Nguyễn Quốc Toàn | Đã nối thử tại máy ngày 18/12. Chờ quyền từng nguồn, đối chiếu cách tính số bán và kiểm chéo trước khi bật. Xem [M7-272](ra-soat/2026-12-19-m7-272.md). |
| 5 | C20 | Xoay token Sheet lộ trong lịch sử git, chung 6 repo (D-m7-196) | phiên lead, Toàn | CHƯA LÀM (DL-442 chỉ miễn quét) |
| 6 | C43, C44 | Chú Dũng duyệt `docs/quy-tac/hinh-san-pham.md` và `boi-canh-video.md`, phân loại 19 SKU cháo sâm (QT-CHUNG-021), MC AI cố định | chú Dũng (qua Toàn) | CHỜ |
| 7 | C63 | Phụ lục hợp đồng triển khai M7 và hợp đồng M7 trong contracts | phiên lead | Chưa có |
| 8 | C67 | Hợp đồng M7 ↔ M5 cho luồng câu lệnh (HT-63), còn năm điểm lệch sau khi nhánh chú `chudung/m7-12122026-cau-khong-phai-la-thuoc-o-bai-dang-video` @ `c874dc48` (MR !1, Toàn chốt, đã gộp 12/12 vào `main` `b9f4b99a`) gỡ điểm 1 (câu miễn trừ đổi thành «Thực phẩm này…» khớp video và M5): M5 đòi duyệt thêm (bài chờ `MARKETING_POST_APPROVE`, quảng cáo chờ bật), M7 thiếu token gọi M5 (vai máy `M7_SERVICE`), M5 không tải được video (`/content` chỉ người dùng M7), link sản phẩm, trạng thái quảng cáo sau `RUNNING` không báo ngược; nhánh M5 `chudung/m5-11122026-dang-bai-hen-gio-quang-cao-tu-cam` đã nằm trong main M5 (kiểm 12/12); rồi bật `M7_M5__ADAPTER=http` | Tài, Toàn | CHỜ |
| 9 | C68 | Chú Dũng trả lời qua Toàn: QA video bắt buộc có tính là "một lần duyệt" của QĐ-31 A không (mã có ba chạm: bấm dựng, QA, duyệt bài); duyệt chữ câu miễn trừ dùng chung với M5 | chú Dũng | CHỜ |
| 10 | C77 | ~~m7.329 (a): Toàn báo Tài là M6 tự kéo dữ liệu từ EP-235 của M7~~ XONG 12/12: Tài đã nhận, sẽ làm khi chạy lại chương trình 70 phút (WP49, hoãn) và xem hợp đồng EP-235 bên M7, có gì nhắn Toàn | Toàn, Tài | Chờ WP49; M7 không làm thêm |

## D. Chặn bởi việc khác

| Mã | Việc | Chờ | Ghi chú |
|---|---|---|---|
| WP53 | Đã đẩy và đồng bộ .63 (10/12); còn xem CI .66 | — | Sau đó WP42, WP45 |
| C22 | Cổng cuối WP47: verifier vùng Nguy hiểm cho 6 dòng CẦN SỬA + 58 dòng CHỜ + gói chưa có dòng | C09, WP53, A1 | CI xanh là hồi quy, không thay verifier (D-m7-163) |
| C37, C03, C40 | Flow: thử một cảnh 360p, rồi một lượt sạch qua AUTO_CHECK 17/17 | C61, WP53 | Đặt `M7_FLOW__SCREENSIZE` trong env worker .63 trước khi kéo bản mới; compose `M7_VIDEO__ENABLEDADAPTERS` và xvfb: CHƯA KIỂM |
| C24 | Lên chạy thật M7 | C17, C22, C13, C19, C09 | Toàn quyết riêng |
| C69 | Màn câu lệnh chọn kênh đích từ danh sách lấy ở M5 (`GET /api/v1/m5/m7/channels`, EP-76 bên M5) thay mã nhập tay; mock trả danh sách mẫu | C67 (M5 gộp nhánh) | DL-457 mục (5); luật "cấu hình trên giao diện" |
| C21, C38, C23 | Muse mở cho VN; ảnh Nano Banana trong Flow; tắt worker tạm `dev-character-images-63` | Muse, Flow ổn, C10 | Gác |

## Hướng dẫn việc mở

Chi tiết câu m7.327 đến m7.329, m7.326 và m7.308 ở [SAN_SANG.md](SAN_SANG.md) mục "Các việc Toàn cần chốt". Duyệt video: https://192.168.1.63:6700 → Kiểm duyệt. C10: trên .63 chạy lại `bash ~/m7-drive/can-sudo-mot-lan-0112.sh`. C16: đổi mật khẩu user ssv và VNC trên .63, không gửi mật khẩu vào chat hay sổ.

## XONG (mỗi việc một dòng, mới nhất ở trên)

| Mã | Việc | Xong | Bằng chứng |
|---|---|---|---|
| C59 | m7.328 · Giữ DL-065 cho M7, phương án B. M3 trả mã kho trong bản chụp nội bộ có chữ ký. | 19/12/2026, phần kỹ thuật M7 | [M7-272](ra-soat/2026-12-19-m7-272.md) · Việc mở quyền chung ở C62. |
| C71 | Gộp nhánh chú Dũng tạo video từ một câu lệnh vào `main`, bỏ khoá `require_approval`, kiểm lại trần lúc duyệt, sửa 2 bài T078, tài liệu DL-457 và SCR-79 | 12/12 (đã đẩy `5521b0c2` lên .66 và GitHub) | D-m7-238; merge `2a255763`, sửa `048491c6`, `83effea8`, `5521b0c2` |
| C41 đến C48 | Góp ý Toàn 03–04/12: bật/tắt phụ đề và chữ trên hình, cỡ tô cháo, bối cảnh từng cảnh, nhân vật và bối cảnh hàng loạt, 7 góc bối cảnh 16:9, gộp Bảng luồng vào tab Lượt, nút tạo chống gửi trùng | 05/12 | `2f6d012` `35c94a1` `0151088` `96ae36d` `994aa7f` `2ac8f72` `ce4874b` `bab731e` `e6f82d6` `9bfec23` `93291a5` `38591f4`, đều là tổ tiên của `bcd38f20`; lên .63 theo D-m7-218 |
| C06 | Bộ đủ ở một SHA cố định: CI GitLab .66 đầy đủ xanh trọn 11/11 | 08–09/12 | pipeline #21 `76bd74b5`, #23 `15362967`, #24 `bcd38f20`; D-m7-221, DL-440 |
| CI | Container test tự tắt sau 6 giờ (T005, health, T161, T175); bước `secrets` miễn đúng commit token lịch sử | 08–09/12 | `25c7bf30`, `bcd38f20`, `e992f163` (DL-442) |
| C07 | `/ke-hoach` chấm lại `SAN_SANG.md` | 07/12 và 09/12 | `SAN_SANG.md` 55,3% |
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
