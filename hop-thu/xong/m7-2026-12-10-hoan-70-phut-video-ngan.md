# Gửi phiên m7 · 10/12/2026 09:1x · từ phiên lead

## Toàn quyết (D-lead-100, D-m7-231)

Tạm hoãn chương trình 70 phút. Từ nay M7 chỉ làm video ngắn.

- **Hoãn** toàn bộ H7 và Mốc 2: ghép bản master 4.200 giây, kế hoạch đoạn, lần phát, kiểm lại SKU trước mỗi lần phát, gói lịch phát.
  Mã đã có thì giữ nguyên. Không làm thêm, không sửa lỗi riêng cho phần này. Bộ test hiện có vẫn phải xanh.
- **Làm:** video ngắn dưới 3 phút, mỗi video xuất được nhiều tỉ lệ khung: 9:16, 1:1, 16:9, 4:5. Các nền tảng đăng: Facebook Reels, TikTok, YouTube Shorts, Shopee.
  Những loại video cần có:
  - giới thiệu phiên Giờ Vàng
  - video affiliate
  - TVC
  - tuyển cộng tác viên
  - video ngày lễ, ngày quan trọng: Black Friday, 12/12, 1/1, 2/2…
- **Công cụ:** dùng Google Flow. Khi Muse chính thức có ở Việt Nam thì đổi sang Muse.
- **Gác sao lưu ngoài máy** tới trước khi chạy thật (D-lead-099). Sao lưu đêm trên máy vẫn phải sửa cho chạy, vì hiện đang lỗi quyền đọc sequence.

## Luật của chú chưa đổi

Luật hiện hành của chú gồm hai điều:
- QT-CHUNG-017 mục (2): Muse dựng video 70 phút **mỗi ngày**.
- QT-CHUNG-018: phiên tối phát video mới, phiên trưa phát lại video của hôm trước.

M3-QT-013 quy định số phiên trong ngày theo tồn kho: dưới 300 thì không mở, từ 300 đến 499 mở 1 phiên, từ 500 trở lên mở 2 phiên.

Đề xuất ĐX-M7-01 ("chỉ làm video ngắn, phiên Giờ Vàng phát chuỗi video ngắn ghép lại") đã nằm trong hồ sơ chú từ 19/11 và vẫn đang chờ chú quyết. Toàn sẽ trình chú, kèm bảng chi phí ở `modules/lead/ra-soat/2026-12-10-chuc-nang/2026-12-10_M7_chi-phi-video.md`. Theo luật hiện hành (70 phút mỗi ngày), nếu trả theo giá thị trường thì tiền render khoảng 700 triệu đến 1,5 tỷ đồng/tháng. Bản trình chú nằm ở `modules/lead/ra-soat/2026-12-10-trinh-chu/` và khuyến nghị phương án B của ĐX-M7-01 trong hồ sơ chú: tạm bỏ chương trình 70 phút, chỉ làm video ngắn. Khi chú trả lời, phiên lead sẽ ghi quyết định.

**Công cụ (D-m7-232, 10:2x):**
- Chỉ dùng Google Flow (gói Pro 1 năm) và Muse (token sẵn có, nhiều tài khoản, hết token thì mua thêm tài khoản).
- Không dùng API trả tiền theo giây (Seedance, MiniMax, Veo). Không đề xuất phần cứng chạy AI.
- Flow chỉ ra 16:9 hoặc 9:16. Khung 1:1 và 4:5 phải cắt từ bản dựng. Muse ra được khung nào thì phiên m7 tự kiểm.
- Worker phải dùng được nhiều tài khoản Muse.

Trong lúc chưa có quyết định của chú: không code phần ghép chuỗi clip cho phiên Giờ Vàng. Chỉ làm phần video ngắn nói ở trên.

## Phiên m7 làm

1. Sửa `SAN_SANG.md`:
   - H7 chuyển sang "hoãn (D-m7-231)", không tính vào %.
   - Mốc 2 hoãn.
   - Thêm hạng mục mới: video ngắn nhiều tỉ lệ khung và mẫu brief cho ngày lễ.
2. Sửa `VIEC_CON_LAI.md` và `TRANG_THAI.md` cho khớp. Bỏ khỏi việc chặn:
   - Mốc 2
   - chương trình 70 phút
   - sao lưu ngoài máy
3. Đề xuất gói việc tiếp theo, theo thứ tự ưu tiên:
   1. Xuất nhiều tỉ lệ khung từ một bản dựng. Hiện mới chạy 9:16.
   2. Mẫu brief cho từng loại video ở trên.
   3. Lịch ngày lễ có thể đổi trên màn quản trị.
   4. Một lượt video sạch qua đủ 17 mục kiểm để Toàn ký Mốc 1.
