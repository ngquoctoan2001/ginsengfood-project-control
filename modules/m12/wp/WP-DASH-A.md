# WP-DASH-A — Trang Tổng quan điều hành theo mẫu A

Trạng thái: ĐẠT, đã lên `.99` (chưa xem bằng tài khoản) · Mức: Thường, riêng phần ẩn số tiền theo vai là Nguy hiểm (kiểm độc lập trước khi deploy) · Quyết định: D-m12-204 · Sheet: M12-171
Chỗ làm: checkout chính `C:\Projects\ginsengfood-ops-core`, nhánh `main` · Base SHA: `f81ad70a8` · Khoá tệp: `m12/WP-DASH-A` (+ `-be`, `-fe` của agent)

## Brief
1. Repo ops-core, nhánh `main`. Phiên m12 khác đang chạy sóng D-m12-203 và giữ seed quyền, catalog quyền, ApiErrorCodes, migrations, nhiều màn kho: không đụng.
2. Khi xong: `/admin/dashboard` hiện đủ các khối của mẫu A bằng số liệu thật. Dashboard cũ bị bỏ, gồm khối "Mức sẵn sàng phát hành" ghi cứng và 9 ô Sức khỏe.
   Trường chưa có nguồn hiện "Chưa có số liệu". Khối Giá trị chỉ có số khi người xem giữ COST_FIGURE_VIEW; API không tính và không trả số tiền cho người khác.
3. Phạm vi:
   - Máy chủ: API mới `GET /api/v1/admin/dashboard/factory-overview` (quyền DASHBOARD_VIEW); hợp đồng `Reporting/FactoryOverviewContracts.cs`; query `GetFactoryOverview`; repo `Reporting/EfFactoryOverviewRepository*.cs` gồm nhiều tệp partial.
   - Giao diện: `apps/admin-web/src/features/dashboard/**`, hook `useFactoryOverview`.
   - Dùng lại `/dashboard/operations` (ô đếm, chỉ số thu hồi, cảnh báo) và `/dashboard/operations/trends` (chuỗi 14 ngày).
4. Mẫu: `ra-soat/2026-12-08-dashboard-mau/mau-a-dieu-hanh.html` (gitignore), phân tích `00-phan-tich-va-3-mau.md`.
5. Kiểm nhanh:
   - Backend: unit và integration (Testcontainers) lọc `FactoryOverview`, cùng các test kiểm kê endpoint, OpenApi và governance bị đụng.
   - Frontend: typecheck admin-web, vitest lọc dashboard và các static guard đã sửa.
   - Không chạy bộ đủ. Phần ẩn tiền: verifier độc lập một lần trước khi deploy.
6. Bằng chứng: lệnh và số test; ảnh chụp trang chạy thật trên máy với tài khoản có và không có COST_FIGURE_VIEW.

## Diễn biến
- 08/12 22:16 · Toàn "triển khai mẫu a nhé" (D-m12-204). Phiên chính viết khung hợp đồng, endpoint, query, repo rỗng và DI. Build API đạt. Sinh lại openapi và types.ts (có `GetFactoryOverview`).
- 08/12 22:25 · Giao 2 coder chạy nền: backend (truy vấn thật 11 khối + test) và frontend (trang mẫu A + test).
- 09/12 · Coder frontend: ĐẠT. Trang mới gồm 6 tệp trong `features/dashboard/`; xoá 11 tệp cũ; sửa 9 test cũ; test mới 8/8; typecheck phần dashboard sạch. Đỏ có sẵn ở tệp người khác (public-trace, hook-return-type…).
- 09/12 · Coder backend: ĐẠT. Repo gồm 9 tệp partial ở `Reporting/`. Không để thư mục con vì guard D3B cấm. Unit 18/18, integration 2/2. Đỏ còn lại ở tệp WP-QT-THIETBI/NHAP.
  Giới hạn: việc chờ ký chỉ nhóm theo vai, vì chưa bảng nào có người được giao; dòng thùng chưa đổi ra hộp; ngưỡng gần hạn cố định 30 ngày.
- 09/12 · Ghép: commit `da1924e8d` (54 tệp, quét bí mật 0 phát hiện). Vitest dashboard 27/27. Chưa kèm openapi.json/types.ts: bản sinh trong cây lẫn phần MRP chưa commit (WP-QT-MRP). Đã nhắn hai phiên đang chạy nhưng tin bị giữ, chưa tới.
- 09/12 · Verifier `da1924e8d`: ĐẠT. Tiêu chí 1–4 có bằng chứng (unit 18/18, integration 2/2, vitest 8/8). Đột biến bắt 3/3: handler, repo, giao diện. Lượt đầu bị chặn vì khoá của phiên chính còn giữ; đã giải khoá rồi chạy lại.
- 09/12 · Sửa `830fcb198`: câu trên ô khoá ghi theo quyền, không liệt kê vai. Lý do: từ `63a3f5473` (CD-20) quản lý kinh doanh cũng giữ COST_FIGURE_VIEW. Vitest 14/14.
- 09/12 07:1x · openapi/types vào `bfe21aeb8`, do phiên m12 kia sinh lại cả cây, có `factory-overview`. Toàn "push 34 commit trên cây và deploy luôn nhé".
  Quét bí mật sạch. Push `3c543edeb..bfe21aeb8` lên .66 + GitHub. Pipeline [#75](http://192.168.1.66/ssavigroup/ginsengfood-ops-core/-/pipelines/75) rút gọn: source-boundary 204 s, database-runtime 666 s, build-images 1.342 s, deploy-99 110 s.
  Trên `.99`: 4 container `bfe21aeb8` healthy, 7 migration đã áp, `/factory-overview` trả 401 khi chưa đăng nhập. Chưa xem trang bằng tài khoản vì hai hồ sơ Chrome đều hết phiên.

## Bước kế tiếp chính xác
Toàn đăng nhập ops trên Chrome rồi mở `/admin/dashboard`; phiên chụp trang làm bằng chứng. Khi Toàn duyệt m12.300 thì sửa seed 02 và chạy trên `.99`.

## Còn lại / CẦN QUYẾT
- m12.300 · Cấp DASHBOARD_VIEW cho ban giám đốc R-BOD, kế hoạch R-PLAN, quản lý kinh doanh R-SALES-MGR? Hiện chỉ R-ADMIN, R-OPS-MGR, R-DEVOPS, R-AUDITOR có quyền này. Sửa seed 02 sau khi WP-QT-RAO nhả khoá.
- Nợ nhẹ (verifier):
  - Chưa test 401/403 cho `/factory-overview`.
  - Chưa test truy vấn tiền thật sự không chạy.
  - Người giữ DASHBOARD_VIEW thấy việc chờ của mọi người và mọi vai (tên phiếu, mã phiếu, không có tiền).
  - Việc chờ chỉ nhóm theo vai; dòng thùng chưa đổi ra hộp; ngưỡng gần hạn cố định 30 ngày.
