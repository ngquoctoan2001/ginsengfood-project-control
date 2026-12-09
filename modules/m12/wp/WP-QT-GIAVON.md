# WP-QT-GIAVON — Đường đọc giá vốn tạm tính

Trạng thái XONG · Mức **Nguy hiểm** (số tiền, phân quyền): verifier ở cổng · Sóng 1 · Không migration · Sheet M12-164 · D-m12-202 · Nền `3c543edeb`.

## Brief

1. Repo `C:\Projects\ginsengfood-ops-core`, checkout chính `main`. Luật chung: `C:\Projects\Project Control\modules\m12\wp\WP-QT-chung.md` (đọc trước, bắt buộc). Chủ khoá `m12/WP-QT-GIAVON`.
2. Mục tiêu **K12 + CD-20**: giá vốn tạm tính đã được tính và lưu (`ConfirmWarehouseReceiptHandler.cs:307-324`) nhưng không API/màn nào đọc. Làm một đường đọc (theo dòng phiếu nhập/lô nguyên liệu và lô thành phẩm nếu số đã có) che theo quyền `COST_FIGURE_VIEW`: thiếu quyền thì không trả số (không phải trả 0), máy chủ quyết, không chỉ ẩn ở giao diện. Hiện số ở màn phiếu nhập kho/tồn kho liên quan cho người có quyền, nhãn "Giá vốn tạm tính". Vai có quyền theo M12-QT-005 (kế toán, kế hoạch, kiểm toán, BGĐ) + quản lý kinh doanh (WP-QT-RAO thêm vào seed 02). Quản trị toàn quyền không xem (`docs/decisions/16-11-21-19-chu-he-thong-quy-tac-m12-lan3-owner-decision.md:32-33`).
3. Phạm vi ghi: query/endpoint đọc mới trong Inventory/Warehouse (Application + Api), DTO, test; admin-web phần hiển thị (kiểm khoá trước: `warehouse-inventory/screens/warehousereceiptdetailpage.tsx` và nhiều tệp khác đang khoá bởi phiên gợi ý lý do — khoá thì làm backend + hook trước, ghi CHỜ KHOÁ). Không sửa `OperationalPermissionCatalog.cs`/seed 02 (RAO giữ; dùng hằng quyền sẵn có). Không migration.
4. Đọc: HO-SO M12-QT-004 (3), M12-QT-005 (3), M9-QT-033; bản đối chiếu mục 2 K12, 3b CD-20, 6A. Tệp luật mới: `docs/quy-tac/gia-von-ai-xem.md` (WP-QT-HOI viết).
5. Kiểm nhanh: test đỏ trước cho: có quyền thấy số đúng; thiếu quyền không có trường số; quản trị toàn quyền không thấy. Unit + integration lọc theo lớp mới; vitest phần UI.
6. Bằng chứng: route, tệp đổi, số test.
7. Luật: `chung/LUAT_SUBAGENT.md` + `WP-QT-chung.md`.
8. Đầu ra theo `WP-QT-chung.md`.

## Diễn biến
- 08/12 21:5x · Giao coder sóng 1.
- 08/12 22:4x · Coder ĐẠT: route `GET receipts/{id}/provisional-cost`, che số theo COST_FIGURE_VIEW, thẻ trên màn chi tiết phiếu nhập. Unit 24/24 (đỏ trước 5/24), integration 2/2, vitest 89/89. Commit `248fe7e7d`. Tệp sinh chưa commit (sinh lại cuối sóng). Còn: số theo lô ở màn tồn. Sheet REVIEW, chờ verifier cổng.
- 09/12 07:xx · Cổng V2: ĐẠT phần đã làm (đột biến 3/3). Còn luật mục 5: hiện giá vốn ở màn tồn kho → làm trong vòng sửa chung PHIENBAN (WP-QT-SUA-V2).
- 09/12 08:xx · Màn tồn kho thành phẩm có cột Giá vốn tạm tính chỉ khi giữ COST_FIGURE_VIEW (cùng đường che máy chủ), test R-SALES-MGR. Commit `51d7893f2`.
- 09/12 08:xx · Seed 02: R-SALES-MGR thêm quyền đọc tồn kho thành phẩm (Toàn giao tự quyết, luật mục 5); sửa liên kết chuông cho việc KCS/lô NL/thu hồi (BS2). Unit 718/718 (lượt này chạy thật các ca vai R-SALES-MGR/quản trị/kho — lượt trước lọc sai tên nên chưa chạy), seed manifest 14/14, vitest 27/27. Commit `b2cd157a4`.
- 09/12 10:xx · Cổng V4 ĐẠT tại `08b399267` (xem [WP-QT-CONG](WP-QT-CONG.md)). Bản sửa sau cổng chưa lên `.99`.
