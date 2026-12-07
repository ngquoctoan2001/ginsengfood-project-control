# WP-V42 — Chặn số ngay tại tổng đài: M8 quay qua kênh nội bộ, dialplan chỉ cho di động trong nước

Trạng thái: CHỜ NGHIỆM THU (W-0614 đã nộp bằng chứng) · Mức: Nguy hiểm (quay số thật, chặn gian lận cước) · Mốc: sóng 2 · m8.165 = A (02/12)
Hạng mục nâng: Tổng đài MobiFone — điều kiện trước gọi khách thật (V42, V38) · Sheet: M8-072 · W-ID: W-0614
Chỗ làm: checkout chính `C:\Projects\ginsengfood-ivr`, `main` · Base SHA: `b3d86a7f` · Khoá tệp: `src/Ivr.Infrastructure/Telephony/AsteriskAriSimGateway.cs`, `src/Ivr.Infrastructure/Telephony/SipTrunk*`, `tests/Ivr.UnitTests/Telephony`, `tests/Ivr.IntegrationTests/Telephony`, `deploy/telephony-vm/config/extensions.conf`, `deploy/telephony-vm/tests`, `deploy/telephony-vm/vm_deploy.py`, `deploy/release-candidate/components.lock.json`, `docs/evidence/W-0614` + `@bo-kiem-du`

## Brief
1. Repo `C:\Projects\ginsengfood-ivr`, chỉ `main`, base `b3d86a7f`. Sửa thẳng checkout chính (D-lead-063). Không commit, không đổi index.
2. Mục tiêu: hiện M8 gọi thẳng `PJSIP/<đường dây>/<số>` qua ARI (`AsteriskAriSimGateway.cs:~256`), nên bảng quay số (dialplan) của Asterisk .64 không được dùng; chặn số chỉ có ở M8. Khi xong: ở đường trunk thật, M8 tạo kênh `Local/<số>@ra-nha-mang` (tên bối cảnh có thể khác, chọn rõ ràng); bối cảnh đó trong `deploy/telephony-vm/config/extensions.conf` chỉ chấp nhận di động trong nước (cùng luật M8 W-0550: `+84[35789]` + 8 số hoặc dạng nội địa tương ứng mà trunk MobiFone đang dùng), số khác ⇒ `Hangup` với lý do rõ, không ra trunk. Hai lớp chặn: M8 (giữ nguyên) + tổng đài. Đường pilot nội bộ (W-0597) và MOCK không đổi hành vi bên ngoài; kênh Local phải giữ được media/DTMF/hangup như hiện nay (cầu ARI, đo nghe máy, `ACTIVE_CALL`).
   Tiêu chí: test unit/integration cho chuỗi kênh mới (đường trunk thật dùng Local, số ngoài luật bị M8 chặn như cũ); test `deploy/telephony-vm/tests` cho dialplan: số di động trong nước đi ra đúng endpoint trunk, số cố định/quốc tế/ngắn bị cúp; `vm_deploy.py verify` kiểm bối cảnh có mặt khi trunk bật; ghim băm `components.lock.json` khi đổi `vm_deploy.py`/config. Ghi rõ những gì chỉ kiểm được trên .64 thật (CHƯA CHẠY) và cách kiểm (một lượt gọi thử số trong danh sách sau khi áp).
3. Phạm vi ghi: các đường dẫn đã khoá. Không chạm `src/Ivr.Infrastructure/{Callbacks,FeatureFlags}`, `deploy/m8/**`, register/traceability/gate-status, `.env*`, `sheet.json`, `du-lieu/`. Cần migration ⇒ dừng báo.
4. Đọc trước: `CLAUDE.md`/`AGENTS.md` repo; `C:\Projects\Project Control\modules\m8\PHIEN.md`; `C:\Projects\Project Control\modules\m8\VIEC_CON_LAI.md` mục V42; `deploy/telephony-vm/README.md` (carrier/trunk, `vm_deploy.py` plan/preflight/apply/verify/rollback); hàng `W-0550`, `W-0598` trong `docs/release/work-register.md`; `C:\Projects\Project Control\modules\m8\cong-nguy-hiem.md` vùng 2. Câu hỏi về code: `graphify query "<câu hỏi>" --graph C:\Projects\ginsengfood-ivr\graphify-out\graph.json`; `graphify affected` trước khi sửa symbol dùng chung.
5. Lệnh kiểm nhanh: `dotnet build Ivr.sln -c Release --no-restore`; unit + tích hợp lọc vùng Telephony/SipTrunk/Ari/InternalPilot; `python -B -X utf8 -m unittest discover -s deploy/telephony-vm/tests`. Bộ đủ: KHÔNG. Vùng Nguy hiểm: CÓ ⇒ verifier ở cổng. Bạn giữ `@bo-kiem-du`. KHÔNG: ssh .99/.64, chạy unit telephony trên máy thật, áp cấu hình .64, gọi trunk thật, `git commit/add/stash/reset`, push.
6. Bằng chứng: `docs/evidence/W-0614/README.md` (+ `acceptance-tests.json` scope lab-run cho phần python).
7. Tuân thủ `C:\Projects\Project Control\chung\LUAT_SUBAGENT.md`.
8. Đầu ra ≤ 25 dòng theo LUAT_SUBAGENT mục 10; tắt mọi tiến trình, `dotnet build-server shutdown`.

## Diễn biến
- 02/12 giao coder.
- 03/12 · Sổ V42 ghi .64 release `8060f491`, lớp Local đã lên .99 từ `1dc4314e`. Ca thử đầu qua cấu hình này còn V57.

## Bước kế tiếp chính xác
Chạy V57 trên cặp đã chốt, lấy bằng chứng kết quả phím, tương quan cuộc gọi và đối soát với M3. [Việc còn lại](../VIEC_CON_LAI.md).
