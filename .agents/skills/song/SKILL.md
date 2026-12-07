---
name: song
description: Chạy sóng gói việc WP đã được giao trong Project Control, giữ khóa tệp và cập nhật bằng chứng từng gói. Dùng cho /song.
---

Đọc [quy tắc Codex của repo](../../../AGENTS.md), [quy trình chạy sóng](../../../.claude/commands/song.md) và [cách làm chung](../../../chung/CACH_LAM.md).

Dùng mã WP được giao hoặc sóng vừa được Toàn duyệt. Kiểm phụ thuộc, nhánh, upstream, quyền và khóa rồi mở hoặc cập nhật phiếu WP. Giao coder phạm vi tệp tách nhau trên checkout chính. Ghi tình trạng vào phiếu và tracker khi bắt đầu và khi có kết quả từng gói. Kiểm theo mức rủi ro hiện hành của D-lead-064, ghim SHA cho lượt kiểm độc lập ở cổng Nguy hiểm.

Phiên chính kiểm diff, giữ index, commit đường dẫn của gói khi phù hợp, và ghi bằng chứng khi đóng sóng. Quyền đồng bộ, push, PR, merge và deploy theo AGENTS.md và repo đích. Chốt trạng thái, việc còn lại, bàn giao và giải khóa của phiên.
