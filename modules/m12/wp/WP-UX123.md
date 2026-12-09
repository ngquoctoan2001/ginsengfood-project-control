# WP-UX123 · UX app xưởng + admin tìm, lọc, bớt chờ · XONG CODE (chờ xem trên trình duyệt)

Toàn duyệt 08/12 23:2x (`ok m12.293 A`, D-m12-206). Nguồn: [đề xuất 08/12](../ra-soat/2026-12-08-de-xuat-ux.md). Mức kiểm Thường (D-lead-064): coder chạy test lọc + typecheck, phiên chính đọc diff, chạy trọn bộ một lần, commit theo đường dẫn.

| Gói | Mục | Agent | Trạng thái |
|---|---|---|---|
| UX1 App xưởng | X1 lỗi KCS độ ẩm, X2 quét tự nhận diện + Enter, X3 giữ màn sáng, X4 rung + việc kế tiếp, X5 nháp trên thẻ việc, X6 mở việc từ hàng đợi, X8 nhảy tới ô thiếu, X9 xem ảnh, X10 tải sẵn offline, X11 tự làm mới, sót A14 | coder UX1 + phiên chính | Xong: `1bcf49431`, `0774fa0ed` |
| UX2 + UX3 Admin | Q1 Ctrl+K tra mã, Q2 rỗng vì lọc, Q7 nhớ bộ lọc, Q8 mở gần đây, Q9 chip đếm, Q10 lọc ngày nhanh, Q3 báo việc mới, Q4 KCS sang dòng sau, Q5 kho mặc định, Q6 hàng chờ tự tải lại, Q11 nút khoá nói lý do, Q14 MISA hàng loạt | coder admin | Xong: `f452e41b4`, `a71bcfee2` (37 màn danh mục, 3 màn lọc ngày, 9 tệp lý do nút khoá), `d27e7b997` (test màn kho) |

Vướng lúc bắt đầu: `shopfloor-task-detail-client.tsx`, `shopfloor-task-detail-queue-panel.tsx`, `RawIntakeDetailPage.tsx` đang do WP-QT-RAO khoá (tệp dở). Mục chạm các tệp đó làm sau khi giải khoá.

Kiểm 09/12 01:xx: trọn bộ chạy theo phần, app xưởng 1648/1648, admin xanh trừ ca có sẵn của phiên khác (giữ hàng WP-QT-NHAP, 9 kiểm tĩnh). Chưa làm: 4 màn không nối Q2 có lý do (WarehouseList, SupplierIngredients mặc định đã là lọc, UsersRoles, WorkItems); Hạn dùng ở tồn kho NL giữ 2 ô (ngày tương lai). Bước kế tiếp: Toàn xem trên trình duyệt/máy Android → push cuối ngày.
