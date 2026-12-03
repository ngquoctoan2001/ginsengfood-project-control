# WP-PROD-B — Hồ sơ compose `prod` cho .99 + hướng dẫn cửa sổ bật prod (02F) viết cho .99

Trạng thái: ĐẠT `7f73e152` · Mức: Thường (chỉ cấu hình mẫu và tài liệu, không bật gì) · Mốc: sóng 2
Hạng mục nâng: Cài lên máy chủ / gọi thật — V54 phần 3 và 5 · Sheet: M8-071 · W-ID: W-0613
Chỗ làm: checkout chính `C:\Projects\ginsengfood-ivr`, `main` · Base SHA: `ebe10814` · Khoá tệp: `deploy/m8/noi-m3/compose.prod.yml` (mới), `deploy/m8/noi-m3/bat-prod.md` (mới), `deploy/m8/tests/test_noi_m3_prod.py` (mới), `deploy/rollouts`, `docs/evidence/W-0613`

## Brief
1. Repo `C:\Projects\ginsengfood-ivr`, chỉ `main`, base `ebe10814`. Sửa thẳng checkout chính (D-lead-063). Không commit, không đổi index.
2. Mục tiêu:
   - (a) Hồ sơ compose `prod` cho .99 dạng lớp phủ giống `deploy/m8/noi-m3/compose.thu-noi-bo.yml` (thử nội bộ, PRODUCTION_REAL env `pilot`): tệp mới `noi-m3/compose.prod.yml` đặt môi trường `prod`/production cho api + worker (+ phrase-tts nếu cần), đọc tệp riêng tư `du-lieu/{api,worker}/prod.env` (không có trong repo), giữ `REAL_CUSTOMER_CALL_ALLOWED=NO` mặc định (chỉ Toàn đổi), không cổng mới ra ngoài. Đọc `deploy/m8/compose.yml` (các dòng ~65, 73, 112, 144) và `deploy/m8/tests/test_compose.py` (~337-340: test hiện chặn production ở đâu) để chọn cách nhỏ nhất; KHÔNG sửa `compose.yml` hay test ghim cũ (nếu thật sự phải sửa thì dừng báo trước).
   - (b) Hướng dẫn `noi-m3/bat-prod.md`: các bước bật `prod` trên .99 theo thứ tự đúng (bài học V16: api lên lớp phủ trước rồi mới đổi cờ; api cần cả mã duyệt câu nói), danh sách số mở dần (m8.168 = A), bản ghi duyệt (D-m8-181: một người duyệt là đủ, người đề xuất khác người duyệt), `LOP_PHU` (W-0607: thay dòng thử nội bộ bằng dòng prod), dừng khẩn (ngắt quay số), lùi về `pilot` một lệnh. Thay nội dung cửa sổ 02F cũ viết cho .61 (`deploy/rollouts/` hoặc `wp` 02F, tìm bằng grep "02F") bằng trỏ sang tệp này.
   Tiêu chí: `python -B -X utf8 -m unittest discover -s deploy/m8/tests` xanh với test mới `test_noi_m3_prod.py` (lớp phủ prod: env đúng, đọc đúng tệp riêng, không cổng mới, `REAL_CUSTOMER_CALL_ALLOWED` không bị ép YES, `docker compose config` hợp lệ khi có tệp riêng giả); kiểm liên kết tài liệu (`document-links`) xanh.
3. Phạm vi ghi: các đường dẫn đã khoá. Không chạm `src/**` (coder khác đang sửa), `deploy/m8/compose.yml`, `deploy/m8/trien-khai.sh`, `deploy/ci/**`, register/traceability/gate-status. Cấm `.env*`, `sheet.json`, `du-lieu/`.
4. Đọc trước: `CLAUDE.md`/`AGENTS.md` repo; `C:\Projects\Project Control\modules\m8\PHIEN.md`; `deploy/m8/README.md` §3 (LOP_PHU); `deploy/m8/noi-m3/thu-noi-bo.md`, `compose.thu-noi-bo.yml`, `deploy/m8/tests/test_noi_m3_thu_noi_bo.py` (mẫu test); `C:\Projects\Project Control\modules\m8\QUYET_DINH.md` D-m8-181, D-m8-183. Câu hỏi về code: `graphify query "<câu hỏi>" --graph C:\Projects\ginsengfood-ivr\graphify-out\graph.json`.
5. Lệnh kiểm nhanh: như mục 2. Bộ đủ: KHÔNG. Vùng Nguy hiểm: không (mẫu cấu hình + tài liệu; bật thật là việc riêng của Toàn). KHÔNG: ssh .99/.64, `docker compose up` thật, test DB, `git commit/add/stash/reset`, push.
6. Bằng chứng: `docs/evidence/W-0613/README.md`.
7. Tuân thủ `C:\Projects\Project Control\chung\LUAT_SUBAGENT.md`.
8. Đầu ra ≤ 25 dòng theo LUAT_SUBAGENT mục 10.

## Diễn biến
- 02/12 giao coder.

## Bước kế tiếp chính xác
Coder báo → phiên chính đọc diff, chạy lại `deploy/m8/tests`, commit W-0613.
