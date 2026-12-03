---
description: (phiên lead) Xem nhanh tình hình một người / một module / cả team: việc giao, hạn, trễ, commit thật, Sheet (D-lead-069)
argument-hint: [Phúc | Tài | chú Dũng | Toàn | m5 | m12 …] (trống = cả team)
---

Đối tượng: $ARGUMENTS

1. Chạy (chỉ đọc): `python -I tools/ban_tin_sang.py --khong-fetch` + `--nguoi <tên>` nếu là người, `--module <mã>` nếu là module.
   Cần số mới nhất (ví dụ trước khi nhắc hạn) thì bỏ `--khong-fetch` (thêm ~1 phút).
2. Trả lời Toàn ngắn, theo thứ tự: việc trễ/đến hạn → hôm qua làm được gì (commit thật, không chỉ lời khai trên Sheet) → cờ im lặng →
   việc chờ Toàn quyết. Có việc trễ thì đưa tin nhắc soạn sẵn để dán Zalo.
3. Cần chi tiết một module thì đọc thêm `modules/<mã>/TRANG_THAI.md` (đoạn cần), không mở luồng khác làm việc mới.
