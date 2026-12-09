# Trạng thái — m8

Mốc **07/12/2026** · Đã đối chiếu mã, hợp đồng, quyết định và runbook trước release. V52 và V39 giữ bằng chứng trên `713c6cc7`. GitLab .66 và GitHub cùng `71c240e7` khi đọc lại. [Biên bản rà](ra-soat/2026-12-07-m8-doi-chieu-truoc-release.md) · [Việc còn lại](VIEC_CON_LAI.md).

## Rà quy tắc chú Dũng 09/12
- [Báo cáo](ra-soat/2026-12-09-quy-tac-chu/doi-chieu.md): bảng M8 trong HO-SO của chú trống; chú không có nhánh sửa M8 mới sau 16/11. Quy tắc mới sau 16/11 chạm M8: QT-CHUNG-030 (05/12: cấm gọi 22:30–08:00, Giờ Vàng giữ tối đa 12 giờ, miễn gọi theo QĐ-13 A), 031, 034, M3-QT-046/047 và bốn dòng M8 trong bản mô tả 09/12.
- M8 khớp phần thuộc M8 (giờ bấm, giờ cấm, khung gọi lại, bấm trễ, thu hồi, tách lỗi kỹ thuật). **Lệch hoặc chờ chú:** giữ đơn (D-m8-182/184 trái QT-CHUNG-011/016/030); hằng V62 (60 phút, 09:00–09:15, 3 lần) không phải lời chú; "chỉ gọi lại khách không nghe máy" (code vẫn gọi lại nghe không bấm, bấm sai); tiêu chí miễn gọi (QĐ-13 A, CHT-01).
- Việc mới V68–V73 ở [VIEC_CON_LAI](VIEC_CON_LAI.md). Không đổi %, không đổi mã, không đổi cờ.

## Đổi từ mốc 05/12 15:10
- `114339cc` (sửa 3 trích dẫn dòng, phiên m8) và `9138ebf6` (giờ cấm gọi 22:30–08:00, Codex của Toàn, Sheet M8-073) đã lên remote ngoài phiên m8.
- `9138ebf6`: mọi chương trình chỉ bắt đầu gọi 08:00–trước 22:30 giờ VN; kiểm lại ngay trước khi quay số; lượt chưa quay trả về hàng đợi giữ hạn; hết hạn ghi `IVR_CONFIRMATION_WINDOW_EXPIRED` để đối soát. 28 tệp mã (đường gọi). Codex kiểm lọc 53/53 PostgreSQL, unit 687 + 203; sóng 1 đã chạy bộ đầy đủ, kết quả bên dưới.
- V62 đã soạn bản thảo nội bộ trong `docs/quy-tac/goi-xac-nhan-don.md` (M8-074). Đề xuất dành 09:00–09:15 riêng cho lượt gọi lại Giờ Vàng; cần tách khung dùng chung hiện nay và mô phỏng trước khi trình duyệt cấu hình.

## Máy thật
- **.99:** M8 **`103d1e75`** từ 07/12 21:02, lần đầu deploy từ GitLab .66 (V65: pipeline .66 #31, image kéo từ kho `192.168.1.66:5050`, bản trước `9138ebf6`; đưa lên thêm W-0620/W-0621/W-0622 của Codex, 4 tệp mã, không migration). Kiểm nhanh: health live/ready 200, restarts 0, 0 lỗi, `REAL_CUSTOMER_CALL_ALLOWED=NO`. `.env` sao lưu `.env.bak-v65-20261207`. Từ 05/12: `LOP_PHU` = thử nội bộ + lượt thử + giờ bấm; trần `GLOBAL` 1.000/60.000; cờ `pilot` rev 6 (ngắt quay số TẮT, gọi khách thật TẮT), `prod` ngắt quay số BẬT. Dừng gọi: `~/v17_ngat.py bat`. Luật ACTIVE: 24/7 bản 2, Giờ Vàng bản 1; 24/7 bản 3 + Giờ Vàng bản 2 còn chờ Phúc duyệt (V61, theo sổ 05/12). M3 `d8fdd64b3e9`.
- **.64:** release `8060f491`; lùi `67ca3fb2`. **Cầu ARI chạy cặp CA mới từ 08/12 21:32** (D-m8-189): lá hết 08/03/2027, CA hết 08/12/2027, kiểm sau đổi đạt (`/healthz` 200, ARI không xác thực 401, log `200 200`). Bộ cũ giữ để lùi tới 13/01/2027. [Phiếu V55](wp/V55-chuan-bi-chung-thu-ari.md).

## Repo ivr (`main`)
- Bản thảo V62 còn ở checkout chính. Nhật ký tuần có các mục Sheet của sóng 1 được nối vào sau phần đã có của phiên khác. Bộ kiểm đọc SHA riêng trong volume bằng chứng.
- Dọn máy 09:57: 0 tiến trình, 0 container phải dừng.
- W-0621 commit local `05ab3199` (M8-076, Chờ review) đồng bộ hướng dẫn và chặn lệnh sandbox MOCK trên hồ sơ pilot/prod. Đã bổ sung bằng chứng tài liệu W-0617/W-0619 và đồng bộ 24 phiếu sang chờ nghiệm thu. K99/E99 còn mở cho V13/V57/V59.

## Sẵn sàng
- **70,25%** (chấm lại 07/12, giữ trọng số; Giờ Vàng 5.000 đơn từ 75 xuống 50 theo bằng chứng mô phỏng, mốc cũ 72,75%). Gọi khách thật: **ĐỎ**. `production_accepted=false`, `deployable=false`. Chi tiết [SAN_SANG.md](SAN_SANG.md).

## Kiểm
- Mốc bộ đủ Linux `9301dbb5` (02/12) đạt unit 3.286, tích hợp 1.831, chaos 8, contract 52, media 14 và cổng 52/52.
- `9138ebf6`: pipeline triển khai `3157884210` xanh theo nhật ký M8-073; 10/10 ca giờ gọi từ ảnh .99, 53/53 PostgreSQL và 217/217 ARI giả lập trước deploy.
- V52 trên `9138ebf6`: **ĐỎ**, bộ .NET 5.281 đạt, 8 hỏng, 0 bỏ qua. Cổng thường 48/52, mở rộng 8/8 trong hai lượt riêng. Ca giọng đọc đồng thời chạy lại riêng đạt 1/1. Collector giữ 5 TRX và dừng trước bước chấm V39. [WP-HS](wp/WP-HS.md).
- `713c6cc7`: bộ đầy đủ đạt **5.289/5.289**, cổng thường **52/52**, mở rộng **8/8**. V39 chấm **2 ĐẠT, 240 XEM, 2 KHÔNG ĐẠT, 0 CHƯA KIỂM**. W-0620 ở XEM; W-0617/W-0619 thiếu hồ sơ bằng chứng luật. [WP-HS](wp/WP-HS.md) · [V39](wp/V39-danh-sach-nghiem-thu.md).
- W-0621 `05ab3199`: cổng thường **52/52** trên Linux ghim SHA. Test triển khai đạt 456 ca Linux và 23 ca `compose config` chạy bù. Kết quả V39 hiện hành dùng bundle `713c6cc7`.
- V13 kiểm cặp local M3 `251df81f9` / M8 `a37485dc` đạt **4/4**. M8 đạt 24 ca tích hợp và 21 ca lời thoại trên SHA ghim. [Bằng chứng V13](wp/V13-hai-loi-ket-qua.md).
- **CHƯA CHẠY:** đơn thử thật sau `9138ebf6`; gọi lại bấm 1 khi M3 có tồn thật (V57); E01–E10 cặp bản mới (V13); cuộc thật qua `ra-nha-mang`; đối soát CDR (V53); diễn tập khôi phục + tắt khẩn (V26); đo tải qua nhà mạng; Viettel/VinaPhone thật.

## Chặn
- V57/V13: Phúc nạp tồn thử 19 SKU trên .99 (G-006, hạn 03/12, **trễ 4 ngày**).
- V61: Phúc duyệt 24/7 bản 3 + Giờ Vàng bản 2, Toàn áp dụng (hạn 05/12, trễ 2 ngày).
- V60/V62: lưu bản thảo nội bộ theo lệnh Toàn 07/12. Phần vận hành chờ cấu hình được kiểm và phiếu phê duyệt tương ứng.
- V13 đã sửa hai nhánh kết quả ở cặp local. Nghiệm thu E01–E10, tồn thử và chữ ký trên .99 còn mở. Trước khi bật QĐ-12, V62 cần chốt khung 09:00–09:15, trần đóng phiên +12 giờ, gọi lại đơn cũ và hợp đồng kế tiếp draft.52.
- Release cần bộ ứng viên cùng SHA, image digest và diễn tập lùi giữ các lớp cấu hình. Nguồn chính IVR đã chuyển sang .66 theo D-lead-079. Pipeline/registry của V65, cảnh báo V27, sao lưu ngoài máy và các phê duyệt release còn mở.

## CẦN TOÀN
- m8.176 Mang bốn câu sang chú buổi thứ 6: lịch và hết hạn Giờ Vàng, duyệt 4 tệp luật + mẫu câu báo huỷ, nghe không bấm có gọi lại không, ghi bảng M8 vào HO-SO: có (đề xuất) / không.
- m8.177 V62: A đưa hằng sang hàng luật (đề xuất) / B bỏ V62, theo QT-CHUNG-015.
- m8.170 Sửa `gate-status.mjs` để ghi được nấc 1: có (đề xuất) / không.
- Không gấp: chép hai gói dự phòng 08/12 (khoá CA ARI, khoá M8 .99) ra USB hoặc ổ riêng; hiện cả hai cùng máy Lead với khoá gốc. [Custody](wp/custody-khoa-m8.md).
- Việc ngoài: X-01 MobiFone, X-02 định danh, X-03 pháp lý VieNeu, PIA, X-04 kênh cảnh báo, X-05 xoay token/khoá CA.

## Quyết định đang hiệu lực
- D-m8-181, D-m8-183, D-m8-184, D-m8-185 (phím/khung giờ), D-m8-186 (Toàn + Phúc duyệt), D-m8-187 (trần ngày); D-lead-060, 063, 064, 065, 066, 068, 069, 071, 074.
- Số W: `NEXT_WORK_ID` theo `docs/release/work-register.md` §2 (W-0620 là số cuối có trong Git).

## Nợ và sổ
- Nợ nhẹ ở [cong-nguy-hiem.md](cong-nguy-hiem.md). Hộp thư đã gửi: [lead-2026-12-01-m8-ngoai-le-nhieu-container.md](../../hop-thu/lead-2026-12-01-m8-ngoai-le-nhieu-container.md). Không có `hop-thu/m8-*` mới.
- `9138ebf6` làm ngoài phiên m8 (Codex), sổ m8 ghi bù 07/12 từ git + tệp tuần trong repo.
