# Dữ kiện M7 cho báo cáo tuần 30/11–05/12/2026 (phiên m7, 05/12 12:41)

Nguồn: `git log origin/main` repo golden-hour-video (`c16c0b3c`; .63 = `95d7577f`, thiếu 1 commit, không có commit chưa push), nhật ký `modules/m7/nhat-ky/2026-11-30…12-04`, `QUYET_DINH.md` D-m7-203…217, nhật ký tuần trong repo (bản dở trên Windows). Số video chờ duyệt lấy theo sổ 04/12, hôm nay chưa đọc DB.

**Đã làm:** 125 commit (30/11: 19 · 01/12: 51 · 02/12: 16 · 03/12: 37 · 04/12: 1, gồm 66 tệp · 05/12: 1). Push: 01/12 `b7f463a`, 03/12 `1fe2b71`, 04/12 `95d7577`, 05/12 `c16c0b3`.
- 30/11: lượt 14 làm video ngắn bằng Muse chạy trọn 34/34 bước, AUTO_CHECK 17/17. Web Mốc 2: dựng và duyệt bảng sản phẩm `5c0abad`, lượt và báo cáo xu hướng `193ee9e`, ánh xạ keyword–SKU `c29b039`. Ký gói worker `b910bab`.
- 01/12, sóng 1 (8 gói): bảo mật khung T176/T180/T181 `3c55431`, rào dev-idp `1aac332`. Đọc M2/M3 thật qua công tắc http LAN `3efb7c0`. Phần phía M7 của M6, M3, M1 (ký webhook `0a38450`, EP-235 `299a905`, số bán M3 `70f6829`, cổng claim M1 `5299259`), mặc định tắt. Chọn loại và tỉ lệ video `1e4935d` `82619d0`. Video đối thoại nhiều giọng `2a4a51d` `7080deb`. Lớp cấu hình production chạy trên S3 `feb20fa`, kiểm env trước go-live `e19f167`. Diễn tập sao lưu và khôi phục trên máy tạm `c35d1fd`.
- 02/12: tài khoản Muse bị khoá (D-m7-203), clip chuyển sang Google Flow (D-m7-204): hợp đồng, worker, máy chủ, màn cấu hình (`da9b342` `9bcd0a9` `cba8d55` `def3ec3`). Mẫu đối thoại cho Giờ Vàng và Tuyển CTV `2b6ef56`.
- 03/12: 9 lần sửa Flow theo giao diện thật (`972a44c` … `1f7bd7e`) → **video Flow đầu tiên chạy trọn qua M7**, SV-20261203-002 (122,5 giây, ASR 0,91). Toàn góp ý (D-m7-207…216) → 8 gói: ẩn/hiện phụ đề `2f6d012`, mỗi lần chạy mở dự án Flow mới `35c94a1`, cỡ tô cháo thật `0151088`, Claude tạo hàng loạt nhân vật và bối cảnh `96ae36d`, bối cảnh theo kịch bản `ce4874b`, gộp màn Studio `bab731e`, 7 góc bối cảnh `9bfec23`, nút tạo chỉ gửi một lần `38591f4`. 23:25 xong video Flow thứ hai SV-20261203-004 (126,8 giây, ASR 0,95, AUTO_CHECK 17/17, tốn 130 tín dụng).
- 04/12: theo D-m7-217 (cấm bao bì giả, Codex vẽ cả cảnh với sản phẩm thật, tải 720p) có `95d7577`. SV-20261204-002 (18 cảnh): Flow từ chối nội dung ở cảnh 4 và báo "hoạt động bất thường" ở cảnh 11 → dừng hàng Flow. Đã dựng ngoài luồng một bản xem nội bộ 98 giây; trong M7, bước dựng bị chặn vì `CLIP_PRODUCT_REFERENCE_RECEIPT_MISSING` (Sheet M7-260: Bị chặn).
- 05/12: video đang phát không bị gỡ khi một SKU ngừng bán (yêu cầu của chú Dũng, QĐ-11), commit `c16c0b3` (Sheet M7-261: Chờ review; build đạt, 6 ca PostgreSQL và 5 ca kiến trúc đạt).

**Còn lại** (hạn 30/11 đã qua; M7 chưa chạy thật, chỉ có bản nội bộ trên .63 với dữ liệu MẪU): Toàn duyệt 6 video đang chờ, ký Mốc 1, làm UAT đợt 1 và 2 (WP41). Sao lưu thật DB .63 (WP44, chờ m7.309). Cổng cuối (WP47): bộ đủ, verifier vùng Nguy hiểm cho 6 dòng CẦN SỬA và 57 dòng CHỜ. Máy chạy thật và bước lên máy (WP48, phần máy của WP50; Anh Tuấn chưa hẹn ngày). Một video Flow chạy trọn qua M7 mà không phải nạp clip tay. Seed `flow.ui_map` mặc định (C40).

**CHƯA CHẠY:** bộ kiểm đủ (xanh lần cuối 17/11) · verifier cổng 0/57 · UAT đợt 1 và 2 · sao lưu/khôi phục trên DB thật .63 · nối thật M3/M6/M1/IdP (mã có, đang tắt mặc định) · một video Flow 720p chạy trọn qua M7 · `c16c0b3` chưa cài lên .63.

**Kế hoạch tuần 07–12/12:** (1) Ổn định Flow: bước dựng nhận clip có biên nhận ảnh tham chiếu, tự sửa cảnh khi bị từ chối nội dung, gửi chậm lại để tránh cảnh báo bất thường → ra một video 720p chạy trọn qua M7; (2) Toàn duyệt video, ký Mốc 1; (3) chạy bộ đủ ở một SHA cố định, chấm lại mức sẵn sàng (54% chấm 30/11, trước sóng 1, chưa tính việc mất Muse); (4) sao lưu thật khi có trả lời m7.309; (5) cài `c16c0b3` lên .63, ghép U09 với Phúc, Tài.

**Khó khăn → cách giải quyết:**
- Muse khoá tài khoản (02/12) → làm clip bằng Google Flow, dùng tài khoản Pro công ty (D-m7-206); Muse vẫn giữ để chọn trong cấu hình.
- Flow đổi giao diện, hai hình mờ chồng nhau, từ chối nội dung, cảnh báo bất thường → bản đồ giao diện sửa được trên UI (`flow.ui_map`), thêm dòng chẩn đoán, mỗi lần chạy mở dự án mới (còn một hình mờ, chấp nhận ở dev/test, D-m7-208), tạm dừng hàng và dựng cảnh từ ảnh Codex.
- Chưa có máy chạy thật → dùng bản nội bộ .63 (D-m7-181). Ổ .63 đầy 85% (03/12) → dọn ổ.
- Hạn mức tuần của tài khoản Claude trên .63 → gom việc, chạy lần lượt.
