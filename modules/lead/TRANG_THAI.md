# Trạng thái — lead

Mốc dữ liệu: 29/11/2026 21:3x (+07, Chủ nhật) · phiên "Phien lead báo cáo tuần toàn" · `git_tong_quan --fetch lead` (so mốc cũ 16/11 20:32) + sổ các luồng.
Sheet, PR, sổ Tài: CHƯA ĐỌC lượt này (không giao scout).
ops-core `main` = origin = gitlab `d9bc85b2b` (28/11; bẩn 5 + 1 chưa theo dõi, 4 worktree phụ) · BP `origin/dev` = `toandeptrai` `96322590c` (28/11), `dev015` `bf2faebe7` (29/11 05:22), `PhucApu` `662642874`
· M4-PLAN `ebe9da565` · module5 `main` `c6d10a43` (PR #200) · M7 `2aec477f` (push 29/11 21:3x) · ivr `main` `b03160b7` · contracts `origin/main` `a57a11f` (đã FF, checkout vẫn kẹt merge 41 xung đột, +1/−126) · deploy `225c586` (2 chưa theo dõi, `edge-98`).

Kế hoạch liên module: `SAN_SANG.md` (25/11, 35, chưa chấm lại).

## Tình hình

- **Báo cáo tuần Toàn kỳ 14/11–29/11:** phiên m8 ghép theo lời Toàn (3 auditor, dữ kiện m12, m34, m7 fork), 200 dòng, tự kiểm sạch; 21:3x phiên lead nhận lại tệp, m8 thôi sửa.
  Tệp: `C:\Projects\bao-cao-tuan\2026-11-14_2026-11-29\bao-cao-tuan-2026-11-14_2026-11-29-Toan.md`. Lead sửa "phiên M3-4" → lời thường; 21:3x Toàn duyệt (lead.112 đúng, lead.113 B)
  → bỏ cụm "đã lộ trong chat"; 21:5x thay số video 3 (115 giây, trượt kiểm lời) theo m7; **đã xuất Word** `…-Toan.docx` khổ dọc, 11 trang, 21 bảng. Chưa gửi Chú.
- **Báo cáo tổng hợp kỳ 14/11–29/11 (gửi Chú):** Toàn đưa báo cáo Phúc (M3 bán hàng) + Tài (một tệp gộp M3 TT-VC, M4, M5, M6, kỳ 14–28/11) 22:4x → 3 auditor (rà Phúc, rà Tài, kiểm chéo)
  → `bao-cao-tong-hop-2026-11-14_2026-11-29.md` + `.docx` khổ dọc 12 trang, 30 bảng; tự kiểm 0 %, 0 mã. Chưa gửi Chú, chưa ghi tab Sheet "Báo cáo tuần" (chờ Toàn chốt bản gửi).
  Bản rà: `…-M3-ban-hang-ra-soat.md`, `…-Tai-ra-soat.md` (27/40 khớp, 7 lệch, 6 không kiểm được); kiểm chéo `ra-soat/2026-11-29-kiem-cheo-tuan.md` (M3 → M6 lệch: M3 chưa phát sự kiện).
- .99 (m8 đọc 21:10): M1–M2 bản 27/11 20:08, M3 27/11 19:15, M8 28/11 18:46; 23 container chạy; sao lưu đêm tới 28–29/11 nhưng chỉ trên máy; HSTS 300 s; cổng 80 trả 400.
- M1–M2: 9 lượt lên .99 trong kỳ, nghiệm thu máy thử 2.253 đạt / 0 không đạt / 5 chặn; **0 mẻ, 0 phiếu thật**; hẹn mẻ thật 30/11.
- M3 → M8: nối + lịch gọi giả lập bật 28/11; đơn khách mới bị chặn (xác minh email), bản sửa trên `dev` chờ Phúc lên 30/11. M8 chưa cuộc gọi thật.
- M7: Mốc 1 xong kỹ thuật 25/11, chờ Toàn ký; Muse chạy lại 29/11 21:10; video 3 lượt 12 đủ 9 clip, dựng 115 giây nhưng trượt kiểm lời (nghe nhầm tên riêng), m7 sửa kiểm lời, làm lại bước đó 30/11.
- Hộp thư: `lead-2026-11-29-m7-dl385` → ghi D-lead-067, soát không còn chỗ M7 → Kho Media, chuyển `hop-thu/xong/`.
- Dọn máy 21:29: dừng 16 tiến trình mồ côi (15 bash, 1 tail, cha đã chết), không đụng phiên khác.

## Cần Lead quyết

| Mã | Nội dung | Đề xuất | Hạn |
|---|---|---|---|
| lead.112–114 | XONG 29/11 21:3x: buổi 27/11 không diễn ra (giữ CHƯA CHẠY) · B · xuất Word | — | — |
| lead.115 | Phạm vi M6 cho 30/11: A chỉ nhập chi phí CSV + nhận sự kiện sau khi cài, nội bộ · B chờ làm đủ | A | 30/11 |
| lead.116 | XONG 01/12 12:36: Toàn chốt **B** (D-m5-071 thay D-m5-069) — Tài làm Tech Provider + Advanced Access `pages_messaging` từ 01/12; bấm đăng ký sau khi Tài gửi nguyên văn lỗi #10; khách thật vẫn chờ Toàn duyệt (D-lead-066) | — | — |
| lead.117 | Bot M4 khi khách hỏi thẳng "người hay máy": A vẫn nhận là trợ lý AI (giữ như mã hiện tại, khớp trang chính sách M5) · B không nhận (J6 của Tài) — câu chat AI Nguy hiểm | A | trước khi bật chat cho khách thật |
| lead.118 | Phúc định bỏ quy tắc "chủ hệ thống" (người duyệt khác người đề xuất, vùng phân quyền) — chưa lưu: A không đưa vào bản 30/11, cần Toàn duyệt + verifier · B để Phúc tự quyết | A | 30/11 |
| lead.119 | Gửi Chú báo cáo tổng hợp + báo cáo Toàn (Word); rồi ghi tab Sheet "Báo cáo tuần" 9 dòng | gửi sau khi đọc | 30/11 |

Tồn chưa kiểm lại lượt này (từ 25/11): lead.103–111 (kế hoạch liên module, HSTS, sao lưu ngoài máy, chế độ pilot). lead.92–98 (16/11) coi như đã qua, theo sổ luồng.
Câu của luồng: m12.244 (giờ bắt đầu P0), m7 chữ ký Mốc 1 + câu 16/17 `bao-08`, m7-claude-01 đăng nhập lại, đổi mật khẩu .63; m6.21; m9.10–11 (sổ m9 dừng 18/11).

## Việc ngoài gần hạn

Anh Tuấn: sao lưu ngoài máy M3/M8, cổng 80, RAM .98, máy thử, máy video (05/12) · MobiFone trunk + giấy định danh (quá hạn) · Chú: lời thoại 3 miền, câu công dụng M4.
Sau khi Toàn duyệt báo cáo: `/tong-hop-tuan` cần báo cáo Phúc/Tài kỳ mới.
