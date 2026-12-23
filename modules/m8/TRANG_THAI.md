# Trạng thái — m8

**22/12 13:00** · `main` .66 = `6531de55`, **chưa lên .99**. Lượt nhanh M8 nay tự chạy `deploy_m8_99`, không còn nút ▶ (D-lead-222); chưa chạy thử trên pipeline thật. Toàn tự quyết lúc đưa lên (lead dừng lượt thử vì .63 nặng). Xem [nhật ký 22/12](nhat-ky/2026-12-22.md).

**Đồng bộ `main` M8 ngày 19/12** · GitLab `.66` vẫn ở `785fefb8`. Bản tại máy `043b1b77` đi trước 6 commit, đã qua kiểm trước khi đẩy. QT-CHUNG-083 khóa đẩy thẳng. Chờ Nguyễn Quốc Toàn cho phép tạo nhánh trên `.66` và mở yêu cầu gộp cho AI máy chú. [Nhật ký](nhat-ky/2026-12-19.md#đồng-bộ-main-m8).

**19/12/2026** · Đã sửa [V89 và V73](ra-soat/2026-12-19-v89-v73.md) trên M3 tại máy. Cặp cần kiểm là M3 `e40199ace` và M8 `043b1b77`. Lúc 10:13 trên .99 vẫn là M3 `426add084` và M8 `785fefb8`. Chưa chạy liên thông, chưa đẩy mã hoặc triển khai. [V31, V59 và M8-080 trước đó](ra-soat/2026-12-19-v31-v59-m8-080.md) · [Nhật ký](nhat-ky/2026-12-19.md). [Việc còn lại](VIEC_CON_LAI.md) · [Bàn giao B7](2026-12-17_ban-giao-B7-M8.md).

[CI đầy đủ 270](http://192.168.1.66/ssavigroup/ginsengfood-ivr/-/pipelines/270) thành công trên 785fefb8, đủ tám bước bắt buộc. Ảnh phụ lỗi ở bước cho phép lỗi. W-0663 đã sửa tại máy, chưa kiểm GitLab trên bản mới. Bước triển khai vẫn thủ công.

**Điểm lịch sử 70,25%** theo mốc chấm 07/12. Hồ sơ phát hành ở nấc 0, gọi khách thật còn đỏ. [Bảng sẵn sàng](SAN_SANG.md).

## Quy tắc 3.0 (từ 14:00 17/12, QĐ-128 A)

- D-lead-173 (17/12): không tạo nhánh `toan/*` nữa, làm thẳng trên `main` (M1–M2, M7, M8), quét bí mật rồi đẩy .66 như trước 17/12; `CLAUDE.md`, `THOI_QUEN.md` đã sửa. Kho ivr không còn nhánh `toan/*`. Toàn kiểm thử, giữ hạ tầng và kiểm an toàn kỹ thuật. Code M8 bàn giao dần cho AI theo B7, hạn gửi danh sách 17:00 18/12.
- MR !1 (W-0653 khoá Alpine) đã gộp 15:24 (`63619bb7`, D-m8-212). Lịch 18:00 và 03:00 tạm dừng (D-lead-158).

## Máy thử

- .99 M8 `785fefb8` từ 11:27 18/12 (pipeline nhanh 260; lượt 248 đỏ trivy CVE-2026-124747, sửa W-0661). Kiểm đạt: health 200, 4 container cùng bản, restart 0, log 10 phút 0 lỗi, `REAL_CUSTOMER_CALL_ALLOWED=NO`, trần GLOBAL 5.000/300.000.
- YC-M8-002 · Đã gửi AI lúc 22:04. Việc 1 giữ trần (D-m8-215). Việc 2 hoãn (D-m8-217): công ty chưa có số MobiFone để thử, chờ giấy tên định danh khoảng 4–5 ngày rồi ký Viettel/VNPT; lúc đó Toàn chạy `~/m8_them_so.py` trên .99. Việc 3 xong.
- .64 ghi gần nhất `8060f491`. Chứng chỉ ARI V55 tới 08/03/2027.

## Đang dở và đường găng

- **V89 và V73** · Đã sửa tại máy. Kiểm 286/286 ca máy chủ và 127/127 ca giao diện. [Bằng chứng và điều kiện nâng cấp](ra-soat/2026-12-19-v89-v73.md). Chờ thử chéo trên đúng cặp .99, giữ tắt báo quà.
- **V62, V73** · Giờ Vàng bản 2 đang áp dụng. Đã so bản 2 với nháp số 3 tại máy, qua 5.184 đầu vào và 18 ca biên. Chờ kiểm trên màn quản trị và thử chéo. M3 trên .99 vẫn thiếu sửa số tự khai của !80. Sáu cặp mới chỉ có 24/7 theo luật cũ 48 giờ, còn thiếu ba ca chính sách tháng 12.
- **Chuỗi lẫn rồi hết chuông** · W-0654 đã đối chiếu với M3. 430 đầu vào lẫn chuyển chờ nhân viên. Hai đầu vào đủ bốn lượt hết chuông mới cho hủy. Còn thử chéo trên đúng cặp.
- **Báo quà V78/V76/V77** · Đã chuẩn bị 531 đoạn. W-0655 xử lý nghe hết rồi cúp máy. Chưa chuyển bộ âm hoặc mở cờ. V77 còn nhánh failed trước HangupRequest, chỉ xem xét khi có mẫu đúng tình huống theo B7.
- **V53** · M8 và CDR .64 khớp 2/2. Chờ Toàn so hai dòng bảng kê MobiFone theo [phiếu](ra-soat/2026-12-17-v53-cdr/phieu-so-bang-ke-mobifone.md) (không vào git).
- **M8-080** · Bộ đọc tại máy nhận cả hai kiểu JSON, loại báo quà khỏi đường quyết định đơn. Bốn mốc .50, .52, .53, .54 và callback đều qua WARN. Chờ đúng cặp trên .99 để kiểm liên thông, giữ cờ báo quà tắt.
- **K99/E99 · V57/V13/V59, V54, V26** · Chờ đúng cặp M3–M8 trên .99 và Toàn ngồi máy.
- **V82 nhiều nhà mạng** · Phần M8 đã chạy trên .99, chia tuyến tắt. Viettel và VNPT chờ cấu hình từ nhà mạng.

- **V31 và V59** · Đã sửa và kiểm tại máy tình huống đóng gói trong lúc khách hủy, thu hồi hàng trùng phím 1 và gửi lặp. Còn đối chiếu trên .99 với phiếu giữ, lô và bút toán M12. [Kết quả](ra-soat/2026-12-19-v31-v59-m8-080.md).
- **V39** · [043b1b77](ra-soat/2026-12-18-v39.md) đã hết lỗi tĩnh. 288 mục chờ bộ kiểm cùng commit.

## Cần Toàn

- Không gấp: khi tiện đăng nhập https://ginsengfood.vn/admin trên Chrome hồ sơ Google công ty (Browser 1) để m8 chạy mô phỏng nháp Giờ Vàng 3 trên bản W-0659 (phiên 09:4x đã hết lúc 11:3x).
- V53: điền phiếu so bảng kê MobiFone.
- B7 · Đã có [bản bàn giao lúc 12:49](../lead/nhat-ky/2026-12-18.md#L69). Cần xác nhận thời điểm nhận mã và người thử chéo.
