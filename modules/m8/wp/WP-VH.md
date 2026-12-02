# WP-VH — Lên bản .99 không mất lớp phủ thử nội bộ + runbook vận hành .99

Trạng thái: ĐẠT (mã) · Mức: Thường · Mốc: sóng 1 (05/12)
Hạng mục nâng: Cài lên máy chủ 75 → 90 (phần mã + runbook; còn ngoại lệ container ở contract do phiên lead) · Sheet: M8-067 · Ước lượng: 4 giờ · W-ID: W-0607
Chỗ làm: checkout chính `C:\Projects\ginsengfood-ivr`, `main` · Base SHA: `769b28a0` · Khoá tệp: `deploy/m8/trien-khai.sh`, `deploy/m8/README.md`, `deploy/m8/noi-m3`, `deploy/m8/tests`, `docs/operations`, `docs/evidence/W-0607` · Kiểm: (SHA khi commit)

## Brief
1. Repo `C:\Projects\ginsengfood-ivr`, chỉ nhánh `main`, base `769b28a0`. Sửa thẳng trong checkout chính (D-lead-063): không nhánh, không worktree, không clone. Không commit, không đổi index.
2. Mục tiêu và tiêu chí:
   - (a) Trên .99 đang chạy **lớp phủ thử nội bộ thường trực** (D-m8-183): `docker compose -p m8 -f compose.yml -f noi-m3/compose.thu-noi-bo.yml -f noi-m3/compose.luot-thu.yml` (thư mục `/data/ginsengfood-ivr`, tệp riêng tư ở `du-lieu/worker/thu-noi-bo.env`, `du-lieu/api/thu-noi-bo.env`). Hiện mỗi lượt `deploy/m8/trien-khai.sh` (job `deploy_m8_99`) tạo lại api/worker **không** có lớp phủ (`deploy/m8/README.md:171-172`), người trực phải chạy tay lại (mẫu các bước tay: `C:\Projects\Project Control\modules\m8\ra-soat\kich-ban-99-0112\v17_sau_deploy.sh`, chỉ đọc). Khi xong: có một cách bật **bền** (do bạn chọn, nhỏ nhất; ví dụ một tệp đánh dấu không bí mật, liệt kê các tệp compose phụ, mà job deploy không ghi đè — kiểm `deploy/ci/cd.gitlab-ci.yml` xem job chép những gì lên .99; hoặc `COMPOSE_FILE`) để **mọi** lệnh `docker compose` trong `trien-khai.sh` (config --images, sao lưu/exec, migrate, up bản mới, up về bản cũ) dùng cùng bộ tệp; tắt cách đó thì hành vi y như cũ. Bộ tệp thiếu một tệp được liệt kê ⇒ dừng trước khi đụng container, báo lỗi rõ.
   - (b) Sửa câu ở `deploy/m8/README.md` §3 và `noi-m3/lan-thu.md`, `noi-m3/thu-noi-bo.md` cho khớp: cách bật/tắt bền, lùi về chạy không lớp phủ.
   - (c) Runbook vận hành M8 trên .99: viết lại `docs/operations/production-operating-model.md` (đang viết cho máy .61 cũ) theo máy hiện hành: .99 chạy api/worker/phrase-tts/postgres compose project `m8` ở `/data/ginsengfood-ivr`; .64 tổng đài Asterisk (`deploy/telephony-vm`); lên bản (pipeline rút gọn → `deploy_m8_99` → `trien-khai.sh`), quay lui, sao lưu 02:30 (`deploy/m8/may-99/sao-luu.sh`), dừng gọi khẩn (ngắt quay số), thêm/bớt số thử, xem log/sức khoẻ, cảnh báo (chưa có kênh nhận: ghi rõ CHƯA CÓ, chờ Toàn chọn kênh). Ngắn, dạng việc → lệnh. Không bí mật, không số điện thoại, không dữ liệu khách. Giữ các liên kết khác trỏ tới tệp này còn đúng.
   Tiêu chí: `python -B -X utf8 -m unittest discover -s deploy/m8/tests -v` xanh, có test mới: bật ⇒ mọi lệnh compose trong `trien-khai.sh` nhận đủ bộ tệp; tắt ⇒ y cũ; thiếu tệp ⇒ dừng trước khi đụng container. `bash -n deploy/m8/trien-khai.sh`. `node deploy/ci/scripts/cd-selftest.mjs` (nếu chạy được ở máy; không được thì ghi lý do). Kiểm liên kết tài liệu của repo (tìm script `document-links` trong `deploy/ci/scripts/`, chạy riêng nó) xanh.
3. Phạm vi ghi: các đường dẫn đã khoá ở trên. Không sửa `deploy/m8/compose.yml`, `deploy/m8/noi-m3/compose.*.yml` trừ khi bắt buộc (dừng hỏi trước). Tệp chỉ phiên chính ghi: `docs/release/work-register.md`, `docs/traceability-tests.md`, `docs/release/gate-status.yaml`, `deploy/ci/**`. Cấm: `.env*`, `sheet.json`, `du-lieu/`.
4. Đọc trước: `CLAUDE.md`/`AGENTS.md` repo; `C:\Projects\Project Control\modules\m8\PHIEN.md` ("Luật repo", "Chạy song song"); `deploy/m8/README.md` §3–4; `deploy/m8/trien-khai.sh`; `deploy/m8/noi-m3/thu-noi-bo.md`, `lan-thu.md`; `deploy/m8/tests/` (cách test cũ giả lập docker); `docs/operations/production-operating-model.md`. Câu hỏi về code: `graphify query "<câu hỏi>" --graph C:\Projects\ginsengfood-ivr\graphify-out\graph.json` trước khi đọc tràn.
5. Lệnh kiểm nhanh: như mục 2. Bộ đủ: KHÔNG chạy. Vùng Nguy hiểm: không. KHÔNG chạy: ssh tới .99/.64, `docker compose up` thật, script máy thật, test DB (khoá `@bo-kiem-du` đang của WP-GV), `git commit/add/stash/reset`, push. Không làm thêm việc ngoài mục 2.
6. Bằng chứng: `docs/evidence/W-0607/README.md`: việc đã đổi, lệnh kiểm + số, cách người trực bật/tắt trên .99.
7. Tuân thủ `C:\Projects\Project Control\chung\LUAT_SUBAGENT.md`.
8. Đầu ra: ≤ 25 dòng theo LUAT_SUBAGENT mục 10. Xong WP-VH thì làm tiếp phiếu `WP-SL.md` (cùng thư mục) nếu phiên chính đã giao trong cùng tin.

## Diễn biến (mỗi vòng một dòng, mới nhất ở cuối)
- 01/12 20:1x giao coder (kèm WP-SL).
- 01/12 20:3x phiên chính: thả `hop-thu/lead-2026-12-01-m8-ngoai-le-nhieu-container.md` (9 container m8 trên .99, chỉ 8443 ra ngoài). Đối soát CDR 2 cuộc 01/12 cần sudo trên .64 (`cdr_tong_hop.py`) ⇒ gộp vào buổi Toàn ngồi máy (cùng V26).
- 01/12 21:52 coder v1: ĐẠT · tệp `LOP_PHU` cạnh `trien-khai.sh` ⇒ `COMPOSE_FILE` cho cả 6 lệnh compose của lượt; thiếu tệp/rỗng dừng trước docker; runbook `production-operating-model.md` viết lại cho .99/.64 · phiên chính chạy lại `deploy/m8/tests` 468 (454 đạt, 14 bỏ qua), `bash -n` · commit **`4e5f1ab1`** (cùng W-0606). Còn: chép lên .99 + tạo `LOP_PHU` (lời Toàn, đi cùng lần lên bản kế).

## Bước kế tiếp chính xác
Coder báo → phiên chính đọc diff đối chiếu tiêu chí, chạy lại test `deploy/m8/tests`, commit W-0607 theo đường dẫn.

## Còn lại / CẦN QUYẾT
- Ngoại lệ nhiều container của M8 vào `MODULE_DEPLOY_CONTRACT.md`: phiên lead (hộp thư). Đối soát CDR 2 cuộc 01/12: phiên chính. Reboot thử .99: cần lời Lead riêng (máy chung M1–M9), chưa làm.
