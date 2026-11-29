# 01D — Gọi thật chỉ danh sách số thử, vẫn gửi kết quả về M3 (chế độ "thử nội bộ")

Trạng thái: ĐẠT (mã: `1f82cfb9` + `b03160b7`), đã push (D-m8-173), lên .99 18:46 chế độ thử TẮT (D-m8-174) · Mức: **Nguy hiểm** (gọi người thật qua nhà mạng) · Mốc: gọi thật (sau bản MOCK 30/11, D-m8-167)
Hạng mục nâng: "Tổng đài và nhà mạng MobiFone" 50 → 70 khi có cuộc thật qua M8 · Ước lượng: 8–10 giờ mã · Duyệt: D-m8-172 (28/11 16:07, m8.162 "oke")
Chỗ làm: checkout chính `C:\Projects\ginsengfood-ivr`, nhánh `main` · Base SHA: `386cd917` · Khoá tệp: `--chu m8/01D` (đã giải) · Kiểm: `1f82cfb9`

## Brief
1. **Repo:** `C:\Projects\ginsengfood-ivr`, chỉ nhánh `main`. Cấm tạo nhánh và worktree. Work ID mới: **W-0597**, lấy theo `NEXT_WORK_ID` trong `docs/release/work-register.md`.
2. **Mục tiêu.** Khi xong, M8 có chế độ bật bằng cấu hình (đề xuất `IVR_INTERNAL_PILOT_ENABLED=YES`, tên cuối do coder chọn theo quy ước repo). Với chế độ này, M8 trên máy thử .99:
   - vẫn ở sandbox M3 và vẫn gửi callback TARGET_V1 về M3 như hiện nay;
   - chạy tiến trình `PRODUCTION_REAL` qua trunk Asterisk .64, nhưng **chỉ quay số có dấu HMAC nằm trong `PilotDestinations`**. Danh sách phải được duyệt bốn mắt `PRODUCTION_PILOT_LIST`, dựng bằng `tools/ops/production-pilot-list.mjs`;
   - **không bao giờ** quay số ngoài danh sách. Đơn của số ngoài danh sách không quay, kết thúc theo đường có sẵn (hết khung hoặc chặn) để M3 đưa vào hàng chờ nhân viên, `dial_evidence=NO_DIAL_FINAL`;
   - giữ `REAL_CUSTOMER_CALL_ALLOWED=NO`. Cấm `PRODUCTION_CALL_OPEN`. Cấm môi trường `prod`.
   - **Tắt chế độ (mặc định):** hành vi giống hệt hiện nay, mọi test cũ xanh.
3. **Tiêu chí đạt.**
   - (a) Test cho từng chốt: bật chế độ mà thiếu một điều kiện (sandbox, cờ gọi thật NO, môi trường khác prod, pilot list khác rỗng, approval bốn mắt khớp băm) thì khởi động **thất bại** hoặc gate **chặn**.
   - (b) Test cho số trong danh sách: quay qua gateway trunk. Số ngoài danh sách: không gọi `originate`, kết thúc có `NO_DIAL_FINAL`.
   - (c) Callback sandbox vẫn hợp lệ ở chế độ này. Ngoài chế độ này, `CallbackDeliveryOptions` giữ nguyên lỗi `BLOCKED_EXTERNAL`.
   - (d) Kill-switch và `lan-thu.sh tat-lich` vẫn dừng được việc quay.
   - (e) Có bộ tự tạo hàng `ivr_sim_channels` `PRODUCTION_REAL` cho chế độ này, giống `MockSimChannelProvisioner`, để lên máy chỉ cần cấu hình.
   - (f) Có lớp phủ compose cho .99 (đề xuất `deploy/m8/noi-m3/compose.thu-noi-bo.yml`) và hướng dẫn bật/tắt trong `deploy/m8/noi-m3/`. Hướng dẫn gồm: dựng pilot list, duyệt bốn mắt, cờ cần đặt qua API admin, đường lùi. **Không lên máy.**
4. **Chốt hiện cấm cách kết hợp này** (scout đọc ở `386cd917`; coder kiểm lại):
   - `src/Ivr.Infrastructure/Configuration/IvrOptionsValidator.cs:56-70,96-101`;
   - `src/Ivr.Infrastructure/Callbacks/CallbackDeliveryOptions.cs:104-117`;
   - `src/Ivr.Infrastructure/FeatureFlags/FeatureFlagGuardrails.cs:16-20,57-64,75-113`;
   - `FeatureFlags/DispatchGate.cs:22-116`;
   - `Telephony/ProductionPilotGate.cs:42-68`;
   - `FeatureFlags/RuntimeGateApprovals.cs:73-89,343-356`;
   - `Telephony/ProductionDialProfile.cs:9-24`;
   - `Telephony/AsteriskSchedulerDispatchGateway.cs:56-71`;
   - `Telephony/AsteriskAriOptions.cs:96-149`;
   - `Telephony/SipTrunkOptions.cs:41-262`;
   - `Intake/TaskIntakeService.cs:440-471,1297-1301,1466`;
   - `Scheduling/SchedulerCapacity.cs:932-946,1100-1252`.

   Kiểm thêm ở BP (chỉ đọc, `C:\Projects\ginsengfood-business-platform`, `OrderIvrTaskAssembler.java`): M3 có gửi `evidence_policy_version` / `privacy_policy_version` không. Không gửi thì nêu cách xử lý, không sửa BP.

   Bất biến phải giữ: với chế độ bật, tập số có thể quay = đúng tập đã duyệt. Nới chốt nào cũng phải đi kèm điều kiện "chế độ thử nội bộ + cờ gọi thật NO + không phải prod".
5. **Phạm vi ghi:**
   - `src/**`, `tests/**`, `deploy/m8/**`;
   - `docs/release/work-register.md` và các tệp sinh lại.
   
   **Cấm:**
   - `.env*`, khoá, mọi số điện thoại thật (test dùng số giả theo quy ước repo, phải qua `scan-pii.sh`);
   - hợp đồng `contracts/` (không đổi hợp đồng; cần đổi thì dừng, báo);
   - `deploy/telephony-vm/**` (cấu hình .64 là việc khác).
6. **Lệnh kiểm nhanh.** `dotnet build` các project đổi; `dotnet test` có `--filter` cho test mới và test của các tệp chốt trên. Sinh lại:
   - `node deploy/ci/scripts/database-docs.mjs --write`
   - `node deploy/ci/scripts/gate-status.mjs --write`
   - `cd deploy/ci && node scripts/generate-test-traceability.mjs`
   
   **Không chạy:** bộ đủ, Testcontainers song song, `s5v4_host.py`, `run_lab.py`, `carrier_window.py`, `vm_deploy.py`, ssh, mọi thứ chạm .64/.99/nhà mạng. **Không commit, không push** (phiên chính commit theo đường dẫn).
7. **Bằng chứng nộp:** danh sách tệp đổi; lệnh test + số đạt/hỏng; bảng chốt cũ → điều kiện mới; cách thử bằng tay trên .99 (chỉ mô tả).
8. Tuân thủ `C:\Projects\Project Control\chung\LUAT_SUBAGENT.md`. Đầu ra ≤ 25 dòng.

## Diễn biến
- 28/11 16:1x giao coder v1.
- 28/11 16:4x coder v1: ĐẠT mức mã.
  - Thiết kế: dùng lại lối `PRODUCTION_REAL` + `ProductionPilotGate`/`PilotDestinations`/`PRODUCTION_PILOT_LIST`. Mọi chốt chỉ nới khi `IvrOptions.IsInternalPilotActive()` đúng (sandbox + PRODUCTION_REAL + VENDOR + TARGET_V1 + gọi thật NO).
  - Hành vi: `PRODUCTION_CALL_OPEN` chặn mọi cuộc; số ngoài danh sách bị cổng chặn trước `originate`, hết khung thì `NO_DIAL_FINAL`.
  - Kiểm: unit `UT-PILOT-NOIBO` + FailGate 49/49; lớp chốt 745/746 (ca hỏng là traceability chưa sinh lại, đã sinh lại); integration lọc 70/70 trên PostgreSQL thật; deploy 6/6 + 31/31; PII đạt.
  - Lệch luật: test viết sau mã, verifier phải bù bằng đột biến.
- 28/11 16:5x ghép: commit `1f82cfb9` (W-0597, kèm hàng W-0598, chưa push). Giao verifier.
- 28/11 17:1x verifier: **CẦN SỬA**.
  - Lỗi duy nhất: B6 (intake `TaskIntakeService.cs:464-471`) không có test nào; đột biến nhận đơn PRODUCTION_REAL khi không ở chế độ thử vẫn sống.
  - Còn lại ĐẠT: B1–B5, B7; build sạch; unit lọc 481/481; integration 70/70; deploy 6/6; PII đạt; đột biến bắt được 10/11.
  - Nợ nhẹ: `tat-lich` chỉ tạo lại worker, api vẫn nhận đơn tới khi chạy lối lùi §9; chữ "đường"/"tổ" ở hàng W-0598 làm cờ PII (phiên chính đã sửa lời).
  - Cấu hình M3: chế độ quay lấy từ M8, không từ task. M3 phải đặt `IVR_RULES_MODE_*=M8_RULES`, điều này .99 đã có từ 14:24, nên không gửi `mock-lab-v4`. Nhãn evidence/privacy `pilot-noi-bo-2811` qua được. Cờ `pilot` của M8 vẫn cần `gh-247-prod-v4`.
- 28/11 17:2x coder v2: ĐẠT. Thêm `tests/Ivr.UnitTests/Intake/InternalPilotIntakeTests.cs` (`UT-PILOT-NOIBO-08..10`): tắt → giữ `REAL_CUSTOMER_CALL_ALLOWED_NO`; bật đủ hồ sơ → nhận đơn; bật mà thiếu điều kiện (5 kiểu) → vẫn giữ. Kết quả 7/7, Intake 301/301, 4/4 đột biến đỏ. Mã sản phẩm không đổi.
- 28/11 17:2x ghép: commit `b03160b7` (chưa push). Giao verifier chấm vòng 2.
- 28/11 17:2x verifier vòng 2: **ĐẠT** `b03160b7`. Test lọc 311/311 (riêng mới 7/7). Đột biến 3/3 bị bắt; gộp hai vòng 13/14, ca từng sống nay đã bị bắt. PII không thêm cờ mới. Nợ: `InternalPilotIntakeTests.cs:189` mẫu `dial_token` giả (ngoài vùng CI quét). Trên .99 còn cần `IVR_PRODUCTION_TARGET_V1_FIELDS_APPROVED=YES`.

## Bước kế tiếp chính xác
Toàn cho push 3 commit (`d50a19f2`, `1f82cfb9`, `b03160b7`). Lên .99 với chế độ thử TẮT, hành vi không đổi. Lượt gọi thật mở khi đủ: SO-THU của m34 lên .99, Anh Tuấn kiểm NAT, Toàn gõ sudo áp trunk .64, cấu hình pilot theo `deploy/m8/noi-m3/thu-noi-bo.md`, và Toàn cho đúng lượt gọi.

## Còn lại / CẦN QUYẾT
- Trước khi chạy thử trên .99 (theo coder, `deploy/m8/noi-m3/thu-noi-bo.md`):
  - (1) chọn mã duyệt danh mục câu nói `Ivr__Speech__Tts__ProductionWhitelistApprovalRecord`; trống thì mọi lượt dừng trước khi quay;
  - (2) M3 trên .99 phải gửi `evidence_policy_version`/`privacy_policy_version` (cấu hình `app.ivr-producer.*`, không sửa mã BP); thiếu thì M8 giữ đơn `NON_MOCK_DEPENDENCY_EVIDENCE_MISSING`;
  - (3) kịch bản và chính sách được duyệt cho `PRODUCTION_REAL`; `mock-lab-v4` bị từ chối.
- Trunk MobiFone trên .64: đang truy vết vì sao không còn (Toàn nói đã gọi thành công tới số Mobi thử).
- Mỗi lượt gọi thật cần Toàn nói rõ đúng lượt đó.
