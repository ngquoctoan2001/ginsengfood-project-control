---
name: quyet
description: Ghi quyết định đã chốt vào sổ đúng luồng Project Control và cập nhật luật hoặc kế hoạch bị ảnh hưởng. Dùng cho /quyet.
---

Đọc [quy tắc Codex của repo](../../../AGENTS.md) và [quy trình ghi quyết định](../../../.claude/commands/quyet.md).

Ghi quyết định Toàn hoặc chú Dũng đã chốt, giữ người chốt và căn cứ. Dùng mã nối tiếp trong `QUYET_DINH.md` và sửa đúng đoạn luật/kế hoạch đang hiệu lực trong phạm vi được ghi. Phiên `lead` ghi thêm quyết định cho luồng khác, luồng đó áp dụng vào sổ riêng khi nạp lại. Với luật trước đây, ghi mã được thay thế. Trả lại những gì vừa ghi và tệp đã sửa.
