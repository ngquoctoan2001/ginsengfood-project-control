# Trạng thái — lead

Mốc dữ liệu: 05/12/2026 09:50 (+07, thứ Bảy) · rà code việc Tài (M4, M5, M6, YDH) + phía M3 cho Phúc; 4 auditor chỉ đọc, test CHƯA CHẠY, chưa vào .99/.98; điểm chính phiên tự mở code kiểm.
BP `dev` (origin = gitlab) `d976460a5`, `dev015` `2a425cc61` · module5 `main` `fcf77ee0` · các repo khác như mốc 04/12 11:3x (ops-core `1a0816d55`, M7 `1fe2b71d`, ivr `d64f1b08`, contracts `bbf480e`, deploy `225c586`).

## Tình hình

- **Tài + Phúc, gói việc 05/12 (D-lead-070/072/073/074), chưa gửi, Toàn gửi cùng lúc:** tin `ra-soat/2026-12-05-tin-phuc-tai.md`; tệp Tài `ra-soat/2026-12-04-tai/2026-12-05_phieu-giao-viec_Tai.md`, tệp Phúc `ra-soat/2026-12-05-phuc/2026-12-05_phieu-giao-viec_Phuc.md`.
  Hạn chót cả lô 07/12. Đọc code: VNPAY, SPX xong, chỉ chờ thông số thật + Phúc lên .99; còn so chữ ký, querydr, hoàn tiền online, rơi về phí nội bộ, GHN chuỗi tiền.
  **QR tĩnh công ty bỏ (D-lead-073):** thanh toán đơn chỉ còn COD + VNPAY; Tài gỡ QR tĩnh cùng SePay (G-030, 06/12); luật giảm 2% + đối soát chuyển khoản thiếu → chú.
  **M5:** chạy nội bộ (chế độ phạm vi) mã đủ. App Review lỗi 1 do .98 chạy bản trước `364c39bc`. Còn: câu hotline, 2 lỗi tranh chấp đăng nhập, cảnh báo theo sổ, diễn tập, ký DL, tài liệu.
  7 việc cho khách thật để sau, chưa ép hạn. Sổ: G-034…G-038. Nhãn giữ "nhân viên tư vấn" (D-m5-075), hotline khi không có người trực (D-m5-076).
  **M6:** mã khá đủ nhưng mọi đầu vào thật tắt (chưa có registry, DQ luôn HOLD, ops-core UNVERIFIED, chưa có kênh cảnh báo, M3 chưa phát doanh thu); 0 commit từ 27/11.
  10 task Cần sửa (G-005) + 20 việc tới hoàn thiện (G-039…G-047; D-lead-074 thêm ROAS Giờ Vàng, tín hiệu M5, CRM/Diamond, KPI ròng). Tài code bằng agent Claude, nhiều phiên không chồng tệp.
  **YDH:** backend + API + 175 câu vào `dev` 05/12; còn màn hỏi đáp, màn gói, màn cấu hình, hồ sơ `demo` + biến compose, tài liệu (G-026/027/031/032/033).
  **M4 (tin Tài 05/12, khớp `dev`):** M4-B/C/D/E chưa có mã; luật M4-A còn ghi "mệt ⇒ món" + NHÁP → Tài sửa, gửi chú hôm nay; cờ gợi món .99 chờ chú duyệt (§9). Bản a4 nhớ hội thoại không có trên remote. G-058…G-063.
  **Phúc (G-048…G-057):** lên .99 tới V455 hôm nay (sao lưu trước, V449 xoá cột); M3 cho M6 (outbox + ký HMAC, API consent, phiên Giờ Vàng, registry, event web + banner, CRM/Diamond), token M5 + M9 (compose thiếu 4 biến M9 → job M9 tắt), port cho M4, rà MR gỡ SePay/QR. BP chưa có bộ gửi outbox nào.
  **Mặc định kỹ thuật phiên chọn:** M3 đẩy + HMAC (DL-O10), consent qua API (DL-O22), event web backend chuyển tiếp, không mở track ra ngoài (DL-O19), M4 giữ bảng kiến thức món riêng. Toàn gỡ chặn: G-064 (06/12).
- **SePay + QR tĩnh bỏ (D-lead-070/072/073, D-m34-172/173/174):** G-016 huỷ; mã thật: 168 tệp SePay + 132 tệp QR tĩnh trên `dev`. Không đụng chuyển khoản M9 (V282, V319–V330, V361).
- **Luật chung mới (D-lead-071):** "cái gì có thể đổi thì cấu hình trên UI" vào `chung/CACH_LAM.md` §2. Các phiên đang mở cần `/phien <mã>` lại.
- **Bản tin sáng:** tác vụ cũ mất đăng ký → tạo lại `ban-tin-sang-team-2`, 8:00 thứ 2–7, lưu ở chế độ Bypass (thư mục cũ `ban-tin-sang-team` còn, không chạy).
- Phúc G-003 (.99 tới V455) hạn hôm nay; G-017/G-018 còn 2 ngày. M3 bản tối thiểu nghiệm thu 08/12. M1–M2 nhập kho 18 SKU xong; cổng bán thật M12–M3 chưa đạt.

## Cần Lead quyết

| Mã | Nội dung | Đề xuất | Hạn |
|---|---|---|---|
| lead.120–124 | XONG 04/12 11:2x: B · Tài gửi chú · cấp khoá khi xin · tạo lại bản tin · luật UI chung | — | — |
| lead.125 | Bản khai M6 (BAN_KHAI) giờ gửi ai, khi proxy .98 do bên mình dựng (D-m6-026): A bỏ bước gửi, lưu trong repo là đủ · B gửi Anh Tuấn như cũ | A | 06/12 (M6-100) |
| lead.126 | DL-112 / m6.21 (release notes, mốc phát hành M6) — chặn M6-125, M6-131 | Toàn chốt cùng Tài trong tuần | 07/12 |
| lead.127 | DL do AI ghi "theo uỷ quyền" từ câu chat của Tài (DL-122): A chấp nhận một lần cho cả cách làm · B đòi Tài ký lại | A | — |
| lead.128 | M5 YouTube (M5-150, 154–161, "Chưa bắt đầu", hạn 18/11–02/12): A dời sau pilot Messenger · B giữ, giao hạn mới | A | — |
| lead.129, 130, m5.65 | XONG 05/12 (D-lead-074): 129 B làm luôn 4 phần M6 · 130 A giữ nhãn, không chối AI khi bị hỏi · m5.65 A hotline | — | — |

Tồn chưa kiểm lại: lead.115, 117, 118, 119 (29/11); lead.103–111 (25/11). Hộp thư lead: 27 tệp chưa chuyển `xong/`; việc của lead: xoay token Sheet 6 repo (01/12), ngoại lệ nhiều container M8 vào `MODULE_DEPLOY_CONTRACT.md` (01/12).

## Việc ngoài gần hạn

Hôm nay 05/12 Tài gửi chú các luật: giảm 2%, an toàn YDH, luật M5 (G-034), luật M6 (G-043). Anh Tuấn: máy video (05/12), máy thử bản sao .99. MobiFone trunk (quá hạn). Chú: lời thoại 3 miền, câu công dụng M4, luật YDH (Tài gửi 06/12).
