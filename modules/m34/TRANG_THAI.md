# Trạng thái — m34

Mốc: 01/12/2026 14:2x (+07) · **D-m34-108 (D-lead-060): chỉ Phúc ghi .99 cho repo bán hàng; phiên m34 CHỈ ĐỌC .99** · Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md)
· BP: **`gitlab/dev` = `origin/dev` = `gitlab/toandeptrai` = local `toandeptrai` = `01fbf078b`** (01/12 17:3x m34 "đồng bộ dev": V52 + commit bỏ GitNexus `48c87b9c7` của phiên lead + 2 merge đồng bộ; trước đó dev `46f259f29` của Phúc: Giờ Vàng nhận COD + giữ hàng M12 cờ tắt `3a778de7a`, điểm hạng M3-218 V439, kết nối kho M12, M3-178 V432–V436). GitHub `toandeptrai` chờ gương. Migration cao nhất V443, số trống kế **V444**; thang hở V422–V429, V431 (V45).
· **.99 chạy `2890157ac`** (Phúc lên 01/12 09:42, Flyway tới V436 không lỗi, be/fe khoẻ, sao lưu CSDL trước; pipeline Phúc chỉ giữ kiem-migration, kiem-tra-khuon, build-images). Bản này chứa `aef4c27e5` + `5a5bc08dc` (N6, N3, V22, V40). **V19 đọc lại cờ 10:24 (D-m34-145, ssh chỉ đọc): khớp** — nối IVR + `M8_RULES`, OTP giả tắt, seed tắt + lớp demo gỡ, tồn thử, VNPAY + 3 hãng sandbox, chat AI, `OTP_TEST_PHONES` khớp băm; `AI_CHANNEL_ADAPTER_MODE=DEV` (thước T2 chốt sau, D-m34-146); lệch `AUTH_COOKIE_SECURE=false`, cron cảnh báo chưa cài. 14:0x đọc thêm: `M4_LLM_COMPOSE_ENABLED=false`, giữ hàng M2 tắt. Log `ra-soat/evidence/2026-12-01-v19-doc-99.log`.
· Đẩy CHỈ lên GitLab, GitHub nhận qua gương (D-m34-117). CI: KHÔNG tự chạy khi đẩy hay merge request; chỉ Phúc bấm tay (D-m34-143/144, `b26bbcc16` 14:5x; `gitlab/dev` = `gitlab/toandeptrai` = `5a5bc08dc` 20:0x; sóng chiều `wp/SONG-3011-CHIEU.md`: RECALL-NO `4b66bd7aa`, V40 `b7e90136f`, KHOI-DONG `12200f4a4`, V22-T3 `ccdb55332`, V22-T1 `dba56b590`, gộp dev M3-069 của Phúc). Bộ đủ 01/12 00:29 trên `5a5bc08dc`: BE 74 hỏng / 8 lớp, FE 7 / 4 tệp, build ĐẠT, KHÔNG ca nào ở vùng m34 sửa (`ra-soat/2026-12-01-bo-du-do.md`); mới: V44 chat web nới chặn an toàn (Tài), V45 thang migration hở V430 (Phúc). 14:49 Phúc bấm tay pipeline #3131208991 trên `dev` `b26bbcc16` (có N6; `23d1d336c` chỉ thêm mã huỷ dự phòng + test).
Sẵn sàng: **47%** (chấm 27/11 19:4x, [SAN_SANG.md](SAN_SANG.md)) · 30/11: mở hết (D-m34-136), lỗi gặp thì sửa.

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

## Cần Toàn quyết (V47, mới từ rà V37)
- **m34.166** M3-226 Phúc gỡ "chủ hệ thống" không có quyết định: V440 xoá bảng `system_owner_audit_log` + bỏ người duyệt ≠ người đề xuất ở 3 luồng; V441 bỏ ở tín dụng nhà phân phối (tiền). Chưa chạy trên .99 (V436). Đề xuất: giữ bảng nhật ký, giữ hai người duyệt tín dụng NPP, phần còn lại công nhận; Phúc sửa trước lượt .99 kế.
- **m34.167** 4 chỗ Phúc tự chốt vùng Nguy hiểm (V435 tự duyệt gộp hồ sơ khách, V439 điểm đổi voucher lưu thẳng, `115a5a70b` mã email bỏ bắt đổi mật khẩu tạm, M3-238 bỏ OTP người nhận khi đã đăng nhập). Đề xuất: giữ cho dev/test, vào cổng verifier trước khách thật.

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
