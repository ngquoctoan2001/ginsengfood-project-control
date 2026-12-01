# Sẵn sàng — M7 Video Giờ Vàng

Mốc: 30/11/2026 16:0x (quyết m7.284–289 = D-m7-181…186) · main = origin = máy Windows `5c30432` · % sẵn sàng: **54** (11/11: 15) · Kịp chạy thật 30/11 (D-lead-025): **ĐỎ** — chưa có máy chạy thật cho M7, cổng G3–G8 đều chưa đạt, chưa người thật nào duyệt và ký.

- Nguồn: 3 scout `/ke-hoach` 30/11 (a: video ngắn lõi H1–H5; b: Mốc 2 + nối module H6–H9, G2; c: G3–G8, máy, việc ngoài code), đọc repo `5c30432`, sổ m7 25–30/11, Sheet `sheet-sync list --module M7` (chỉ đọc).
- % tăng mạnh vì bảng 11/11 đã cũ: Mốc 2 có mã từ 26/11 (H6–H8 trước ghi 0), luồng video ngắn đã chạy thật trên .63.
- Lớp 1 ở HEAD chưa vững: bộ kiểm đủ xanh lần cuối 17/11 (`68c9100`), **25→30/11 CHƯA CHẠY**; từ đó chỉ có test lọc từng gói. Bậc 75 dưới đây dựa trên lượt chạy thật (lớp 2), sẽ chấm lại khi WP47 chạy bộ đủ.
- Máy .63 (máy dev/dựng, adapter thật) được tính là "máy chủ chạy thử" CHỈ cho luồng video ngắn; đường đăng nhập vẫn là dev-idp không mật khẩu (D-m7-156).

## Hạng mục lõi (tổng trọng số 100, giữ trọng số 03/11 = tỉ lệ giờ ước)

| Hạng mục | Trọng số | Bậc | Bằng chứng |
|---|---|---|---|
| H1 Khung hệ thống: đăng nhập, quyền, audit, bí mật, đóng gói | 11 | 50 | OIDC/BFF, RBAC, audit HMAC, công tắc dừng T014 `f4dedfe` + màn `948ce2d`, màn audit T018 `039edd8`, bí mật thư mục T177 `754b7b1`, kho S3 T175 `71f1f1f`; bộ đủ 17/11. Thiếu T176 giới hạn tần suất (0 `AddRateLimiter` trong `src`), T180 khoá DataProtection lưu rõ (`Security/M7Authentication.cs:51-52`), T181 phiên BFF trong RAM (`ServerSessionStore.cs:11-13`), IdP thật, gói worker chưa ký (T059) |
| H2 Bộ chặn nội dung, bộ luật, AI viết kịch bản | 11 | 75 | 30/11 Claude thuê bao viết kịch bản v6, bộ chặn bắt đúng `BANNED_SPECIFIC_DATETIME`, v7 GREEN (`nhat-ky/2026-11-30.md`); GuardCorpus 2079/2079, EVM-01 83/83 (`58ec2a6`). Dữ liệu sản phẩm, Giấy xác nhận, CTA còn MẪU (D-m7-080) |
| H3 Xem, duyệt, QA, nhãn AI | 3 | 75 | Duyệt + xuất gói video T190 (17/11) và video 2 lượt 6 (25/11) trên .63, bằng tài khoản dev; nhãn AI ở caption/gói/manifest (DL-368). Chưa người thật duyệt (D-m7-087) |
| H4 Studio dựng video: giọng, khung hình, clip, phụ đề, ghép, kiểm | 20 | 75 | Lượt 14 `01a22af9` SUCCEEDED 34/34 (30/11 12:53): Muse thật, 3 cảnh sản phẩm `still_motion` (D-m7-177), VieNeu, ASR 0,921, ffmpeg 116,3 s, AUTO_CHECK 17/17. Chưa có lượt sạch MỘT LẦN từ đầu (lượt 14 dùng lại 6 clip lượt 13); worker `-dirty` chưa ký |
| H5 Video ngắn, gói xuất, nghiệm thu đợt 1 | 10 | 75 | Brief → kịch bản AI → guard → Studio → duyệt → gói T085 READY (25/11). T104, T105 (nghiệm thu đợt 1) = 0, chưa chữ ký |
| H6 Xu hướng nhập tay | 6 | 40 | 12/14 task có mã (T093 `e87c949` … T120 `6555589`, T100 `864bcfb`); thiếu web T101 (SCR-36…38), T102 ánh xạ keyword–SKU |
| H7 Chương trình 70 phút | 16 | 40 | L2–L5 có mã (`94392a0` … `2b7786a`, web `262eaea`); AbSM0f 108/108 trên manifest 27/11. Thiếu T114 SCR-19, T115 màn dựng/duyệt bảng; ráp master 24:17 > 15:00; chưa đoạn nào qua Muse thật; .63 chưa có chương trình nào (BOARD_STRATEGY chưa ACTIVE) |
| H8 Phát, lịch phát, tín hiệu M6, nghiệm thu đợt 2 | 16 | 40 | L6–L8 `e5f23b7` `262eaea` `5547b1c` `e3f50bf`, T153 `754223a`, T157 `91bf778` (sink giả), T160, T161 `ffe8595`. Thiếu T158 (chờ DL-O17), T162, T163 UAT đợt 2 (18 ca người dùng + chữ ký) |
| H9 Nối thật module khác, lên chạy thật | 7 | 10 | Chỉ T164 adapter M2 thật `RealAvailabilityAdapter.cs` (`5547b1c`, test với HTTP giả); T165–T174 chưa có; T168 bỏ (DL-385) |

% = (50×11 + 75×11 + 75×3 + 75×20 + 75×10 + 40×6 + 40×16 + 40×16 + 10×7) / 100 = 54,4 → **54**.

**Hạng mục mở rộng (không tính %):** E1 Kho ảnh/nhân vật/Muse nhiều tài khoản (WP29) — phần đã làm thực tế (thư viện nhân vật, ảnh sản phẩm, ghép bảng) phục vụ D-m7-173; phần còn lại dời sau 30/11 (D-m7-095).

**Sổ sách lệch git (WP47 sửa):** Sheet M7 cập nhật cuối 27/11; ≥ 69 task đã có mã vẫn "Chưa bắt đầu"/"Đang làm" (21 task H1–H5, ≥ 48 task H6–H8). Sổ cổng `docs/06-tracking/DANH_SACH_CONG.md` v1.69: ĐẠT 34, CẦN SỬA 6 (đã có commit sửa, chưa chấm lại), CHỜ 57; thiếu ≥ 10 dòng cho commit 27–28/11 chạm quyền, xuất gói, webhook HMAC (T138–T142, T145–T147, T150–T152).

## Cổng G1–G8 (`chung/CONG_PRODUCTION.md` §3)

| Cổng | Trạng thái | Đã có · thiếu gì |
|---|---|---|
| G1 Chức năng lõi | chưa | Video ngắn chạy thật (75); Mốc 2 mới có mã (40); chưa hạng mục nào ≥ 90 |
| G2 Liên module | chưa | M2 availability: M7 có adapter thật nhưng stack .63 chạy `mock`, chưa principal M7 ở ops-core, adapter chỉ nhận `https` (`RealAvailabilityAdapter.cs:79`), .99 chạy http. M3 phiên: endpoint có (`PublicGoldenHourController.java:30`), M7 giả (T165). M3 snapshot/số bán: bên kia không có (DL-056). M1 ProductPublicView có (`ProductPublicV1Endpoints.cs:34`), M7 giả (T167). M1 claim: không mở (guard chặn, DL-O27). M6 tín hiệu: tên event hai bên lệch, M6 chưa có bên nhận (DL-O17/O21). IdP thật: chưa chủ. Hợp đồng M7 trong `ginsengfood-contracts`: không có. Kho Media: bỏ (DL-385) |
| G3 Bảo mật | chưa | Có: OIDC/BFF/RBAC, audit HMAC, CSRF 403 (`CsrfMiddleware.cs:30-31`), proxy tin cậy, `.env`/`sheet.json` không trong git, cấu hình gitleaks. Thiếu: T176, T180, T181, IdP thật, gitleaks chưa chạy lần nào (CI tắt), dev-idp mở cả LAN (DL-370), mật khẩu ssv/VNC .63 đã lộ chat 28/11 chưa đổi |
| G4 Dữ liệu | chưa | Có: 43 migration, test baseline, vai DB, sao lưu đêm `7fe7cc3`, diễn tập khôi phục `ffe8595` (container tạm), dọn DB/tệp dry-run (DL-382), dữ liệu toàn MẪU. Thiếu: sao lưu/khôi phục trên DB thật .63, test nâng migration từ bản đang chạy, nơi chép ngoài máy + người giữ khoá (DL-O56), kho S3 chưa có `m7-objstore` |
| G5 Triển khai | chưa (lệch có chủ ý) | Có: non-root, `read_only` + `cap_drop`, `/health/ready`, kiểm khói 15/15, chạy trên .63. Lệch hợp đồng (1 container cổng 8000) vì M7 nhiều dịch vụ + worker systemd; phần M7 của `MODULE_DEPLOY_CONTRACT.md` còn ví dụ cũ; không registry/CD; chứng chỉ CA nội bộ; `video.ginsengfood.vn` trên `.98` trả 503 chờ máy |
| G6 Vận hành | chưa | Có: log tương quan, OTLP, 21 nguồn cảnh báo, công tắc dừng, 46 mục RU. Thiếu: 18 RU chưa ai chạy, RTO chưa đo, chưa nối kênh cảnh báo/người trực (DL-O62) |
| G7 Kiểm thử | chưa | Bộ đủ 25→30/11 CHƯA CHẠY; CI tắt (D-m7-023); verifier cổng 0/57 (D-m7-163); UAT đợt 1 T104/T105 = 0, đợt 2 T163 v0.5 (2/9 tiêu chí BRD); TC-NPERF TODO; 2 test web đỏ sẵn |
| G8 Ngoài code | chưa | Máy chạy thật M7 chưa giao (Toàn xin 16/11; sổ lead ghi 05/12, `modules/lead/SAN_SANG.md` ghi "chưa ngày" — lệch); xem bảng việc ngoài code |

## Gói việc

Luật làn: một checkout, khoá tệp `tools/khoa_tep.py`, commit theo đường dẫn (D-lead-063); kiểm Thường/Nguy hiểm (D-lead-064); chạy thật sớm (D-m7-150). Mã sửa ở .63, bản fork máy Lead mở lượt và giữ sổ (D-m7-110).

| WP | Mục tiêu · tiêu chí đạt | Phạm vi · tệp nóng | Rủi ro | Phụ thuộc | Ước lượng | Trạng thái |
|---|---|---|---|---|---|---|
| WP41 Nghiệm thu video ngắn + chữ ký | Toàn duyệt SV-20261128-003 lượt 14, ký Mốc 1 (D-m7-087), chạy TC-UAT đợt 1 (T104, T105). Đạt: video APPROVED bằng người thật, gói READY, manifest cờ AI, biên bản ký | `ShortVideoReviewScreen.tsx`, `ShortVideoPackageService.cs` (chỉ sửa khi gặp lỗi) | Thấp | Toàn | 12–16 giờ (phần lớn của Toàn) | chưa bắt đầu |
| WP42 Một lượt sạch tự chạy | Video 95–120 s đi brief → AUTO_CHECK 17/17 trong MỘT lượt, không sửa tay: ngưỡng câu bắt buộc 0,98 → 0,90 (D-m7-182), mẫu prompt tránh cụm ngày giờ cấm, cảnh có người nhưng shot chỉ sản phẩm (cảnh 9) không ra hộp trơn, nhập ảnh túi/viên/tô khi có | `prompts/*`, `StudioWorker/Steps/Visual/*`, `Domain/Studio/Asr/*` | Vừa (Muse thay đổi giao diện) | Toàn: ảnh | 10–14 giờ | chưa bắt đầu |
| WP43 Khoá bảo mật khung (Nguy hiểm) | T176 (429 + `Retry-After` ở `/health/*`, `/auth/*`), T180 (khoá DataProtection mã hoá, thiếu khoá bọc thì không khởi động ở staging/production), T181 phiên sống sau khởi động lại, T059 ký gói worker, gitleaks toàn lịch sử một lần, hàng rào dev-idp: edge chỉ nghe 127.0.0.1 + hầm ssh (D-m7-186). Verifier độc lập một lần ở cổng | `Api/ApiHost.cs`, `Api/Security/*`, `deploy/worker-ubuntu/build-worker-package.sh`, `docs/05-reference/env-reference.md` | Vừa (đăng nhập) | không | 22–28 giờ | chưa bắt đầu |
| WP44 Dữ liệu và vận hành trên .63 | Sao lưu thật + khôi phục thử trên DB .63, test nâng migration từ bản cũ, diễn tập RU-27/29/43, nối cảnh báo. Đạt: biên bản `TEST_STRATEGY.md` §12.2, RTO đo được | `deploy/backup/*`, `OPERATIONS_RUNBOOK.md` RU-40…43 | Vừa (DB thật dev) | D-m7-185 (chép ra .99 cần quyền ghi); sudo Toàn; DB khôi phục thử trên .63 | 12–16 giờ | chưa bắt đầu |
| WP45 Web Mốc 2 còn thiếu | T114 SCR-19 + T115 (dựng/sửa/duyệt bảng), T101 (lượt/báo cáo xu hướng), T102 (ánh xạ keyword–SKU). Đạt: Toàn đi phiên → bảng → duyệt → chương trình trên giao diện, không curl; vitest + ảnh | `web/src/app/(khung)/(chuong-trinh)/**`, thư mục mới `(xu-huong)/**`, `nav-model.ts`, `web/src/lib/api/schema.d.ts` | Thấp | không | ~22 giờ | chưa bắt đầu |
| WP46 Nối M2 + M1 + M3 đọc phiên | T164 gọi ops-core thật (một SKU SELLABLE, một NOT_SELLABLE), T167 phần xem ProductPublicView, T165 chỉ đọc phiên. Đạt: `/health/ready` báo M2=real, TC-RCK-018/019 đạt | `Infrastructure/Integration/{Availability,ProductPublicView,CommerceRuntime}/*`, `deploy/compose/*` | Vừa | Lead/m12 tạo principal M7; Anh Tuấn HTTPS/cổng .63→.99 hoặc DL cho http LAN; M3 chỉ đọc phiên (D-m7-184) | ~17 giờ | chưa bắt đầu |
| WP47 Cổng cuối + dọn sổ | Bộ đủ ở một SHA cố định (khoá `@bo-kiem-du`), sửa 2 test web đỏ + 14 ca Architecture đỏ sẵn, verifier theo vùng Nguy hiểm cho 6 CẦN SỬA + 57 CHỜ + ≥ 10 dòng thiếu, Sheet ≥ 69 task, thử tải TC-NPERF-002, chấm lại bậc. Đạt: CHỜ 0 không lý do, bộ đủ xanh ghi SHA | `docs/06-tracking/*`, test | Vừa | các WP code đóng băng (luật verifier) | 30–40 giờ | chưa bắt đầu |
| WP48 Lên máy chạy thật | Phụ lục 9 điểm deploy contract cho M7, `video.` trên edge `.98`, chứng chỉ, registry/CD, T171–T174 | `deploy/**`, `C:\Projects\deploy` (phiên lead) | Cao | máy Anh Tuấn (D-m7-181) | 6–10 giờ + T171–T174 ~30 giờ | chờ máy |
| WP49 Mốc 2 phần còn lại (không dời, D-m7-183) | T166 số bán (nhập tệp + adapter theo hợp đồng nháp), T158/T169 kênh tín hiệu M6 thật phía M7 (theo tên event chốt với Tài), claim M1 phía M7 (guard vẫn chặn tới khi M1 mở), T108 nguồn Google/TikTok, tối ưu ráp master 24:17 → ≤ 15:00, T162 fixture 2 lần phát thu hồi | `Application/Program*`, `Application/Broadcast*`, `Infrastructure/Integration/*`, `deploy/compose/*` (né WP46) | Vừa | Tài (bên nhận M6), DL-O17/O21 | ~40 giờ | chưa bắt đầu |
| WP50 IdP + chạy thật phía M7 | T170 nối IdP thật (theo IdP Lead chỉ), T171–T174 phần làm được trước khi có máy (gói triển khai, kiểm khói, runbook bật/tắt), T161 phần máy thật | `Api/Security/*` (sau WP43), `deploy/**` | Cao | chủ IdP, máy | ~30 giờ | chờ WP43 |
| WP51 Chọn loại + tỉ lệ trong luồng tạo (D-m7-187) | Màn tạo video ngắn chọn LOẠI (mọi loại ACTIVE) và TỈ LỆ/hồ sơ đầu ra (9:16, 16:9, 1:1, 4:5, 3:4) loại cho phép; hồ sơ mới ACTIVE; dây chuyền (khung hình, Muse, phụ đề, mẫu dựng, AUTO_CHECK) theo tỉ lệ; kích hoạt RECRUIT_CTV, TVC, thêm GOLDEN_HOUR_INTRO; Cấu hình loại thêm loại mới không sửa mã. Đạt: Toàn tạo PRODUCT_INTRO 16:9 và RECRUIT_CTV 9:16 từ giao diện, một lượt thật tỉ lệ khác 9:16 | `web/.../video-ngan/tao/**`, `web/.../cau-hinh/loai-video-ngan/**`, `Application/ShortVideo/*`, seed loại + hồ sơ, `prompts/SHORT_VIDEO_SCRIPT_GENERATE/*` | Vừa (Muse theo tỉ lệ) | không | ~30 giờ | chưa bắt đầu (UI-A sau WP45) |
| WP52 Video đối thoại nhiều người (D-m7-187) | Kịch bản có vai (`speaker` mỗi câu), Claude viết hội thoại 2+ nhân vật dẫn tới sản phẩm / Giờ Vàng / tuyển CTV; giọng theo nhân vật (FR-STU-003, VieNeu nhiều giọng); phụ đề theo người nói; ASR theo câu. Đạt: một video đối thoại nam + nữ hai giọng chạy thật, ASR + AUTO_CHECK đạt | `prompts/*`, `Domain/ShortVideo/Scripts/*`, `StudioWorker/Steps/Tts/*`, phụ đề, `gh_character` (mẫu giọng) | Cao (TTS nhiều giọng, khớp hình) | gói worker + sudo Toàn | ~40 giờ | chưa bắt đầu (A sau WP42) |

Tổng ≈ 140–175 giờ ước (chưa tính WP48 phần T171–T174). Nhịp đo cao nhất 50–60 giờ ước/ngày khi 3–4 làn chạy liền → khoảng 3–4 ngày làm việc cho WP41–WP47 nếu ngoài code gỡ kịp.

## Đường găng

1. **Bản nội bộ trên .63** (D-m7-181): WP41 (Toàn duyệt + ký) song song WP43 (bảo mật, ~1,5 ngày) → hàng rào dev-idp + đổi mật khẩu .63 → video ngắn dùng nội bộ: xuất gói, đăng tay. Sớm nhất 02/12.
2. **Mốc 2 dùng được trên .63:** WP45 (~1 ngày) → Toàn chạy UAT đợt 2 T163 → WP46 khi có principal + đường mạng.
3. **Cổng cuối:** WP44 + WP47 sau khi WP41–WP46 đóng băng mã (D-m7-163).
4. **Chạy thật:** WP48 chỉ khi có máy (sổ lead ghi 05/12, chưa xác nhận).

## Việc ngoài code (phiên `lead` gom về `modules/lead/VIEC_NGOAI.md`)

| Việc | Ai gỡ | Cần trước | Trạng thái |
|---|---|---|---|
| Duyệt video lượt 14, ký Mốc 1, chạy UAT đợt 1 | Toàn | ngay (WP41) | chờ |
| Ảnh thật túi cháo, viên cháo, tô cháo đã nấu (`ra-soat/anh-san-pham/*`, đang 0 tệp) | Toàn | WP42 (02/12) | chưa |
| Đổi mật khẩu ssv và VNC .63; đăng nhập lại `m7-claude-01`; Codex `m7codex` | Toàn | ngay | chưa |
| Máy chạy thật M7 (VM Ubuntu ≥ 16 GB, ổ 1 TB), chứng chỉ, mở cổng .63/.99 | Anh Tuấn (phiên lead hỏi) | WP48 | chưa giao; 4 thư M7 03–07/11 vẫn nằm `hop-thu/` |
| Principal M7 ở ops-core (`SellableCheck`, `ProductPublicView`) | Lead/m12 | WP46 | chưa |
| IdP thật cho M7 (DL-O24) | Lead chỉ chủ | WP48 | chưa có chủ |
| Snapshot + số bán M3 hay sửa DL-056 | Lead quyết (m7.287); Phúc nếu dựng | WP46 | quá hạn 20–24/11 |
| Tên event + bên nhận tín hiệu M6 (DL-O17/O21) | Lead + Tài | sau 30/11 | mở |
| Hợp đồng M7 trong `ginsengfood-contracts` | phiên lead | WP46 | chưa |
| Nơi sao lưu ngoài máy + người giữ khoá (DL-O56) | Toàn (m7.288) | WP44 | chưa quyết |
| Người trực + kênh cảnh báo (DL-O62) | Toàn | WP44 | chưa nối |
| Giấy xác nhận, câu công dụng, CTA thật; xác nhận nhãn AI caption (DL-368, DL-O09) | Toàn / Chú / pháp chế | trước khi phát công khai | chưa |
| Nhạc nền có quyền dùng (D-m7-114) | Toàn | tuỳ | chưa |

## Không kịp 30/11 + bản tối thiểu chạy được

- **Không kịp:** chạy thật M7 trên máy riêng (chưa có máy), cổng G3–G8, nối thật M3/M6/IdP, UAT đợt 2, chương trình 70 phút dùng được qua giao diện. Lý do: máy chạy thật chưa giao, láng giềng chưa có endpoint/hợp đồng, Mốc 2 mới có mã từ 26/11, bộ đủ và verifier chưa chạy.
- **Không dời việc nào (D-m7-183):** mọi việc còn lại vào WP41–WP50, làm luôn khi có làn rảnh; phần chờ bên ngoài thì M7 làm hết phía mình rồi chờ nối.
- **Bản tối thiểu chạy được ngay trên .63 (nội bộ, dữ liệu MẪU, D-lead-066):** video ngắn từ brief → kịch bản AI → Studio (Claude, Codex, Muse, VieNeu, faster-whisper, ffmpeg) → duyệt → gói xuất, người vận hành đăng tay. Đã chạy thật 30/11 (lượt 14). Cần trước khi dùng: Toàn duyệt + ký (WP41), hàng rào dev-idp + đổi mật khẩu .63 (WP43 phần đầu).
