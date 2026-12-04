# Trạng thái — m8

Mốc: **02/12/2026 03:59** (đồng hồ máy) · phiên m8 · sóng 1 xong (`/song` 01/12 20:1x → 02/12 04:00): WP-GV, WP-VH, WP-SL, WP-HS. Lịch sử: `nhat-ky/2026-12-01.md`, `nhat-ky/2026-12-02.md`. Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md).

**04/12 · Hiện trạng mới nhất:** .99 M8 `d64f1b08`, M3 `251c6abe8`, vẫn thử nội bộ qua một trung kế MobiFone. Đã đọc lại `GLOBAL` = 1.000 lượt quay / 60.000 giây nghe mỗi ngày (D-m8-187). `prod` chưa có bản cấp quyền còn hiệu lực. Xem [đối chiếu quyết định và trạng thái release](ra-soat/2026-12-04-m8-doi-chieu-quyet-dinh-release.md) và [WP06](wp/M8-WP06.md). Các mốc bên dưới là lịch sử sóng 1–2.

## Máy thật
- **.99 (03/12 12:12):** M8 `1dc4314e` (sóng 2: W-0612…W-0618; quay qua `Local/<số>@ra-nha-mang`; `LOP_PHU` giữ lớp phủ) + lớp phủ thử nội bộ THƯỜNG TRỰC (D-m8-183): lịch BẬT, ngắt quay số TẮT, cờ pilot rev 6, danh sách dấu 2 số; số ngoài danh sách về hàng chờ nhân viên; `REAL_CUSTOMER_CALL_ALLOWED=NO`. Dừng gọi: `~/v17_ngat.py bat`. M3 `2890157ac` + dòng số thử 3 cặp + OTP 50/ngày tạm (Phúc gỡ khi xong đợt).
- **.64 (03/12 07:56):** release `8060f491` (bộ công cụ `80cdb974`, W-0614): trunk MobiFone, bối cảnh `ra-nha-mang` chỉ cho di động VN, CDR tối giản, UFW SIP/RTP chỉ nhà mạng; preflight/apply/verify PASS (Toàn gõ sudo). Lùi: `rollback` về `67ca3fb2`. Chứng thư lá ARI hết 13/01/2027 (thay trước ~14/12).
- **Cuộc gọi thật 01/12 (V17):** đơn 610 bấm 0 → `IVR_CUSTOMER_CANCELLED` → M3 `ACCEPTED`; đơn 611 bấm 1 → `IVR_CONFIRMED` → M3 `REVIEW_REQUIRED` (M3 thiếu ảnh tồn kho, Phúc V49). Lượt bấm 1 với người giữ số thử MobiFone hẹn 02/12.

## Repo ivr (`main`)
- **GitLab = GitHub = `ebe10814` (02/12 12:32)**: 8 commit sóng 1 (lên remote 07:37 ngoài phiên m8) + W-0611 làm mới khoá gói (push theo lời Toàn). Sóng 1: `cd907fac` W-0608, `4e5f1ab1` W-0606+W-0607, `f3ddfb05` W-0609, `052bb0e7` + `9301dbb5` + `f7564db9` + `5ba4972a` W-0610. Mã sản phẩm đổi so với .99 (`769b28a0`): chỉ W-0608 (khoá trần, verifier ĐẠT 02/12). Quét trước push `ebe10814` PASS, gitleaks 0.
- **Sóng 2 (02/12, ĐÃ PUSH, GitLab = GitHub = `80cdb974` lúc 15:19):** `b3d86a7f` W-0612 đường prod (verifier ĐẠT, nợ nhẹ P-1…P-4), `7f73e152` W-0613 compose prod + hướng dẫn bật prod, `589f870e` + `65f6b2be` + `b959371a` W-0614 chặn số ở tổng đài (verifier: 1 lỗi trung bình đã sửa, đạt), `80cdb974` W-0615 ghim busybox r32 cho ops-agent (CVE mới). Quét trước push PASS, gitleaks 0. **.64 áp 03/12, .99 lên `1dc4314e` 03/12 12:12.**
- Dirty không phải của phiên: `docs/weekly-tracking/nguyen-quoc-toan.md` (để nguyên).

## Sẵn sàng
- **73%** (01/12 trước sóng 70, 27/11 54). Giờ Vàng 50 → 75. Gọi khách thật: **ĐỎ**. Đã có mã callback/cờ và hồ sơ `prod` chủ trương mở danh sách. Còn kiểm trên cặp bản M3–M8, bàn giao CDR, vận hành và hồ sơ bên ngoài. Chi tiết [SAN_SANG.md](SAN_SANG.md).
- `production_accepted=false`, `deployable=false`.

## Kiểm
- **Bộ đủ Linux `9301dbb5` 02/12 01:55–03:55: XANH** — unit 3.286/3.286, tích hợp 1.831/1.831 (PostgreSQL thật), chaos 8/8, contract 52/52, media 14/14; gate sweep 52/52; mở rộng 8/8; `ACCEPTANCE_EVIDENCE_COLLECTED`. Hai lượt trước bị từ chối vì lỗi lọt của W-0605 (test `UT-TEL-NONMOCK-13`, chữ "đường" ở bằng chứng) → W-0610.
- **Chấm nghiệm thu `9301dbb5`:** 2 ĐẠT, 229 XEM, 3 KHÔNG ĐẠT (thiếu giấy tờ W-0606/W-0609/W-0610, đã bổ sung `f7564db9`/`5ba4972a`; lượt chụp sau xác nhận), 0 CHƯA KIỂM. Danh sách cho Toàn: [wp/V39-danh-sach-nghiem-thu.md](wp/V39-danh-sach-nghiem-thu.md).
- **Mô phỏng 5.000 đơn chế độ luật `cd907fac`:** 1 worker hoàn tất 77:46,5 (hạn 82), 0 giữ/0 lỗi; 2 worker 77:47,0, 0 deadlock.
- PII Linux trên `5ba4972a`: PASS. `deploy/m8/tests` 468 (454 đạt, 14 bỏ qua Linux), `dien-tap` 88 (83 đạt, 5 bỏ qua lab).
- **CHƯA CHẠY:** verifier cổng Nguy hiểm cho W-0608; gitleaks + pre-push-scan cho 8 commit mới; `LOP_PHU`/`trien-khai.sh` mới với Docker thật; diễn tập khôi phục trên .99 (V26); đối soát CDR 2 cuộc 01/12 (cần sudo .64).

## Sóng 1 (phiếu `wp/`)
| WP | Kết quả | Còn lại |
|---|---|---|
| WP-GV (M8-066) | ĐẠT mã: W-0608 khoá trần N5 + W-0609 mô phỏng | verifier ở cổng trước khi chạy > 1 tiến trình gọi; đo qua nhà mạng (X-01) |
| WP-VH (M8-067) | ĐẠT mã: `LOP_PHU` giữ lớp phủ khi lên bản; runbook .99 | chép lên .99 + tạo `LOP_PHU` ở lần lên bản kế (lời Toàn); hộp thư lead ngoại lệ container; CDR |
| WP-SL (M8-068) | ĐẠT mã: diễn tập hết LỆCH giả | Toàn diễn tập V26 trên .99, duyệt RPO/RTO |
| WP-HS (M8-069) | ĐẠT: gói `--extended` `9301dbb5` + V39 | Toàn đọc 2 ĐẠT rồi 229 XEM |

## CẦN TOÀN
- Có lên .99 bản `ebe10814` không (V50; chỉ W-0608 đổi mã sản phẩm; kèm `LOP_PHU`; dừng hẳn worker cũ trước).
- V54: m8.168 A và Phúc duyệt thứ hai (D-m8-186). Đổi cờ qua API với phiếu đúng thay đổi. V42 đã cài lớp chặn số tại .64. Còn diễn tập hồ sơ `prod` .99 và xử lý m8.170 (`gate-status.mjs`).
- Buổi ngồi máy (gộp): V26 diễn tập khôi phục + tắt khẩn, đối soát CDR (sudo .64), V43 nghe tốc độ, đọc V39.
- Việc ngoài: X-01 MobiFone, X-04 kênh cảnh báo, X-05 xoay token/mật khẩu/khoá CA (m8.126), Phúc V49 + bản `01fbf078b`.

## Quyết định đang hiệu lực
- D-m8-181 (ngoại lệ chỉ thử nội bộ), D-m8-186 (Toàn + Phúc cho prod; Phúc duyệt bản luật, Toàn áp dụng), D-m8-187 (trần ngày), D-m8-184 (giữ hàng: kho 7 ngày, M3 nhắc 48 giờ / buộc chốt 6 ngày; thay D-m8-182), D-m8-183 (thử nội bộ thường trực); D-lead-060, D-lead-063, D-lead-064, D-lead-065, D-lead-066, D-lead-068.
- Số W: `NEXT_WORK_ID` W-0611.

## Nợ và sổ
- Nợ nhẹ ở [cong-nguy-hiem.md](cong-nguy-hiem.md); W-0605 "chờ bộ đủ" đã có bộ đủ xanh `9301dbb5`.
- Hộp thư đã gửi: [lead-2026-12-01-m8-ngoai-le-nhieu-container.md](../../hop-thu/lead-2026-12-01-m8-ngoai-le-nhieu-container.md).
