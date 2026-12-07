# Trạng thái — m8

Mốc: **07/12/2026 17:07** (đồng hồ máy) · V52 xanh, V39 chấm trên IVR `main` local **`713c6cc7`**. Sửa mã tại `71c240e7` (W-0620), bổ sung dẫn chiếu bằng chứng tới `713c6cc7`. Lần đối chiếu 14:30 thấy GitLab/GitHub ở `71c240e7`. Lịch sử: `nhat-ky/`. Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md).

## Đổi từ mốc 05/12 15:10
- `114339cc` (sửa 3 trích dẫn dòng, phiên m8) và `9138ebf6` (giờ cấm gọi 22:30–08:00, Codex của Toàn, Sheet M8-073) đã lên remote ngoài phiên m8.
- `9138ebf6`: mọi chương trình chỉ bắt đầu gọi 08:00–trước 22:30 giờ VN; kiểm lại ngay trước khi quay số; lượt chưa quay trả về hàng đợi giữ hạn; hết hạn ghi `IVR_CONFIRMATION_WINDOW_EXPIRED` để đối soát. 28 tệp mã (đường gọi). Codex kiểm lọc 53/53 PostgreSQL, unit 687 + 203; sóng 1 đã chạy bộ đầy đủ, kết quả bên dưới.
- V62 đã soạn bản thảo nội bộ trong `docs/quy-tac/goi-xac-nhan-don.md` (M8-074). Đề xuất dành 09:00–09:15 riêng cho lượt gọi lại Giờ Vàng; cần tách khung dùng chung hiện nay và mô phỏng trước khi trình duyệt cấu hình.

## Máy thật
- **.99:** M8 **`9138ebf6`** qua kiểm nhanh lúc 07:43 07/12 (bằng chứng phiên lead, `modules/lead/nhat-ky/2026-12-07.md`); phiên m8 chưa đọc máy hôm nay. Từ 05/12: `LOP_PHU` = thử nội bộ + lượt thử + giờ bấm; trần `GLOBAL` 1.000/60.000; cờ `pilot` rev 6 (ngắt quay số TẮT, gọi khách thật TẮT), `prod` ngắt quay số BẬT. Dừng gọi: `~/v17_ngat.py bat`. Luật ACTIVE: 24/7 bản 2, Giờ Vàng bản 1; 24/7 bản 3 + Giờ Vàng bản 2 còn chờ Phúc duyệt (V61, theo sổ 05/12). M3 `d8fdd64b3e9`.
- **.64:** release `8060f491`; lùi `67ca3fb2`. **Chứng thư lá ARI hết 13/01/2027, phải thay trước ~14/12 (còn 7 ngày)** — V55.

## Repo ivr (`main`)
- Bản thảo V62 còn ở checkout chính. Nhật ký tuần có các mục Sheet của sóng 1 được nối vào sau phần đã có của phiên khác. Bộ kiểm đọc SHA riêng trong volume bằng chứng.
- Dọn máy 09:57: 0 tiến trình, 0 container phải dừng.
- 23 phiếu `wp/*.md` (W-0553…W-0590, K99) còn ghi `ĐANG LÀM` từ 20–28/11 dù mã đã gộp từ lâu: phiếu cũ chưa đóng, không phải việc dở.

## Sẵn sàng
- **70,25%** (chấm lại 07/12, giữ trọng số; Giờ Vàng 5.000 đơn từ 75 xuống 50 theo bằng chứng mô phỏng, mốc cũ 72,75%). Gọi khách thật: **ĐỎ**. `production_accepted=false`, `deployable=false`. Chi tiết [SAN_SANG.md](SAN_SANG.md).

## Kiểm
- Bộ đủ Linux xanh lần cuối `9301dbb5` (02/12): unit 3.286, tích hợp 1.831, chaos 8, contract 52, media 14; gate 52/52.
- `9138ebf6`: pipeline triển khai `3157884210` xanh theo nhật ký M8-073; 10/10 ca giờ gọi từ ảnh .99, 53/53 PostgreSQL và 217/217 ARI giả lập trước deploy.
- V52 trên `9138ebf6`: **ĐỎ**, bộ .NET 5.281 đạt, 8 hỏng, 0 bỏ qua. Cổng thường 48/52, mở rộng 8/8 trong hai lượt riêng. Ca giọng đọc đồng thời chạy lại riêng đạt 1/1. Collector giữ 5 TRX và dừng trước bước chấm V39. [WP-HS](wp/WP-HS.md).
- `713c6cc7`: bộ đầy đủ đạt **5.289/5.289**, cổng thường **52/52**, mở rộng **8/8**. V39 chấm **2 ĐẠT, 240 XEM, 2 KHÔNG ĐẠT, 0 CHƯA KIỂM**. W-0620 ở XEM; W-0617/W-0619 thiếu hồ sơ bằng chứng luật. [WP-HS](wp/WP-HS.md) · [V39](wp/V39-danh-sach-nghiem-thu.md).
- **CHƯA CHẠY:** đơn thử thật sau `9138ebf6`; gọi lại bấm 1 khi M3 có tồn thật (V57); E01–E10 cặp bản mới (V13); cuộc thật qua `ra-nha-mang`; đối soát CDR (V53); diễn tập khôi phục + tắt khẩn (V26); đo tải qua nhà mạng; Viettel/VinaPhone thật.

## Chặn
- V57/V13: Phúc nạp tồn thử 19 SKU trên .99 (G-006, hạn 03/12, **trễ 4 ngày**).
- V61: Phúc duyệt 24/7 bản 3 + Giờ Vàng bản 2, Toàn áp dụng (hạn 05/12, trễ 2 ngày).
- V60/V62: lưu bản thảo nội bộ theo lệnh Toàn 07/12. Phần vận hành chờ cấu hình được kiểm và phiếu phê duyệt tương ứng.

## CẦN TOÀN
- m8.170 Sửa `gate-status.mjs` để ghi được nấc 1: có (đề xuất) / không.
- m8.172 Phần chuẩn bị V55 xong cho 08/12 (M8-075), chưa thay hai lá ARI. Còn chốt giờ, nơi ký cả hai CA và cách tạo lại riêng dịch vụ `ari` trên .99. [Phiếu V55](wp/V55-chuan-bi-chung-thu-ari.md).
- Việc ngoài: X-01 MobiFone, X-02 định danh, X-03 pháp lý VieNeu, PIA, X-04 kênh cảnh báo, X-05 xoay token/khoá CA.

## Quyết định đang hiệu lực
- D-m8-181, D-m8-183, D-m8-184, D-m8-185 (phím/khung giờ), D-m8-186 (Toàn + Phúc duyệt), D-m8-187 (trần ngày); D-lead-060, 063, 064, 065, 066, 068, 069, 071, 074.
- Số W: `NEXT_WORK_ID` theo `docs/release/work-register.md` §2 (W-0620 là số cuối có trong Git).

## Nợ và sổ
- Nợ nhẹ ở [cong-nguy-hiem.md](cong-nguy-hiem.md). Hộp thư đã gửi: [lead-2026-12-01-m8-ngoai-le-nhieu-container.md](../../hop-thu/lead-2026-12-01-m8-ngoai-le-nhieu-container.md). Không có `hop-thu/m8-*` mới.
- `9138ebf6` làm ngoài phiên m8 (Codex), sổ m8 ghi bù 07/12 từ git + tệp tuần trong repo.
