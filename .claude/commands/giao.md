---
description: (phiên lead) Ghi một việc Toàn giao qua Zalo vào sổ việc giao, đổi trạng thái/hạn, soạn tin Zalo nếu Toàn nhờ (D-lead-069)
argument-hint: <câu giao việc, hoặc dán tin Zalo; hoặc "xong G-007", "huỷ G-007", "dời G-007 10/12 vì …">
---

Việc: $ARGUMENTS

Sổ: `modules/lead/viec-giao.md` (chỉ phiên lead ghi). Không giao việc trên Sheet; Sheet chỉ để các bạn tự ghi việc mình làm.

1. **Giao mới** (câu kiểu "giao Tài sửa lỗi #10, hạn thứ 6" hoặc tin Zalo dán vào):
   - Tách: người (Phúc · Tài · chú Dũng · Toàn), module, việc, xong khi, hạn. Hạn nói tương đối ("thứ 6", "mai") thì đổi thành dd/mm/yyyy theo `date`.
   - Thiếu "xong khi" thì tự đặt bằng chứng hợp lý nhất (code trên nhánh chính / lên .99 / ảnh…) và nói rõ trong câu trả lời.
     Thiếu người hoặc việc mới hỏi lại một câu. Thiếu hạn thì để trống và nhắc Toàn.
   - Cột **Việc** viết bằng lời thường, không mã commit/tên biến (bản tin dùng lại chữ này trong tin nhắc Zalo).
   - Thêm dòng cuối bảng, mã `G-<số kế tiếp>`, Trạng thái `Đang làm`, Ngày giao = hôm nay.
2. **Đổi:** "xong G-n" (chỉ khi có bằng chứng như cột Xong khi; không có thì hỏi) → `Xong` + ghi ngày vào Ghi chú;
   "huỷ G-n" → `Huỷ`; "dời G-n <ngày> vì <lý do>" → sửa Hạn, Ghi chú thêm "đổi hạn lần k: lý do" (k ≥ 2 → nhắc đưa vào họp tuần với chú).
3. **Soạn tin Zalo** chỉ khi Toàn nhờ ("soạn tin luôn"): giọng `CLAUDE.md` §7 (miền Tây, ngắn; Tài/Phúc anh–em chốt dứt khoát,
   chú Dũng con–chú), nói việc gì, hạn, xong khi nào; không đường dẫn/mã. Tin dài kỹ thuật thì để tệp `.md` kèm theo `chung/MAU.md` §3.
4. Trả lời 1–2 dòng: dòng đã ghi (mã, người, hạn) + tin Zalo nếu có. Ghi một dòng nhật ký lead. Không commit trừ khi Toàn bảo.
