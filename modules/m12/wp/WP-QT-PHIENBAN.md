# WP-QT-PHIENBAN — Số vận hành có phiên bản, người duyệt, giờ hiệu lực

Trạng thái XONG · Mức **Nguy hiểm** (người duyệt khác người sửa): verifier ở cổng · Sóng 4 · **Giữ suất migration sóng 4** · Sheet M12-179 · D-m12-202/203.

## Brief

1. Repo `C:\Projects\ginsengfood-ops-core`, checkout chính `main`. Luật chung: `C:\Projects\Project Control\modules\m12\wp\WP-QT-chung.md` (đọc trước, bắt buộc). Chủ khoá `m12/WP-QT-PHIENBAN`.
2. Mục tiêu **CD-25** (QT-CHUNG-006 áp cho M1–M2): mọi số vận hành trong `op_config` (ngưỡng ẩm, dung sai, bằng chứng, giữ hàng, trả dư, MRP… trừ bí mật và hạ tầng) đổi theo phiên bản:
   - Người có quyền sửa tạo **bản chờ duyệt** (giá trị mới, lý do, giờ hiệu lực ≥ bây giờ).
   - Người có quyền duyệt, **khác người sửa**, duyệt hoặc từ chối; duyệt xong bản có hiệu lực đúng giờ đã đặt; bản cũ giữ trong lịch sử.
   - Bộ đọc (`Application/Abstractions/Ports/IOperationalConfigReader.cs`, bộ đệm 30 giây) lấy bản đang hiệu lực theo giờ; chưa có bản thì dùng mặc định trong mã như hiện nay.
   - Màn Cấu hình vận hành: cột phiên bản, trạng thái (chờ duyệt / hiệu lực / hết hiệu lực / từ chối), người sửa, người duyệt, giờ hiệu lực; xem lịch sử từng khoá.
   - Quyền duyệt mới (catalog + seed 02) cấp cho vai của chú Dũng và BGĐ; quyền sửa giữ như cũ. Dữ liệu cũ chuyển thành phiên bản 1 đang hiệu lực.
   - **Bổ sung 09/12 (rà lại, D-m12-207):** sửa cấu hình bắt buộc lý do ở máy chủ (`ReasonConfigRegistryCommands.cs:264-306` hiện không bắt); giờ hiệu lực người sửa chọn, **mặc định 00:00 hôm sau giờ Việt Nam** (câu 5 gửi chú); quyền duyệt seed chỉ cho `R-BOD`, tài khoản chú Toàn gán trên màn Vai/Quyền (cùng cách quyền khoá SKU).
   - **Suất migration:** làm mọi phần mã/test/UI trước; cuối lượt thử khai khoá `AppDbContextModelSnapshot.cs` + `live-migration-inventory.json`; khai được thì viết migration, bị khoá (WP-QT-MRP-THIETBI hoặc WP-QT-NGUON giữ) thì ghi `CẦN MIGRATION` đủ đặc tả.
3. Phạm vi ghi: `OperationalConfig*` (domain/app/infra/api), màn Cấu hình vận hành admin-web, `OperationalPermissionCatalog.cs` + `db/seeds/02_roles_permissions.sql` (khoá ngắn chủ `m12/WP-QT-PHIENBAN-nong` rồi giải ngay), test. **Giữ suất migration sóng 4.**
4. Đọc: `docs/quy-tac/so-van-hanh-phien-ban.md` (WP-QT-HOI viết); `C:\Projects\quan-ly-he-thong\nhat-ky-chung\HO-SO-CHUNG.md` QT-CHUNG-006.
5. Kiểm nhanh: test đỏ trước: cùng người sửa-duyệt bị chặn; bản tương lai chưa có hiệu lực; tới giờ thì có hiệu lực (giờ giả); bản bị từ chối không áp; dữ liệu cũ thành v1. Unit + integration (Testcontainers) lọc; vitest phần UI.
6. Bằng chứng: tệp đổi, migration, số test.
7. Luật: `chung/LUAT_SUBAGENT.md` + `WP-QT-chung.md`.
8. Đầu ra theo `WP-QT-chung.md`.

## Diễn biến
- 09/12 02:5x · Giao coder, nền `e64e4d4e0` (bổ sung lý do bắt buộc, giờ hiệu lực mặc định 00:00 hôm sau, quyền duyệt seed R-BOD).
- 09/12 04:0x · Vòng 1: bảng `op_config_version` (migration tay `20261209060000_QtPhienBanOpConfigVersion`, snapshot chỉ phần gói), sửa khoá đã khai = trình phiên bản kèm lý do bắt buộc + giờ hiệu lực (mặc định 00:00 hôm sau giờ VN), người duyệt khác người trình, quyền `OPERATIONAL_CONFIG_APPROVE` seed chỉ R-BOD (ADMIN_FULL không hàm ý), ghi thẳng trả 422 `OP_CONFIG_VERSION_REQUIRED`, "Dùng mặc định" = bản null; màn Cấu hình vận hành có phiên bản/chờ duyệt/lịch sử. Test đỏ trước 19/20; OperationalConfigVersion* 25/25; unit lọc 1758 đạt / 10 đỏ (9 so snapshot do mô hình NGUON vòng 2 chưa có migration, 1 `P1aTesterLegacyKeyStructuralTests` có sẵn từ QR); vitest 50/50; đột biến snapshot đỏ đúng. Commit `ff0175ff3` (56 tệp). Integration 9 lớp CHƯA CHẠY (chặn PendingModelChanges của NGUON) → chạy trong NGUON vòng 3. Tự chọn: duyệt sau giờ hiệu lực thì hiệu lực ngay; giờ hiệu lực tự chọn mọi giờ từ nay (chờ chú); mọi khoá không phải SECRET_REF đi qua phiên bản kể cả `misa.test_mode`; bật lại/ngừng cũng qua phiên bản.
- 09/12 04:4x · Integration 9 lớp chạy lần đầu (trong NGUON vòng 3): 51/53 → sửa `ReasonConfigRegistryCommands.cs` (khoá đã khai chưa có dòng op_config trả 422 thay 404) + test P1a thêm lý do → 53/53. Thêm `op_config_version` vào allowlist Validate-P01Schema. Commit `5723d9302` (+ allowlist trong `fcb8c8d2a`). Mức Nguy hiểm: chờ verifier ở cổng.

## Vòng 2 (sửa sau cổng V2, chung GIAVON) — chủ khoá `m12/WP-QT-SUA-V2`
Brief: repo ops-core `main` (nền HEAD lúc giao). Sửa theo [WP-QT-CONG](WP-QT-CONG.md) dòng V2:
1. Luật chéo (`OperationalConfigWriteValidation.cs`, `StoredLookup`): kiểm tại giờ hiệu lực của bản trình **và** tại mọi giờ hiệu lực sau đó của các bản đã duyệt của khoá cặp, cả lúc trình lẫn lúc duyệt (`OperationalConfigVersionCommands.cs:162-175`); test đỏ trước gồm ca "khoá cặp đổi sau lúc trình → duyệt trả 422, bản vẫn PENDING" và ca hai khoá giữ hàng (tổng 30 giờ hiệu lực D+5, mỗi lượt 36 giờ hiệu lực D+1 → bản sau bị chặn). Đột biến P3 phải đỏ.
2. Luật `so-van-hanh-phien-ban.md` mục 5: bản chờ duyệt hiện thành việc cần làm cho người có quyền duyệt (dùng khuôn việc cần làm theo vai của BS2 `e64e4d4e0`), quá 2 ngày nhắc lại; màn Cấu hình vận hành cảnh báo khi một bản đã duyệt có giờ hiệu lực muộn hơn sẽ đè bản mới hơn.
3. `GET …/versions` của khoá SECRET_REF không trả dòng gốc như bản 1 (trả rỗng hoặc 422 như lúc trình).
4. GIAVON: hiện "Giá vốn tạm tính" ở màn tồn kho liên quan (luật `gia-von-ai-xem.md` mục 5) theo cùng đường che ở máy chủ (trường vắng hẳn khi thiếu `COST_FIGURE_VIEW`); test R-SALES-MGR xem được, quản trị/kho không.
Kiểm: test lọc + đột biến lại P3, integration dưới `@bo-kiem-du`. Đổi API thì cuối lượt khai khoá tệp sinh (`openapi.json`, `generated/*`) rồi sinh lại theo lệnh repo; bị khoá thì ghi CHỜ SINH.
- 09/12 07:xx · Cổng V2: CẦN SỬA (luật chéo chỉ kiểm một thời điểm; kiểm lại lúc duyệt không có test — đột biến sống). Phiếu sửa: mục Vòng 2.
- 09/12 08:xx · Vòng 2 (sửa sau cổng V2): luật chéo kiểm ở mọi giờ hiệu lực sau đó của bản đã duyệt khoá cặp (lúc trình + lúc duyệt); bản chờ duyệt thành việc trong chuông cho người giữ mã duyệt, quá 2 ngày nhắc lại; màn lịch sử cảnh báo bản cũ hiệu lực muộn đè bản mới; khoá bí mật trả lịch sử rỗng. Đỏ trước unit 3 + vitest 6; unit 301/301, integration 21/21, vitest 32/32; đột biến P3 đỏ 2 ca. Commit `51d7893f2`. Giao thêm: seed R-SALES-MGR xem tồn thành phẩm, sửa liên kết việc BS2 bị bộ lọc chuông loại.
- 09/12 10:xx · Cổng V4 ĐẠT tại `08b399267` (xem [WP-QT-CONG](WP-QT-CONG.md)). Bản sửa sau cổng chưa lên `.99`.
