# WP-HS — Gói bằng chứng nghiệm thu (--extended) trên commit cuối sóng 1

Trạng thái: V52 ĐẠT, V39 đã chấm trên `713c6cc7` · Mức: Thường · Mốc: sóng 1 (07/12)
Hạng mục nâng: Hồ sơ phát hành 30 → 50; Phần mềm lõi 75 → 90 (cùng V13, Toàn ký) · Sheet: M8-069 · Ước lượng: 2 giờ máy + Toàn đọc
Chỗ làm: phiên chính, không coder. Bộ chụp clone **commit** HEAD vào volume `m8goi0112` (không lấy tệp đang sửa) · Khoá: `@bo-kiem-du` (sau WP-GV) · Kiểm: (SHA cuối sóng)

## Cách chạy (như V47 01/12)
- Chụp: `C:\Projects\_wt\_luu\m8-goi-0112\chup-ext.sh` (`collect-acceptance-evidence.mjs --extended`), chờ hết container runner GitLab.
- Chấm: `cham.sh` đổi tên gói sang SHA mới (`acceptance-batches.mjs`).
- Tiêu chí: `ACCEPTANCE_EVIDENCE_COLLECTED`; mở rộng 8/8; 0 KHÔNG ĐẠT, 0 CHƯA KIỂM; sinh lại `wp/V39-danh-sach-nghiem-thu.md`; đóng "chờ bộ đủ" của W-0605 trong `cong-nguy-hiem.md`.

## Diễn biến
- 01/12 20:1x lập phiếu; chờ các WP code commit.
- 02/12 02:07 chụp lượt 1 trên `f3ddfb05` (01:21 → 02:06, UTC 18:21–19:06): **từ chối** vì unit 3.285/3.286 — `UT-TEL-NONMOCK-13` còn đòi không có `ISpeechRenderer` ở máy không MOCK, trái với W-0605 (lỗi lọt của W-0605, test lọc không bắt). Tích hợp 1.831/1.831, chaos 8/8. Sửa test **W-0610 `052bb0e7`** (79/79 lọc). Chụp lại trên `052bb0e7`.
- 02/12 02:56 chụp lượt 2 trên `052bb0e7`: test xanh hết (unit 3.286/3.286, tích hợp 1.831/1.831, chaos 8/8, contract 52/52) nhưng sweep 51/52: `scan-pii.sh` bắt chữ "đường quay" ở `docs/evidence/W-0605/README.md:3` (luật địa chỉ; lỗi lọt W-0605). Đổi chữ, commit `9301dbb5` (W-0610), quét PII trên clone sạch PASS. Chụp lượt 3 trên `9301dbb5`.
- 02/12 03:59 chụp lượt 3 trên `9301dbb5`: **ACCEPTANCE_EVIDENCE_COLLECTED** — unit 3.286/3.286, tích hợp 1.831/1.831, chaos 8/8, contract 52/52, media 14/14, gate 52/52, mở rộng 8/8. Chấm: 2 ĐẠT, 229 XEM, 3 KHÔNG ĐẠT (thiếu khai báo W-0606/W-0609, thiếu README W-0610 → bổ sung `f7564db9`, `5ba4972a`; chấm khác SHA thì công cụ từ chối hết nên xác nhận ở lượt chụp sau), 0 CHƯA KIỂM. Sinh lại `wp/V39`. PII trên `5ba4972a` PASS.
- 07/12 11:09 · V52 bắt đầu bộ đầy đủ và `--extended` Linux trên đúng `9138ebf62071b31b9b030b8b5ee78e43b9e3e3a4`. Không thấy container runner hoạt động trước lượt. Khóa `@bo-kiem-du`, container `m8-v52-9138ebf6`, đầu ra `C:/Projects/_wt/_luu/m8-goi-0112/goi-ext-9138ebf6/`.
- 07/12 12:06 · Bộ .NET hoàn tất **5.281 đạt / 8 hỏng / 0 bỏ qua** trong 5.289 ca. Unit 3.361/3.364, integration 1.846/1.851, contract 52/52, media 14/14, chaos 8/8. Collector thoát 1 và giữ 5 TRX cùng `tests.log`. Hai lượt cổng chạy riêng trên cùng commit; chưa có `acceptance-run.json` để chấm lại V39 hoặc xác nhận W-0606/0609/0610/0611.
- 07/12 · Cổng thường chạy riêng: **48/52 đạt**, 41 mục được cấu hình bỏ khỏi lượt thường. Bốn mục đỏ: `capacity-selftest.mjs` (hằng lý do hoãn), `dial-token-production-bundle-validator.mjs` (hash `ProviderPorts.cs`), `generate-test-traceability.mjs` (bảng truy vết cũ), `opt-out-suppression-bundle-validator.mjs` (hash `TaskIntakeService.cs`). Xem `sweep-separate.log`.
- 07/12 12:26 · Cổng mở rộng chạy riêng **8/8 đạt** (`extended-separate.log`). Chạy lại riêng ca `UT-REGION-PIN-07` trên cùng SHA **1/1 đạt** (`recheck-voice-turn-restored.log`), giữ số 8 đỏ của lượt đầy đủ. Collector từ chối gói nghiệm thu nên không có bản chấm V39 mới. M8-069 tiếp tục Đang làm.
- 07/12 · W-0620 ghép thành commit local `71c240e7`: sửa 8 test đỏ, bổ sung thông báo tiếng Việt, đối chiếu và cập nhật hai ghim nguồn đang dùng, sinh lại bảng truy vết. Kiểm riêng 4 cổng đạt, hai mẫu duyệt tiếp tục ở `VALID_NOT_READY`. Chạy test lọc rồi thu bộ đầy đủ `--extended` trên đúng SHA mới.
- 07/12 12:43 · Kiểm lọc trên `71c240e7`: unit 54/54, integration 50/50, 0 bỏ qua. Bắt đầu bộ đầy đủ Linux và `--extended`, thư mục `C:/Projects/_wt/_luu/m8-goi-0112/goi-ext-71c240e7/`.
- 07/12 14:13 · Bộ .NET đầy đủ trên `71c240e7` đạt **5.289/5.289**, 0 bỏ qua. Unit 3.364, integration 1.851, contract 52, media 14, chaos 8. Collector chuyển sang hai lượt cổng kiểm.
- 07/12 14:30 · `ACCEPTANCE_EVIDENCE_COLLECTED` trên `71c240e7`, cổng thường 52/52, mở rộng 8/8. V39 lần này **2 ĐẠT, 239 XEM, 3 KHÔNG ĐẠT, 0 CHƯA KIỂM**. W-0617/W-0619 thiếu gói luật. W-0620 thiếu dẫn tên bốn cổng trong README dù các kết quả đều đạt.
- 07/12 14:32 · Bổ sung dẫn chiếu W-0620 trong README theo commit `bc8168ea`. Kiểm khai báo 9 mã test và 4 cổng đều nhận. Bắt đầu chụp bộ đầy đủ mới để V39 dùng bằng chứng đúng SHA, không gán gói `71c240e7` cho commit mới.
- 07/12 15:31 · `bc8168ea` có **5.289/5.289** test đạt, cổng thường 51/52. Quét PII Linux khớp nhầm hai câu ở README W-0620 (dòng 21–22) vì chữ dùng để mô tả luồng kỹ thuật. Collector dừng ở cổng thường.
- 07/12 15:32 · Chỉnh hai câu trong README ở `713c6cc7`, kiểm lại tệp bằng chính scanner Linux đạt. Bản này chỉ đổi README so với `71c240e7`. Chạy toàn bộ cổng thường trước, sau đó mới vào collector đầy đủ trên `713c6cc7`.
- 07/12 15:36 · Cổng thường chạy trước test đạt 52/52 trên `713c6cc7`, gồm `scan-pii.sh`. Collector bắt đầu bộ đầy đủ sau cổng này.
- 07/12 17:07 · `ACCEPTANCE_EVIDENCE_COLLECTED` trên `713c6cc7102dac774b38001e365c54ef2466b820`: unit 3.364, integration 1.851, contract 52, media 14, chaos 8, tổng **5.289/5.289**, 0 bỏ qua. Cổng thường **52/52**, mở rộng **8/8**. Bằng chứng `C:/Projects/_wt/_luu/m8-goi-0112/goi-ext-713c6cc7/acceptance-run.json`.
- 07/12 17:07 · Chấm [V39](V39-danh-sach-nghiem-thu.md) bằng gói đúng SHA: **2 ĐẠT, 240 XEM, 2 KHÔNG ĐẠT, 0 CHƯA KIỂM**. W-0620 qua phần bằng chứng và test, ở XEM để Toàn đọc. W-0617/W-0619 thiếu gói chứng cứ của hồ sơ luật. V39 chưa chuyển dòng nào sang ACCEPTED.

## Phân loại 8 ca đỏ trên 9138ebf6

| Số ca | Nhóm | Dấu hiệu và căn cứ |
|---:|---|---|
| 1 | Dashboard thời hạn | `DashboardContractTests.cs:580` chỉ thu chuỗi hằng gán trực tiếp; lý do hoãn mới `CallingHoursClosedBeforeDispatch` ở `PostgresSchedulerStore.cs:120` tham chiếu hằng từ `CustomerCallingHours` (`9138ebf6`). |
| 1 | Chữ ký gateway | `PinRegionGatewayTests.cs:293` vẫn đòi `RegionalVoiceMap` là tham số tùy chọn cuối. `CarrierRouting` được thêm sau tham số này trong `ba8a0218`. |
| 1 | Giọng đọc đồng thời | `PinRegionTurnTests.cs:221–228` đợi 50 ms rồi đóng phạm vi. Trong bộ đầy đủ, giá trị đọc trong lượt ra North thay vì South; chạy riêng đạt 1/1 trên cùng SHA. Kết quả phụ thuộc thời điểm thực thi là một khả năng cần xử lý. |
| 1 | Thông báo quản trị | `CallRuleAdminUnitTests.cs:91` ghi thiếu câu tiếng Việt cho `NEXT_MORNING_FIRST_CALL_IS_CHECKOUT_BASED`, `NEXT_MORNING_NOT_ALLOWED`, `NEXT_MORNING_SESSION_STOP_REQUIRED`, các mã thêm từ chính sách `79210b26`. |
| 3 | Biên claim | `CallRuleClaimRecheckTests.cs:173,406,717` không lấy được lượt theo các fixture khung cũ quanh ngày hoặc lịch rộng. Đối chiếu lại kỳ vọng với chặn bắt đầu gọi 22:30–08:00. |
| 1 | Kiểm cấu hình | `CallRuleAdminVerifierTests.cs:531` mong khung rộng qua kiểm, bộ xác thực trả `WORST_PATH_EXCEEDS_HORIZON` khi cuộc đầu có thể bị đẩy 480 phút qua giờ cấm. |

## Bước kế tiếp chính xác
V41 Toàn đọc V39 và quyết nhận các mục. W-0617/W-0619 còn thiếu gói chứng cứ của hồ sơ luật.

## Còn lại / CẦN QUYẾT
- Toàn đọc 2 dòng ĐẠT rồi 240 dòng XEM (V39). m8.170 còn mở.
