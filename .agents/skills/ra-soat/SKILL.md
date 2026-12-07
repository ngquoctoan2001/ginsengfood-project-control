---
name: ra-soat
description: Rà task, người, module, báo cáo hoặc điểm nối trong Project Control bằng Git, CI và Sheet. Dùng cho /ra-soat.
---

Đọc [quy tắc Codex của repo](../../../AGENTS.md) và [quy trình rà soát](../../../.claude/commands/ra-soat.md).

Xác định loại rà và đối tượng. Kiểm nhánh, upstream, working tree, khóa và SHA nguồn. Pull fast-forward khi đủ điều kiện và được phép. Khi phải giữ checkout, ghi `CHƯA PULL`, lý do và SHA thực sự đã rà. Dùng SHA đã chốt cho mỗi brief auditor.

Rà task thường dùng `tools/sheet_lead.mjs can-ra` lấy đủ tập cần rà và đối chiếu từng ID với code, tài liệu, PR, test. Ghi Đạt hoặc Cần sửa, đọc lại các ô Sheet qua `ghi` theo quyền của từng người và soạn tin nháp. Với chế độ chỉ đọc được Toàn yêu cầu, ghi bảng tại chỗ và trả bằng chứng. `bao-cao` và `lien-module` dùng đúng khuôn riêng trong quy trình. Phiên chính ghép bảng, ghi sổ và nêu phần còn thiếu bằng chứng.
