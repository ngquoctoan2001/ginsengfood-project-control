# Trạng thái — m34

Mốc: **05/12/2026 13:4x (+07)** · Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md) (cập nhật cuối 03/12) · Phiên chỉ đọc .99 (D-lead-060).
· BP: **`gitlab/dev` = `gitlab/toandeptrai` = `origin/dev` = `9b25ee6ca`** (05/12 03:58, Tài gộp dev015); `gitlab/PhucApu` `d8fdd64b3`, `gitlab/dev015` `410f7b940` đều đã nằm trong dev. Migration cao nhất trên dev **V455**; V456 đang là tệp chưa commit của phiên Codex (lập kế hoạch đại lý) → số trống kế cho người khác **V457**.
· Checkout `toandeptrai` = `9b25ee6ca` nhưng **bẩn 31 tệp + 6 mới** của các phiên Codex của Toàn đang chạy (khoá `codex/ph03-05-12`, `codex/ph07-05-12`, `codex/toan-g3-m34-20261205`, `@bo-kiem-du` của `codex/toan-g3-m34-db-20261205`): m34 không sửa, không pull, không chạy test trong lúc này.
· **.99 M3 `251c6abe8`** (theo m12 04/12), M12 `d93075b64`. G-003 (Phúc lên bản dev mới tới V455, bật cờ mục A, nâng ghim hợp đồng) hạn 05/12, CHƯA lên.
Sẵn sàng: **46%** (chấm 01/12, chưa chấm lại) · Chạy thật: ĐỎ · Mốc: nghiệm thu bản tối thiểu **08/12** (D-m34-160), còn 3 ngày.

## Thay đổi từ 02/12 (nhật ký 03/12, 04/12)
- 03/12: ba lượt "đồng bộ dev" (`962bcd349`, `bcf1f86b2`, `5a9fd721d`); webhook M12 → M3 chạy thật 12:58 (V72 XONG); chú Dũng duyệt luật giữ hàng 7 ngày gồm phần M3 (ops-core `e205426ce`); D-m34-171 bật mọi cờ test trên .99 (`wp/BAT-CO-99.md`).
- 04/12: Codex đồng bộ dev `c5d1f4956` (giữ sửa callback IVR `e3c3db53a`); m12 nhập kho thật 18 SKU (37.600 hộp, C9 tồn 0) → hộp thư `hop-thu/m34-2026-12-04-m12-18-sku-nhap-kho-xong.md`; m12 gửi hợp đồng nhả giữ khi chạm trần (`hop-thu/m34-2026-12-04-m12-nkb-provider.md`, việc của Phúc).
- 04–05/12 phiên lead ghi D-m34-172…174: YDH làm trong M3 (Tài), bỏ SePay + QR tĩnh, M3 chỉ COD + VNPAY; Tài gỡ mã hạn 06/12 (G-030). Đã sửa `SAN_SANG.md` hạng mục 5.
- Từ 04/12 việc giao Phúc/Tài nằm ở sổ `modules/lead/viec-giao.md` (G-003…G-028), không giao trên Sheet.

## Rà 05/12 (thay số liệu báo cáo tuần 30/11–05/12: chưa ai nộp)
- `/ra-soat` 13:23–13:37 trên `9b25ee6ca`, CHƯA PULL (checkout đang dùng), không chạy test: Phúc 9 → Đạt 3 / Cần sửa 6 (chờ sửa 39; M3-256 rà lại Đạt sau D-m34-176); Tài M3 1 → Cần sửa 1; Tài M4 10 → Đạt 7 / Cần sửa 3. Sheet verified 20/20. Bản rà `ra-soat/2026-12-05-phuc-tai.md`, tin nháp `ra-soat/2026-12-05-phuc-tai-tin-nhan-nhap.md` CHƯA GỬI.
- Chính: Phúc gom 10 commit "đang dở" (825 tệp) vào dev 04/12 + huỷ 5 job test rồi lên .99; luật tiền/nghiệp vụ tự chốt chưa qua chú (M3-255, 237, M4-042, YDH); V44 đổi kỳ vọng test an toàn; M3-257 cấp quyền bằng SQL thẳng DB .99 (→ CONG-NH-2); YDH chưa bật được trên .99 (compose thiếu biến, profile `demo`).

## Rà task của Toàn 05/12 (D-m34-175)
- 35 task (M3 34, M4 1) → Đạt 33 / Cần sửa 2 (M3-112 chờ V17; M3-131 nâng ghim hợp đồng, Phúc làm trong G-003). Sheet verified 35/35 (J theo kết quả). Bản rà `ra-soat/2026-12-05-toan.md`.
- Việc mới: V73 sửa nhẹ (câu ô trần, `waitingLevel`, câu 422), V74 verifier cổng giữ hàng lượt 3 trước V26, V75 đo `X-Forwarded-For` qua Caddy .98, V76 Toàn thu hồi khoá GHCR trên .60 cũ, V77 Toàn ghi nhận bảng ngoại lệ triển khai. CONG-NH-2 thêm: xoá `OTP_TEST_PHONES` trước khách thật, huỷ + hoàn tiền đơn Giờ Vàng đã thu trước V22.

## Chờ người khác
- Phúc: G-003 lượt .99 (hạn 05/12), G-006 tồn thử, G-007 khoá tài khoản mẫu, G-008 quyền hàng chờ, G-009 cảnh báo email, G-010 sao lưu về máy Phúc, G-011 diễn tập công tắc khẩn, G-017 huỷ đơn sau xác nhận (06/12, 0 commit từ 03/12), G-018 đăng nhập + mật khẩu 8 (06/12).
- Tài: G-013 SPX (07/12), G-014 canh AI sau lượt .99, G-020 phí ship rơi về nội bộ (07/12), G-022 hoàn tiền VNPAY sandbox, G-025…027 YDH, G-028 số ca bộ chặn an toàn, G-030 gỡ SePay/QR tĩnh (06/12).
- Toàn: V15 đơn bấm 1 trọn vòng, V16 NT-99, V23 màn quản trị IVR (sau lượt .99).

## Luật gọi + nối M3 → M8 · M4 · NK-b
- Mã M3 → M8 đủ, cổng giữ hàng verifier ĐẠT 02/12; chờ lượt .99 để chạy E-M8. Nợ dời: N1/N4, N5, N7, gọi lại `LOCAL_CALLER_RESTRICTED`, đua lúc `settle`.
- M4: thước T2 Page (D-m34-146); `M4_LLM_COMPOSE_ENABLED` tắt tới verifier (D-m34-152). Page chỉ trả lời khi Tài bật .98 (V25).
- NK-b (V27): tạm dừng; m12 đã có hợp đồng nhả giữ khi chạm trần, phía nhận M3 là Phúc.

## Phiếu cũ còn ghi ĐANG LÀM (không phải việc dở thật)
`wp/M34-VH-LOG.md`, `M34-VH-OPS.md`, `M3M8-WP0910.md`, `NM3-12b.md`, `NM3-17.md`, `chuyen-may-99.md` (tháng 11) → đóng ở `/cuoi-phien`.

## Câu chờ Toàn
- m34.180 (05/12): gỡ khối by-code cổng 80 cho .98 (M3-191), vì M5 đã đi cửa TLS 8446? A gỡ sau khi m34 đọc log nginx .99 thấy 7 ngày không còn lượt by-code qua cổng 80 (m34 sửa `nginx/m34.conf` + test, Phúc lên cùng lượt kế); B giữ. Đề xuất A. Không gỡ thì không sao (khối chỉ GET, chỉ allow .98, cờ mặc định tắt).
- Đã chốt 13:4x: m34.177 A (D-m34-175), m34.178 B (D-m34-176), m34.179 A (D-m34-177).

## Quyết định gần nhất (chi tiết `QUYET_DINH.md`)
- D-m34-169 m34 code phần M3 của WP-48H · 170 M3 gia hạn giữ tới khi kho chốt · 171 bật mọi cờ test trên .99 · 172 YDH trong M3, bỏ SePay · 173 Tài gỡ mã SePay hạn 06/12 · 174 bỏ QR tĩnh, chỉ COD + VNPAY.
