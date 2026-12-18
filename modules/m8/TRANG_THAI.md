# Trạng thái — m8

Mốc **18/12/2026 03:1x** (+07) · IVR `main` .66 = máy Toàn = `55aa14bc`; .99 chạy `d711d38d` (W-0654…W-0657, `phien_ban.py` 01:02). Sau đó chỉ W-0658 `b3d7272a` (ghim dòng test tắt khẩn) và ghi Sheet, không đổi mã chạy nên không đưa lên .99. Pipeline đủ 238: dotnet đạt, governance đỏ 3 ca ghim dòng, đã sửa W-0658. Checkout sạch. Hợp đồng draft.54 `0383d74c…`, M3 ghim ở MR !64 chưa gộp. [Việc còn lại](VIEC_CON_LAI.md) · [Nhật ký 17/12](nhat-ky/2026-12-17.md) · [Bàn giao B7](2026-12-17_ban-giao-B7-M8.md).

**Sẵn sàng 70,25%** theo mốc chấm 07/12. Hồ sơ phát hành ở nấc 0, gọi khách thật còn đỏ. [Bảng sẵn sàng](SAN_SANG.md).

## Quy tắc 3.0 (từ 14:00 17/12, QĐ-128 A)

- D-lead-173 (17/12): không tạo nhánh `toan/*` nữa, làm thẳng trên `main` (M1–M2, M7, M8), quét bí mật rồi đẩy .66 như trước 17/12; `CLAUDE.md`, `THOI_QUEN.md` đã sửa. Kho ivr không còn nhánh `toan/*`. Toàn kiểm thử, giữ hạ tầng và kiểm an toàn kỹ thuật. Code M8 bàn giao dần cho AI theo B7, hạn gửi danh sách 17:00 18/12.
- MR !1 (W-0653 khoá Alpine) đã gộp 15:24 (`63619bb7`, D-m8-212). Lịch 18:00 và 03:00 tạm dừng (D-lead-158).

## Máy thử

- .99 M8 `d711d38d` từ 01:02 18/12 (pipeline nhanh 237, D-lead-175; trước đó `165c363d` 18:23 qua pipeline 228, D-m8-213). Kiểm đạt: health 200, 4 container cùng thẻ, restart 0, không lỗi, `REAL_CUSTOMER_CALL_ALLOWED=NO`. Đơn thử MOCK CHƯA CHẠY: hồ sơ thử nội bộ không có đường MOCK riêng. Lệnh gọi đơn thử 623 không quay (số ngoài danh sách thí điểm), kiểm lại 08:10.
- YC-M8-002 · Đã gửi AI lúc 22:04. Việc 1 giữ trần (D-m8-215). Việc 2 hoãn (D-m8-217): công ty chưa có số MobiFone để thử, chờ giấy tên định danh khoảng 4–5 ngày rồi ký Viettel/VNPT; lúc đó Toàn chạy `~/m8_them_so.py` trên .99. Việc 3 xong.
- .64 ghi gần nhất `8060f491`. Chứng chỉ ARI V55 tới 08/03/2027.

## Đang dở và đường găng

- **V62** · Phần M8 xong: W-0651, verifier ĐẠT, hợp đồng draft.54 R6 `597531f6…`, đã báo m34 ghim lại (M3 `dev` còn R5 `83fb6d5b…`). Bản nháp Giờ Vàng bản 3 trên .99 đã sửa theo mẫu mới 17/12 21:5x (Kiểm hợp lệ, mô phỏng đúng), chưa gửi duyệt. Còn chờ chú duyệt bốn tệp luật (m8.176).
- **Chuỗi lẫn rồi hết chuông** · Tệp dở của Codex trên checkout: `HasNoAnswerProof` không coi là bằng chứng không nghe khi chuỗi có cuộc người nghe mà cuộc cuối hết chuông. Việc này nằm đầu danh sách B7: làm xong test rồi commit lên `main`, đẩy .66.
- **Báo quà V78/V76/V77** · Bank 531 đoạn đã duyệt và chép lên .99, chỗ chỉ đọc. Chuyển bank và bật cờ sau khi chú duyệt luật báo quà. Còn nợ nhẹ ARI: `failed` trước HangupRequest.
- **V53** · M8 và CDR .64 khớp 2/2. Chờ Toàn so hai dòng bảng kê MobiFone theo [phiếu](ra-soat/2026-12-17-v53-cdr/phieu-so-bang-ke-mobifone.md) (không vào git).
- **M8-080** · Cổng hợp đồng WARN còn 4 cảnh báo `IVR_NOTICE_DELIVERED` so với .50/.52 (D-m8-198).
- **K99/E99 · V57/V13/V59, V54, V26** · Chờ đúng cặp M3–M8 trên .99 và Toàn ngồi máy.
- **V82 nhiều nhà mạng** · Phần M8 đã chạy trên .99, chia tuyến tắt. Viettel và VNPT chờ cấu hình từ nhà mạng.

## Cần Toàn

- Phiên tối Giờ Vàng: giữ hai cuộc gọi lại cách 90 giây trong khung 20:00–21:00 như mẫu, hay mỗi khung một cuộc.
- V53: điền phiếu so bảng kê MobiFone.
- B7: duyệt danh sách bàn giao và gửi chú trước 17:00 18/12.
