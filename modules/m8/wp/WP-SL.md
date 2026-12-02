# WP-SL — Diễn tập khôi phục không báo LỆCH giả vì cách viết CHECK ARRAY

Trạng thái: ĐẠT (mã) · Mức: Thường · Mốc: sóng 1 (05/12)
Hạng mục nâng: Sao lưu và khôi phục 75 → 90 (phần công cụ; còn Toàn diễn tập V26 + duyệt RPO/RTO) · Sheet: M8-068 · Ước lượng: 1–2 giờ · W-ID: W-0606
Chỗ làm: checkout chính `C:\Projects\ginsengfood-ivr`, `main` · Base SHA: `769b28a0` · Khoá tệp: `deploy/backup/dien-tap`, `docs/evidence/W-0606` · Kiểm: (SHA khi commit)

## Brief
1. Repo `C:\Projects\ginsengfood-ivr`, chỉ `main`, base `769b28a0`. Sửa thẳng trong checkout chính (D-lead-063). Không commit, không đổi index.
2. Mục tiêu: công cụ `deploy/backup/dien-tap/dien_tap_khoi_phuc.py` tiêu chí (h) (migrate vào DB rỗng rồi so schema với DB sống, khoảng dòng 1000–1030; chuẩn hoá ở `chuan_hoa_schema` ~dòng 288) đang báo `LECH` chỉ vì PostgreSQL in cùng một ràng buộc `CHECK (... = ANY (ARRAY[...]))` theo hai cách: DB sống `ARRAY[('X'::character varying)::text, ...]`, DB dựng từ rỗng `(ARRAY['X'::character varying, ...])::text[]` (`docs/evidence/W-0541/README.md:11-31`). Khi xong: hai cách viết cùng giá trị được coi là như nhau (chuẩn hoá về một dạng trước khi băm/so, chỉ cho mẫu ARRAY này); khác biệt thật vẫn `LECH`.
   Tiêu chí (test mới trong `test_dien_tap_khoi_phuc.py`, docker giả như các test sẵn có): (1) hai cách viết cùng danh sách giá trị ⇒ cùng hash, (h) `DAT`; (2) khác một giá trị trong ARRAY ⇒ `LECH`; (3) khác cột/bảng ⇒ `LECH`; (4) các test cũ xanh. Biên bản ghi rõ có chuẩn hoá ARRAY (một trường hoặc một dòng), để người đọc biết.
3. Phạm vi ghi: `deploy/backup/dien-tap/*` (mã, test, README nếu có), `docs/evidence/W-0606/README.md`. Tệp chỉ phiên chính ghi: register, traceability, gate-status. Cấm `.env*`, `sheet.json`.
4. Đọc trước: phần đầu `dien_tap_khoi_phuc.py` (docstring, mã thoát), `chuan_hoa_schema`, `hash_schema`, bước (h); đầu tệp test (DockerGia); `docs/evidence/W-0541/README.md`.
5. Lệnh kiểm nhanh: `python -B -X utf8 -m unittest discover -s deploy/backup/dien-tap -v`. Không chạy test lab Docker thật (`IVR_DIEN_TAP_DOCKER_LAB`), không bộ đủ. Vùng Nguy hiểm: không (công cụ chỉ đọc DB sống, không đổi). KHÔNG: ssh .99, chạy diễn tập thật, `git commit/add/stash/reset`, push.
6. Bằng chứng: `docs/evidence/W-0606/README.md` (nguyên nhân, cách chuẩn hoá, lệnh + số test).
7. Tuân thủ `C:\Projects\Project Control\chung\LUAT_SUBAGENT.md`.
8. Đầu ra: ≤ 25 dòng theo LUAT_SUBAGENT mục 10.

## Diễn biến (mỗi vòng một dòng, mới nhất ở cuối)
- 01/12 20:1x giao cùng coder WP-VH (làm sau WP-VH).
- 01/12 21:52 coder v1: ĐẠT · `chuan_hoa_schema` đưa `(ARRAY['X'::character varying, …])::text[]` về dạng DB sống, biên bản thêm trường `chuan_hoa_schema`; 4 test mới (2 đỏ trước sửa); unittest 88 (83 đạt, 5 bỏ qua lab), phiên chính chạy lại xanh · commit **`4e5f1ab1`** (cùng W-0607). Còn: Toàn diễn tập V26 trên .99.

## Bước kế tiếp chính xác
Coder báo → phiên chính đọc diff, chạy lại unittest, commit W-0606; sau đó Toàn diễn tập V26 trên .99 (một buổi).

## Còn lại / CẦN QUYẾT
- RPO/RTO cần Toàn duyệt sau diễn tập.
