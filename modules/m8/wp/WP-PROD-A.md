# WP-PROD-A — Đường `prod` trong mã: M3 nhận kết quả ở prod, đặt cờ prod có bản ghi duyệt, prod vẫn chỉ gọi số trong danh sách

Trạng thái: ĐẠT mã `b3d86a7f`, chờ verifier cổng · Mức: Nguy hiểm (gọi khách thật, cờ production) · Mốc: sóng 2
Hạng mục nâng: Tổng đài/gọi thật — mở đường `prod` (V54 phần 1, 2, m8.168 = A, m8.169 = A theo lệ "tự làm, không hỏi" 02/12) · Sheet: M8-070 · W-ID: W-0612
Chỗ làm: checkout chính `C:\Projects\ginsengfood-ivr`, `main` · Base SHA: `ebe10814` · Khoá tệp: `src/Ivr.Infrastructure/Callbacks`, `src/Ivr.Infrastructure/FeatureFlags`, `src/Ivr.Infrastructure/RuntimeGates` (nếu có), `src/Ivr.Ops`, `tests/Ivr.UnitTests/{Callbacks,FeatureFlags,Ops}`, `tests/Ivr.IntegrationTests/{Callbacks,FeatureFlags}`, `docs/evidence/W-0612` + `@bo-kiem-du`

## Brief
1. Repo `C:\Projects\ginsengfood-ivr`, chỉ `main`, base `ebe10814`. Sửa thẳng checkout chính (D-lead-063). Không commit, không đổi index.
2. Mục tiêu (mọi thứ sau cờ, không bật gì; `REAL_CUSTOMER_CALL_ALLOWED` giữ `NO`):
   - (0) Trước khi sửa: viết test chứng minh 3 chốt hiện nay (đỏ/chặn): `CallbackDeliveryOptionsValidator` từ chối TARGET_V1 ngoài sandbox/pilot (`CallbackDeliveryOptions.cs:~104-117`); `FeatureFlagAdminService` từ chối mọi thay đổi tăng rủi ro ở `production` ("Risk-increasing production changes require an approved deployment", `FeatureFlagAdminService.cs:~76-81`); ghi kết quả.
   - (1) Callback TARGET_V1 hợp lệ ở môi trường production **chỉ khi** có hồ sơ production đã duyệt theo cùng kiểu thử nội bộ W-0597 (`IsInternalPilotActive`): IvrIssuer, HTTPS, bản ghi duyệt runtime gate cho `prod` còn hiệu lực. Không có hồ sơ ⇒ vẫn từ chối như cũ.
   - (2) Đặt cờ DB `production` tăng rủi ro được khi có bản ghi duyệt khớp đúng thay đổi (dấu vân thay đổi, `ivr_runtime_gate_approvals` kiểu `FEATURE_FLAG_CHANGE` hoặc `PRODUCTION_CALL` cho env `prod`), người đề xuất khác người duyệt (giữ `RejectSelfAuthorization`; theo D-m8-181 một người duyệt là đủ, không đòi hai người duyệt), có audit; giảm rủi ro (ngắt quay số) luôn được. Ưu tiên tái dùng đường duyệt của pilot; nếu cần lệnh mới thì đặt ở `src/Ivr.Ops` với test.
   - (3) m8.168 = A: ở `prod`, chỉ số có trong danh sách dấu đã duyệt (`PRODUCTION_PILOT_LIST`, như pilot) được quay; số ngoài danh sách ⇒ `NO_DIAL_FINAL`/hàng chờ nhân viên như pilot. Mở dần = thêm số vào danh sách (bản ghi duyệt mới cho băm danh sách). Kiểm mã hiện có đã làm vậy cho env `prod` chưa; chưa thì làm.
   Tiêu chí: test (0) đỏ trước sửa; sau sửa: có hồ sơ duyệt ⇒ callback prod hợp lệ, cờ prod đổi được, số trong danh sách quay; thiếu một điều kiện (không duyệt, tự duyệt, sai dấu vân, HTTP, số ngoài danh sách) ⇒ từ chối, có test cho từng ca; ngắt quay số vẫn luôn được; test pilot/sandbox cũ xanh.
3. Phạm vi ghi: các thư mục đã khoá. Cần migration ⇒ DỪNG báo trước. Tệp chỉ phiên chính ghi: register, traceability, gate-status, `appsettings*`, `deploy/**`. Cấm `.env*`, `sheet.json`, `du-lieu/`, OpenAPI/tệp ghim hash, `ProviderPorts.cs`. Không sửa `src/Ivr.Infrastructure/Telephony` trừ khi (3) bắt buộc (báo trước, vì V42 sẽ làm ở đó).
4. Đọc trước: `CLAUDE.md`/`AGENTS.md` repo; `C:\Projects\Project Control\modules\m8\PHIEN.md` (Luật repo, Chạy song song); `deploy/m8/noi-m3/thu-noi-bo.md` (đường pilot W-0597: bản ghi duyệt, dấu số, cờ); `C:\Projects\Project Control\modules\m8\QUYET_DINH.md` D-m8-181, D-m8-183; `cong-nguy-hiem.md` vùng 2. Câu hỏi về code: `graphify query "<câu hỏi>" --graph C:\Projects\ginsengfood-ivr\graphify-out\graph.json` trước khi đọc tràn; `graphify affected "<symbol>"` trước khi sửa symbol dùng chung; không `graphify extract`.
5. Lệnh kiểm nhanh: `dotnet build Ivr.sln -c Release --no-restore`; unit + tích hợp lọc theo vùng Callbacks/FeatureFlags/RuntimeGate/InternalPilot. Bộ đủ: KHÔNG. Vùng Nguy hiểm: CÓ ⇒ không tự chấm, verifier ở cổng. Bạn giữ `@bo-kiem-du`. KHÔNG: ssh .99/.64, script máy thật, đổi cờ ở bất kỳ DB thật nào, `git commit/add/stash/reset`, push.
6. Bằng chứng: `docs/evidence/W-0612/README.md` (3 chốt trước/sau, cách duyệt, bảng ca từ chối, lệnh + số).
7. Tuân thủ `C:\Projects\Project Control\chung\LUAT_SUBAGENT.md`.
8. Đầu ra ≤ 25 dòng theo LUAT_SUBAGENT mục 10; tắt mọi tiến trình, `dotnet build-server shutdown`.

## Diễn biến
- 02/12 giao coder.

## Bước kế tiếp chính xác
Coder báo → phiên chính đọc diff, commit W-0612; verifier cổng trước khi bật `prod`.

## Còn lại / CẦN QUYẾT
- Ai là người duyệt (m8.168 phần 2) chỉ cần khi bật thật; mã không phụ thuộc tên người.
