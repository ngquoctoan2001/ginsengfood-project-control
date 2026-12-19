# Trạng thái — m8

**18/12/2026** · Trên .99 lúc 17:17 M8 chạy 785fefb8, M3 chạy 426add084. Mã đặt đơn và IVR của M3 trùng 400f5ca65. M8 tại máy có sáu commit tới 043b1b77, chưa đẩy hoặc triển khai. Không gọi thật theo D-m8-221. [Kết quả M8-080, V62, V73](ra-soat/2026-12-18-kiem-m8-080-v62-v73.md) · [Nhật ký](nhat-ky/2026-12-18.md). [Việc còn lại](VIEC_CON_LAI.md) · [Bàn giao B7](2026-12-17_ban-giao-B7-M8.md).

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

- **V62, V73** · Giờ Vàng bản 2 đang áp dụng. Đã so bản 2 với nháp số 3 tại máy, qua 5.184 đầu vào và 18 ca biên. Chờ kiểm trên màn quản trị và thử chéo. M3 trên .99 vẫn thiếu sửa số tự khai của !80. Sáu cặp mới chỉ có 24/7 theo luật cũ 48 giờ, còn thiếu ba ca chính sách tháng 12.
- **Chuỗi lẫn rồi hết chuông** · W-0654 đã sửa tại 6125e162. Cả 430 tổ hợp có kết quả khác trước lần cuối hết chuông đi nhánh đối soát. Cần kiểm cùng lý do và số lượt ở M3. W-0664 đã gắn mã cho hai test này.
- **Báo quà V78/V76/V77** · Đã chuẩn bị 531 đoạn. W-0655 xử lý nghe hết rồi cúp máy. Chưa chuyển bộ âm hoặc mở cờ. V77 còn nhánh failed trước HangupRequest, chỉ xem xét khi có mẫu đúng tình huống theo B7.
- **V53** · M8 và CDR .64 khớp 2/2. Chờ Toàn so hai dòng bảng kê MobiFone theo [phiếu](ra-soat/2026-12-17-v53-cdr/phieu-so-bang-ke-mobifone.md) (không vào git).
- **M8-080** · Bốn cảnh báo trên .50 và .52 hết ở đề xuất draft.55, giữ WARN và cả bốn mốc. Còn chặn tích hợp do M3 chỉ gửi và nhận JSON thường. Cần sửa bộ đọc, kiểm cặp bản, sau đó mới xem xét mở báo quà. Cờ giữ tắt.
- **K99/E99 · V57/V13/V59, V54, V26** · Chờ đúng cặp M3–M8 trên .99 và Toàn ngồi máy.
- **V82 nhiều nhà mạng** · Phần M8 đã chạy trên .99, chia tuyến tắt. Viettel và VNPT chờ cấu hình từ nhà mạng.

- **V31 và V59** · Mô phỏng hai lần đọc khi còn được hủy, sau đó khóa ở trạng thái đã đóng gói vẫn ra CANCELLED. Cần M3 kiểm lại trong giao dịch và thử chéo với Tài. [Các ca đối chứng](ra-soat/2026-12-18-kiem-m8-080-v62-v73.md).
- **V39** · [043b1b77](ra-soat/2026-12-18-v39.md) đã hết lỗi tĩnh. 288 mục chờ bộ kiểm cùng commit.

## Cần Toàn

- Không gấp: khi tiện đăng nhập https://ginsengfood.vn/admin trên Chrome hồ sơ Google công ty (Browser 1) để m8 chạy mô phỏng nháp Giờ Vàng 3 trên bản W-0659 (phiên 09:4x đã hết lúc 11:3x).
- V53: điền phiếu so bảng kê MobiFone.
- B7 · Đã có [bản bàn giao lúc 12:49](../lead/nhat-ky/2026-12-18.md#L69). Cần xác nhận thời điểm nhận mã và người thử chéo.
