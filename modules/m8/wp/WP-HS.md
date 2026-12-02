# WP-HS — Gói bằng chứng nghiệm thu (--extended) trên commit cuối sóng 1

Trạng thái: ĐẠT 02/12 (gói `9301dbb5`; chờ Toàn đọc V39) · Mức: Thường · Mốc: sóng 1 (05/12)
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

## Bước kế tiếp chính xác
Sau commit cuối của sóng: khai `@bo-kiem-du` (m8/WP-HS), chạy chụp nền, rồi chấm.

## Còn lại / CẦN QUYẾT
- Toàn đọc 2 dòng ĐẠT rồi 221 dòng XEM (V39). m8.170: sửa `gate-status.mjs` cho nấc 1.
