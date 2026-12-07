---
name: tong-hop-tuan
description: Tổng hợp báo cáo tuần Ginsengfood gửi chú Dũng từ báo cáo Toàn, Phúc, Tài và kết quả đối chiếu liên module. Dùng cho /tong-hop-tuan.
---

Đọc [quy tắc Codex của repo](../../../AGENTS.md), [quy trình tổng hợp tuần](../../../.claude/commands/tong-hop-tuan.md) và [văn báo cáo](../../../chung/VAN_BAO_CAO.md).

Ở luồng `lead`, xác định kỳ, kiểm đầu vào và bản rà, đối chiếu commit sau mốc báo cáo và các điểm nối ở cả hai đầu. Giữ ba phần M3 theo người. Dùng số đã đối chiếu cho bản tổng hợp và làm Markdown/Word theo mẫu. Khi Toàn chốt bản gửi, đồng bộ bản gửi với Sheet theo quy trình và đọc lại dòng đã ghi.
