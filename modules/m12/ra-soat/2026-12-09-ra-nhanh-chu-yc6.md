# Rà hai nhánh chú Dũng 09/12 (YC-M12 "sửa ngay") so với `main`

Ngày 09/12/2026 14:xx. Người review theo luật: Toàn (M1–M2). Rà chỉ đọc bằng hai auditor độc lập, phiên chính kiểm lại các điểm chính.

Bối cảnh: máy chú làm 6 mục "sửa ngay" trên hai nhánh, đẩy lên .66 trưa 09/12. Phiên m12 cũng làm cùng 6 mục (D-m12-212) và commit lên `main` cục bộ (`7210473a6`, `17edefa40`, chưa push). Hai bên làm cùng thiết kế, cùng tên định danh: khoá `source.cultivation_crops`, đơn vị `m3`, `CULTIVATION_LOT`.

| Nhánh | Commit | So với `main` | Gộp thẳng |
|---|---|---|---|
| `chudung/m12-09122026-vung-trong-danh-muc-duoc-lieu-nuoc-tuoi` | `ce6eba289`, `569ea84a5` | `17edefa40` | Không: 23 tệp xung đột, hai migration (`20261209110000` / `20261209130000`) làm cùng việc, trùng lớp `CultivationTraceLinks` |
| `chudung/m12-09122026-bang-dieu-khien-theo-ngay-tuan-thang-nam` | `06260bb4b`, `fc858f0e7` | `7210473a6` | Không: 28 tệp xung đột (`openapi.json`, kiểu sinh, DTO), hai tên cờ `overdue` / `isOverdue` |

## Nhánh chú làm đúng hơn `main` (lỗi của `main`)

1. **Cột "% theo gạo" trống trên dữ liệu thật.** `main` đọc `quantityPerBatch400`, mà công thức PILOT bị cấm mang số này (`RecipeLineRules.cs:85`, seed `11a_sku_recipe_g1.sql:333` ghi NULL). Cả 19 SKU G1 là PILOT nên cột ra "—". Test đạt chỉ vì dữ liệu giả. Nhánh chú tính đúng: tỷ lệ dòng ÷ tỷ lệ gạo × lượng gạo neo, đổi g/ml, lít tính ngang kg (`RecipesPage.helpers.ts`), kèm sửa độ rộng cột `global.css`.
2. **KCS kỳ Ngày.** `main` giữ 30 ngày gần nhất khi xem kỳ Ngày, trái câu "số phát sinh tính theo kỳ". Nhánh chú đếm theo kỳ ở mọi kỳ.
3. **Test đỏ.** `QtRaoQcMigrationDownGuardIntegrationTests.cs:60` đòi migration cuối là Rao. Thêm `20261209130000` làm test này đỏ. Nhánh chú sửa thành `MigrateAsync(Rao)`.
4. Catalog `02_API_ENDPOINT_CATALOG.md` còn mã băm openapi cũ (`docs:api:check` sẽ lệch). `dashboard-display-text.test.ts` thiếu `periodStart/periodEnd` (typecheck test chưa chạy).
5. Hiển thị: nhật ký hiện "m³" thay vì "m3"; nút lô trồng trên đồ thị có tên cây và phụ đề "tên cây · khu"; chế độ tìm "Lô trồng".
6. Test trên DB thật: Down của migration lô trồng, truy ngược mẻ về lô trồng, tờ trình đổi số (người duyệt thấy, người trình không thấy, quá 2 ngày có cờ), nhãn "Quá hạn".

## `main` đúng hơn nhánh chú

- Nhánh vùng trồng sửa manifest seed mà quên mã băm ghim `production-staging-post-seed.json`, nên kiểm E07 đỏ và dựng DB production sạch báo `E07_PROFILE_DRIFT`.
- Đường ghi bù khi phiếu nhập sinh lô sau lúc ký bàn giao không có test; thiếu test phiếu nhập trộn hai nguồn.
- Khoá danh mục ghi chủ `M01`; đúng là `M05` (Nguồn gốc). Bộ đọc cấu hình là tham số tuỳ chọn, nên khi thiếu đăng ký thì âm thầm dùng mặc định. Danh mục rỗng thì màn vẫn hiện 9 tên trong khi máy chủ từ chối hết.
- Nhánh dashboard dẫn từ Việc cần làm về màn cấu hình chung; `main` mở đúng phiên bản chờ duyệt. Tên cờ `isOverdue` đúng kiểu bool.

## Kết quả (09/12 14:30)

Toàn chọn A ("Ok A, làm luôn"). Commit `1d95fc5d5` trên `main` lấy các mục 1–6:
- % theo gạo: công thức chạy thử dùng tỷ lệ, công thức cố định dùng lượng mỗi mẻ. A1 ra 4,615%, nước lọc ra 436,051%.
- KCS đếm theo kỳ.
- Nút lô trồng có tên cây và phụ đề; thêm chế độ tìm "Lô trồng"; nhật ký hiện m³.
- Test QtRao đã xanh. Thêm test trên DB thật.

Không lấy sang `main`:
- `work-items-overdue.test.tsx`: `operational-config-versions.test.tsx` đã kiểm cùng việc.
- `cultivationCrops.ts`.

Ghi chú cho máy chú trên `main`: `docs/chudung/2026-12-09-hai-nhanh-sua-ngay-khong-gop.md` (`9c6237819`, 10/12). Còn chờ: Toàn đóng hai MR trên .66 (dán lý do ở cuối tệp này) rồi xoá hai nhánh.

## Đề xuất: A cho cả hai nhánh

Giữ `main`, đóng hai nhánh, lấy sang `main` một commit gồm các mục 1–6 ở trên: áp thẳng phần áp được, sửa tên cho khớp `main` (`IsOverdue`, migration `20261209130000`). Chạy lại test phần đổi rồi push sớm để máy chú thấy bản trên `main`, tránh làm trùng lần nữa.

Phương án B (lùi `main`, gộp nhánh chú) phải thêm commit revert. Sau đó vẫn phải sửa mã băm seed, chủ khoá, test ghi bù và liên kết mở đúng phiên bản.

Cả hai bản đều chưa làm: kênh tin nhắn ngoài ứng dụng cho tờ trình (chờ chú chốt kênh); `.99` chưa có đơn vị m3 cho tới khi chạy lại seed 01 lúc lên bản; người không có quyền xem cấu hình thấy danh mục cây mặc định.

## Lý do ghi vào MR (Toàn dán khi đóng)

**Nhánh vùng trồng:**
> Đóng, không gộp. Ba yêu cầu YC-M12-02, 04, 07 đã có trên nhánh chính, cùng hành vi: danh mục `source.cultivation_crops`, kỳ ngày theo giờ Việt Nam, liên kết `CULTIVATION_LOT_TO_RAW_LOT` (căn cứ `docs/quy-tac/van-hanh-lien-thong-04-12-2026.md` mục Vùng trồng). Gộp sẽ xung đột 23 tệp, có hai migration làm cùng một việc và hai lớp `CultivationTraceLinks` trùng tên.
>
> Nhánh này còn ba chỗ cần sửa:
> 1. Đổi `deploy/seed/production-seed-manifest.sha256` mà chưa cập nhật `db/validation/profiles/production-staging-post-seed.json`, nên kiểm E07 đỏ.
> 2. Chưa có test cho ca phiếu nhập sinh lô sau khi đã ký bàn giao.
> 3. Khoá danh mục ghi chủ `M01`, đúng là `M05`.
>
> Các phần tốt của nhánh đã chép sang nhánh chính: sửa `QtRaoQcMigrationDownGuardIntegrationTests`, test Down migration trên DB thật, test truy ngược mẻ về lô trồng, phụ đề nút "tên cây · khu", chế độ tìm "Lô trồng", hiện đơn vị m³.

**Nhánh bảng điều khiển:**
> Không gộp. Nhánh chính đã có bản làm cùng YC-M12-38, 42, 43, nên 28 tệp xung đột, gồm `openapi.json` và kiểu sinh. Các phần nhánh này làm đúng hơn đã lấy sang nhánh chính:
> 1. "% theo gạo" tính bằng `RecipesPage.helpers.ts`. Bản nhánh chính đọc định mức cố định một mẻ, mà công thức chạy thử không lưu số này, nên cột trống. Kèm sửa độ rộng cột.
> 2. KCS đếm theo kỳ đã chọn, kể cả kỳ ngày.
> 3. Test tờ trình đổi số trên PostgreSQL thật, nhãn "Quá hạn", kỳ tuần/tháng; đổi theo tên trường `isOverdue` và liên kết mở đúng phiên bản của nhánh chính.
> 4. Đồng bộ lại `02_API_ENDPOINT_CATALOG.md`.
>
> Phần báo qua tin nhắn ngoài ứng dụng (QT-CHUNG-006) cả hai bản chưa làm, chờ chú chốt kênh.
