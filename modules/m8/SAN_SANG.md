# Sẵn sàng — M8 IVR

Mốc: **02/12/2026 03:58** (đồng hồ máy, sau sóng 1) · % sẵn sàng: **73** (trung bình trọng số; 01/12 trước sóng 70, 27/11 là 54) · **Gọi khách thật: ĐỎ** — gọi thử nội bộ qua MobiFone đã chạy thật (2 cuộc 01/12), nhưng đường bật cho môi trường `prod` chưa có trong mã/cấu hình (3 chốt cứng, kết luận từ đọc mã, CHƯA CHẠY thử; WP-PROD), M3 chưa tự xác nhận khi khách bấm 1, pháp lý giọng/PIA chưa ký, MobiFone chưa xác nhận kênh/cước, chỉ gọi được nội mạng. Hạn 30/11 (D-lead-025) đã qua; theo D-lead-066 mọi nơi vẫn dev/test.

Nguồn: `/ke-hoach` 01/12, 4 scout chỉ đọc (đường tới `prod` + triển khai/vận hành; nối M3; nhà mạng + giọng + Giờ Vàng; sao lưu + bảo mật + hồ sơ), cùng việc phiên chính làm trên máy 01/12 (`nhat-ky/2026-12-01.md`). Bậc theo `chung/CONG_PRODUCTION.md` §1.

**Máy (01/12):** .99 chạy M8 `769b28a0` (W-0605) + lớp phủ thử nội bộ thường trực (D-m8-183: PRODUCTION_REAL, môi trường `pilot`, chỉ số trong danh sách dấu được quay, lịch BẬT, ngắt quay số TẮT, `REAL_CUSTOMER_CALL_ALLOWED=NO`); M3 `2890157ac` + dòng số thử 3 cặp + OTP 50/ngày tạm (Phúc gỡ khi xong đợt). .64 release `67ca3fb2`: trunk MobiFone, CDR tối giản, UFW chỉ nhà mạng.

## Hạng mục lõi (tổng trọng số 100, giữ trọng số cũ)

| Hạng mục (người ngoài hiểu được) | Trọng số | Bậc | Bằng chứng (tệp:dòng / lệnh / SHA) | Thiếu để lên bậc kế |
|---|---:|---:|---|---|
| Phần mềm IVR lõi: nhận đơn, lập lịch giờ gọi, gọi, nhận phím, gọi lại, trả kết quả | 25 | 75 | Bộ đủ Linux `9adb85ea` 5.188/5.188 + gate 52/52 + mở rộng 8/8 (`_wt/_luu/m8-goi-0112/goi-ext-9adb85ea/`); .99 `769b28a0`: đơn M3 609/610/611 nhận → gọi thật → phím 0/1 → callback (nhật ký 01/12 15:27–16:15); W-0605 verifier ĐẠT | 90: bộ đủ trên `769b28a0` (V20 mới), Toàn ký phiếu ca (V13) |
| Nối với M3: nhận đơn từ M3, trả kết quả về M3 | 20 | 75 | Không nghe → `ACCEPTED` (606), bấm 0 → `ACCEPTED` (610), bấm 1 → 200 `REVIEW_REQUIRED` (611: M3 thiếu ảnh tồn kho WMS cho SKU, `OrderIvrResultServiceImpl.java:90-93` @`2890157ac`); hash draft.52 khớp hai phía (`IvrContractPinTest.java:30`); hợp đồng vẫn `DRAFT` (`docs/api-changelog.md:3`) | 90: Phúc V49 (ảnh tồn kho) + lên bản có `01fbf078b`; chạy lại E01–E10 bản mới; Toàn + M3 ký phiếu; ký hợp đồng (m34 V20, 05/12) |
| Tổng đài và nhà mạng MobiFone | 15 | 75 | 2 cuộc thật qua worker → .64 → MobiFone 01/12 (nghe 22 s/12 s chuông, DTMF 0 và 1 nhận được → router 2 chiều đạt); release .64 `67ca3fb2` verify PASS; W-0598/W-0602/W-0603 | 90: Toàn ký phiếu; 100: MobiFone xác nhận kênh/CPS/cước/chặn quốc tế (X-01), ngoại mạng (X-02) |
| Giọng đọc, lời thoại 3 miền, tên địa bàn | 10 | 75 | Kho clip lab 522 câu + kho câu tự bổ sung 3.322 cụm (VieNeu dựng trước, đồng bộ sang .64) phát trong 2 cuộc thật, người nghe báo rõ; luật N1 giữ (01/12) | 90: Toàn nghe duyệt trên `/admin/ivr/phrases`, kích hoạt hồ sơ giọng (V43); 100: pháp lý VieNeu (X-03, `MODELS.lock:11`) |
| Giờ Vàng 5.000 đơn | 10 | 75 | Mô phỏng lại 01–02/12 trên `cd907fac` chế độ luật (`RULES_ALLOWED`, Giờ Vàng bản 1, MOCK, 36 kênh, 2 cuộc/giây): 1 worker hoàn tất 77:46,5 (dư 4:13,5/82 phút), 5.000 xong/0 giữ/0 lỗi, callback khớp; 2 worker 77:47,0, khoá trần N5 0 deadlock (`docs/reports/2026-12-ket-qua-5000-don-ban-hien-hanh.md`, W-0609 `f3ddfb05`); test đua N5 `IT-COST-RACE-01` (W-0608 `cd907fac`) | 90: verifier cổng Nguy hiểm cho W-0608; đo qua nhà mạng (X-01, `M8-WP08`); chạy trong khung 08:00–22:08 thật |
| Cài lên máy chủ (.99 + .64) | 10 | 75 | Pipeline GitLab 01/12 (publish 24 phút + `deploy_m8_99`) lên `769b28a0`; quay lui tự động diễn tập 30/11 (V12, 84 s); .64 `vm_deploy` apply/verify/rollback 01/12 | 90: runbook .99 viết lại + `trien-khai.sh` giữ lớp phủ; ngoại lệ nhiều container vào `MODULE_DEPLOY_CONTRACT.md` (phiên lead) |
| Sao lưu và khôi phục | 5 | 75 | Cron 02:30 (`deploy/m8/may-99/sao-luu.sh:2-4`); khôi phục 14/11 RTO 9,7 s trên 45 migration nhưng công cụ báo `LECH` vì so chữ `CHECK … ARRAY` (`docs/evidence/W-0541/README.md`) — bậc có điều kiện | 90: sửa so sánh (`deploy/backup/dien-tap/dien_tap_khoi_phuc.py:288-300`), Toàn tự diễn tập trên 53 migration (V26), duyệt RPO/RTO |
| Hồ sơ phát hành | 5 | 30 | `docs/release/readiness-board.md:30-33`: nấc 0, 310/589 ACCEPTED, 228 EVIDENCE_SUBMITTED, 11 gate BLOCKED_EXTERNAL; chấm `9adb85ea`: 2 ĐẠT, 221 XEM, 2 KHÔNG ĐẠT (đã sửa `a9426f9e`), 0 CHƯA KIỂM; `gate-status.mjs:261,461` sinh cứng `attained:false` | 50: gói `--extended` trên HEAD + chấm lại; Toàn đọc 2 ĐẠT + 221 XEM; quyết sửa `gate-status.mjs` cho nấc 1 |
| **Tổng** | **100** | **73** | (25×75 + 20×75 + 15×75 + 10×75 + 10×75 + 10×75 + 5×75 + 5×30)/100 = 72,75 | |

Nếu sóng 1–2 đạt: lõi 90, nối M3 90, tổng đài 90, giọng 90, Giờ Vàng 75, cài máy 90, sao lưu 90, hồ sơ 50 ⇒ **87%**. 100 cần việc ngoài (MobiFone, pháp lý, ký) và WP-PROD.

**Mở rộng (ngoài trọng số):**
- Gọi ngoại mạng Viettel/Vina: bậc 0. Chờ giấy định danh (X-02, [WP06](wp/M8-WP06.md)).
- `dial_evidence` phía M8: 75 (W-0596, trên .99 từ 28/11). Phía M3: 50, cờ `APP_IVR_QUOTA_EVIDENCE_ENABLED=false`.
- Đo cước bằng CDR: 50. Đối soát với 2 cuộc 01/12 CHƯA CHẠY.

## Cổng G1–G8 (`chung/CONG_PRODUCTION.md` §3)

| Cổng | Kết luận | Thiếu gì · đóng bằng gì |
|---|---|---|
| G1 Chức năng lõi | CHƯA | Chưa hạng mục nào ≥ 90 · V13 (E01–E10 bản mới) + Toàn ký |
| G2 Liên module | CHƯA | Bấm 1 → M3 `REVIEW_REQUIRED` (Phúc V49 + bản `01fbf078b`); hợp đồng `DRAFT` chưa ký (m34 V20); `dial_evidence` M3 tắt · WP-M3 |
| G3 Bảo mật | CHƯA | Token Sheet `e464cd05` chưa xoay (`.gitleaksignore:2623-2627` ghi là bí mật thật); mật khẩu sudo lộ chưa đổi; khoá CA ARI chưa rõ chỗ, chứng thư lá hết 13/01/2027 (thay trước ~14/12, H-05); 401/403 lớp 2 mới đo 178 tuyến 17/11, 32 tuyến draft.50/51 CHƯA CHẠY; trivy ảnh phụ CHƯA CHẠY · WP-BM |
| G4 Dữ liệu | CHƯA | Công cụ diễn tập hết báo LỆCH giả (W-0606 `4e5f1ab1`); khôi phục trên schema hiện hành CHƯA CHẠY (V26, Toàn); RPO/RTO chưa duyệt; sao lưu khác máy dựa vào Anh Tuấn (D-m8-122, chưa xác nhận) · WP-SL |
| G5 Triển khai | CHƯA | Đường `prod` chưa có (WP-PROD); `trien-khai.sh` bỏ lớp phủ thử nội bộ mỗi lần lên bản (`deploy/m8/README.md:171-172`); ngoại lệ nhiều container chưa vào contract · WP-VH |
| G6 Vận hành | CHƯA | Không Alertmanager/kênh nhận (X-04/V27); tắt khẩn trên bản mới CHƯA CHẠY; runbook `production-operating-model.md` còn viết cho .61 · WP-VH |
| G7 Kiểm thử | CHƯA | Bộ đủ Linux `9301dbb5` 02/12 xanh (unit 3.286, tích hợp 1.831, chaos 8, contract 52, media 14; gate 52/52; mở rộng 8/8), mô phỏng 5.000 đơn chế độ luật đạt; còn: CI định kỳ chờ X-08, đo tải qua nhà mạng CHƯA CHẠY, Toàn đọc V39 |
| G8 Ngoài code | CHƯA | MobiFone, định danh, pháp lý VieNeu, PIA (`pia.md:3` DRAFT_UNSIGNED), DF-03 — bảng việc ngoài dưới đây |

## Gói việc (mức theo D-lead-064: Thường / Nguy hiểm)

Đã xong từ mốc 27/11 (chi tiết `VIEC_CON_LAI.md`, nhật ký 28/11–01/12): K99, L10, DE (W-0596), 01D (W-0597), TRUNK64 (W-0598), V10–V12, V14–V17, V45–V47 (W-0599…W-0601), W-0602…W-0605, gói bằng chứng `--extended` 8/8.

| WP | Mục tiêu | Mức | Rủi ro | Phụ thuộc | Mốc | Giờ | Trạng thái |
|---|---|---|---|---|---|---:|---|
| WP-HS | Gói `--extended` trên `769b28a0` (bộ đủ + oasdiff + gate + chấm lại, mở verifier W-0605); cập nhật `wp/V39`; Toàn đọc 2 ĐẠT rồi 221 XEM | Thường | Thấp | — | 03/12 | 2 máy + Toàn | ĐẠT 02/12 trên `9301dbb5` (2 ĐẠT, 229 XEM, 3 thiếu giấy đã bổ sung); chờ Toàn đọc V39 (M8-069) |
| WP-SL | Sửa so sánh chữ schema ở `dien_tap_khoi_phuc.py`; Toàn diễn tập khôi phục + tắt khẩn trên bản mới (V26); trình RPO/RTO | Thường (diễn tập: Toàn trên máy) | Thấp | Toàn 1 buổi | 05/12 | 3 + 1 | ĐẠT mã `4e5f1ab1`; chờ Toàn diễn tập (M8-068) |
| WP-VH | `trien-khai.sh` giữ lớp phủ thử nội bộ khi lên bản (đưa `v17_sau_deploy.sh` vào repo); runbook .99 thay `production-operating-model.md`; đối soát CDR 2 cuộc; reboot .99 thử; hộp thư lead về ngoại lệ container | Thường | Trung | X-04 cho phần cảnh báo | 05/12 | 6 | ĐẠT mã `4e5f1ab1`; chờ lên .99 (M8-067) |
| WP-GV | Mô phỏng 5.000 đơn trên bản hiện hành có đường luật `RULES_ALLOWED` + test đua N5 (nhiều tiến trình qua trần) | Nguy hiểm (trần, đua) | Trung | — (phần nhà mạng chờ X-01) | 05/12 | 6 | ĐẠT mã `cd907fac` + `f3ddfb05`; verifier ở cổng (M8-066) |
| WP-GIONG | V43: Toàn nghe tốc độ, kích hoạt hồ sơ giọng; nghe duyệt cụm địa bàn trên `/admin/ivr/phrases` (cụm chưa duyệt hiện vẫn phát, `SpeechPhraseStore.cs:338`); V44 bộ 9 cặp nếu bỏ đề xuất hoãn | Thường | Thấp | Giờ Toàn; V44 cần máy có VieNeu | 05/12 | 2 + Toàn | CHỜ Toàn |
| WP-M3 | Nối M3 lên 90: sau Phúc V49 + lên bản có `01fbf078b`, chạy lại E01, E05, E06-A/B, E10, không nghe, sai phím, gọi lại (V13); bấm 1 → M3 `CONFIRMED` đúng một lần; Toàn + M3 ký `wp/huong-dan-bac-90-noi-m3.md` §4; bật `dial_evidence` M3 | Thường | Trung | Phúc (V49 hạn 03/12, lên bản), m34 V14/V16/V20 | 05/12 | 4 + Toàn | CHẶN Phúc |
| WP-BM | Bảo mật: thay chứng thư lá ARI trước ~14/12 (cần chỗ khoá CA, m8.126); đo `do_loi_vao.py` 32 tuyến mới trên .99; đọc trivy của `publish_images_fast` + quét ảnh phụ; xoay token/mật khẩu (lead + Toàn) | Nguy hiểm (chứng thư, khoá) | Trung | Toàn (khoá CA), phiên lead (token) | 12/12 | 4 | CHỜ m8.126 |
| WP-PROD | Mở đường `prod` (khách thật): (1) callback TARGET_V1 ở `prod` (`CallbackDeliveryOptions.cs:104-117`); (2) cách đặt cờ DB `prod` bốn mắt (`FeatureFlagAdminService.cs:76-81` từ chối hết); (3) hồ sơ compose `prod` .99 (`deploy/m8/compose.yml:65,73,112,144` + `test_compose.py:337-340`); (4) duyệt lại kịch bản bởi 2 người thật cho `prod` (`ScriptContentContracts.cs:291-304` không gắn môi trường); (5) chặn số ở tổng đài (V42, m8.165); (6) cửa sổ 02F viết lại cho .99 | Nguy hiểm | Cao | m8.168, m8.169; X-01, X-03, PIA; cổng verifier | sau sóng 1 | 16–24 | CHƯA MỞ |

**Tiêu chí đạt và tệp nóng** (phiếu `wp/` lập khi giao sóng; chỉ phiên chính chạy lệnh trên .99/.64):

| WP | Tiêu chí đạt | Phạm vi ghi · tệp nóng |
|---|---|---|
| WP-HS | `ACCEPTANCE_EVIDENCE_COLLECTED` trên `769b28a0`; `acceptance-batches` 0 KHÔNG ĐẠT, 0 CHƯA KIỂM; `wp/V39` sinh lại | `_wt/_luu/`, `modules/m8/wp/V39-danh-sach-nghiem-thu.md`; repo chỉ đọc (`@bo-kiem-du`) |
| WP-SL | Công cụ diễn tập báo KHỚP trên 53 migration; Toàn ghi RTO; tắt khẩn chặn cuộc kế tiếp trên bản mới | `deploy/backup/dien-tap/*`, `docs/evidence/W-06xx/` |
| WP-VH | Lên bản lại không mất lớp phủ (test); runbook mới qua `document-links`; CDR khớp 2 cuộc | `deploy/m8/trien-khai.sh`, `deploy/m8/noi-m3/*`, `deploy/m8/README.md`, `docs/operations/` |
| WP-GV | Báo cáo 5.000 đơn ở D-m8-106 có ca luật; test đua đỏ khi bỏ khoá | `tools/capacity-sim/*`, `tests/Ivr.IntegrationTests/Scheduling/*`, `docs/reports/` |
| WP-GIONG | Hồ sơ giọng ACTIVE; Toàn ghi đạt sau nghe; số cụm REVIEWED | cấu hình .99 qua API M8, `modules/m8/wp/` |
| WP-M3 | Mỗi ca có tương quan M3 → task → job → callback, `doi_soat_m3.py` KHỚP; phiếu ký | `ra-soat/` (không vào git), `modules/m8/wp/K99-E99-tren-99.md` |
| WP-BM | `ra-soat/kich-ban-64-bao-tri/kiem-han-chung-thu-tu-99.sh` hạn mới; 32 tuyến đúng mã; trivy 0 HIGH/CRITICAL | `.64` `/opt/ivr/input/ari-tls-*`, `.99` `du-lieu/ari/tls`, `ra-soat/` |
| WP-PROD | Verifier độc lập ĐẠT; bật `prod` với danh sách số mở dần mà số ngoài danh sách vẫn `NO_DIAL_FINAL`; lùi về `pilot` một lệnh | `src/Ivr.Infrastructure/{Callbacks,FeatureFlags,Telephony}/*`, `src/Ivr.Ops/*`, `deploy/m8/compose*.yml`, `deploy/m8/tests/*`, `deploy/rollouts/` |

Kiểm chéo: mỗi hạng mục lõi dưới 90 có WP (lõi: WP-HS + WP-M3; nối M3: WP-M3; tổng đài: WP-PROD + X-01; giọng: WP-GIONG + X-03; Giờ Vàng: WP-GV; cài máy: WP-VH; sao lưu: WP-SL; hồ sơ: WP-HS). Sóng 1 không chung tệp nóng: WP-HS (chỉ đọc repo), WP-SL (`deploy/backup/`), WP-VH (`deploy/m8/`), WP-GV (`tools/capacity-sim`, test Scheduling). WP-PROD đụng `deploy/m8/compose*.yml` như WP-VH nên để sóng 2. Ước lượng sóng 1 ≈ 17 giờ máy/coder + 3 buổi của Toàn: một làn phiên chính + 2 coder trong 3–4 ngày là thực tế.

## Sóng và đường găng

- **Sóng 1 (02–05/12, không chờ ngoài):** WP-HS → WP-SL, WP-VH, WP-GV song song; WP-GIONG theo giờ Toàn; WP-M3 khi Phúc lên bản.
- **Sóng 2 (sau m8.168/m8.169):** WP-PROD (Nguy hiểm, verifier) + WP-BM (chứng thư trước ~14/12).
- **Đường găng tới gọi khách thật:** X-01 MobiFone xác nhận kênh/cước → WP-PROD → pháp lý (X-03, PIA, DF-03) → cổng Nguy hiểm cuối → Toàn quyết `REAL_CUSTOMER_CALL_ALLOWED`. Phần mềm không gỡ được các mắt ngoài.

## Việc ngoài code (phiên `lead` gom về `modules/lead/VIEC_NGOAI.md`)

| Việc | Ai gỡ | Cần trước | Trạng thái (chỉ "đã" khi có bằng chứng) |
|---|---|---|---|
| X-01 MobiFone xác nhận kênh (400 cuộc/10 s/IP, D-m8-106), CPS, cước 6+1, chặn quốc tế, loại tổng đài 3CL/3CB | Toàn | trước WP-PROD | Gọi thật nội mạng đã chạy 01/12; chưa có xác nhận giấy (V32, hạn 24/11 đã qua) |
| X-02 Giấy định danh (ngoại mạng) | đơn vị dịch vụ | trước gọi khách ngoài MobiFone | Hồ sơ 31/10, chưa có ngày (V33) |
| X-03 Pháp lý VieNeu (`MODELS.lock` PENDING_SEP_SIGNATURE) + kho artifact | chú Dũng ký (D-m8-117); Chú cấp kho | trước bật `prod` | Chưa |
| PIA (`pia.md` DRAFT_UNSIGNED), DF-03, lưu giữ dữ liệu | Legal/Privacy (Toàn chỉ định) | trước bật `prod` | Chưa có người và ngày |
| Phúc: V49 ảnh tồn kho 19 SKU; lên bản có `01fbf078b`; gán `ORDER.IVR_HOLD.STAFF_OVERRIDE` (m34 V14); gỡ OTP 50 + dòng số thử khi xong đợt | Phúc (Toàn nhắn) | 03/12 | V49 Toàn đã nhắn 01/12 |
| m34 V20 ký hợp đồng draft.52 | Toàn + m34 | 05/12 | Chưa |
| X-04 Kênh nhận cảnh báo + người trực (V27) | Toàn | 03/12 | Người trực = Toàn; kênh chưa chọn |
| X-05 Xoay token Sheet 6 repo, đổi mật khẩu sudo đã lộ (V35); chỗ khoá CA ARI (m8.126) | phiên lead + Toàn | 05/12; chứng thư trước ~14/12 | Chưa thấy bằng chứng |
| Anh Tuấn: sao lưu `/data` ngoài máy (V36); bàn giao máy thử (D-lead-065) | Anh Tuấn | 05/12 | Mở |
| X-08 Token GitLab `api` cho CI đêm | Toàn | — | Chưa |

## Không kịp + bản đang chạy

- **Chưa có ngày:** gọi khách thật (WP-PROD + X-01 + X-03 + PIA), ngoại mạng (X-02), đo tải qua nhà mạng, nghiệm thu 100%.
- **Bản đang chạy (01/12, dev/test):** đơn M3 trên .99 tới số trong danh sách thử → M8 gọi thật qua MobiFone → phím 1/0/không nghe → kết quả về M3; số khác không quay, về hàng chờ nhân viên; dừng bằng một lệnh (`~/v17_ngat.py bat`).

## Rủi ro lớn nhất

1. **Đường `prod` cần mã mới ở vùng Nguy hiểm** (callback, cờ, compose, duyệt lại): 16–24 giờ + verifier, rồi vẫn chờ MobiFone và pháp lý. Cách giảm: chốt m8.168/m8.169 sớm, làm WP-PROD ngay sau sóng 1, giữ `pilot` làm đường lùi.
2. **M3 chưa tự xác nhận đơn khi khách bấm 1** (ảnh tồn kho WMS hết hạn là lại UNKNOWN). Cách giảm: Phúc V49 + bản `01fbf078b` (bấm 1 mà không kiểm được hàng → hàng chờ nhân viên ngay); m34 làm nguồn tồn tự làm mới.
3. **Việc ngoài không có ngày** (MobiFone, định danh, pháp lý) và **giờ của Toàn/Phúc** là nút thắt. Cách giảm: gom các buổi của Toàn (nghe giọng, diễn tập, ký phiếu) vào một buổi; nhắn Phúc một lần đủ việc.

## Câu cần Lead quyết (xem trả lời trong chat 01/12)

- m8.168 Mở `prod` theo cách nào: (A) danh sách số mở dần ở `prod` (an toàn, đề xuất) hay (B) `PRODUCTION_CALL_OPEN`. Người duyệt thứ hai cho kịch bản/pháp lý là Phúc theo D-m8-186.
- m8.169 Đặt cờ DB `prod`: (A) thêm lệnh `Ivr.Ops` bốn mắt có test (đề xuất) hay (B) SQL tay có biên bản.
- m8.165 (còn mở) V42 chặn số ở tổng đài trước khi gọi khách thật: làm theo đề xuất A.
- m8.170 Sửa `gate-status.mjs` để ghi được nấc 1 khi đủ điều kiện: có (đề xuất) / không.
