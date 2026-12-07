---
name: phien
description: Mở hoặc nạp lại phiên Project Control theo module, đọc mốc Git, việc dở, hộp thư và câu cần Toàn quyết. Dùng cho /phien.
---

Đọc [quy tắc Codex của repo](../../../AGENTS.md) và [quy trình mở phiên](../../../.claude/commands/phien.md).

Dùng mã luồng trong đối số. Nạp `PHIEN.md`, `SAN_SANG.md`, `TRANG_THAI.md` và quyết định mới của luồng. Gom mốc Git qua `tools/git_tong_quan.py`, việc dở trong `wp/`, khóa, Sheet và `hop-thu/` trong phạm vi. Ghi bảng đầu phiên, nhật ký và mốc Git nếu bước này được yêu cầu dưới dạng mở phiên. Với yêu cầu chỉ xem, trả kết quả đọc.

Đề xuất gói kế theo mốc hiện hành. Khi tiếp nhận từ một phiên khác, ghim SHA, phạm vi đang dở và bước chạy lại từ sổ. Xử lý việc dọn tiến trình theo AGENTS.md.
