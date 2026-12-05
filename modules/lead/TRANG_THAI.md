# Trạng thái — lead

Mốc dữ liệu: 04/12/2026 11:3x (+07, thứ Sáu) · `/phien lead` + lượt giao gấp việc Tài · `git_tong_quan --fetch` (mốc lưu 11:08) + bản tin chạy tay 11:07 + 2 auditor rà code Tài.
ops-core `origin/main` = gitlab `1a0816d55` (checkout `da9df69be` +1 chưa push) · BP `origin/dev` `f2be5f630`, `toandeptrai` `c5d1f4956`, `dev015` `3294ff919`, `PhucApu` `251c6abe8`
· M4-PLAN `ebe9da565` · module5 `fcf77ee0` · M7 `1fe2b71d` · ivr `origin/main` `d64f1b08` (+1 chưa push) · contracts `origin/main` `bbf480e` (+1 chưa push) · deploy `225c586`.

## Tình hình

- **Tài (D-lead-070):** Toàn chốt lead.120 B (YDH làm lại theo lời Toàn giao, mọi việc Tài chạy song song nhiều phiên/agent), 121 (Tài gửi luật YDH cho chú Dũng),
  122 (khoá Claude Toàn cấp khi Tài xin). Đã rà code việc trễ (2 auditor, chỉ đọc, test CHƯA CHẠY) → 8 tệp `ra-soat/2026-12-04-tai/` + tin `ra-soat/2026-12-04-tin-tai.md`.
  **Chưa gửi: Toàn tự gửi Zalo.** Sổ `viec-giao.md`: G-004/005/013/014/015 đặt hạn mới (lần 1), thêm G-019…G-029 (hạn 04–12/12).
  Rà thấy: MISA 0 dòng mã sau 17 ngày; M6 0 commit cho 10 task từ 27/11, 11 DL chưa ký (DL M5 vẫn ký đều); V34 phí ship vẫn chặn 409, GHN đọc "30.000" thành 30;
  thanh toán 0 commit từ 21/11 (chữ ký VNPAY không hằng thời gian, chưa querydr/hoàn tiền); token M5↔M3 mã hai phía có từ 13–14/11, chỉ còn đặt token.
  Sổ cũ ghi "0 commit vận chuyển từ 27/11" sai: Tài có 5 commit gỡ Viettel Post 02–03/12.
  **13:1x (D-lead-072):** hạn chót cả lô 07/12; danh sách soạn lại theo 7 phần (thanh toán, vận chuyển, AI M4, M5, M6, YDH, MISA) + tin Zalo mới; thêm G-030 gỡ sạch mã SePay (06/12).
- **YDH:** bước 1 trên `dev` (`2574a924d`, V444). Thiết kế đã là RAG một lượt bằng Postgres FTS, không agent. Đề xuất cắt 38 giờ → 4 làn ~18–20 giờ: dùng lại bộ Claude của M4
  (`ClaudeRealProviderClient`, `anthropic-java`) và rate limiter có sẵn, citations của Claude thay ráp trích dẫn tay, bộ 116 ca thành eval chạy sau. .99 chạy hồ sơ `demo` → chốt chặn YDH phải thêm `demo`.
- **SePay bỏ (D-lead-070/072, D-m34-172/173):** G-016 huỷ; m34 tự gỡ khỏi sổ m34. Mã: 168 tệp thật trên `dev` (thanh toán + giờ vàng/giỏ hàng; vận chuyển 1 câu luật, M4 1 dòng chú thích; M5/M6/YDH/ops-core/M7/ivr 0) → Tài gỡ ngay, G-030 hạn 06/12, Phúc rà phần giờ vàng.
- **Luật chung mới (D-lead-071):** "cái gì có thể đổi thì cấu hình trên UI" vào `chung/CACH_LAM.md` §2. Các phiên đang mở cần `/phien <mã>` lại.
- **Bản tin sáng:** tác vụ cũ mất đăng ký → tạo lại `ban-tin-sang-team-2`, 8:00 thứ 2–7, lưu ở chế độ Bypass (thư mục cũ `ban-tin-sang-team` còn, không chạy).
- Phúc G-003 (.99 tới V450) còn 1 ngày; G-017/G-018 còn 2 ngày. M3 bản tối thiểu nghiệm thu 08/12. M1–M2 nhập kho 18 SKU xong; cổng bán thật M12–M3 chưa đạt.

## Cần Lead quyết

| Mã | Nội dung | Đề xuất | Hạn |
|---|---|---|---|
| lead.120–124 | XONG 04/12 11:2x: B · Tài gửi chú · cấp khoá khi xin · tạo lại bản tin · luật UI chung | — | — |
| lead.125 | Bản khai M6 (BAN_KHAI) giờ gửi ai, khi proxy .98 do bên mình dựng (D-m6-026): A bỏ bước gửi, lưu trong repo là đủ · B gửi Anh Tuấn như cũ | A | 06/12 (M6-100) |
| lead.126 | DL-112 / m6.21 (release notes, mốc phát hành M6) — chặn M6-125, M6-131 | Toàn chốt cùng Tài trong tuần | 07/12 |
| lead.127 | DL do AI ghi "theo uỷ quyền" từ câu chat của Tài (DL-122): A chấp nhận một lần cho cả cách làm · B đòi Tài ký lại | A | — |
| lead.128 | M5 YouTube (M5-150, 154–161, "Chưa bắt đầu", hạn 18/11–02/12): A dời sau pilot Messenger · B giữ, giao hạn mới | A | — |

Tồn chưa kiểm lại: lead.115, 117, 118, 119 (29/11); lead.103–111 (25/11). Hộp thư lead: 27 tệp chưa chuyển `xong/`; việc của lead: xoay token Sheet 6 repo (01/12), ngoại lệ nhiều container M8 vào `MODULE_DEPLOY_CONTRACT.md` (01/12).

## Việc ngoài gần hạn

Hôm nay (thứ Sáu): họp 30 phút với chú Dũng. Anh Tuấn: máy video (05/12), máy thử bản sao .99. MobiFone trunk (quá hạn). Chú: lời thoại 3 miền, câu công dụng M4, luật YDH (Tài gửi 06/12).
