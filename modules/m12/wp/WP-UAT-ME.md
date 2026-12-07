# WP-UAT-ME — Hồi quy theo mẻ

Trạng thái: ĐANG LÀM · Mức: Thường · Mốc A/C · Sheet M12-131. Nền Git `980984e66`.

## Brief

1. Checkout chính `C:\Projects\ginsengfood-ops-core`, nhánh `main`. Phiên chính giữ khoá DB `@bo-kiem-du`. Coder tài liệu giữ phạm vi khoá `m12/song1-uat-docs-0712`.
2. Sửa kịch bản theo cấu hình đang dùng. Ngưỡng mẻ là cấu hình mặc định 20, dải cấu hình 1–100; ca phải chọn rõ ngưỡng hiệu lực. Dung sai mặc định ±2%, fixture riêng có thể giữ ±5%. Giữ mã ca, danh mục 109 ca và E2E-01.
3. Phạm vi coder: `tools/uat/function-catalog/catalog.json`, hai bản sinh 01-12, hai runbook HDSD/giáo án 02-11 và danh sách chạy lại trong evidence cục bộ. Phiên chính thực thi lab; mọi mã và ledger hiện hữu ngoài phạm vi giữ nguyên.
4. Đọc `tools/uat/function-catalog/README.md`, luật theo mẻ, code khoá cấu hình, kịch bản C02-F08-T04 và các fixture QTM.
5. Coder sinh lại và kiểm nhất quán MD/XLSX bằng công cụ repo. Phiên chính chạy lọc năm lớp Integration với PostgreSQL dùng một lần. 109 ca giao diện và E2E-01 dùng kết quả riêng từng ca.
6. Trả đường dẫn, mã ca sửa, kết quả verify và phần còn lại. Chứng cứ thực thi có SHA và loại kiểm.
7. Tuân thủ `C:\Projects\Project Control\chung\LUAT_SUBAGENT.md`.
8. Đầu ra tối đa 25 dòng. Không push, không deploy, phiên chính giữ tracker và commit.

## Diễn biến

- 07/12 · `f724f4d5d` có catalog 2.405 ca, đã lập danh sách 109 ca + E2E-01. Soát lại tại `980984e66` phát hiện ngưỡng 20 còn gắn cứng trong một số mô tả và dung sai mặc định cũ ±5%.
- 07/12 · PostgreSQL riêng, Integration lọc trên `980984e66` **10/10, 0 bỏ qua**, gồm `BatchPlanChainIntegrationTests`, `BatchMrpIntegrationTests`, `BatchSettlementIntegrationTests`, `EquipmentMaintenanceApiIntegrationTests` và `ExternalFinishedGoodsAdminPathIntegrationTests`. Danh sách 109 ca và E2E-01 là phiếu thao tác giao diện cần ghi bằng chứng riêng.
- 07/12 · Commit cục bộ `c57f144df` sửa ngưỡng hiệu lực, dung sai mặc định ±2%, giữ fixture ±5% và đối chiếu trả dư QTM theo phiếu đã hạch toán. MD/XLSX và catalog cùng 639 chức năng, 2.405 ca, 0 orphan, 801 công thức tính lại sạch. Danh sách cục bộ vẫn đủ 109 mã và E2E-01.
- 07/12 · PostgreSQL 18 lab mới chạy đủ 177 migration và seed clean-ops 49 tệp × 2. API Testing khởi động, `ready` và đăng nhập tài khoản lab trả 200, API danh mục cấu hình trả 401 vô danh và 200 khi có quyền, có đủ hai khoá. Kiểm tải `ready` 30/30 HTTP 200, đồng thời 4, p95 49 ms. Dọn API và đúng container của lượt. Kịch bản 109 ca UI/E2E-01 còn thiếu lab giao diện tách biệt và fixture đầy đủ. Đường seed full-fixture dừng trước khi mở ứng dụng. Bằng chứng ops-core `.artifacts/m12-song1-uat-lab-0712/clean-seed-runtime.log`.
- 07/12 · Tái hiện SQLSTATE 23514 ở fixture FRM01–04 và P06. Commit cục bộ `acbe64894` cho dòng tỷ lệ 0 trong BOM giữ lượng trống, bỏ dòng đó khỏi nhu cầu MRP và lập dòng lệnh cho nguyên liệu quản tồn có tỷ lệ dương. PostgreSQL 18 mới qua **80 tệp seed × 2**, API ready/đăng nhập đạt, `ready` tải nhẹ 30/30, p95 33 ms. Runtime giữ mã API `980984e66`, hai fixture theo bản sửa. Nhật ký ops-core `.artifacts/m12-song1-uat-lab-0712/full-fixture-validation-p06.log`.
- 07/12 · Dựng UI từ snapshot `980984e66` và API Testing trên lab riêng, đăng nhập bằng tài khoản quản trị của lab. Kiểm nhanh theo ba ca: C02-F08-T04 chặn 0, 21 và 1,5 mẻ, hiện ngưỡng 1–20 và nút lưu vô hiệu; C02-F08-T05 chặn loại Sản xuất khi SKU A1 còn chờ chốt chạy thử; C02-F08-T01 lập nhu cầu thử `DEM-08122026-000001`, 1 mẻ × 10 kg, mở FRM-01 ở trạng thái BẢN NHÁP TỰ SINH và định mức “Chạy thử • tính theo công thức nguồn”. Sổ 109 ca quy định vai R-OPS-MGR ở ba ca này. Lượt nhanh dùng quản trị lab và chưa chấm đủ các bước đối soát của phiếu chính thức. Dừng UI/API và DB riêng sau kiểm.

## Còn lại

- Chạy bộ 109 ca theo đúng vai và đối chiếu E2E-01. Cần fixture đã duyệt chốt chạy thử, đề nghị chốt lập theo quy trình cũ và dữ liệu tách người lập/ký ở các chặng. Dùng danh sách 109 mã đã sửa làm sổ theo dõi; ghi rõ môi trường, actor, số phiếu và kết quả cho từng ca.

## Lượt lab tiếp theo ngày 07/12

- Runtime `980984e66`, sổ giữ đủ 109 mã. Có 16 đạt UI, 1 lỗi UI, 7 đạt API, 19 có bằng chứng API một phần, 16 bị chặn do thiếu fixture và 50 chưa chạy. Ca E05-F22-T04 thiếu lọc theo Kết quả trên màn vệ sinh.
- E2E-01 nối thật trên lab từ nhu cầu A1 qua MRP, nguồn cung, sản xuất, QC sau sấy, 48 gói thành 12 hộp và QTM xác nhận. D-m12-191 cho phép PRINTER_DEFERRED riêng lab. Hai lệnh in vẫn QUEUED.
- Lượt thử QC dùng script cũ đưa mẻ sang INSPECTED với sai loại inspection. FRM-20 trả 409, yêu cầu phát hành bị chặn, QR chưa công khai. Còn chạy lại đường QC form-driven trên mẻ mới và kiểm KQCT, phát hành, nhập kho, truy xuất.
- Checkpoint và danh sách bằng chứng trong [biên bản CI và UAT](../ra-soat/2026-12-07-ci-3162170462-va-uat-lab.md). M12-131 tiếp tục Đang làm.
- 07/12 · `8b9b9bb0e` sửa fixture đọc `FINISHED_GOODS_QC` từ FRM-20 đã ký, dừng nếu thiếu kết quả đạt. 56/56 test fixture và 1/1 ca PostgreSQL luồng FRM-20 đạt. Giữ bằng chứng E2E-01 A1 cũ ở điểm dừng. Lượt A1 mới qua KQCT, phát hành, kho và truy xuất còn mở. [Đối chiếu release](../ra-soat/2026-12-07-m12-doi-chieu-truoc-release.md)
