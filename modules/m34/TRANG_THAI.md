# Trạng thái — m34

Mốc: 02/12/2026 13:3x (+07) · **D-m34-108 (D-lead-060): chỉ Phúc ghi .99 cho repo bán hàng; phiên m34 CHỈ ĐỌC .99** · Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md)
· BP: **`gitlab/dev` = `gitlab/toandeptrai` = local = `bcf1f86b2`** (03/12 09:2x "đồng bộ dev", gộp dev015 của Tài + nhánh chú Dũng M4; có V69, V57, IP be, nợ giữ hàng + nợ nhẹ `df6e59708`); trước đó 02/12 13:5x: V58 `c1f9778cf`, V59 `620fb3bab`, V54+V56 `99642a49e`, V60+V55 `7e180a81e`, nợ verifier `f92f88c1f`. Migration cao nhất V448, số trống kế **V449**; thang hở V422–V429, V431 (V45).
· **02/12 chiều:** cổng giữ hàng (V52, M3-240, M3-242) verifier độc lập ĐẠT, đột biến 5/5; NT-99 sửa cho bản tối thiểu 08/12 (V61, V62); cảnh báo `canh-bao.sh` báo hàng chờ nhân viên + email Toàn/Phúc (Phúc cài trên .99); giới hạn tần suất 5 đường công khai; gitleaks bấm tay. Sheet M3-240…246 Hoàn thành. Mở mới: V69.
· **.99 chạy `2890157ac`** (Phúc lên 01/12 09:42, Flyway tới V436 không lỗi, be/fe khoẻ, sao lưu CSDL trước; pipeline Phúc chỉ giữ kiem-migration, kiem-tra-khuon, build-images). Bản này chứa `aef4c27e5` + `5a5bc08dc` (N6, N3, V22, V40). **V19 đọc lại cờ 10:24 (D-m34-145, ssh chỉ đọc): khớp** — nối IVR + `M8_RULES`, OTP giả tắt, seed tắt + lớp demo gỡ, tồn thử, VNPAY + 3 hãng sandbox, chat AI, `OTP_TEST_PHONES` khớp băm; `AI_CHANNEL_ADAPTER_MODE=DEV` (thước T2 chốt sau, D-m34-146); lệch `AUTH_COOKIE_SECURE=false`, cron cảnh báo chưa cài. 14:0x đọc thêm: `M4_LLM_COMPOSE_ENABLED=false`, giữ hàng M2 tắt. Log `ra-soat/evidence/2026-12-01-v19-doc-99.log`.
· Đẩy CHỈ lên GitLab, GitHub nhận qua gương (D-m34-117). CI: KHÔNG tự chạy khi đẩy hay merge request; chỉ Phúc bấm tay (D-m34-143/144, `b26bbcc16` 14:5x; `gitlab/dev` = `gitlab/toandeptrai` = `5a5bc08dc` 20:0x; sóng chiều `wp/SONG-3011-CHIEU.md`: RECALL-NO `4b66bd7aa`, V40 `b7e90136f`, KHOI-DONG `12200f4a4`, V22-T3 `ccdb55332`, V22-T1 `dba56b590`, gộp dev M3-069 của Phúc). Bộ đủ 01/12 00:29 trên `5a5bc08dc`: BE 74 hỏng / 8 lớp, FE 7 / 4 tệp, build ĐẠT, KHÔNG ca nào ở vùng m34 sửa (`ra-soat/2026-12-01-bo-du-do.md`); mới: V44 chat web nới chặn an toàn (Tài), V45 thang migration hở V430 (Phúc). 14:49 Phúc bấm tay pipeline #3131208991 trên `dev` `b26bbcc16` (có N6; `23d1d336c` chỉ thêm mã huỷ dự phòng + test).
Sẵn sàng: **46%** (chấm lại 01/12 19:5x, `/ke-hoach`, [SAN_SANG.md](SAN_SANG.md); #8 AI 50 → 40 vì test an toàn đỏ) · Chạy thật: ĐỎ; mốc m34: nghiệm thu bản tối thiểu 08/12 (D-m34-160) · Sóng 1 đề xuất: LUOT-99-B (Phúc), TAI-AN-TOAN, TAI-TIEN-SHIP, PHUC-LOI, VAN-HANH-2.

## Xong 30/11
- V10 ghim draft.52 + test quyền IVR (09:21) · V24 sổ chung luật gọi (hàng M3-07) · V41 đóng 15 phiếu cũ · V42a ca đỏ kiến trúc CI.
- V21 nợ luật gọi: N6 (khách bấm 1, kiểm hàng chưa trả lời ⇒ chờ nhân viên, không huỷ; verifier độc lập ĐẠT, đột biến 4/4) + N3 (cảnh báo trần 0 trên màn Điều kiện gửi đơn); N2 giữ luật 24 giờ T-781 làm mặc định (D-lead-066). Phiếu [wp/V21-NO-LUAT-GOI.md](wp/V21-NO-LUAT-GOI.md). Sheet M3-229, M3-230, M3-231.
- Sau gộp dev 14:0x chạy lại: chặn an toàn Page 387/387, M4 turn service 268/268, ranh giới module 15/15, OpenAPI điều kiện gửi đơn 2/2.
- D-m34-143 CI chỉ Phúc chạy: tin đã gửi 10:5x; Phúc sửa một phần (`342adc7dc`). 14:47 Toàn "tắt đi" → D-m34-144: m34 huỷ 2 pipeline, tắt hẳn tự chạy (`b26bbcc16`).

## Chờ người khác
- **V13 lên bản + cờ XONG 01/12**, V19 XONG 10:24. Mở: **V15** Toàn đặt 2 đơn COD thử (m8 kiểm), V16 NT-99 (A2 ĐẠT), V17 sau V15, V23 màn quản trị IVR. Phúc còn: cron cảnh báo, `AUTH_COOKIE_SECURE=true`, khoá tài khoản mẫu.
- V25 Tài bật AI trên M5 (.98) cho M4 trả lời Page · V42 Phúc: 3 ca đỏ CI còn lại · Phúc: V31 giữ hàng tới khi có kết quả, V46 mật khẩu 8 ký tự · Tài: V34 phí nội bộ dự phòng, V35, V44.

## Toàn đã chốt 01/12 14:10 (V38 XONG, D-m34-146…156)
- T2 cho cổng chặn an toàn Page (M4-035 Hoàn thành) · mật khẩu tối thiểu 8 (khách + mật khẩu tạm nhân viên) · 183 tệp E2E là lệnh Toàn · V412 không kiểm hồi tố · công nhận hạn Sheet mới · mọi hãng lỗi thì rơi về phí nội bộ · OWN-456 dùng trong dev/test, Chú duyệt 19 câu trước khách thật · **m8.164: bỏ mốc 48 giờ giữ hàng, giữ tới khi có kết quả (thay D-m34-111)** · m34.135 không sửa · V37 rà ngay task Phúc/Tài · NK-b mở cùng V26.
- **V37 rà xong 16:04** (`ra-soat/2026-12-01-phuc-tai.md`, Sheet 51/51 verified): Phúc 22 → Đạt 11 / Cần sửa 11 (chờ sửa 32); Tài M3 13 Đạt; Tài M4 16 → Đạt 10 / Cần sửa 6. Tin gộp Phúc + Tài `ra-soat/2026-12-01-phuc-tai-tin-nhan-nhap.md` CHƯA GỬI.

## Toàn đã chốt 01/12 tối
- 21:05 m12.275 A: sửa M12 (D-m34-157) · 21:06 m34.167–169 theo đề xuất (D-m34-159…161), 21:12 m34.166 "theo ý phúc, gỡ là đúng" (D-m34-162 thay D-m34-158: M3-226 nguyên trạng); 4 chỗ Phúc tự chốt giữ cho dev/test, vào CONG-NH-2; **nghiệm thu bản tối thiểu 08/12**; cảnh báo qua email Toàn + Phúc. Không còn câu chờ Toàn. Mã câu mới nhất m34.169.

- 02/12 08:24 m34.170–175 (D-m34-163…168): sửa tiêu đề hàng chờ (V67), E04/E09 không áp dụng bản tối thiểu, NT-99 chạy phần được 03/12, giá web cũ 4 TPCN, Phúc kéo sao lưu M3 về máy Phúc, trần giữ hàng theo D-m12-168 (lưới 7 ngày; V31 = WP-48H §3). Tổng hợp + tin Phúc: `ra-soat/2026-12-02-tong-hop-cho-toan.md`. Mã câu mới nhất m34.175.
## Luật gọi + nối M3 → M8
- Mã M3-02…06 trên .99 từ 27/11, bật 28/11 14:24. Cổng Nguy hiểm 27/11 ĐẠT sau T2 `776ab3a8f` (chưa lên .99, chờ V13). Sổ chung `modules/lead/wp/theo-doi-luat-goi.md`.
- Nợ dời sau 30/11: N1/N4 (điều kiện gửi đơn đang tắt), N5, N7, gọi lại `LOCAL_CALLER_RESTRICTED`, đua lúc `settle`, 3 nợ nhẹ verifier N6.
- Nghiệm thu 15/11: E01, E02, E03, E05, E06-A/B, E10 ĐẠT. Hướng dẫn kiểm trên .99: `wp/GOI-LENH-NOI-M8-THAT.md`.

## M4
- D-m34-136/137/138/141 (28/11): chat AI web hiện; M4 trên Page qua M5; chặn an toàn Page vòng 10 thước T2 ĐẠT, Toàn chốt T2 01/12 (D-m34-146). Chế độ trả lời Page trên .99 = `DEV`; Page chỉ trả lời khi Tài bật phía .98 (V25).
- Nhánh M4 chú Dũng (chăm sóc khách quay lại, liên kết Messenger, nháp đơn Messenger) đã vào dev qua Phúc 30/11; m34 không rà phần này (Phúc rà, D-lead-054), chỉ chạy lại test chặn an toàn của mình: xanh.

## Nối M12 ↔ M3 trên .99
- XONG 17/11. M3 hỏi tồn 13.661 lượt/48 giờ, đều 200 "chưa có tồn"; giữ/nhả + webhook tắt (D-m12-145).

## NK-b
- Phiếu `wp/SUA-SAU-RA-SOAT-NKB.md` (V27): tạm dừng tới khi Toàn lệnh.

## Phúc / Tài
- Rà báo cáo tuần 14/11–29/11 (`C:\Projects\bao-cao-tuan\2026-11-14_2026-11-29\…-ra-soat.md`): Phúc M3 14/22 khớp; Tài M3 16/24; Tài M4 17/21. Không ai nộp bản 22–29/11.

## Quyết định gần nhất (chi tiết `QUYET_DINH.md`)
- D-m34-136 mở hết 30/11 · 137 M4 trên Page · 138 m34 vá đường Page · 139 không tắt nối, làm EMAIL-STAFF · 140 số thử · 141 Page ưu tiên an toàn · 142 tệp việc còn lại · 143 CI chỉ Phúc chạy · 144 tắt hẳn CI tự chạy (m34 sửa tệp CI).
