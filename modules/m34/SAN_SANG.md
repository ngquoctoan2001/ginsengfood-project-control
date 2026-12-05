# Sẵn sàng — m34 (M3 bán hàng, M3 vận chuyển + thanh toán, M4 AI tư vấn, M3 → M8)

Mốc: 01/12 19:5x · % sẵn sàng: **46** (27/11: 47; 10/11: 40) · Chạy thật: **ĐỎ** — chưa hạng mục nào lên 75; mới 1/32 ô nghiệm thu có kết quả; lớp 1 đang đỏ ở vùng an toàn chat, thanh toán, đăng nhập. Hạn 30/11 (D-lead-025) đã qua, mọi trang vẫn dev/test (D-lead-066); **mốc mới: nghiệm thu bản tối thiểu 08/12 (D-m34-160)**, chạy thật khi Toàn cho.

Ref: `gitlab/dev` = `origin/dev` = `toandeptrai` = `01fbf078b` (01/12 17:3x; migration cao nhất V443, số kế V444, hở V422–V429, V431) · .99 M3 `2890157ac` (01/12 09:42, Flyway V436), M8 `769b28a0` (01/12 15:20, sổ m8) · M4-PLAN `ebe9da565` (dừng 27/11).
Chưa có trên .99: V52 `01fbf078b`, M3-218 `78f88fc61`, Giờ Vàng nhận COD + giữ hàng M12 `3a778de7a`, M3-226 `34069a0d1` (V440/V441), 4 TPCN `d6db1d89f`.
Nguồn: 3 scout 01/12 chiều (chỉ đọc, không ssh, không chạy test) + rà V37 hôm nay (2 auditor, test lọc trên `46f259f29`: `ra-soat/2026-12-01-phuc-tai.md`) + đọc cờ .99 V19 (`ra-soat/evidence/2026-12-01-v19-doc-99.log`). Số test tự khai chưa ai chạy lại không dùng để nâng bậc. Lên .99 chỉ Phúc (D-lead-060); kiểm Thường/Nguy hiểm (D-lead-064).

## Hạng mục lõi (tổng trọng số 100)

| # | Hạng mục (người ngoài hiểu được) | Người | Trọng số | Bậc 27/11 → 01/12 | Bằng chứng | Còn thiếu tới 75 / 90 |
|---|---|---|---|---|---|---|
| 1 | Cửa hàng web: xem sản phẩm, giỏ, đăng nhập khách, OTP | Phúc | 15 | 50 → 50 | Người thật đặt trên .99: COD 598, VNPAY sandbox 600 PAID (`docs/weekly-tracking/truong-cong-phuc.md:16273-16290`), Toàn đặt 610/611 qua OTP email 01/12 (`../m8/nhat-ky/2026-12-01.md:37`); cờ OTP giả tắt, `OTP_TEST_PHONES` có (log V19) | 75: đăng nhập tài khoản khách + tra cứu đơn chưa có ô NT-99 (V61); V50 Vĩnh Long/Cần Thơ không đặt được; V51 Basa dưới sàn; V46 mật khẩu 8; ảnh `/404.png` 57/60 (V66). 90: NT-99 A–B (V16) |
| 2 | Đặt hàng lõi: tạo đơn, vòng đời, huỷ, hết hạn | Phúc | 10 | 40 → 40 | Tạo đơn chạy trên .99 (598, 600, 606, 610, 611); nút Huỷ đơn tay `ab106e2d9` đã lên .99, NT-99 C3 chưa chạy; khách tự huỷ không có (`CustomerOrderController.java:59,85` chỉ GET), `ORDER.CANCEL` chưa gán vai (`V252:137-138`), job hết hạn tắt (`application.yml:402`); 8 ca Postgres thanh toán đỏ do `3a778de7a` (V48) | 75: V28 huỷ + hết hạn (Nguy hiểm), NT-99 C3–C5, V14 quyền hàng chờ. 90: cổng Nguy hiểm tiền (CONG-NH-2) + V16 |
| 3 | Khách hàng, khuyến mãi, hạng thành viên, cộng tác viên | Phúc | 10 | 40 → 40 | M3-218 điểm hạng `78f88fc61` Đạt lớp 1 (unit 170/170, Postgres 9/9, vitest 40/40; rà V37) chưa lên .99; hạng/menu `95be0ac29` trên .99; M3-178 nhiều SĐT/gộp hồ sơ trên .99 (V435 tự duyệt, câu m34.167); FE CTV 4 ca đỏ (bộ đủ 01/12) | 75: khách mới/Silver/Gold mua qua giao diện trên .99 (V62, M3-109 trễ từ 23/11); lên .99 M3-218. 90: cổng Nguy hiểm V439 (tiền) |
| 4 | Quản trị M3 + quản trị hệ thống (tài khoản, vai, quyền) | Phúc | 10 | 40 → 40 | Toàn đăng nhập admin .99, xem đơn + ngoại lệ IVR 01/12; mã email admin vẫn 404/423 (`AdminEmailCodeLoginServiceImpl.java:60-67,102-107`, trái D-m34-098); đỏ 54 + 6 ca đăng nhập/phân quyền (bộ đủ 01/12); M3-226 bỏ hai người duyệt + xoá nhật ký kiểm toán chưa có quyết định (m34.166) | 75: V29, V14, V46, NT-99 A5 + D1–D3 (V23). 90: cổng Nguy hiểm đăng nhập/phân quyền (CONG-NH-2) |
| 5 | Thanh toán: COD, VNPAY, đối soát (SePay + QR tĩnh bỏ, D-m34-172…174) | Tài | 15 | 50 → 50 | VNPAY sandbox 600 PAID, IPN 200 (27/11, chưa lặp lại); rà V37: M3-001…005, 017, 174, 176, 177, 209, 210 Đạt, unit M3 1.915 ca 0 hỏng; SePay + QR tĩnh bỏ khỏi M3, Tài gỡ mã hạn 06/12 (G-030); Tài 0 commit mã thanh toán/vận chuyển từ 27/11 | 75: NT-99 B6 trên bản mới, V48, V33 (đối soát treo, so chữ ký hằng định `VnpayGatewayAdapter.java:175`). 90: V16 + cổng Nguy hiểm tiền + thông số VNPAY thật |
| 6 | Vận chuyển: phí nội bộ, vận đơn tay, GHN, Viettel Post, SPX | Tài | 10 | 50 → 50 | Phí GHN 38.500đ, VTP 41.880đ trên .99 (26/11); đơn 611 phí TP.HCM 39.880đ (01/12); SPX có trên .99 chưa thử; unit SPX 831 ca, GHN/VTP 122/122 (rà V37); webhook `/spx` chưa mở (`SecurityConfig.java:445-446`); phí vận đơn không qua `usableFee` (`CarrierShipmentService.java:558`) | 75: V34 (SPX + vận đơn sandbox + rơi về phí nội bộ D-m34-151 + GHN "30.000"), V50, V57 mở `/spx`, NT-99 B7 + C4. 90: V16 + cổng Nguy hiểm trước hãng thật |
| 7 | Gọi xác nhận đơn tự động M3 → M8 | Toàn | 15 | 50 → 50 | Mã đủ, verifier ĐẠT (luật gọi T2, SO-THU/EMAIL-STAFF, N6, RECALL-NO); V52 `01fbf078b` OrderIvr* 1.134/1.134; trên .99 01/12: đơn 606 không nghe → hàng chờ nhân viên, 610 bấm 0 → huỷ, 611 bấm 1 → ngoại lệ cần rà (thiếu ảnh chụp tồn V49), gọi thật 2 số thử xong (sổ m8); hợp đồng draft.52 + callback 1.1.0 khớp hai phía | 75: V52 + V49 lên .99, V14, bấm 1 → Đã xác nhận + nhân viên xác nhận ở hàng chờ (V15), bộ E01–E10 trên bản mới (V17), quản trị IVR (V23). 90: NT-99 D, V20 ký hợp đồng, verifier trước khi bật điều kiện gửi đơn (V22), lô gọi nhà mạng (WP11, X-01/02/03 phía m8) |
| 8 | AI tư vấn M4: M5 gọi M4, chat web, an toàn sức khoẻ | Tài | 10 | 50 → **40** | Hạ vì lớp 1 an toàn đỏ: `DietAvoidPhrasesChatTest` 6 ca (chặn an toàn bị nới, V44) trên dev và đã chạy trên .99; đường Page thước T2 ĐẠT, Toàn chốt (D-m34-146), .99 bật đường + khoá + `DEV`; chưa có lượt M5 → M4 thật (.98 chưa bật, Meta chưa duyệt); trạng thái hội thoại chỉ ở RAM, audit AI tắt (M4-012), lỗ J1 (M4-016) | 50: V44 + verifier. 75: V25 một lượt M5 → M4 thật, V35, NT-99 E1–E2. 90: người duyệt an toàn sức khoẻ, Chú duyệt 19 câu (D-m34-152), verifier trước `M4_LLM_COMPOSE` |
| 9 | Phiên Giờ Vàng phía M3 + nối kho M12 | Phúc | 5 | 40 → 40 | M3 hỏi tồn M12 38/38 lượt 200 (30/11); M12 Production 0 mẻ, 0 tồn; giữ hàng M2 tắt (log V19); Giờ Vàng nhận COD + giữ hàng M12 `3a778de7a` chỉ trên dev, Phúc thử localhost (vitest 2 đỏ, Playwright 49/51) | 75: tồn thật M12 (V26), lên .99 mã Giờ Vàng mới, một phiên Giờ Vàng mua COD + VNPAY sandbox (NT-99 B8), V31 (+ trần 48 giờ phía M12, V64), V45. 90: V26 giữ/nhả thật, V27 NK-b |

Tính: (15·50 + 10·40 + 10·40 + 10·40 + 15·50 + 10·50 + 15·50 + 10·40 + 5·40) / 100 = 45,5 ≈ **46**. Trọng số giữ từ 03/11. Đổi duy nhất: #8 50 → 40 (lớp 1 an toàn đỏ; Tài sửa V44 thì về 50).

**Hạng mục mở rộng (không tính %):** M3 → M7 Giờ Vàng (chưa có hợp đồng) · M3 → M6 `ORDER_VERIFIED` (có hợp đồng `asyncapi/business-platform-events.v1.yaml:138`, M3 chưa phát, V63) · M3 ↔ M9 (sổ m9 cũ) · GHN/VTP/SPX cho khách thật · OTP SMS brandname, đăng nhập Google · 2FA nhân viên · VAT/hoá đơn.

## Cổng G1–G8 (`chung/CONG_PRODUCTION.md` §3)

| Cổng | Kết quả | Thiếu gì |
|---|---|---|
| G1 Chức năng lõi | chưa | cao nhất 50; huỷ/hết hạn đơn 0 mã (V28) |
| G2 Liên module | chưa | M3 ↔ M8 gần 75 (hợp đồng khớp, đã chạy với M8 thật + gọi thật; thiếu nhánh bấm 1 → xác nhận). M3 ↔ M2: hỏi tồn chạy, tồn 0, giữ/nhả + webhook tắt, S01–S18 chưa chạy, D-m34-153 vướng trần 48 giờ M12 (V64). M5 → M4: chưa lượt thật (V25). M3 → M6 hợp đồng có, M3 chưa phát (V63). M3 ↔ M7 chưa hợp đồng. `ginsengfood-contracts` bản IVR còn 1.0.0 (nguồn thật ở repo ivr) |
| G3 Bảo mật | chưa | có: nginx 4 vùng giới hạn, giới hạn OTP/chat/preview/phí ship trong mã, webhook GHN/VTP + ops-core có chữ ký, OTP giả tắt, lớp demo gỡ. Thiếu: V29 (404/423 + 60 ca đỏ), V33 chữ ký VNPAY, V46, V47 (M3-226), V57 `/spx`, V58 giới hạn tần suất 5 đường POST công khai (consultation-leads, `public/leads`, product-events, orders/lookup, messenger-checkout/preview), V59 gitleaks trong CI, `AUTH_COOKIE_SECURE=false` + profile production không bật (V13) |
| G4 Dữ liệu | chưa | có: 400 migration 0 trùng (`kiem_migration.py`), `trien-khai.sh` tự dump, lượt 01/12 có dump, khôi phục thử 10/11 + 14/11. Thiếu: V45 thang hở; chưa thử khôi phục ở V436+; lượt kế chạy V440 xoá bảng nhật ký (V47); sao lưu ra ngoài máy (V39); tài khoản mẫu + SKU `DEMO/…` chưa xác nhận gỡ (V13, NT-99 A3/A4) |
| G5 Triển khai | gần đạt | có: `USER app`/`node`, `/api/health/ready`, `cap_drop ALL`, đủ 8 lớp compose .99 trong git (V40), lùi tự động. Thiếu: ngoại lệ so với `MODULE_DEPLOY_CONTRACT.md` (bó nhiều container, cổng 8080/3000, `/api/health/ready`) chưa ghi (V60); chưa diễn tập lùi trên .99 |
| G6 Vận hành | chưa | có: `[rid=…]`, `canh-bao.sh` 7 kiểm, `VAN_HANH.md`, `KHOI_PHUC.md`, công tắc khẩn vnpay/ghn/vtp/spx, `AI_RUNTIME_KILL_SWITCH`. Thiếu: cron cảnh báo 0 dòng trên .99 (V13); cảnh báo chỉ ghi tệp, không tới người (V54); chưa diễn tập công tắc khẩn (V55); runbook lệch `M8_RULES`/hàng chờ nhân viên, `canh-bao.sh` còn mã theo hạn huỷ cũ (V56) |
| G7 Kiểm thử | chưa | CI chỉ bấm tay (D-m34-144); bản .99 chỉ qua kiem-migration + khuôn + build; bộ đủ 01/12 trên `5a5bc08dc` BE 74 / FE 7 đỏ; đỏ mới V44, V48; NT-99 1/32 ô; chưa thử tải (V53) |
| G8 Ngoài code | chưa | bảng dưới; `modules/lead/VIEC_NGOAI.md` cũ từ 02/11, thiếu 5 việc (phiên `lead`) |

## Gói việc

Làn: **L1** Toàn qua phiên m34 (mã M3 → M8, deploy/m34, tài liệu, verifier, soạn yêu cầu; không ghi .99) · **L2** Phúc (mã M3, lên .99) · **L3** Tài (thanh toán, vận chuyển, M4). Phiếu đang dùng: `wp/LUOT-99.md` (mẫu lượt .99), `wp/GOI-LENH-NOI-M8-THAT.md`, `wp/SUA-SAU-RA-SOAT-NKB.md` (NK-b, chờ V26). Việc chi tiết theo mã V: [VIEC_CON_LAI.md](VIEC_CON_LAI.md).

| WP | Mục tiêu → tiêu chí đạt | Làn | Mức | Tệp nóng | Phụ thuộc | Sóng | Ước | Trạng thái |
|---|---|---|---|---|---|---|---|---|
| LUOT-99-B | MỘT lượt .99 đưa `dev` mới nhất lên (V52, M3-218, Giờ Vàng COD; bật hết cờ test mục A `wp/BAT-CO-99.md` (D-m34-171), giữ hàng M12 bật khi M12 có tồn 19 SKU, 4 TPCN) + V13 còn lại (cron cảnh báo, `AUTH_COOKIE_SECURE=true`, khoá tài khoản mẫu) + V49 ảnh chụp tồn thử 19 SKU + V50 giao nội bộ vùng nhà máy + V51 giá vốn Basa + V14 quyền hàng chờ → Flyway sạch, m34 đọc lại cờ (như V19), một đơn bấm 1 tự xác nhận | L2 (+ L1 soạn phiếu, đọc lại) | Nguy hiểm (migration V440, quyền) | `.env`, lớp phủ .99 | V45, V48 trên dev (V440/V441 lên nguyên trạng, D-m34-162) | 1 | Phúc 0,5 ngày, m34 2 giờ | CHƯA LÀM |
| NT-99-CHAY | thêm ô thiếu vào NT-99 (đăng nhập khách + tra cứu đơn V61, khách mới/Silver/Gold V62) rồi Toàn chạy đủ trên bản LUOT-99-B; mỗi ô có kết quả; phần đạt lên 90 | L1 viết, Toàn chạy (+ Phúc) | Thường | `nghiem-thu/NT-99.md` | LUOT-99-B | 1 viết → 2 chạy | viết 1 giờ, chạy 3 giờ | PHIẾU XONG 02/12 (V61, V62); chờ Toàn chạy đợt 1 03/12, đợt 2 sau LUOT-99-B |
| E-M8 | V15 hai đơn trọn vòng (bấm 1 → xác nhận; hàng chờ → nhân viên xác nhận/huỷ) + V17 bộ E01–E10 trên bản mới + V23 quản trị IVR → Toàn ký E02/E03, mở V20 | L1 + m8 | Thường | — (chạy) | LUOT-99-B, V14 | 2 | 0,5 ngày | CHƯA LÀM |
| TAI-AN-TOAN | V44 sửa chặn an toàn chat web + verifier; M4-012 lưu bền trạng thái giữ chuyển người + bật audit AI; M4-016 lỗ J1; M4-032 câu lọt FinalGuard + 14 ca nợ vào repo; V25 bật .98, một lượt M5 → M4 thật | L3 | Nguy hiểm (câu chat AI) | `ai/`, `advisorsales/` | Meta (giới hạn tài khoản vai trò) | 1 | 2–3 ngày | CHƯA LÀM (Tài 0 commit từ 27/11) |
| TAI-TIEN-SHIP | V34 (SPX báo phí + vận đơn sandbox, rơi về phí nội bộ D-m34-151, GHN "30.000"), V33 (so chữ ký hằng định, đối soát treo, phí vận đơn qua `usableFee`, khoá riêng mã truy cập đơn), SPX trần thời gian tổng | L3 | Nguy hiểm (tiền) | `shipping/`, `payment/`, `order/` VNPAY | — | 1–2 | 2 ngày | CHƯA LÀM |
| PHUC-LOI | V28 huỷ + hết hạn đơn (Nguy hiểm), V29 đăng nhập (404/423 + 60 ca đỏ), V46 mật khẩu 8, V31 bỏ mốc 48 giờ (sau V64), V45, V48 | L2 | Nguy hiểm | `order/`, `identity/`, migration V444+ | V64 (m12) cho V31 | 1–2 | 3–4 ngày | CHƯA LÀM |
| BAO-MAT-CONG | V57 mở `/spx` trong `SecurityConfig`, V58 giới hạn tần suất 5 đường POST công khai (nginx zone + mã), V59 gitleaks trong `.gitlab-ci.yml` | L1 (báo Phúc trước) | Thường | `SecurityConfig.java`, `deploy/m34/nginx/m34.conf`, `.gitlab-ci.yml` | — (sóng 2 để không chồng `SecurityConfig` với PHUC-LOI) | 2 | 0,5 ngày | V58 `c1f9778cf`, V59 `620fb3bab` XONG MÃ 02/12; V57 chờ V29; còn V69 (đường công khai khác) |
| VAN-HANH-2 | V56 runbook + `canh-bao.sh` theo `M8_RULES`/hàng chờ, V54 cảnh báo tới người qua email Toàn + Phúc (D-m34-161), V60 ghi ngoại lệ deploy contract, V55 phiếu diễn tập công tắc khẩn (Phúc chạy trên .99) | L1 (+ L2 diễn tập) | Thường | `deploy/m34/VAN_HANH.md`, `deploy/m34/canh-bao.sh`, `deploy/m34/README.md` | — | 1 | 1 ngày | XONG MÃ 02/12 (`99642a49e`, `7e180a81e`); Phúc cài cron + email, diễn tập trên .99 |
| BO-DU-99 | bộ đủ BE + FE MỘT lần trên đúng SHA của LUOT-99-B dưới `@bo-kiem-du` → bảng đỏ theo người; đỏ vùng Nguy hiểm báo chủ trong ngày | L1 | — | khoá `@bo-kiem-du` | LUOT-99-B (SHA chốt) | 2 | ~4 giờ máy | CHƯA LÀM |
| CONG-NH-2 | cổng Nguy hiểm (1 verifier mỗi gói) trước khi có khách thật (cờ đã bật để test trên .99, D-m34-171): V28 huỷ/hoàn, đăng nhập/phân quyền V29, M3-218 V439, 4 chỗ Phúc tự chốt (D-m34-159), điều kiện gửi đơn V22 trước khi bật, M3-257 cấp quyền bằng SQL thẳng DB .99 (rà 05/12), giữ hàng lượt 3 V74 (`e42f78965`, `df6e59708`), xoá `OTP_TEST_PHONES` trên .99 trước khách thật (M3-227), đường huỷ + hoàn tiền đơn Giờ Vàng đã thu trước khi bật V22 (M3-235) | L1 | Nguy hiểm | — (đọc) | PHUC-LOI, V47 | 3 | 1–2 giờ mỗi gói | CHƯA LÀM; phần giữ hàng (V52, M3-240, M3-242) verifier ĐẠT 02/12, nợ N1 sửa `f92f88c1f` |
| THU-TAI | V53 thử tải cơ bản: cửa hàng, preview/tạo đơn, chat (k6 hoặc tương đương, máy thử, ngoài giờ) | L1 | Thường | `deploy/m34/tests/` hoặc công cụ mới | LUOT-99-B | 3 | 0,5 ngày | CHƯA LÀM |

**Kiểm chéo:**
- Mọi hạng mục lõi dưới 90 có gói: 1 (LUOT-99-B, NT-99-CHAY, PHUC-LOI V46) · 2 (PHUC-LOI V28, NT-99-CHAY, CONG-NH-2) · 3 (LUOT-99-B M3-218, NT-99-CHAY V62, CONG-NH-2) · 4 (PHUC-LOI V29, LUOT-99-B V14, E-M8 V23, CONG-NH-2) · 5 (TAI-TIEN-SHIP, NT-99-CHAY B6, PHUC-LOI V48) · 6 (TAI-TIEN-SHIP, LUOT-99-B V50, BAO-MAT-CONG V57) · 7 (LUOT-99-B, E-M8, NT-99-CHAY D) · 8 (TAI-AN-TOAN) · 9 (V26 chặn ở tồn thật M12; LUOT-99-B đưa mã lên, PHUC-LOI V31/V45).
- Tệp nóng: `SecurityConfig.java` chỉ BAO-MAT-CONG (sóng 2) và PHUC-LOI V29 (sóng 1–2) chạm → BAO-MAT-CONG chạy sau khi V29 vào dev; `deploy/m34/` chỉ VAN-HANH-2 ghi (BAO-MAT-CONG chạm `nginx/m34.conf`, khác tệp); `.env` .99 chỉ LUOT-99-B (Phúc).
- Ước lượng: L1 ~3 ngày-AI (phiếu LUOT-99-B, NT-99-CHAY, VAN-HANH-2, BAO-MAT-CONG, BO-DU-99, CONG-NH-2, THU-TAI) — được. **L2 Phúc là nút cổ chai**: 0,5 ngày lượt .99 + 3–4 ngày PHUC-LOI + 32 task chờ sửa + 11 task Cần sửa hôm nay. **L3 Tài**: 0 commit từ 27/11, 2 gói 4–5 ngày. Toàn: chạy NT-99 + E-M8 ~1 ngày.

## Đường găng tới nghiệm thu bản tối thiểu 08/12 (D-m34-160)

1. **Sóng 1 (02–03/12):** Phúc sửa V45, V48 trên dev → LUOT-99-B (kèm V13 còn lại, V49, V50, V51, V14) → m34 đọc lại cờ. Song song: TAI-AN-TOAN (V44 trước), TAI-TIEN-SHIP, PHUC-LOI, VAN-HANH-2; m34 viết thêm ô NT-99.
2. **Sóng 2 (04–05/12):** Toàn chạy NT-99 + E-M8 trên bản LUOT-99-B; BO-DU-99; BAO-MAT-CONG; lượt .99 sửa lỗi chặn (Phúc).
3. **Sóng 3 (06–08/12):** CONG-NH-2 cho các gói Nguy hiểm đã xong; THU-TAI; V20 ký hợp đồng M3–M8; NT-99 phần còn lại → nghiệm thu bản tối thiểu (90 cho hạng mục 1, 2, 7).
4. Sau: tồn thật M12 → V26/V27 → hạng mục 9; VNPAY/hãng thật khi đối tác cấp; M4 cho khách thật khi Chú duyệt + Meta duyệt.

## Việc ngoài code (phiên `lead` gom về `modules/lead/VIEC_NGOAI.md`, đang cũ từ 02/11)

| Việc | Ai gỡ | Cần trước | Trạng thái 01/12 |
|---|---|---|---|
| Thông số VNPAY thật + IP | VNPAY; Tài theo dõi | trước bán online thật | CHẶN, chưa ngày; V33 0 commit; chạy sandbox |
| Báo giá GHN + tài khoản thật | chị Lan; Tài | trước hãng thật | quá hạn 21/11; 29/11 "hãng chưa cấp tài khoản thật" |
| Cân + kích thước 18/19 SKU | xưởng; Tài | trước hãng thật | quá hạn 21/11; phí theo hộp giả định |
| Hợp đồng SPX + tệp địa chỉ | chị Lan; Tài | trước SPX thật | chưa ngày |
| Brandname SMS cho OTP | Toàn | trước bán thật (bản tối thiểu dùng OTP email) | chưa có |
| Người duyệt an toàn sức khoẻ, Chú duyệt 19 câu công dụng, pháp chế | Toàn, Chú | trước M4 cho khách thật | D-m34-152: Tài duyệt dùng dev/test; OWN-435 chặn tới 05/12 (mốc 27/11) |
| Meta duyệt app (Tech Provider, `pages_messaging`) | Tài | trước M4 trả lời mọi khách trên Page | đăng ký xong, App Review còn nháp (sổ m5 01/12) |
| Sao lưu .99 ra ngoài máy | Anh Tuấn, Toàn | 05/12 (V39) | CHỜ; sao lưu đêm chỉ nằm trên .99 |
| Quyền hàng chờ `ORDER.IVR_HOLD.STAFF_OVERRIDE` + người trực | Phúc gán, Toàn chọn người | trước E-M8 | V14 CHƯA LÀM |
| Tồn thật ở M12 (mẻ, phiếu nhập) | Toàn/chị Lan qua m12 | trước V26, hạng mục 9 | 0 mẻ, 0 tồn (30/11) |
| Giấy định danh tên công ty, MobiFone, pháp lý giọng (gọi nhà mạng lô lớn) | Toàn, phiên m8 (X-01/02/03) | trước WP11 | quá hạn 29/11 (sổ lead) |

## Bản tối thiểu chạy thật (D-m34-160, nghiệm thu 08/12) + phần dời

**Bản tối thiểu:** web ginsengfood.vn · khách vãng lai đặt hàng OTP email · **COD** · giao nội bộ + vận đơn tay · gọi xác nhận M3 → M8 (`M8_RULES`, giả lập hoặc gọi thật số đã đăng ký) → bấm 1 xác nhận / bấm 0 huỷ / không nghe hoặc kiểm hàng không trả lời được → hàng chờ nhân viên (V52) · nhân viên huỷ tay có lý do · 19 SKU chuẩn, tồn thử, nhân viên kiểm kho khi xác nhận.
Điều kiện: LUOT-99-B, NT-99 phần A–D ĐẠT, E-M8, V28 bản tối thiểu (quản trị huỷ + hoàn tay) qua cổng Nguy hiểm, V29, sao lưu ra ngoài máy (V39), cảnh báo tới người (V54).

**Dời khỏi bản tối thiểu:** VNPAY thật + đối soát · GHN/VTP/SPX thật · Giờ Vàng có giữ hàng thật (cần tồn M12) · M4 trả lời khách thật (chat web, Page) · khách Silver/Gold + điểm hạng ra tiền · M3 → M6, M3 → M7 · OTP SMS · gọi nhà mạng lô lớn · NK-b.
