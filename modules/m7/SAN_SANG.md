# Sẵn sàng — M7 Video Giờ Vàng · Kế hoạch hoàn thiện tới khi đưa chú nghiệm thu

**23/12/2026 · Toàn duyệt 10:2x (D-m7-289…295); phần code máy Toàn viết đã xong, đã lên .66 (`main` `40a80760`) và .63 (`5e4f4d35`, 24/12 07:25, D-m7-296)** · Theo [khuôn 23/12](../lead/ke-hoach/2026-12-23-khuon-ke-hoach-hoan-thien.md). Thước máy chú chấm 08:03 ngày 23/12: M7 **46,9/100**, phần code 36,9/50 (**73,75 %**), E2E-05 38,3. Bản trước (18/12, 53,8 theo thang dự án) ở Git `6d7651b:modules/m7/SAN_SANG.md`. Bằng chứng đầu vào: [bang-chung.md 23/12](ra-soat/2026-12-23-kpi/bang-chung.md) (ngoài git) của phiên m7 cũ. Phiên đó xác nhận chưa viết nháp kế hoạch nào.

**Đích:** (1) code mức 1, nằm trên `main` và có bài kiểm tự động; (2) chạy thật trên .63, nối thật M3 và M2 trên .99, M5 và M6 trên .98, M4 trên .99; cờ nào giữ tắt thì ghi lý do; (3) mọi màn Studio vận hành thử bằng dữ liệu thử, có bằng chứng; (4) Toàn thử Đạt trên phiếu kiểm thử M7 trên Y. Đạt đủ bốn điều mới đưa chú thử và nghiệm thu.

**Ba điều rút ra khi khảo sát**
1. **Code của thước gần đủ.** Phần T03 chặn tên đơn vị nghiên cứu (DL-495) và chỗ chứa câu chuyện thương hiệu, số liệu khoa học (DL-496) đã vào `main` .66 ở `f29ca820` sáng 23/12. Bản này chưa lên .63. Nếu máy chú chấm lại theo bằng chứng, phần code lên **100 %** khi HM-M7-01 được tính theo chỗ chứa và luồng duyệt (m7.358 A). Nếu máy chú chờ nội dung câu thì code là **88,75 %**.
2. **Phần thiếu thật là chạy thật và thử.** Trên .63, phiên Giờ Vàng, số bán và «còn bán được» vẫn đọc giả lập (`M7_ADAPTERS__M3`, `M3SALES`, `M2` = `mock`). Chưa có lần phát nào để lịch kiểm lại chạy. Muốn tạo lần phát thì phải có master ghép đúng thời lượng phiên (`ShowingService.cs:183-191`), mà chương trình dài đang hoãn (m7.359). M6 chưa viết phần kéo, M4 chưa có hợp đồng.
3. **74/83 màn Studio CHƯA CHẠY** trên bản hiện hành. T02, T03, HM-M7-01 và E2E-05 là mục `can_chu: true`: Toàn thử Đạt là điều kiện trước, còn 15 điểm chỉ có khi chú thử. T01 (`can_chu: false`) đã có lượt 01 của Toàn ngày 19/12 Đạt đủ 4 bước, nhưng `tieu-chi.json` chưa ghi `nkt_thu`.

**Người làm.** `quan-ly-he-thong/modules/m7/HO-SO.md:8` ghi: từ 13h34 ngày 21/12 chú trực tiếp làm M7 với AI, «không giao việc M7 cho Nguyễn Quốc Toàn trong giai đoạn này». Toàn chốt m7.357 B (D-m7-289): máy Toàn viết thẳng `main` phần code còn lại, agent kiểm thử độc lập thử chéo (D-m7-295), báo chú trong ghi chú đối chiếu (D-m7-294).

## Nguồn đã đối chiếu

| Nguồn | Đã đọc |
|---|---|
| Bản mô tả | `ban-goc-M1-M9.md` :287–331 (M7), :428 (5.1), :443 (E2E-05); `ra-m1-m2-m7-m8.md` :67–74, :133–328 (c, d); `PHAN-3.md` CHT-02, 08, 09, 14, 36, 40, 41, 42; `PHAN-4.md` :27–41 |
| Luật chú | `modules/m7/HO-SO.md` :99–156 (M7-QT-001…020, QT-CHUNG liên quan); `SO-GOP-Y.md` GY-M7-001…021 (chưa mục nào Xong); `HO-SO-CHUNG.md` :158–222 (QĐ-184 A); `DOI-CHIEU-SAN-PHAM-M4-M7-2026-12-20.md` |
| KPI | `cong-cu/kpi.py` :29–116; `tieu-chi.json` (M7-T01, T02, T03, HM-M7-01, E2E-05); `diem/2026-12-22.json`, `2026-12-23.json`; giao việc 23/12 `GV-2212-CHU-01` |
| Phiếu | PR-M7-001…008 còn mở; YC-M7-012 (Tài); phiếu kiểm thử M7 trên Y, lần 01–06 |
| Kho M7 | `main` `2c414d40`; 83 route `web/src/app/(khung)/`; 6 luật `docs/quy-tac/` (đều CHỜ DUYỆT); cờ trong `deploy/compose/compose.yaml`, `prod.env.example`; `DECISION_LOG.md` tới DL-496 |
| Kho bên kia | Kho bán hàng `toandeptrai` (`e2e37d3df`), `origin/dev` `e00df9b2e`, `deploy/m34/compose.m7-cua.yml`; `module5` và `m6/`; ops-core; `ginsengfood-contracts` (không có hợp đồng M7 hiện hành) |
| Máy thật | .63 `ad53615e` theo bang-chung 07:47 ngày 23/12 (chỉ đọc sổ, phiên này không ssh) |

## A. Bảng năng lực

Loại thử: **Toàn** = mục `can_chu: false` hoặc mục kỹ thuật; **Chú** = `can_chu: true` hoặc luật nội dung.

| Mã | Năng lực | Nguồn | Code | Bài kiểm tự động | Máy thử | Thao tác trên giao diện | Toàn thử | Còn phải làm | Chặn bởi | Loại thử |
|---|---|---|---|---|---|---|---|---|---|---|
| A1 | Không gửi duyệt, không duyệt bảng quá trần sản phẩm (mặc định 4) | M7-T01; mô tả :293, :329; QT-CHUNG-032; CHT-02 | Đủ, có bài kiểm (`5c8ade00`) | `BoardLifecycleApiTests.M7T01*`, `GoldenHourProductCapTests` (6), `GoldenHourProductCapMigrationTests` (4) | .63 `ad53615e`, phiên M3 giả lập | Toàn 19/12 10h18–12h34, [Phiên Giờ Vàng](https://192.168.1.63:6700/chuong-trinh/phien): 5 mã bị chặn, 4 mã gửi được (dữ liệu thử) | Lượt 01 Đạt 4/4 | Thử chéo bằng agent kiểm thử độc lập 23/12: ĐẠT (Domain 297/297, Integration 37/37, 9 đột biến bị giết; [thu-cheo.md](ra-soat/2026-12-23-kpi/thu-cheo.md)); thêm 2 ca trần ở `a3bb92c9`. Máy chú ghi `nkt_thu`; thử lại với phiên M3 thật sau G2 | Máy chú | Toàn |
| A2 | Trần lấy theo phiên M3 (`maxProductsPerSession`) | M7-T01 «M3 chưa trả trần»; rà C-1 :255–267 | Một phần. M7 đủ (`CommerceRuntimeResponseParser.cs:50`). Phần M3 ở `e2e37d3df`, chỉ có trên `toandeptrai` | M7 `CommerceRuntimeResponseParserTests.M7T01*`, `BoardLifecycleApiTests` :689; M3 trong `e2e37d3df` | Đọc thử phiên 112 trên .99 lúc 07:59 ngày 23/12: chưa có trường trần nên dùng 4 | CHƯA THAO TÁC | — | Đưa `e2e37d3df` vào `dev` và lên .99; Phúc đặt trần trên màn quy tắc Giờ Vàng; đổi .63 sang `M3=real` | Phiên m34 mở yêu cầu gộp, Phúc rà, AI máy chú gộp | Toàn |
| A3 | Năm thời lượng 45/55/60/65/70 phút; mua chung luôn 45 phút; mua sớm theo hạng | HO-SO :143–153 (20/12); M7-T01 | Đủ, có bài kiểm (`0fd23cbb`) | `LayoutTemplateRulesTests`, `SaleWindowDurationTests` | .63 có đủ năm mẫu | Toàn 24/12 08:09–08:11 mở đủ năm mẫu trên `5e4f4d35` (GH-20261222-01 đến 05) | Đạt đủ năm mẫu | Máy chú ghi `nkt_thu` theo ghi chú 24/12 | — | Toàn |
| A4 | Giá hoặc hạn mức đổi thì chặn bản cũ; kiểm lại ở mốc 60 phút, 10 phút và quét phút cuối | M7-T02; mô tả :301, :330 | Đủ, có bài kiểm (`cfa2a5f3`, `3a7aa9a2`) | `ShowingOfferTests.OfferChangesBlockAtLastCheckOrFinalSweepAsync` (4), `ShowingRecheckApiTests`, `ShowingScheduleRulesTests` | .63 bật `M7_SHOWING__SCHEDULEENABLED`, chưa có lần phát; M3 giả lập | CHƯA THAO TÁC | Lượt 01: Chưa thử được (chưa có lịch duyệt) | G3: tạo lần phát trên phiên M3 thật, đổi giá thử, thấy bị chặn | m7.359; G2 | Chú |
| A5 | M2 thu hồi hoặc khoá bán, M3 hết hàng hoặc hết hạn mức thì chặn trước khi xuất | M7-T02; QT-CHUNG-028, 029 | Đủ, có bài kiểm | `ShowingOperationsTests.M2RecallOrSaleLockBlocksBeforeExportAsync` (3), `…M3SoldOutOrQuotaExhaustedBlocksBeforeExportAsync` (2) | M2, M3 giả lập | CHƯA THAO TÁC | — | G2 nối M2 thật (tài khoản máy `SVC-M7` trên ops-core), rồi thử ở G3 | Toàn (ops-core) | Chú |
| A6 | Phiên M3 đổi giờ hoặc huỷ thì M7 kiểm lại | M7-T02 «chương trình đổi»; DL-057 | Đủ, có bài kiểm (`a3bb92c9`, DL-498). M3 chưa trả `window_start_at`, `window_end_at` thì M7 dùng `liveTime`/`endTime` | `ShowingScheduledSessionChangeTests` (6 ca lần kiểm theo lịch T60: dời giờ cập nhật, `GH_SHOWING_SESSION_MOVED`, `GH_SESSION_DURATION_MISMATCH`, `GH_PROGRAM_EXPIRED`, `CANCELLED`, `CLOSED`) | — | CHƯA THAO TÁC | — | Thử ở G3 | Phúc (trường giờ phiên) | Chú |
| A7 | Công dụng, số liệu chỉ dùng câu đã duyệt của đúng sản phẩm | M7-T03; mô tả :331; M7-QT-003; QT-CHUNG-036 | Đủ, có bài kiểm. Trước 24/12 luật chỉ áp cho TPBVSK, cháo sâm lọt; sửa ở `13f56bfc` (DL-501). Nợ: câu rút khỏi thư viện sau khi dựng bản ghép, đoạn gắn nhiều sản phẩm | `OrdinaryFoodClaimTests`, `GuardCorpus.Tests`, `ProductProfileApiTests.TcClm036*` | .63 `1932705a` có DL-501 từ 24/12 10:57 | CHƯA THAO TÁC trên bản hiện hành. PR-M7-003: chú ghi Chưa đạt 17/12 | — | G1 thử; trả lời PR-M7-003 | Chú thử lại PR-M7-003 | Chú |
| A8 | Không nêu tên viện, trường, đơn vị nghiên cứu chưa duyệt | M7-T03 «thiếu tên đơn vị nghiên cứu»; CHT-42; rà D-8 :326 | Đủ, có bài kiểm (`f29ca820` DL-495; sửa chỗ lọt và chặn oan `a3bb92c9` DL-497 sau thử chéo, `40a80760` DL-500 sau lượt kiểm cuối) | `ResearchPartnerTests` 40 ca; ca API EP-123 trong `ScriptWriteApiTests` (422 `GH_COMPLIANCE_BLOCKED`, lý do `RESEARCH_PARTNER_UNAPPROVED`) | .63 `5e4f4d35` có từ 24/12 | Phiên m7 đi thử 24/12 chặn đúng; Toàn CHƯA THAO TÁC | — | G1 đưa lên .63 rồi Toàn thử; chú duyệt đơn vị được nêu tên | Toàn kêu deploy; chú (CHT-42) | Chú |
| A9 | Câu MC chỉ định tính; đọc giá, số lượng, quyền lợi lấy từ M3; «25 phút» có tính là số liệu không | M7-QT-002 thay bằng QT-008; M7-QT-015; CHT-42 | Một phần: đọc giá theo M3 đã có (M7-273), bộ câu MC chưa chốt | Bài giá theo ngữ cảnh M7-273 | .63 | CHƯA THAO TÁC | — | Chờ chú trả lời CHT-42 rồi chỉnh bộ câu | Chú, pháp chế/QA | Chú |
| A10 | Chỗ chứa câu theo mã: quản trị đề xuất → kiểm → người duyệt kích hoạt; có phiên bản, nhật ký | HM-M7-01; mô tả :301; QT-CHUNG-036 | Đủ, có bài kiểm | `ProductProfileApiTests` (`OnlyTheAdminRoleProposes`, `OnlyAHumanApproverActivates`, `ActivationNeedsAFreshIfMatch…`); web `product-profiles-*` | .63 có màn ở bản cũ và một hồ sơ `MOCK-SELLABLE` | CHƯA THAO TÁC | — | G1: Toàn thử trên [Hồ sơ tuân thủ sản phẩm](https://192.168.1.63:6700/cau-hinh/ho-so-san-pham) | — | Chú |
| A11 | Câu chuyện thương hiệu, số liệu khoa học (bắt buộc ghi nguồn) cũng qua duyệt | M7-QT-003; QT-CHUNG-036 | Đủ, có bài kiểm (`f29ca820`, DL-496, migration `_L1_ClaimKindStoryScience`) | `ProductProfileApiTests.BrandStoryAndScienceData…` | Chưa lên .63 | CHƯA THAO TÁC | — | G1 | Toàn kêu deploy | Chú |
| A12 | Nội dung câu đã duyệt cho từng mã. Thước ghi 19 mã; bản đối chiếu 20/12 có 23 mã (4 viên, 19 cháo) | HM-M7-01; CHT-14; đối chiếu sản phẩm :5, :12, :37 | Chưa có nội dung (mức 4) | Không áp dụng | .63 chỉ có hồ sơ thử | CHƯA THAO TÁC | — | Chú chỉ định người duyệt; nạp rồi kích hoạt câu (G4) | Chú, pháp chế/QA, R&D/QC | Chú |
| A13 | M3 → M7: chương trình sự kiện và giá | E2E-05; mô tả :319 | Đủ, có bài kiểm | M7 `HttpEventProgramSourceTests`, `EventProgramSyncServiceTests`; M3 `InternalEventProgramControllerTest` | Thật (`M7_M3EVENT__ADAPTER=http`). Vòng tự kéo tắt từ 17/12 (D-m7-265) | 18/12: 22 nháp lấy giá thật | — | Bật lại vòng khi Toàn cho | Toàn | Chú |
| A14 | M7 → M5 đăng bài, M5 trả kết quả | E2E-05 «1 một phần» | Đủ, có bài kiểm | M7 `SentenceVideoM5PairTests`; M5 `test/content-hub/m7-pair.ts` | Thật (`M7_M5__ADAPTER=http`, `M7_M5RESULT__ENABLED=true`) | 18/12 09:50 đăng bài thật, kết quả về M7 (D-m7-270) | — | Đề nghị máy chú nâng «1p» thành «1». Còn lệch: Reels tối đa 90 giây, video M7 khoảng 2 phút | Tài | Chú |
| A15 | M7 → M5 chạy quảng cáo trong trần | M7-QT-006; QT-CHUNG-066 | Đủ, có bài kiểm | Cùng bộ kiểm cặp M5 | Thật, chưa có lượt | CHƯA THAO TÁC | — | Thử một lượt trong trần 100 nghìn | Tài, Toàn | Chú |
| A16 | M7 → M6: thay đổi lần phát (EP-235, M6 kéo) | E2E-05; SRS M6 IR-M7-01 | Một phần. M7 đủ, `compose.yaml` truyền `M7_M6READ__*` (`a3bb92c9`). M6 chưa viết phần kéo | M7 `M6ShowingChangeApiTests`, `M6ShowingChangeGateTests`; bài compose | Tắt | CHƯA THAO TÁC | — | Tài viết client M6; cấp danh tính máy cho M6; bật cờ | Tài | Chú |
| A17 | M7 → M4: tri thức đã duyệt (và lịch phát) | E2E-05; mô tả :319; rà D-10 :328 | Không làm: Toàn chọn m7.360 C (D-m7-292), đề nghị chú bỏ M4 khỏi E2E-05 | — | — | — | — | Chờ chú trả lời đề nghị trong ghi chú đối chiếu | Chú | Chú |
| A18 | M6 → M7: tín hiệu thị trường (IR-M6-02) | Mô tả :319 «hiệu quả (M6)» | Một phần. M7 có adapter `real` theo hợp đồng nháp (`5173ed01`, DL-499), mặc định tắt; M6 chưa có endpoint | `M6MarketSignalTrendSourceTests` (43 ca) | — | — | — | Tài mở endpoint theo `docs/06-tracking/IR-M6-02-cho-M6.md` (M6 phải có https); bật `M7_ADAPTERS__M6=real` | Tài | Toàn |
| A19 | M3 ↔ M7: thông báo cần duyệt và đóng thông báo | M7-QT-007 | Đủ, có bài kiểm | M7 `M3ApprovalHttpTests`, `ApprovalNoticeTests`; M3 `InternalAdminNotificationControllerTest` | Cờ tắt (`M7_APPROVALNOTICES__ADAPTER=off`) | CHƯA THAO TÁC | — | Cấp chìa trên .99, bật cờ, thử một lượt | Toàn | Toàn |
| A20 | M3 → M7: bản chụp phiên có chữ ký, số bán theo ngày | M7-272; D-m7-280; DL-065 | Một phần. M7 đủ; phần M3 ở `e2e37d3df`, chưa vào `dev` | M7 `M3SalesTrendSourceTests`, `M3SalesDraftContractTests`; M3 `InternalM7SnapshotControllerTest`, `M7DailySalesSecurityChainTest` | `M3SALES=mock`; cờ phía M3 tắt | CHƯA THAO TÁC | — | Gộp vào `dev`, cửa 8447 mở thêm đường, cấp mã, đổi `M3SALES=real` | Phúc, AI máy chú, phiên m34 | Toàn |
| A21 | M1, M2 → M7: thông tin SKU công khai, còn bán được | Mô tả :319 | Đủ, có bài kiểm (M7 và ops-core) | ops-core `AvailabilitySellableV1ApiContractTests`; M7 `AvailabilityPostureTests` | `M1=mock`, `M2=mock` | CHƯA THAO TÁC | — | Tạo tài khoản máy `SVC-M7`, đặt `M7_OPSCORE__*`, đổi `real` | Toàn (ops-core) | Toàn |
| A22 | Video giao trước 07:00 mỗi ngày; tối phát video mới, trưa phát lại | Mô tả :293; QT-CHUNG-017, 018; CHT-41 | Một phần: có lịch video ngắn, chưa có giao trước 07:00 (máy chú chấm mức 5) | Chưa đối chiếu | Lịch video ngắn bật | CHƯA THAO TÁC | — | Chốt cách giao với chú sau phim mẫu (M7-QT-011) | Chú, Phúc | Chú |
| A23 | Loại video sản phẩm 5, 15, 30 giây | Mô tả :295; rà :201 | Chưa có (loại hiện tại 50–75 giây và từ 91 giây, D-m7-287) | — | — | CHƯA THAO TÁC | — | Thử tạo trên màn Loại video ngắn. Nếu luật tối thiểu chặn thì là việc code | Toàn quyết phạm vi | Toàn |
| A24 | Kho tư liệu: Drive, ảnh nhân vật, ảnh vùng trồng và nhà máy từ M1–M2 | Mô tả :305–313; M7-QT-004; GY-M7-001, 004 | Một phần: thư viện nguồn Drive đã gộp 22/12 (`69e9fc4a`); chưa có ảnh M1–M2 | Chưa đối chiếu | Cần tài khoản đọc Drive | CHƯA THAO TÁC | — | Cấp tài khoản đọc Drive; nạp 4 thư mục | Chú (GY đã giao) | Chú |
| A25 | Bản tóm tắt ngày làm đầu vào kịch bản | QT-CHUNG-019 | Chưa có (theo hồ sơ chú) | — | — | — | — | Hỏi chú còn cần không | Chú | Chú |
| A26 | Xu hướng nhập tay → báo cáo → SKU | Mô tả :291 | Đủ, có bài kiểm (web `trend-*`) | `trend-import-screen`, `trend-reports-screens` | Chưa có lần nhập | CHƯA THAO TÁC (18/12 mới mở xem) | — | G6 nhập một tệp mẫu | — | Toàn |
| A27 | Video một câu lệnh, một lần duyệt | M7-QT-006; GY-M7-005 | Đủ, có bài kiểm | `sentence-video-screen`, `SentenceVideoApiTests` | Thật (gửi M5) | Có lượt 17–18/12 trên bản cũ (D-m7-264, 270) | Chưa ghi phiếu | G6 chạy lại trên bản hiện hành | Tài (PR-M7-006) | Toàn |
| A28 | Nội dung theo dịp làm trước 7 ngày, đủ kênh | M7-QT-007; GY-M7-006, 009; QT-CHUNG-048–050 | Một phần: có nháp và chuông; chưa có thành phẩm và năm kênh | `event-preparation-screen` | .63 có 352 việc, 66 nháp | 18/12 mở xem, gặp lỗi mất ghi chú | — | Làm sau phim mẫu | Chú (đang sửa các GY) | Chú |
| A29 | Mỗi sản phẩm một MC AI cố định; chân bài cho mọi sản phẩm | M7-QT-001, 009 | Một phần | Chưa đối chiếu | — | CHƯA THAO TÁC | — | Làm sau phim mẫu | Chú | Chú |
| A30 | Phim mẫu theo 10 nguyên tắc: chú duyệt rồi mới nhân rộng | M7-QT-011, 016–020 | Một phần: bộ dựng có; nội dung phim do chú làm với AI | — | Muse, Flow | Phiếu Y lần 03–06 chưa tích | Chưa tích | Không phải việc code; theo phiên video thử | Chú | Chú |
| A31 | Duyệt theo giây, sửa đúng cảnh | `docs/quy-tac/duyet-video-theo-giay.md` (CHỜ DUYỆT); GY-M7-003 | Một phần: có ở 23 tệp; nhánh chú `chudung/m7-22122026-nut-yeu-cau-sua-video-…` có 5 commit chưa gộp | `ReviewNotesPanel` | — | CHƯA THAO TÁC | — | Rà và gộp nhánh chú khi Toàn bảo | Chú duyệt luật; Toàn bảo gộp | Chú |
| A32 | Trần Claude API 25 USD mỗi tuần | QT-CHUNG-082 | Đủ, có bài kiểm (`9b1b1f37`, !13 `28d82a52`) | Bài trần tuần | Thật, 2.400 xu | — | PR-M7-005: Tài ghi Chưa đạt | Trả lời ý Tài | Tài | Toàn |
| A33 | Cháo chỉ dùng tên Sâm Savigin | QT-CHUNG-085 | Đủ, có bài kiểm (M7-278, `ab883d9e`) | Bài M7-278 | Chạy trên .63 | CHƯA THAO TÁC | — | G6 | — | Chú |
| A34 | Bảng theo dõi: tiêu chuẩn video, kho, lịch, phiên bản, duyệt, xuất bản, lỗi | Mô tả :323; QT-CHUNG-033 | Đủ, có bài kiểm (web) | `reports-*`, `system-status-screen` | Chạy | 18/12 mới mở xem | — | G6 | — | Toàn |
| A35 | Lỗi Studio chú báo: GY-M7-019, 020, 021 (đang sửa); 008, 014–018 (mới) | `SO-GOP-Y.md` :17–30 | Một phần | — | — | — | Lần 02 trên phiếu Y chưa tích | Đối chiếu từng GY khi chú báo xong; GY-008, 014–018 cần người nhận | Chú, AI máy chú | Chú |
| A36 | Thư viện nhạc nền | GY-M7-010; PR-M7-004 | Đủ, có bài kiểm | `audio-tracks-screen` | Chạy | 18/12 Toàn Đạt (PR-M7-004) | Đạt | Không còn | — | Toàn |
| A37 | Ảnh nền không chữ, web song ngữ, phụ đề tiếng Anh | GY-M7-011, 012; QT-CHUNG-057–059 | Một phần; chú ghi phần dịch làm sau | — | — | — | — | Ngoài đợt này (QT-CHUNG-059) | Chú | Chú |
| A38 | Sáu luật trong `docs/quy-tac/`: bối cảnh, duyệt theo giây, hình sản phẩm, nhân vật trẻ em và nghề y, nhóm nhân vật, video về nhóm | `docs/quy-tac/*.md` (đều CHỜ DUYỆT) | Một phần: đa số đã có code theo DL | — | — | — | — | Chờ chú duyệt; chưa duyệt thì không vận hành trên giao diện thật | Chú | Chú |

## B. Màn hình và luồng giao diện

Có 83 trang trong `web/src/app/(khung)/`. Vai theo `RbacMatrix.cs:80-115`: ED biên tập, AP duyệt, OP vận hành, AD quản trị, AU kiểm toán; vai nào cũng xem được. «Đã mở xem 18/12» chỉ là quan sát ([kiểm 18/12](ra-soat/2026-12-18-san-pham-m7-kiem.md)), không tính là vận hành thử.

| Nhóm | Trang | Đã vận hành thử | Dữ liệu thử cần | Vai thao tác |
|---|---|---|---|---|
| Trang đầu (1) | `/` | **CHƯA CHẠY** (đã mở xem 18/12) | — | Mọi vai |
| Cấu hình (14) | `/cau-hinh`, `/cau-hinh/bo-luat`, `/cai-dat`, `/ho-so-dau-ra`, `/ho-so-san-pham`, `/loai-video-ngan`, `/luat-tuan-thu`, `/mau-giong`, `/mau-kich-ban`, `/mau-prompt`, `/nguon-xu-huong`, `/nha-cung-cap-clip`, `/nhac`, `/xu-huong` | `/cau-hinh/nhac` Đạt (PR-M7-004, 18/12). 13 trang còn lại **CHƯA CHẠY**, trong đó 5 trang mới mở xem 18/12 | Hồ sơ sản phẩm của mã thật (G4); tên đơn vị trong `organization_names`; mẫu giọng, mẫu kịch bản thử | AD đề xuất; AP kích hoạt hồ sơ, luật; ED, AU xem |
| Chương trình, phiên Giờ Vàng (18) | `/chuong-trinh`, `/[programId]`, `/[programId]/bien-the`, `/brief`, `/doan`, `/ke-hoach-doan`, `/master`, `/chuong-trinh/bang/[boardId]`, `/brief/[briefId]`, `/doan/[segmentId]`, `/lan-phat`, `/lan-phat/[showingId]`, `/lan-phat/[showingId]/goi/[packageId]`, `/lan-phat/ban-ghi`, `/master/[masterId]`, `/phien`, `/phien/[sessionRef]`, `/su-kien` | `/phien` và `/bang/[boardId]`: Toàn 19/12 Đạt, dữ liệu thử, bản cũ. 16 trang còn lại **CHƯA CHẠY** (`/chuong-trinh`, `/lan-phat`, `/su-kien` mới mở xem) | Phiên M3 thật có trần (G2); chương trình có master thử ghép đúng thời lượng (G3) | ED dựng bảng, brief; AP duyệt; OP lần phát |
| Duyệt (7) | `/duyet`, `/duyet/bang/[boardId]`, `/bien-the/[variantId]`, `/brief/[briefId]`, `/doan/[segmentId]`, `/master/[masterId]`, `/video-ngan/[shortVideoId]` | `/duyet/video-ngan/[id]` có thao tác 17/12 trên bản cũ, chưa có phiếu. 6 trang còn lại **CHƯA CHẠY** | Mỗi loại có một bản chờ duyệt | AP |
| Studio (9) | `/studio`, `/studio/bang-luong`, `/buoc/[stepId]`, `/hang-viec`, `/luot`, `/luot/[runId]`, `/phien-nha-cung-cap`, `/worker`, `/worker/[workerId]` | `/studio/luot/[runId]` có thao tác 28/11 trên bản cũ. 8 trang còn lại **CHƯA CHẠY** | Một lượt dựng có sẵn. Không tạo video mới khi `kill.video_jobs` còn bật | OP; AD sửa worker |
| Thư viện (7) | `/thu-vien`, `/thu-vien/boi-canh/moi`, `/dia-diem/[venueCode]`, `/nhan-vat/[characterCode]`, `/nhan-vat/moi`, `/nhap-anh`, `/nhom/[groupCode]` | `/thu-vien` có thao tác 30/11 (duyệt 16 ảnh, bản cũ). 6 trang còn lại **CHƯA CHẠY** | Ảnh sản phẩm thật đã duyệt; một nhóm, một địa điểm thử | ED; AP duyệt ảnh |
| Vận hành (8) | `/van-hanh`, `/audit`, `/bao-cao`, `/cong-tac`, `/evidence`, `/evidence/[evidenceId]`, `/outbox`, `/tinh-trang` | **CHƯA CHẠY** cả 8. Công tắc từng đổi qua API, chưa qua màn | Không cần thêm | OP; AD đổi công tắc; AU kiểm chuỗi audit |
| Video ngắn (10) | `/video-ngan`, `/[shortVideoId]`, `/brief`, `/kich-ban`, `/kich-ban/[versionNo]`, `/cau-lenh`, `/cau-lenh/[jobId]`, `/goi/[packageId]`, `/sap-het-han`, `/tao` | `/tao` có thao tác 30/11; `/cau-lenh` và `/cau-lenh/[jobId]` có thao tác 17–18/12, đều trên bản cũ. 7 trang còn lại **CHƯA CHẠY** | Video thử «[THỬ PR-M7-006 b3] Cháo sâm bữa sáng…» có sẵn | ED; AP duyệt |
| Xu hướng (9) | `/xu-huong`, `/bao-cao`, `/bao-cao/[reportId]`, `/gop-keyword`, `/keyword/[keywordId]`, `/luot`, `/luot/[runId]`, `/nhap`, `/nhap/[importId]` | **CHƯA CHẠY** cả 9 | Một tệp xu hướng mẫu | ED, OP |

Tổng: **3 Đạt** (trên bản cũ), **6 có thao tác cũ chưa có phiếu**, **74 CHƯA CHẠY**. Ngoài khung còn `/dang-nhap` và `/web-health` (dùng hằng ngày), cùng 6 trang mẫu `/kho-giao-dien/*` không đưa vào vận hành.

## C. Kết nối liên module M7 chịu

Chưa có hợp đồng M7 hiện hành trong `ginsengfood-contracts`. Thả `hop-thu/lead-…` để phiên lead ghi bốn đường M3, EP-235, IR-M6-02 và sửa enum `product_group` cũ trong `external-public-product.schema.json`.

| Hợp đồng | Chiều | Bên kia, ai giữ | Hiện tại | Bài kiểm hợp đồng | Đầu cuối trên máy thử | Còn lại |
|---|---|---|---|---|---|---|
| `GET /api/v1/golden-hour/sessions[/{id}]` | M7 gọi M3 | M3, Phúc | .63 giả lập; đọc thử .99 được ngày 23/12 | M7 `RealCommerceRuntimeAdapterTests`; M3 `PublicGoldenHourControllerTest` | Chưa | Bên kia: cửa 8447 mở hai đường (nay trả 404). Bên mình: đổi `M7_ADAPTERS__M3=real` |
| `maxProductsPerSession` trong phiên | M3 → M7 | M3, Phúc | M3 chưa trả | Như dòng trên | Chưa | Bên kia: `e2e37d3df` vào `dev`, đặt trần |
| `GET /api/v1/internal/event-programs[/{code}]` | M7 gọi M3 | M3, Phúc | Thật; vòng tự kéo tắt | M7 `HttpEventProgramSourceTests`; M3 `InternalEventProgramControllerTest` | 18/12: 22 nháp giá thật | Bên mình: bật lại vòng |
| `POST /api/v1/internal/admin-notifications`, `/resolve` | M7 gọi M3 | M3, Phúc | Cờ tắt | M7 `M3ApprovalHttpTests`; M3 `InternalAdminNotificationControllerTest` | Chưa | Bên mình: chìa .99, bật cờ |
| `GET /api/v1/internal/m7/sessions/{id}/snapshot` | M7 gọi M3 | M3, Phúc | Phía M3 chỉ có trên `toandeptrai`, cờ M3 tắt | M3 `InternalM7SnapshotControllerTest`, `M7SnapshotSecurityChainTest` | Chưa | Bên kia: gộp `dev`, cửa, cờ. Bên mình: chọn nguồn bản chụp `endpoint` |
| `GET /api/v1/internal/m7/sales-daily` | M7 gọi M3 | M3, Phúc | Như dòng trên | M7 `M3SalesTrendSourceTests`; M3 `M7DailySalesSecurityChainTest` | Chưa | Như trên; bên mình đổi `M3SALES=real` |
| Trường giờ phiên `window_start_at`, `window_end_at` (DL-057) | M3 → M7 | M3, Phúc | M3 chưa có | — | Chưa | Bên kia |
| `POST /v1/availability/check` | M7 gọi M2 | M2, Toàn | Giả lập | ops-core `AvailabilitySellableV1ApiContractTests`; M7 `AvailabilityPostureTests` | Chưa | Bên mình (m12): tài khoản máy `SVC-M7` |
| `GET /v1/skus/{skuId}/public` | M7 gọi M1 | M1, Toàn | Giả lập | M7 `OpsCoreProductPublicViewContractTests` so fixture với lược đồ contracts (`a3bb92c9`); parser nhận mọi mã nhóm SKU đúng mẫu. Lược đồ contracts còn enum ba nhóm cũ (phiên lead) | Chưa | Bên mình: cùng tài khoản máy |
| Webhook `ops-core.recall.*`, `sellable.*` | M2 → M7 | M2, Toàn | Tắt. Ops-core chỉ gửi được một bên nhận | M7 `OpsCoreWebhookTests` | — | Giữ tắt vì M7 tự kéo khi kiểm (DL-071) |
| `POST api/v1/m5/m7/publish-requests` | M7 → M5 | M5, Tài | Thật | M7 `SentenceVideoM5PairTests`; M5 `m7-pair.ts` | 18/12 đăng bài thật | Bên kia: sổ trang đích, Reels 90 giây |
| `POST api/v1/m5/m7/ad-launch-requests` | M7 → M5 | M5, Tài | Thật, chưa có lượt | Như trên | Chưa | Thử một lượt trong trần |
| `GET …/m5/media/{job}/{request}/video` | M5 gọi M7 | M5, Tài | Thật | M5 `m7-media.probe.ts` | Có (YC-M7-004) | Không còn |
| `POST …/m5/sentence-video-results` | M5 → M7 | M5, Tài | Thật | `SentenceVideoApiTests` | Có: `PUBLISHED` đã về | Không còn |
| EP-235 `GET /api/v1/gh/integrations/m6/showing-changes` | M6 kéo M7 | M6, Tài | M7 có, tắt; `compose.yaml` đã truyền cờ (`a3bb92c9`) | M7 `M6ShowingChangeApiTests`, `M6ShowingChangeGateTests` | Chưa | Bên mình: danh tính máy, bật cờ. Bên kia: client M6, bảng đo theo `gh_program_id` |
| 11 sự kiện `m7.gh-*` (outbox) | M7 → M6 | M6, Tài | Tắt (`M7_EVENTS__ENABLED=false`) | Chưa có bài cặp | — | Giữ tắt vì D-m7-245 chọn cho M6 kéo EP-235. Tài sửa tên sự kiện đang lệch trong tài liệu M6 |
| IR-M6-02 tín hiệu thị trường (`GET /api/v1/m6/market-signals`, tên nháp) | M7 gọi M6 | M6, Tài | M7 có adapter, tắt (`5173ed01`) | M7 `M6MarketSignalTrendSourceTests` | — | Bên kia: endpoint theo `docs/06-tracking/IR-M6-02-cho-M6.md` |
| Tri thức đã duyệt, lịch phát | M7 → M4 | M4, Tài | Không làm (m7.360 C) | — | — | Đề nghị chú bỏ M4 khỏi E2E-05 |
| Bình luận vai MC cũ | M5 → M7 | M5, Tài | Đã bỏ (DL-009) | — | — | Tài gỡ code phía M5, không bật `M5_M7_DISPATCH_MODE=real` |

## D. Vận hành

**Cờ trên .63**

| Cờ | Hiện tại | Đích | Điều kiện, lý do |
|---|---|---|---|
| `M7_ADAPTERS__M3` | `mock` | `real` | Sau khi cửa 8447 mở đường phiên (G2) |
| Nguồn bản chụp phiên (`M7_M3__SNAPSHOTSOURCE`) | `session` | `endpoint` | `e2e37d3df` lên .99, M3 cấp mã cho M7 |
| `M7_ADAPTERS__M3SALES` | `mock` | `real` | Như trên, kèm Phúc bật `M7_SALES_ENABLED` trên .99 |
| `M7_ADAPTERS__M2`, `M1` | `mock` | `real` | Có `SVC-M7` trên ops-core .99 |
| `M7_SHOWING__SCHEDULEENABLED` | `true` | Giữ | — |
| `M7_EVENTPROGRAM__LOOPENABLED` | `false` | `true` | Khi Toàn cho (tắt từ 17/12 theo D-m7-265) |
| `M7_APPROVALNOTICES__ADAPTER`, `LOOPENABLED` | `off`, `false` | `http`, `true` | Có chìa .99 |
| `M7_M6READ__ENABLED`, `CLIENTIDS` | Tắt; `compose.yaml` truyền từ `a3bb92c9` | Bật | Khi có client M6 |
| `M7_EVENTS__ENABLED` | `false` | Giữ tắt | D-m7-245 dùng cách kéo EP-235 |
| `M7_INBOUND__OPSCOREWEBHOOK__ENABLED` | `false` | Giữ tắt | DL-071: M7 tự kéo |
| `M7_ADAPTERS__M6` (nguồn xu hướng M6) | `mock` | `real` | Khi M6 có endpoint https (DL-499) |
| `kill.video_jobs` | Bật | Toàn quyết | Do phiên video thử giữ. G3 không cần tạo video mới nếu chọn m7.359 A |
| `kill.ai_generation` | Mở từ 18/12 | Giữ | Trần 2.400 xu mỗi tuần |

**Cấu hình trên giao diện:** `golden_hour.max_products` (4; giá trị M3 trả thì thắng); khoá `recheck.*` (mốc kiểm lại, chu kỳ quét); `organization_names` ở màn Luật tuân thủ; hồ sơ tuân thủ từng mã; năm mẫu thời lượng (đã có); loại video ngắn; trần chi.

**Tài khoản theo vai:** đủ năm vai ED, AP, OP, AD, AU trên .63. Người chú chỉ định duyệt câu cần một tài khoản vai AP (G4). Tài khoản máy cần có: `SVC-M7` trên ops-core, mã M7 ở cửa .99 phía M3, danh tính máy của M6 để gọi EP-235.

**Dữ liệu nền:** phiên M3 thật trên .99 có trần và mã kho; hồ sơ tuân thủ cho 19 hoặc 23 mã (chú chốt số mã); năm mẫu thời lượng (đã có). Dữ liệu thử phải mang nhãn thử, không lẫn với dữ liệu bán thật.

**Giám sát:** các màn `/van-hanh/tinh-trang`, `/van-hanh/outbox`, `/van-hanh/bao-cao`; node exporter của .63 trên Prometheus .66 (`:9095`).

**Sao lưu và quay lui:** chạy `bash tools/ci_dang_chay.sh golden-hour` trước, thấy .63 và .66 RẢNH mới bấm Run pipeline `main` với `M7_FAST_DEPLOY=true`. Bước triển khai trên .63 sao lưu DB, kiểm sức khoẻ, hỏng thì tự lùi về bản trước. Sau deploy kiểm `kill.video_jobs` và vòng sự kiện vẫn như trước. Migration `_L1_ClaimKindStoryScience` chỉ nới một ràng buộc. Hỏi phiên video thử trước khi deploy, vì bước này tạo lại worker.

## E. Chờ người khác

| Ai | Việc | Chặn mục A |
|---|---|---|
| Phiên m34 (Toàn) | Mở yêu cầu gộp `e2e37d3df` (trần, bản chụp phiên, số bán theo ngày) vào `dev`; sửa `deploy/m34/compose.m7-cua.yml` mở thêm `/api/v1/golden-hour/sessions[/{id}]`, `/internal/m7/sessions/{id}/snapshot`, `/internal/m7/sales-daily` | A2, A4, A5, A20 |
| Phúc | Rà yêu cầu gộp trên; đặt trần sản phẩm trên màn quy tắc Giờ Vàng; bật `M7_SNAPSHOT_ENABLED`, `M7_SALES_ENABLED` trên .99; trả trường giờ phiên (DL-057) | A2, A6, A20 |
| AI máy chú | Gộp vào `dev`, đưa lên .99 | A2, A20 |
| Toàn (ops-core, phiên m12) | Tạo tài khoản máy `SVC-M7` cho M7 gọi M1, M2 trên .99 | A5, A21 |
| Tài | Viết client M6 kéo EP-235 và bảng đo theo `gh_program_id`; sửa tên sự kiện trong tài liệu M6; endpoint IR-M6-02 https theo `docs/06-tracking/IR-M6-02-cho-M6.md`; M5: sổ trang đích, Reels 90 giây và video 2 phút, thử quảng cáo; YC-M7-012; thử PR-M7-005, 006, 007 | A14–A16, A18, A27, A32 |
| Chú | CHT-14: chỉ định người duyệt câu, chốt 19 hay 23 mã · CHT-42: câu MC định tính, «25 phút» có tính là số liệu, đơn vị nghiên cứu nào được nêu tên · duyệt 6 luật `docs/quy-tac/` · M7-QT-011 phim mẫu · thử PR-M7-001, 002, 003, 005, 007 · GY-M7-007, 013 chờ chú duyệt · CHT-09 (đẩy video sang M6 quảng cáo), CHT-36, CHT-40, CHT-41 · đề nghị bỏ M4 khỏi E2E-05 (m7.360 C) | A7–A12, A17, A22, A24, A25, A28–A31, A35, A38 |
| Chú (thử theo thước) | Thử T02, T03, HM-M7-01, E2E-05 sau khi Toàn Đạt (`can_chu: true`) | A4–A12, A13–A17 |
| Máy chú | Ghi `nkt_thu` cho T01 theo lượt 01 và lượt thử chéo; chấm lại T03 (`["1","1"]`), HM-M7-01 mức 1 (m7.358 A), E2E-05 (M7 → M5 thành «1»; M4 theo trả lời của chú) | A1, A8, A10–A11, A14 |
| Phiên video thử (m7 cũ) | Báo lúc nào deploy .63 được mà không cắt lượt Muse đang giữ | G1 |

## F. Gói việc theo thứ tự làm

**Code phải viết: đã xong 23/12, đã lên .66 (`main` `40a80760`), .63 chạy `5e4f4d35` từ 24/12 07:25 (#340)** (D-m7-289; agent kiểm thử độc lập chấm, [thu-cheo.md](ra-soat/2026-12-23-kpi/thu-cheo.md)).
- **C1** `a3bb92c9`: `compose.yaml` truyền `M7_M6READ__ENABLED`, `M7_M6READ__CLIENTIDS`; bài compose; env-reference 2.98.
- **C2** `a3bb92c9`: ca API EP-123 «Viện Pasteur kiểm nghiệm» bị 422, «ôn thi đại học» lưu được.
- **C3** `a3bb92c9`: sáu ca phiên M3 dời giờ, huỷ, đóng ở lần kiểm theo lịch.
- **C4:** bỏ (m7.360 C).
- **C5** `5173ed01` (DL-499): adapter IR-M6-02 theo hợp đồng nháp, mặc định tắt; việc phía M6 ở `docs/06-tracking/IR-M6-02-cho-M6.md`.
- **C6** `a3bb92c9`: bài cặp `GET /v1/skus/{skuId}/public` theo lược đồ contracts; parser siết theo lược đồ, nhận mọi mã nhóm SKU đúng mẫu của ops-core.
- **C7** `a3bb92c9` (DL-497, sinh từ thử chéo): bộ chặn tên đơn vị nghiên cứu chặn thêm «ĐH», bệnh viện, trường cao đẳng, trung tâm nghiên cứu, «Viện Dinh dưỡng», «Đại học <Tên>»; bỏ chặn oan «thi đại học». Hai ca API trần sản phẩm.
- **C7c** `40a80760` (DL-500, sinh từ lượt kiểm cuối): bỏ chặn oan «phương pháp Pasteur», «làm ở trung tâm nghiên cứu»; bắt ký tự vô hình, «ĐAI HOC …», «vien nghien cuu» không dấu; thêm ca cho 4 đột biến còn sống (chạy lại 6/6 bị bắt). Còn 2 đột biến nhẹ chưa có ca: hạn tổng lời gọi M6 lấy từ cấu hình, thứ tự báo khi phiên vừa dời giờ vừa hết hạn duyệt. Bộ tích hợp đủ CHƯA CHẠY XONG (mất điện).

| Gói | Mã A | Bắt đầu khi | Xong khi | Lên máy thử |
|---|---|---|---|---|
| **G0** Ghi nhận phần đã xong | A1, A8, A10, A11, A14 | Xong code và đẩy .66 (D-m7-294) | Đã điền mục «Bài kiểm đã chạy» trong bang-chung bằng lượt kiểm cục bộ trên `2c414d40`. Ghi chú đối chiếu đã đặt vào thư mục Toàn trên Y (D-lead-210). Máy chú chấm lại: T03 `["1","1"]`, T01 có `nkt_thu`, HM theo m7.358, E2E-05 M7 → M5 lên «1» | Không |
| **G1** Bản mới lên .63, Toàn thử lượt mới trên giao diện | A3, A7, A8, A10, A11 | Toàn kêu deploy (D-m7-293), `ci_dang_chay.sh` báo RẢNH, phiên video thử đồng ý | .63 chạy `2c414d40` hoặc mới hơn, công tắc giữ nguyên (**đạt 24/12: `5e4f4d35`, #340**). Phiếu Y có lượt mới: T01 đủ năm mẫu, T03 chặn và cho qua đúng, hồ sơ sản phẩm có đề xuất, thiếu nguồn bị báo, kích hoạt bằng vai AP; mỗi bước có link và giờ | Có |
| **G2** Nối thật M3, M2, M1 (phiên, trần, số bán, còn bán được) | A2, A5, A20, A21, C6 | Phần yêu cầu gộp (m34) và `SVC-M7` (m12) làm ngay; đổi cờ khi .99 đã có `e2e37d3df` | Cờ trên .63 ở `real`. M7 đọc phiên thật có `maxProductsPerSession` do M3 trả. Gọi `availability/check` lên .99 trả 200. Log và ảnh màn có trong `ra-soat/`. Ghi chú «nối giả lập» trên thước hết đúng | Có (đổi env, tạo lại dịch vụ) |
| **G3** Lần phát đầu tiên, lịch kiểm lại chạy thật | A4, A5, A6 | Sau G2 và m7.364 (cách làm master thử: code không có đường gắn video có sẵn vào đoạn; `kill.video_jobs` chặn worker ghép) | Một lần phát trên .63 gắn phiên M3 thật. Chạy đủ T60, T10, quét cuối và có bản ghi. Đổi giá thử trên M3 .99 thì lần phát bị chặn `GH_OFFER_CHANGED`. Khoá bán thử bên M2 thì cũng bị chặn. T02 lên 20 điểm máy thử và chuyển chú thử | Có |
| **G4** Câu duyệt cho từng mã | A9, A12 | Khi chú chỉ định người duyệt (CHT-14) và trả lời CHT-42 | Hồ sơ của đủ số mã chú chốt ở trạng thái đang dùng; mỗi câu có người duyệt và giờ; kịch bản chỉ chọn được câu đang dùng | Có (dữ liệu, không đổi bản) |
| **G5** Nối M6 (E2E-05) | A16, A18 | Phía M7 xong (C1, C5). Client M6 và endpoint IR-M6-02 khi Tài làm | M6 trên .98 kéo EP-235 đọc được lần phát của G3; M7 đọc tín hiệu thị trường của M6. Chú trả lời đề nghị bỏ M4. E2E-05 thành `["1","1"]` hoặc theo chú | Có |
| **G6** Vận hành thử mọi màn Studio | Bảng B; A26, A27, A33, A34, A36 | Sau G1 với các màn không cần chương trình. Màn chương trình, master, lần phát làm sau G3 | Phiếu Y có một lượt cho mỗi nhóm màn ở bảng B: mỗi màn có link, thao tác, kết quả. Bảng B không còn CHƯA CHẠY | Không (dùng bản G1) |
| **G7** Đưa chú thử và nghiệm thu | Mục G | Sau khi Toàn Đạt G1–G6 | Mục G đã chép vào lượt mới của phiếu kiểm thử M7. Toàn tích «Xong – gửi AI» | Không |

Việc ngoài thước, làm theo nhịp chú: A22–A25, A28–A31, A35, A37, A38.

## G. Bộ nghiệm thu cho chú

Mở bằng máy trong mạng công ty: https://192.168.1.63:6700. Đây là phần đưa vào phiếu kiểm thử sau khi Toàn thử Đạt.

**Phần Toàn thử (T01 và các màn ở bảng B)**

| Mục | Mục đích | Link | Dữ liệu | Các bước | Kết quả cần thấy |
|---|---|---|---|---|---|
| T01 trần sản phẩm | Không quá trần mỗi phiên, trần lấy theo M3 | [Phiên Giờ Vàng](https://192.168.1.63:6700/chuong-trinh/phien) | Phiên M3 thật có trần 4; một phiên thử 5 mã | 1. Mở phiên, bấm Dựng bảng. 2. Bấm Gửi duyệt khi có 5 mã. 3. Bỏ một mã, gửi lại | Bước 2 báo vượt số sản phẩm được gửi duyệt; bước 3 gửi được, bảng sang chờ duyệt; màn chi tiết phiên hiện trần do M3 trả |
| T01 thời lượng | Đủ năm mẫu, mua chung luôn 45 phút | `/chuong-trinh/phien/[sessionRef]` | Năm mẫu 45, 55, 60, 65, 70 | Chọn lần lượt từng mẫu | Pha mua chung luôn 45 phút; pha mua sớm theo mẫu |

**Phần chú thử (`can_chu: true`)**

| Mục | Mục đích | Link | Dữ liệu | Các bước | Kết quả cần thấy |
|---|---|---|---|---|---|
| T02 | Giá, tồn, chương trình đổi thì không phát bản cũ | `/chuong-trinh/lan-phat/[showingId]` | Lần phát của G3 trên phiên M3 thật | 1. Đổi giá thử của phiên trên M3 .99 (người giữ M3 làm). 2. Chờ mốc kiểm 10 phút hoặc bấm kiểm lại | Lần phát chuyển sang bị chặn, lý do giá đổi, có bản ghi lần kiểm |
| T03 | Không nêu công dụng, số liệu, đơn vị nghiên cứu chưa duyệt | [Video ngắn](https://192.168.1.63:6700/video-ngan) → kịch bản | Video thử «[THỬ PR-M7-006 b3] Cháo sâm bữa sáng…» | 1. Sửa một câu thành «Sản phẩm được Viện Pasteur kiểm nghiệm.», lưu. 2. Đổi thành «Bữa sáng ấm bụng cho con ôn thi đại học.», lưu. 3. Thêm một câu công dụng không có trong hồ sơ | Bước 1 và 3 không đạt, có lý do; bước 2 qua |
| HM-M7-01 | Câu đã duyệt nằm trong hệ thống, đúng người duyệt | [Hồ sơ tuân thủ sản phẩm](https://192.168.1.63:6700/cau-hinh/ho-so-san-pham) | Hồ sơ mã thật sau G4 | 1. Xem hồ sơ một mã. 2. Mở một câu số liệu khoa học. 3. Dựng kịch bản cho mã đó | Câu đang dùng có tên người duyệt và giờ; câu số liệu có nguồn; kịch bản chỉ chọn được câu đang dùng |
| E2E-05 | Giờ Vàng → M7 → M5, M6 → M4 khớp giá, tồn, quyền, khung giờ | `/chuong-trinh/lan-phat`; https://mkt.ginsengfood.vn (M5, M6); M4 theo m7.360 | Lần phát G3 | 1. Xem lần phát trên M7. 2. Xem bài ở lịch đăng M5. 3. Xem bảng đo M6. 4. Xem M4 | Cùng mã chương trình, cùng giá và khung giờ ở mọi nơi |

## H. Tổng

**Dòng A theo trạng thái code (38 dòng, sau `5173ed01`):** Đủ, có bài kiểm 20 · Thiếu bài kiểm 0 · Một phần 14 (thêm A18: phía M7 xong, M6 chưa) · Chưa có 3 (A12 nội dung câu, A23, A25) · Không làm 1 (A17, m7.360 C).
**Thao tác trên giao diện:** Đạt 2 (A1, A36) · có thao tác cũ chưa có phiếu 3 (A13, A14, A27) · CHƯA THAO TÁC 27 · không áp dụng hoặc chờ việc khác 6 (A18, A25, A32, A35, A37, A38).
**Màn Studio:** 3 Đạt · 6 có thao tác cũ · 74 CHƯA CHẠY.

**Điểm KPI dự kiến** (M7 = trung bình 4 mục; code % = điểm xây dựng trung bình / 50; E2E-05 tính ở module E2E). HM theo m7.358 A, trong ngoặc là phương án B.

| Sau | T01 | T02 | T03 | HM-M7-01 | **M7** | **Code %** | E2E-05 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Hiện tại (23/12 08:03) | 70 | 60 | 52,5 | 5 | **46,9** | 73,75 | 38,3 |
| G0 máy chú chấm lại | 85 | 60 | 60 | 50 (27,5) | **63,8** (58,1) | **100** (88,75) | 43,3 |
| G1 bản mới trên .63 | 85 | 60 | 70 | 60 (37,5) | **68,8** (63,1) | 100 (88,75) | 43,3 |
| G2 nối thật M3, M2 | 85 | 60 | 70 | 60 (37,5) | 68,8 (63,1) | 100 (88,75) | 43,3 |
| G3 lần phát và kiểm lại thật | 85 | 70 | 70 | 60 (37,5) | **71,3** (65,6) | 100 (88,75) | 43,3 |
| G4 câu duyệt đủ mã | 85 | 70 | 70 | 70 | **73,8** | 100 | 43,3 |
| G5 M6, M4 | 85 | 70 | 70 | 70 | 73,8 | 100 | **70** |
| Chú thử Đạt T02, T03, HM, E2E-05 | 85 | 85 | 85 | 85 | **85** | 100 | 85 |
| Chú nghiệm thu đủ | 100 | 100 | 100 | 100 | **100** | 100 | 100 |

T01 lên 85 ở G0 chỉ khi máy chú nhận lượt 01 của Toàn. Vì code T01 do máy Toàn viết, máy chú có thể đòi thêm người thử chéo (m7.363); khi đó T01 lên 85 sau lượt thử chéo, M7 ở G0 là 60,0 (A) hoặc 54,4 (B). G6 và G7 không đổi điểm thước. Đó là điều kiện để Toàn thử Đạt trước khi đưa chú. T03 đang có «Chưa đạt» của chú nên 15 điểm thử chỉ có khi chú thử lại và ghi Đạt.

## Câu cần Toàn quyết

Tiếp số từ m7.356. Câu còn mở từ trước giữ nguyên: m7.307, 309, 310, 311, 324, 326, 342. **Toàn đã trả lời m7.357–363 lúc 10:2x ngày 23/12** (D-m7-289…295): 357 B, 358 A, 359 A, 360 C, 361 chờ xong hết và Toàn kêu, 362 gửi khi xong, 363 agent kiểm thử độc lập.

- **m7.357 · Ai viết phần code còn lại (C1–C6)?** A: máy Toàn chỉ làm hạ tầng, cờ, tài khoản máy, deploy và kiểm thử; phần code gửi chú qua phiếu YC cho AI máy chú. B: máy Toàn viết thẳng `main` theo D-lead-173, báo chú từng commit. C: hỏi chú trước rồi mới làm. **Đề xuất A**, vì chú ghi ngày 21/12 không giao việc M7 cho Toàn và phần code còn lại nhỏ. Hai commit DL-495, DL-496 sáng nay thì báo chú trong ghi chú G0.
- **m7.358 · HM-M7-01 tính phần code thế nào?** A: đề nghị máy chú ghi mức 1 vì chỗ chứa, luồng duyệt và bài kiểm đã ở `main`; nội dung câu tính ở phần chú thử và nghiệm thu. B: để máy chú ghi «1, 4» (27,5) tới khi có câu duyệt. **Đề xuất A**, vì đúng với lời giao «code đủ mức 1, nội dung câu chờ chú». Việc nạp sẵn nháp câu (chưa kích hoạt) từ bản đối chiếu 20/12 để chú quyết trong ghi chú G0, vì bản đó ghi «chưa duyệt phát».
- **m7.359 · T02 cần lần phát, mà lần phát cần master ghép đúng thời lượng phiên; chương trình dài đang hoãn (D-lead-104, D-m7-231).** A: mở riêng đường ghép một master thử từ đoạn có sẵn (theo QĐ-16 A ghép 25 + 45 từ đoạn ngắn), dán nhãn thử, chạy trên phiên M3 thật, không tạo video mới. B: chờ phim mẫu của chú (M7-QT-011) rồi làm chương trình thật. C: đề nghị chú đổi cách thử T02 sang video ngắn. **Đề xuất A**: không tốn lượt Flow, Muse và thử được đúng phần kiểm lại. Đầu G3 kiểm đường ghép trên .63 trước; nếu phải tạo đoạn mới thì trình lại.
- **m7.360 · M7 trả gì cho M4 (E2E-05)?** A: M7 mở API chỉ đọc gồm câu đã duyệt theo mã và lịch phát Giờ Vàng; Tài viết phần M4 đọc; luật ghi vào `docs/quy-tac/` chờ chú duyệt. B: M4 lấy lịch thẳng từ M3, chỉ lấy câu duyệt từ M7. C: đề nghị chú bỏ M4 khỏi E2E-05. **Đề xuất A**: mô tả :319 ghi «ra: tri thức cho M4», và M4-QT-016, 027 cần biết lịch Giờ Vàng.
- **m7.361 · Đưa `2c414d40` (DL-495, DL-496, một migration) lên .63 bằng đường nhanh?** A: làm ngay sau khi `ci_dang_chay.sh` báo RẢNH và phiên video thử đồng ý, giữ nguyên công tắc. B: chờ gộp cùng lần đổi cờ ở G2. **Đề xuất A**: Toàn thử được T03 và thư viện câu ngay, còn G2 phụ thuộc người khác.
- **m7.362 · Gửi máy chú ghi chú đối chiếu G0** (Markdown trong thư mục Toàn trên Y, gồm T01 lượt 01, T03, HM, E2E-05)? A: gửi ngay sau khi duyệt kế hoạch. B: chờ G1 xong để kèm lượt thử mới. **Đề xuất A**: điểm code lên ngay, G1 bổ sung sau.

- **m7.363 · Ai thử chéo phần máy Toàn viết** (T01 `5c8ade00`, `0fd23cbb`; DL-495, DL-496 `f29ca820`)? Theo D-lead-215, việc tự viết cần người khác thử chéo, và người thử chéo M7-282 hiện chưa phân. A: Tài, như D-m7-282. B: Phúc. C: nhờ chú. **Đề xuất A**: Tài đã thử chéo M7 ở !14 và PR-M7-005 đến 007.

- **m7.364 · Master thử cho T02 làm bằng cách nào?** Khảo sát 23/12: code không có đường gắn video có sẵn vào đoạn chương trình (chỉ ghép từ đoạn của chính chương trình, đã QA); `kill.video_jobs` bật thì worker không nhận việc ghép. A: dùng đường «hình tĩnh từ ảnh thật» (`STILL_MOTION`) có sẵn, giọng đọc máy, render và ghép trên .63, không Flow, Muse, không tốn tiền, không code; khi chạy tạm mở `kill.video_jobs` (hỏi phiên video thử); chưa xác minh chạy được cho mọi ô. B: viết đường «gắn video có sẵn vào đoạn» lặp đủ thời lượng, nhãn THỬ (code lớn, đụng luật ghép «không đệm, không cắt»). C: chờ phim mẫu của chú. **Đề xuất A**, làm lúc chạy G3 sau khi deploy.

Trả lời mẫu: `ok m7.364 A`.
