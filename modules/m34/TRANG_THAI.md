# Trạng thái — m34

Mốc: **07/12/2026 10:0x (+07)** · Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md) (cập nhật cuối 03/12) · Phiên chỉ đọc .99 (D-lead-060).
· BP: **`gitlab/dev` = `origin/dev` = `ad3c7a68e`** (07/12 02:01, Tài gộp dev015); `dev015` `8a560d8b8`, `PhucApu` `de1f7ae1d` đều đã trong dev. Migration cao nhất trên dev **V465** (V456–V459, V464 trống).
· **`toandeptrai` = `gitlab/toandeptrai` = `72fe06840`** (05/12 14:14, Codex của Toàn, 87 tệp: đơn phân phối M3, M4 nhắc mua lại + số liệu ngày, M9; thuộc kế hoạch PH-01…07 của m12): **trước dev 1, sau dev 25 commit**. Thử gộp (`merge-tree`): 8 tệp xung đột (M4 `M4CareNoticeDelivery`, `OpsCoreWebhookEventRouting/Processor`, `OrderRecallStopScanJdbcRepository`, `application.yml`, 3 test) + submodule hợp đồng (lấy `1216e0659`, con cháu của `be9cb2125` trên dev). **V456–V458 của `72fe06840` phải đổi lên V466–V468** (dev đã V465, Flyway out-of-order false). Tài báo dùng V456 → V469+.
· Checkout `toandeptrai` sạch trừ 2 tệp nhật ký tuần (`nguyen-phat-tai.md`, `nguyen-quoc-toan.md`); không khoá tệp nào.
· **.99 M3 `d8fdd64b3`** (Flyway V455, ghim hợp đồng cũ `a3b4bbf84`, có nền YDH chưa bật; theo phiên lead 07:43). M8 `9138ebf6`, M12 `df6cbf04c`.
Sẵn sàng: **46%** (chấm 01/12, chưa chấm lại) · Chạy thật: ĐỎ · Mốc: nghiệm thu bản tối thiểu **08/12** (D-m34-160), còn 1 ngày: ĐỎ (Phúc dời lên .99 09/12, giữ hàng thật 10/12 theo báo cáo tổng hợp 05/12).

## Thay đổi từ 05/12 13:4x
- dev +25 commit: chú Dũng 6 (M3 giữ bán lô sạch khi thu hồi lô khác, khoá tạo vận đơn đúng đơn, thông báo thu hồi theo lô M3+M4, tên quyền tiếng Việt; M4 Messenger mua tiếp; M9 voucher) **gộp qua `dev015` của Tài** (vá B19/B19b), không qua Phúc như D-lead-054.
- Tài: YDH a2/a3 (`3ebe1554f`, `962288bb9`, `dcab1e3d8`, `87cdf4278`), sửa chat báo giá món, chuyển CSKH đường thật, luật M4-A + YDH (người duyệt = Toàn, `f61847ef1`). **0 commit SePay/QR**: mã SePay còn ở 78 tệp → G-030 quá hạn 06/12.
- Phúc: `a999909bf` M3-025 nối kho M12 (cổng kho, chặn bán, giữ hàng, huỷ đơn, cảnh báo; V460–V463) vào dev 05/12 15:23; G-017/G-018 (huỷ sau xác nhận, đăng nhập + mật khẩu 8, hạn 06/12) chưa thấy commit.
- Ghi YDH vào phạm vi rà của Tài (`PHIEN.md` `tai-ydh`) và `SAN_SANG.md` (hạng mục 10, không tính %; gói TAI-YDH) theo D-m34-172 / D-lead-070.

## Sheet M3/M4 (đọc 07/12 10:0x)
- M3 269 dòng: Hoàn thành 105, Chờ review 74, Đang làm 55, Chưa bắt đầu 26, Bị chặn 2 (M3-020, M3-165). Quá hạn chưa xong: Phúc 34, Tài 9, **Toàn 34** (phần lớn dòng tháng 11 cũ: WP07–WP11, .60, .99 lần đầu).
- M4 56 dòng: Chờ review 16, Đang làm 7; quá hạn Tài 12.

## Chờ người khác (sổ `modules/lead/viec-giao.md`)
- Phúc: G-003 phần còn lại (lên dev V465, cờ mục A, ghim hợp đồng; .99 mới tới V455), G-006…012, G-017 + G-018 (quá hạn 06/12).
- Tài: G-030 gỡ SePay/QR (quá hạn 06/12); lô hạn 07/12: G-013 SPX, G-020 phí ship, G-021 VNPAY, G-022 hoàn tiền, G-029 lưu bền AI; YDH G-025 (luật, chờ Toàn duyệt), G-026, G-027, G-031, G-032, G-033 (06–07/12).
- Toàn: V15 đơn bấm 1 trọn vòng, V16 NT-99, V23 màn quản trị IVR (sau lượt .99); duyệt luật YDH + M4-A.

## Luật gọi + nối M3 → M8 · M4 · NK-b
- Mã M3 → M8 đủ, cổng giữ hàng verifier ĐẠT 02/12; chờ lượt .99 để chạy E-M8. Nợ dời: N1/N4, N5, N7, gọi lại `LOCAL_CALLER_RESTRICTED`, đua lúc `settle`.
- M4: thước T2 Page (D-m34-146); `M4_LLM_COMPOSE_ENABLED` tắt tới verifier (D-m34-152). Page chỉ trả lời khi Tài bật .98 (V25).
- NK-b (V27): tạm dừng; m12 đã có hợp đồng nhả giữ khi chạm trần, phía nhận M3 là Phúc.

## Phiếu cũ còn ghi ĐANG LÀM (không phải việc dở thật)
`wp/M34-VH-LOG.md`, `M34-VH-OPS.md`, `M3M8-WP0910.md`, `NM3-12b.md`, `NM3-17.md`, `chuyen-may-99.md` (tháng 11) → đóng ở `/cuoi-phien`.

## Câu chờ Toàn
- m34.180 (05/12): gỡ khối by-code cổng 80 cho .98 (M3-191)? A gỡ sau khi đọc log nginx .99 thấy 7 ngày không còn lượt by-code; B giữ. Đề xuất A.
- m34.181 (07/12): `72fe06840` vào dev tối nay (A, đề xuất: theo nhịp D-lead-069, kèm tệp luật `docs/quy-tac` cho phần đơn phân phối/M4 nhắc mua lại, màn chưa dùng tới khi chú duyệt) hay giữ trên `toandeptrai` tới khi chú duyệt (B)?
- m34.182 (07/12): luật YDH (Tài đổi người duyệt thành Toàn): A bạn duyệt rồi chuyển chú (giữ D-m34-172 + §9), m34 tóm 1 trang các câu cần quyết; B bạn duyệt là đủ. Đề xuất A.
- m34.183 (07/12): nghiệm thu bản tối thiểu: A dời 10/12 (sau lượt .99 của Phúc 09/12); B giữ 08/12, chạy phần NT-99 chạy được trên `d8fdd64b3`. Đề xuất A.

## Quyết định gần nhất (chi tiết `QUYET_DINH.md`)
- D-m34-172 YDH trong M3, bỏ SePay · 173 Tài gỡ mã SePay hạn 06/12 · 174 bỏ QR tĩnh, chỉ COD + VNPAY · 175 rà 35 task Toàn · 176 mật khẩu 8 · 177 ca "người già" chờ chú qua luật M4-A.
