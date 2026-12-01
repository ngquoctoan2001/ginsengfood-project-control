# Trạng thái — m34

Mốc: 01/12/2026 00:3x (+07) · **D-m34-108 (D-lead-060): chỉ Phúc ghi .99 cho repo bán hàng; phiên m34 CHỈ ĐỌC .99** · Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md)
· BP: `gitlab/dev` = `gitlab/toandeptrai` = local `toandeptrai` = `aef4c27e5` (30/11 14:06). Gồm: gộp dev `5fd5f11ca` (`0331d7f71`: nhánh M4/M9 chú Dũng `dev015` do Phúc gộp, migration V417–V421, CI .63 `342adc7dc`) · V21 `af0e68d16` (N6) + `d7fd5e4fe` (N3) · V42a `07444a542` · trước đó `34c192fb7` (ghim draft.52 `bcf862b5b`, quyền IVR `c557596c1`), `da44d94b1` (SO-THU, EMAIL-STAFF, chặn an toàn Page). Migration cao nhất V421: lần sau lấy từ V422.
· `gitlab/toandeptrai` được đẩy tới `af0e68d16` trong khoảng 12:31–13:52 không phải từ phiên này (ghi SHA, không coi là bất thường).
· .99 vẫn chạy ảnh `4e5d26ae` (27/11), nối M3 → M8 + `M8_RULES` bật từ 28/11 14:24 (m8 đọc 30/11 09:10). Bản mới chờ Phúc (V13).
· Đẩy CHỈ lên GitLab, GitHub nhận qua gương (D-m34-117). CI: KHÔNG tự chạy khi đẩy hay merge request; chỉ Phúc bấm tay (D-m34-143/144, `b26bbcc16` 14:5x; `gitlab/dev` = `gitlab/toandeptrai` = `5a5bc08dc` 20:0x; sóng chiều `wp/SONG-3011-CHIEU.md`: RECALL-NO `4b66bd7aa`, V40 `b7e90136f`, KHOI-DONG `12200f4a4`, V22-T3 `ccdb55332`, V22-T1 `dba56b590`, gộp dev M3-069 của Phúc). Bộ đủ 01/12 00:29 trên `5a5bc08dc`: BE 74 hỏng / 8 lớp, FE 7 / 4 tệp, build ĐẠT, KHÔNG ca nào ở vùng m34 sửa (`ra-soat/2026-12-01-bo-du-do.md`); mới: V44 chat web nới chặn an toàn (Tài), V45 thang migration hở V430 (Phúc). 14:49 Phúc bấm tay pipeline #3131208991 trên `dev` `b26bbcc16` (có N6; `23d1d336c` chỉ thêm mã huỷ dự phòng + test).
Sẵn sàng: **47%** (chấm 27/11 19:4x, [SAN_SANG.md](SAN_SANG.md)) · 30/11: mở hết (D-m34-136), lỗi gặp thì sửa.

## Xong 30/11
- V10 ghim draft.52 + test quyền IVR (09:21) · V24 sổ chung luật gọi (hàng M3-07) · V41 đóng 15 phiếu cũ · V42a ca đỏ kiến trúc CI.
- V21 nợ luật gọi: N6 (khách bấm 1, kiểm hàng chưa trả lời ⇒ chờ nhân viên, không huỷ; verifier độc lập ĐẠT, đột biến 4/4) + N3 (cảnh báo trần 0 trên màn Điều kiện gửi đơn); N2 giữ luật 24 giờ T-781 làm mặc định (D-lead-066). Phiếu [wp/V21-NO-LUAT-GOI.md](wp/V21-NO-LUAT-GOI.md). Sheet M3-229, M3-230, M3-231.
- Sau gộp dev 14:0x chạy lại: chặn an toàn Page 387/387, M4 turn service 268/268, ranh giới module 15/15, OpenAPI điều kiện gửi đơn 2/2.
- D-m34-143 CI chỉ Phúc chạy: tin đã gửi 10:5x; Phúc sửa một phần (`342adc7dc`). 14:47 Toàn "tắt đi" → D-m34-144: m34 huỷ 2 pipeline, tắt hẳn tự chạy (`b26bbcc16`).

## Chờ người khác
- **V13** Phúc lên `aef4c27e5` trên .99 + dòng `OTP_TEST_PHONES` (gửi riêng, `ra-soat/so-thu-rieng/`, gitignored), giữ nối + `M8_RULES`. Bản này có M4 chú Dũng (V417–V421; bộ gửi chăm sóc tắt mặc định, cờ `ai.care-notices.enabled`). Sau V13: V15 hai đơn thử, V16 NT-99, V17 bộ tình huống, V19 đọc lại cờ, V23 xem màn quản trị IVR.
- V25 Tài bật AI trên M5 (.98) cho M4 trả lời Page · V42 Phúc: 3 ca đỏ CI còn lại · V30 Phúc: migration điểm theo hạng lấy số ≥ V422.

## Cần Toàn quyết (V38)
- m34.157 thước cổng chặn an toàn Page (đề xuất T2) · mật khẩu 4 ký tự · xoá 183 tệp test đầu-cuối · V412 cổng hồi tố · hạn Sheet quá 30/11 · dự phòng phí nội bộ · OWN-456 · m8.164. Thứ tự gộp nhánh chú Dũng / `dev015`: hết cần, Phúc đã gộp vào dev 30/11.
- m34.135 (LEGACY_V4, chưa gấp): huỷ đơn giữ vì lỗi kỹ thuật ở chế độ cũ vẫn tính vào khách; đề xuất giữ LEGACY, sửa sau.
- V37 `/ra-soat` 81 task M3 + 4 M4: Toàn chọn lúc chạy.

## Luật gọi + nối M3 → M8
- Mã M3-02…06 trên .99 từ 27/11, bật 28/11 14:24. Cổng Nguy hiểm 27/11 ĐẠT sau T2 `776ab3a8f` (chưa lên .99, chờ V13). Sổ chung `modules/lead/wp/theo-doi-luat-goi.md`.
- Nợ dời sau 30/11: N1/N4 (điều kiện gửi đơn đang tắt), N5, N7, gọi lại `LOCAL_CALLER_RESTRICTED`, đua lúc `settle`, 3 nợ nhẹ verifier N6.
- Nghiệm thu 15/11: E01, E02, E03, E05, E06-A/B, E10 ĐẠT. Hướng dẫn kiểm trên .99: `wp/GOI-LENH-NOI-M8-THAT.md`.

## M4
- D-m34-136/137/138/141 (28/11): chat AI web hiện; M4 trên Page qua M5; chặn an toàn Page vòng 10 thước T2 ĐẠT. Chế độ trả lời Page trên .99 để trống (BLOCKED) tới khi chốt thước (V38) và Tài bật phía .98 (V25).
- Nhánh M4 chú Dũng (chăm sóc khách quay lại, liên kết Messenger, nháp đơn Messenger) đã vào dev qua Phúc 30/11; m34 không rà phần này (Phúc rà, D-lead-054), chỉ chạy lại test chặn an toàn của mình: xanh.

## Nối M12 ↔ M3 trên .99
- XONG 17/11. M3 hỏi tồn 13.661 lượt/48 giờ, đều 200 "chưa có tồn"; giữ/nhả + webhook tắt (D-m12-145).

## NK-b
- Phiếu `wp/SUA-SAU-RA-SOAT-NKB.md` (V27): tạm dừng tới khi Toàn lệnh.

## Phúc / Tài
- Rà báo cáo tuần 14/11–29/11 (`C:\Projects\bao-cao-tuan\2026-11-14_2026-11-29\…-ra-soat.md`): Phúc M3 14/22 khớp; Tài M3 16/24; Tài M4 17/21. Không ai nộp bản 22–29/11.

## Quyết định gần nhất (chi tiết `QUYET_DINH.md`)
- D-m34-136 mở hết 30/11 · 137 M4 trên Page · 138 m34 vá đường Page · 139 không tắt nối, làm EMAIL-STAFF · 140 số thử · 141 Page ưu tiên an toàn · 142 tệp việc còn lại · 143 CI chỉ Phúc chạy · 144 tắt hẳn CI tự chạy (m34 sửa tệp CI).
