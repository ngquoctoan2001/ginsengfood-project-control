# Kiểm chéo tuần 14/11–29/11/2026 (cho báo cáo tổng hợp gửi Chú)

Phiên lead, 29/11 ~22:5x, một auditor chỉ đọc; fetch 29/11 22:48. Đầu vào: báo cáo Toàn (chốt 29/11 ~21:50), Phúc M3 bán hàng (28/11 15:50), Tài gộp M3/M4/M5/M6 (28/11 ~13:00).
Nhánh chung không có commit sau 29/11 21:50. Đầu: M7 `2aec477f` · BP `dev` `96322590c`, `dev015` `bf2faebe7` · ops-core `d9bc85b2b` · ivr `b03160b7` · module5 `c6d10a43`.

## (a) Commit sau giờ chốt báo cáo

| Báo cáo · câu | Commit | Tác động |
|---|---|---|
| Phúc: khách chỉ có mã email lỗi khi bật nối M8, chờ Toàn (câu 4) | `19e984c6a`, `b92d17034` 28/11 17:15 Toàn | Đã sửa trong mã (phương án b), chưa lên .99 |
| Phúc: Toàn mở M4 trả lời Page (đang làm) | `2abed352d`…`96322590c` 15:57–19:06 Toàn | Làm thêm, kết luận không đổi |
| Tài: OTP email chưa đặt được, "anh Phúc sửa" | `19e984c6a` Toàn | Sai một phần: Toàn đã sửa, còn chờ Phúc lên bản |
| Tài: kiểm tự động trên Page thử ~75% | module5 `a5d57728` 28/11 13:10 (PR #198) | Đã gộp sau giờ chốt 10 phút |
| Tài (không nhắc): M5 mở cho M4 trả lời tin riêng | `aa0b50f0` (PR #199, cờ tắt), `c6d10a43` (PR #200, đóng 7 ca lọt) | Thêm việc xong, cờ tắt |
| Tài: bot soạn câu tự nhiên, sửa lần 7 | `dev015` `15d8a1d7b` (cờ tắt), `61fcc513a` | Tiến thêm, chưa vào `dev` |
| Tài: trả lời đúng món, vẫn lỗi thì tắt | `dev015` `dad19d2ec` (tắt câu một món), `bf2faebe7` 29/11 05:22 | Đã tắt như dự phòng; chưa vào `dev` |
| Tài: 28–30/11 gộp 3 việc chat vào bản chung | `dev015` hơn `dev` 49 commit | Chưa xong tới 22:48 29/11 |
| Ngoài nhánh chung | chú Dũng module5 `f5ae035a` 29/11 08:42; BP nhánh `chudung/m4-28112026-…` | Chưa gộp, không báo cáo nào nhắc |

## (b) Chỗ nối liên module

| Chỗ nối | Kết luận | Bằng chứng |
|---|---|---|
| M3 → M8 hợp đồng | Khớp | BP `IvrContractPinTest.java:25` ghim draft.51; ivr lên draft.52 (`36a28a55`); BP đọc báo quay số (`IvrDialEvidenceQueryAdapter.java:53`) |
| M3 → M8 OTP email | Ba báo cáo nói ba lớp, không ngược; lệch người sửa (Tài ghi Phúc, thực tế Toàn) và mã lỗi (Phúc 422, commit 409) | `OrderIvrCheckoutBridge.java:68,81`: COD khách chỉ có email → nhân viên gọi, không gửi M8; khách mới thật chưa được gọi tự động tới khi có SMS thương hiệu |
| Bản M3 trên .99 | Lệch, Phúc sai | `4e5d26aee` lên 27/11 19:15 (Toàn, ngoại lệ D-m34-120), không phải 15:09 |
| M5 → M4 | Mã hai phía khớp; chạy thật chưa kiểm chứng; Tài không nhắc | M5 `http-m4-advisor.ts:95` ↔ BP `ChannelAdviseController.java:54,102`; cờ BP BLOCKED (`07f9a9903`), cờ M5 PR #199; hợp đồng chỉ ở module5 docs |
| M3 ↔ M1–M2 | Khớp (13.661 lượt chưa kiểm chứng) | ops-core ghim `a57a11f` (`e98aa9458`); BP ghim `a3b4bbf` (trễ 95 commit); mã giữ/nhả có, chưa chạy |
| M3 → M6 | **Lệch** | M6 `track.py:32` chỉ nhận sự kiện duyệt web; `order_verified.py:35` "Not wired"; `dashboard.py:45` "chưa có nguồn doanh thu M3"; M3 không phát sự kiện doanh thu (hợp đồng có ở `asyncapi/business-platform-events.v1.yaml:138`) |
| M5 đọc trạng thái đơn M3 | Mã khớp; chưa chạy thật | M5 `http-m3-order-state-reader.ts:150` ↔ BP `OrderChannelStateController.java:38,57`; hai cờ tắt; hợp đồng v1 nháp ở nhánh contracts `2d6807d` |
| VNPAY | Hai báo cáo lệch; chưa kiểm chứng | Phúc: đơn 600 PAID 08:49 27/11, sau mở đủ địa chỉ 13:36 chưa thử; Tài: thành công ~14:00 |
| GHN/VTP/SPX | Khớp phần mã; số phí chưa kiểm chứng | Ba bộ nối ở `dev`; SPX dùng địa chỉ thay thế (`80257c1b5`), trỏ máy thử hãng |

## Đã áp vào bản gửi Chú

1. OTP email: một câu gộp (email chạy từ 26/11; đơn COD khách mới bị chặn 28/11; Toàn sửa trong code, chờ Phúc lên 30/11; khách mới thật chưa được gọi tự động tới khi có SMS thương hiệu).
2. M6: phía nhận xong (chưa cài); bán hàng chưa phát sự kiện đơn, doanh thu theo chiến dịch mới thử bằng dữ liệu giả.
3. Thêm việc xong sau giờ chốt của Tài (kiểm tự động Page thử; M5 cho M4 trả lời tin riêng, cờ tắt); ba việc chat còn ở nhánh Tài.
4. VNPAY: ghi "đơn thử thanh toán thành công 27/11", không ghi giờ.
5. Bỏ qua trong bản gửi Chú: repo hợp đồng chung dừng 16/11; hợp đồng M3–M8, M5–M4, M5 đọc đơn M3 nằm rải ở repo module; M3 còn ghim hợp đồng kho cũ.
