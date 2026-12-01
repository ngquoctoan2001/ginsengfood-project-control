# Trạng thái — m8

Mốc: **01/12/2026 16:01** (đồng hồ máy) · phiên m8 · 01/12: V45–V47, V10–V11, V14–V17; **cuộc gọi thật đầu tiên qua M8 thành công 15:58** (chi tiết `nhat-ky/2026-12-01.md`, `VIEC_CON_LAI.md`)

## Máy thật (đọc 27/11 19:27, chỉ đọc)
- **01/12 15:58 CUỘC GỌI THẬT ĐẦU TIÊN (V17):** đơn M3 610 số thử MobiFone → M8 `769b28a0` chế độ thử nội bộ (PRODUCTION_REAL, kênh `SIM-INTERNAL-PILOT-001`) → trunk .64 → nghe máy sau 22 giây, phím 0 (người giữ máy bấm nhầm) → `IVR_CUSTOMER_CANCELLED` → callback M3 200 `ACCEPTED`. Người nghe báo câu đọc rõ. **16:15 lượt bấm 1** (số người nhà Toàn, đơn 611): `IVR_CONFIRMED` → M3 trả `REVIEW_REQUIRED` (phía M3 xem). V17 xong cả hai phím.
- **.99 hiện tại (01/12 16:00):** M8 `769b28a0` (W-0605) + lớp phủ thử nội bộ THƯỜNG TRỰC (D-m8-183: lịch BẬT, ngắt quay số TẮT, cờ pilot rev 6; chỉ số trong danh sách dấu đã duyệt đổ chuông, số khác về hàng chờ nhân viên; `REAL_CUSTOMER_CALL_ALLOWED=NO`). M3 `2890157ac` + dòng số thử + OTP 50/ngày tạm (Phúc gỡ khi xong đợt). .64 release `67ca3fb2` có trunk MobiFone (V15), CDR tối giản, UFW chỉ nhà mạng.
- **01/12 repo ivr:** đã push tới `769b28a0` (GitLab = GitHub): W-0599…W-0605. Dừng gọi: `~/v17_ngat.py bat` trên .99.
- **01/12 repo ivr (D-m8-180, local, chưa push):** V45 W-0599 `847dee8b` ảnh phát hành backup/postgres hết HIGH (ảnh gốc `f2f98726`); V46 W-0600 `8e2c3d9e` nợ nhẹ V19 (N-a, N-b, N-d); nhật ký tuần `b213a219`. V47 CHẶN: cây còn thay đổi gỡ GitNexus của người khác. .99 không đổi. Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md).
- **30/11 18:35 V25 (D-m8-179):** .99 bật `Ivr:Voice:ProfileSource=STORE`, `RegionSource=STORE` (api+worker), `Variants:Enabled=true` (worker); 0 hồ sơ giọng nên cuộc gọi chưa đổi; 34 tỉnh, 3.321 cụm READY; lịch bật lại 18:35. Sao lưu `cau-hinh-20261130T113402Z-Fc0Z`. Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md) (V43 Toàn chọn tốc độ, V44 bộ giọng 9 cặp m8.166).
- **30/11 09:30–09:33 V12 diễn tập quay lui XONG (D-m8-177):** `trien-khai.sh 386cd917` kiểm hỏng có chủ ý → tự về `b03160b7` sau 84 giây, health/ready/JWKS 200, cấu hình K99 còn, lịch bật lại 09:33. M3 .99 vẫn `4e5d26ae` (chờ Phúc, V10). Theo dõi việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md).
- **30/11 repo ivr (D-m8-178, đẩy 16:34):** GitLab = GitHub = HEAD `b303bb5c`: V23 `f5be90f8`, V29 `463ca8f0`, V24 ghim `18e862b9`, V40 hồ sơ `d126b5da`, V21 `ca1cdd94`, V22 `5f5f22d3` + 5 mục Sheet. .99 vẫn chạy `b03160b7` (các commit này không đổi mã sản phẩm).
- `ginsengfood-ivr`: 28/11 17:2x HEAD local **`b03160b7`** (thêm `d50a19f2` TRUNK64, `1f82cfb9` + `b03160b7` 01D; **đã push GitLab + GitHub** D-m8-173; **.99 chạy `b03160b7` từ 18:46** D-m8-174, chế độ thử TẮT, lịch BẬT lại 19:00). Trước đó HEAD **`386cd917`** = `169a6859` + 5 commit W-0596 (`36a28a55` `dial_evidence` + draft.52 `f47bac93…`, `0b22e614` gitleaks giả, `c873bbec` vòng 2 sau verifier, `536172ae` bảng lối vào, `386cd917` chữ bằng chứng): **đã push 28/11 12:3x và ĐÃ LÊN .99 12:48** (GitLab = GitHub = .99 `386cd917`, D-m8-169; pipeline `3125911787`, trivy 0, `trien-khai.sh` 5/5, 53 migration). Verifier cổng Nguy hiểm vòng 2 ĐẠT; bộ đủ `c873bbec` unit 3239/3239, integration 1819/1820 (ca đỏ bảng lối vào sửa ở `536172ae`, chạy lại riêng nhóm đó 34/34, không có lượt đủ 1820/1820), contract 52, media 14, chaos 8; gitleaks 0, PII PASS. GitLab = GitHub `169a6859` (27/11 17:39, runbook .99). Trước đó 27/11: `09fb5a2b` (agent MOCK m34), `e7ce8510` (ghim gói Asterisk + gitleaks giả), `75aa3a9c` (sửa định dạng C#). Không do phiên này push.
- **28/11 13:34–14:02 qua giao diện M3 (Claude in Chrome, toan.it):** trần GLOBAL 1000 cuộc / 60000 giây; luật ACTIVE: Giờ Vàng v1 (2 cuộc 0/2.5 phút, tầm xa 7, không mốc phiên), 24/7 v2 (3 cuộc 0/7.5/14.5 phút, tầm xa 17), duyệt bằng System Administrator (M8 cấm tự duyệt); toan.it có 19 quyền IVR trực tiếp. 13:33 sửa chìa tầng nguy hiểm M8 = tệp M3 (D-m8-170). **14:24 Phúc bật nối + `M8_RULES` (be vẫn ảnh `4e5d26ae`, chưa có sửa T2); 14:26:31 m8 BẬT LỊCH GỌI** (lớp phủ `compose.luot-thu.yml`; trien-khai/dat-cau-hinh sau này sẽ tắt, phải bật lại).
- **28/11 11:13–11:14 đã đặt trên .99 (D-m8-163, D-m8-168):** ngân sách ngày bật (api + worker), trần 120 giây/cuộc, `IntakeMode=RULES_ALLOWED` + muối khoá số (api), đơn lạ MOCK = không nghe máy; lịch vẫn TẮT, trần 0 hàng, bảng luật 0. Sao lưu A `cau-hinh-20261128T041300Z-kSsK` (trước K99), B `cau-hinh-20261128T041402Z-siOa` (trước a+c).
- (trước 28/11 12:48) **.99 chạy M8 `75aa3a9c`** (triển khai 27/11 04:08Z, 52 migration, cái cuối `W0586RegionProvinces`): có giọng/tốc độ, tỉnh–vùng, draft.51, luật gọi L-05/L-07/L-11. Lịch TẮT, `REAL_CUSTOMER_CALL_ALLOWED=NO`, `ASPNETCORE_ENVIRONMENT=SandboxM3`, 0 task trong 7 ngày, 5 callback chết cũ, 0 cuộc dở; sao lưu đêm còn chạy (bản 27/11 02:30).
- M3 .99: be `4e5d26ae` (27/11 19:15, phiên m34 ngoại lệ một lần D-m34-120; lần sau chỉ Phúc), ghim draft.51 `abf1d485…61fd` khớp M8; đã có `IvrDialEvidenceQueryAdapter` đọc `dial_evidence` mà M8 chưa trả.
- .64: Asterisk 22.11.0 từ 20/11; chưa RTP, chưa CDR; chứng thư lá ARI hết hạn 13/01/2027.

## Sẵn sàng
- **54%** (không đổi). Kịp 30/11 gọi khách thật: **ĐỎ** (0 cuộc qua worker + trunk, MobiFone chưa hẹn, pháp lý giọng chưa ký). Bản tối thiểu MOCK 30/11: **VÀNG**. Sóng 1–2 đạt hết ⇒ 70%.
- `production_accepted=false`, `deployable=false`.

## Kiểm
- **Bộ đủ 30/11 09:59–10:45 trên HEAD `556462a5` (code sản phẩm = `b03160b7` đang chạy .99): XANH HẾT** (V20): build 0/0; unit 3.285/3.285, contract 52/52, media 14/14, chaos 8/8, integration 1.828/1.828 (PostgreSQL thật); test triển khai 18/18 tệp. Trước đó `c873bbec` 28/11. Trước đó `cebf9d1c` 26/11: unit 3235/3235, integration 1781/1781, python 458 OK.
- **30/11 V24:** oasdiff 50→52 không breaking; gate-sweep đủ (2 ghim sửa `18e862b9`, PII Linux đạt).
- **CHƯA CHẠY:** H64 bảo trì .64 (lịch tối 28/11 22:30 không chạy); 0 đơn vào M8 trên .99 từ 14/11 (E99/L10); mọi ca trên bản mới (ca E gần nhất trên ảnh `10f335de` 14/11 và E07/E08 17/11), oasdiff draft.50→51, gitleaks chế độ git, trivy ảnh `75aa3a9c`, gate-sweep lần hai, bank 9 cặp, làm nóng cụm, nghe tốc độ 0.80/1.20.

## Gói việc tới 30/11 (chi tiết [SAN_SANG.md](SAN_SANG.md))
- Làn máy (phiên chính, Toàn duyệt): **K99** kiểm sau lên + cấu hình bắt buộc + trần → **E99** chạy lại bộ ca MOCK, Toàn tự đặt 2 đơn → **L10** luật gọi với M3 (Phúc bật cờ) → **GIONG99** bank + làm nóng + bật giọng, Toàn nghe → **VH** quay lui, khôi phục, tắt khẩn. **H64** bảo trì .64 tối 28/11 22:30.
- Làn code: **DE** xong mã, commit `36a28a55` (W-0596), verifier cổng Nguy hiểm đang chạy; hộp thư m34 đã gửi hash draft.52; push + lên .99 là lượt riêng. Làn sổ: **QUET**, **07F**.
- **Đổi thứ tự 27/11 21:3x (D-m34-135 do m34 chuyển):** nối M3 → M8 trên .99 đang TẮT tới lượt LUOT-99 của Phúc chiều 28/11. Sáng 28/11: K99 + (a) `IntakeMode=RULES_ALLOWED` + muối + (c) `"*"` = không nghe, lịch vẫn tắt; Toàn soạn 2 bảng luật, Phúc duyệt. Chiều 28/11 ngay sau khi Phúc bật nối + `M8_RULES`: (e) bật lịch thường trực, rồi E99 chạy ở chế độ luật (gộp L10). Chi tiết [wp/K99-E99-tren-99.md](wp/K99-E99-tren-99.md).
- Chặn ngoài: **01D**, **08** phần nhà mạng, **02F** (X-01 MobiFone, X-03, X-07).

## CẦN TOÀN
- **Đã chốt 27/11 19:4x ("ok 155-159"):** D-m8-163 chuỗi K99 + E99 trên .99 từ 08:30 28/11 (Toàn đặt 2 đơn); D-m8-164 `dial_evidence` làm ngay (W-0596); D-m8-165 bật giọng mới trên .99 coi là máy thử; D-m8-166 bảo trì .64 28/11 22:30; D-m8-167 30/11 = bản MOCK, gọi thật là mốc riêng.
- Việc ngoài: X-01 hẹn MobiFone; nhắn Phúc bật `M8_RULES` + quyền (29/11); báo Anh Tuấn khung .64; X-04 kênh cảnh báo; X-05 xoay token Sheet, đổi mật khẩu đã lộ, khoá CA (m8.126); X-07 số nội bộ.
- **m8.160 ĐÃ CHỐT (D-m8-168, "ok 160" 28/11):** phía M8 cho D-m34-135: (a) `IntakeMode=RULES_ALLOWED` + muối khoá số (sinh trên .99, không in), (c) `"*"` = không nghe máy, cả hai sáng 28/11 lịch vẫn tắt; (e) bật lịch gọi thường trực ngay sau khi Phúc bật nối + `M8_RULES`. Đề xuất: có.
- **28/11 15:52–17:2x (D-m8-171/172, D-lead-066):**
  - Đơn COD thử bị M3 chặn; KHÔNG tắt nối vì mọi trang chỉ dev/test.
  - m8.161 = A: m34 viết SO-THU + EMAIL-STAFF (D-m34-140).
  - m8.162 = 01D: mã ĐẠT, `1f82cfb9` + `b03160b7` (W-0597, chế độ thử nội bộ, mặc định tắt).
  - m8.163: trunk mất vì cửa sổ L35 tự đóng sau cuộc 23/10; TRUNK64 mã ĐẠT `d50a19f2` (W-0598). Cả 3 commit đã push (D-m8-173) và lên .99 lúc 18:46 với chế độ thử TẮT (D-m8-174); lịch gọi bật lại 19:00 (MOCK); chưa áp .64.
  - Gọi thật số thử còn chờ: SO-THU lên .99 (Phúc), 2 nhãn chính sách M3 `pilot-noi-bo-2811`, Anh Tuấn kiểm NAT, Toàn gõ sudo áp trunk .64, cấu hình pilot theo `deploy/m8/noi-m3/thu-noi-bo.md` (mã duyệt câu nói, kịch bản PRODUCTION_REAL, cờ `gh-247-prod-v4`, `IVR_PRODUCTION_TARGET_V1_FIELDS_APPROVED`), và Toàn cho đúng lượt gọi.
- Câu cũ còn mở (giữ mặc định KE_HOACH §6): m8.124–126, m8.138–140, m8.142–144.

## Quyết định đang hiệu lực
- D-m8-157, 160, 161, 162; D-m8-138; D-m8-150 (bỏ chờ CI, dựng ảnh rồi kéo lên .99); D-lead-060 (lên .99 phía M3 chỉ Phúc), D-lead-063 (một checkout, khoá tệp), D-lead-064 (kiểm Thường/Nguy hiểm), D-lead-065 (.99 làm máy thử tới khi Anh Tuấn bàn giao máy thử).
- Số W: `NEXT_WORK_ID` W-0596 (W-0584/W-0585 giữ cho bank và bật giọng trên .99).

## Nợ và sổ
- Nợ nhẹ ở [cong-nguy-hiem.md](cong-nguy-hiem.md); N-12 báo động chưa đặt trần (m8.145 = C, chỉ checklist).
- Sổ lệch đã biết: tracker lead L-08/L-09 còn "CHƯA LÀM" (đã push + đã lên .99); hồ sơ phát hành nay 579 work item (EVIDENCE_SUBMITTED 218). Sửa ở gói 07F.
- Hộp thư chưa xử lý: [m8-2026-11-27-m3-dial-evidence.md](../../hop-thu/m8-2026-11-27-m3-dial-evidence.md) (gói DE).
- Dirty không do phiên trong repo ivr: không còn. Nợ: `deploy/m8/tests/test_noi_m3_lan_thu.py` 2 ca đỏ từ `169a6859` (commit của Toàn ở phiên khác) ĐÃ SỬA 30/11 `f5be90f8`. Sổ đăng ký ivr W-0596 và bằng chứng W-0597/W-0598 ĐÃ SỬA 30/11 `463ca8f0`. 29/11 đổi số hai dòng quyết định trùng: 16:30 → D-m8-175, 16:37 → D-m8-176.
