# Trạng thái — m8

Mốc: **05/12/2026 13:45** (đồng hồ máy) · phiên m8 (`/phien m8` + dữ kiện báo cáo tuần) · ivr `main` = GitLab = GitHub = `79210b26` (05/12 10:40). Lịch sử: `nhat-ky/`. Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md). Dữ kiện tuần 30/11–05/12: [ra-soat/2026-12-05-du-kien-bao-cao-tuan.md](ra-soat/2026-12-05-du-kien-bao-cao-tuan.md).

## Máy thật (theo sổ 04/12, hôm nay chưa đọc máy)
- **.99:** M8 `d64f1b08` + lớp phủ thử nội bộ thường trực (D-m8-183): lịch BẬT, ngắt quay số TẮT, chỉ quay số trong danh sách dấu 2 số, `REAL_CUSTOMER_CALL_ALLOWED=NO`. Dừng gọi: `~/v17_ngat.py bat`. M3 `251c6abe8`, 5 ảnh tồn DEMO, 0 SKU thật. Trần `GLOBAL` 1.000 lượt / 60.000 giây (D-m8-187).
- **.64:** release `8060f491` (chặn số lớp 2, chỉ di động VN qua `ra-nha-mang`); lùi về `67ca3fb2`. Chứng thư lá ARI hết 13/01/2027, thay trước ~14/12.
- **Chưa lên .99:** `ccbc08b7` (Phúc duyệt thứ hai), `a06c4cee` (rào release + trần), `ba8a0218` (chọn tuyến theo mạng, cờ tắt), khoá gói `b217bfce` `05ff02ce`, `79210b26` (Giờ Vàng gọi lại sáng hôm sau).

## Repo ivr (`main`)
- Tuần 30/11–05/12: 48 commit, đã push hết. 04–05/12 có 7 commit, nhật ký m8 hai ngày đó không có (đọc từ git): `ccbc08b7`, `a06c4cee`, `fbc646bf` (lab 3 trunk), `ba8a0218`, `b217bfce`, `05ff02ce`, `79210b26`.
- Dirty không phải của phiên: `docs/weekly-tracking/nguyen-quoc-toan.md` (để nguyên).

## Sẵn sàng
- **73%** (chấm 02/12, chưa chấm lại sau sóng 2 và 04–05/12). Gọi khách thật: **ĐỎ**. `production_accepted=false`, `deployable=false`. Chi tiết [SAN_SANG.md](SAN_SANG.md).

## Kiểm
- Bộ đủ Linux xanh lần cuối `9301dbb5` (02/12): unit 3.286, tích hợp 1.831, chaos 8, contract 52, media 14; gate 52/52.
- Mô phỏng 5.000 đơn chế độ luật `cd907fac`: 1 worker 77:46,5 (hạn 82), 2 worker 0 deadlock.
- **CHƯA CHẠY:** bộ đủ trên commit 03–05/12; test của `79210b26` (sổ chưa ghi); gọi lại bấm 1 khi M3 có tồn thật (V57); E01–E10 cặp bản mới (V13); cuộc thật qua `ra-nha-mang`; đối soát CDR 2 cuộc 01/12 (V53); diễn tập khôi phục + tắt khẩn trên .99 (V26); đo tải qua nhà mạng; tuyến Viettel/VinaPhone thật (WP06 mới có lab).

## Chặn
- V57/V13: Phúc nạp tồn thử 19 SKU trên .99 (G-006, hạn 03/12, trễ 2 ngày).
- V61: Phúc duyệt 24/7 bản 3 + Giờ Vàng bản 2, Toàn áp dụng (hạn 05/12).
- V60: chú Dũng duyệt `docs/quy-tac/` (D-lead-069) trước khi vận hành thật.

## CẦN TOÀN
- m8.170 Sửa `gate-status.mjs` để ghi được nấc 1: có (đề xuất) / không.
- m8.171 Lên .99 bản `79210b26` (pipeline rút gọn + `deploy_m8_99`, giữ `LOP_PHU`), trước đó chạy test lọc của các commit 04–05/12: có (đề xuất) / không.
- Buổi ngồi máy (gộp): V26, V53 (sudo .64), V43 nghe tốc độ, V41 đọc V39.
- Việc ngoài: X-01 MobiFone, X-02 định danh, X-03 pháp lý VieNeu, PIA, X-04 kênh cảnh báo, X-05 xoay token/khoá CA (m8.126).

## Quyết định đang hiệu lực
- D-m8-181, D-m8-183, D-m8-184, D-m8-185 (phần phím/khung giờ), D-m8-186 (Toàn + Phúc duyệt), D-m8-187 (trần ngày); D-lead-060, 063, 064, 065, 066, 068, 069.
- Số W: `NEXT_WORK_ID` theo `docs/release/work-register.md` §2 (W-0619 là số cuối có trong git).

## Nợ và sổ
- Nợ nhẹ ở [cong-nguy-hiem.md](cong-nguy-hiem.md). Hộp thư đã gửi: [lead-2026-12-01-m8-ngoai-le-nhieu-container.md](../../hop-thu/lead-2026-12-01-m8-ngoai-le-nhieu-container.md).
- Sổ lệch git: 04–05/12 thiếu nhật ký; `SAN_SANG.md` và `VIEC_CON_LAI.md` chưa ghi WP06 lab, trần 1.000/60.000 đã sửa mã, Giờ Vàng sáng hôm sau.
