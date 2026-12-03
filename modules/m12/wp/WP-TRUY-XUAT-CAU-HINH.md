# WP-TRUY-XUAT-CAU-HINH — trang truy xuất công khai: thêm mục mới bật/tắt trên giao diện (mặc định tắt)

Lập 03/12/2026 · phiên m12 fork 2 · quyết định D-m12-185 · luật `docs/quy-tac/truy-xuat-cong-khai.md` (ops-core `2805d4946`, CHỜ DUYỆT)
Repo: `C:\Projects\ginsengfood-ops-core`, nhánh `main`. Mức kiểm: **Thường** (D-lead-064).

## Đích
Chủ hệ thống bật/tắt trên màn "Trường hiển thị" (đã có, D-m12-129) **thêm các mục mới**, mỗi mục **mặc định tắt**. Bộ 16 trường đã chốt
giữ nguyên trạng thái bật. Nhóm cấm giữ khoá cứng. Bật QR công khai vẫn bấm tay (không đụng).

## Hiện trạng mã (đọc trước, dùng graphify trước khi grep tràn)
- Danh sách trường: `services/operational-api/src/Ginsengfood.Operational.Application/Mappings/Trace/PublicTraceMapper.cs`
  (`PublicFieldCodes`, `RequiredValidFieldCodes`, `ForbiddenFieldCodes`, `ValueWhenAllowed`, `CountLeakage`).
- Khoá: `…/Mappings/Trace/PublicTraceFieldLock.cs` (trường không thuộc `PublicFieldCodes` = `NOT_PUBLISHABLE`, deny by default).
- Dòng chiếu: `…/Infrastructure/Persistence/Writers/Trace/EfPublicTraceProjectionWriter.cs` + khoá `PublicTraceProjectionKeys`
  (`WriterOwned`); nội dung SKU đọc qua `IProductPublicContentReadPort.GetEffectiveAsync` (có `PublicName`, `PublicSafeDescription`,
  thành phần, định vị, hướng dẫn, câu lợi ích — xem `ProductPublicContentResponse`).
- Chính sách: bảng `op_public_trace_policy`, seed 12 (ép `is_public=false` cho dòng khoá mỗi lần deploy), tài liệu
  `docs/software-specs/data/csv/public_trace_policy.csv`.
- Admin: `apps/admin-web/src/features/traceability/public-content/PublicTraceFieldPolicyTab.tsx` (tự liệt kê dòng chính sách; kiểm nhãn
  tiếng Việt cho mã trường/nhóm mới ở value-labels).
- Trang công khai: `apps/public-trace` (route `app/trace/[qrCode]/page.tsx`, kiểu `PublicTracePublicResponse`).

## Việc (đợt 1, gói này)
Thêm 6 mã trường công khai mới, **mặc định `is_public = false`**, có chỗ hiện trên trang, đi đủ đường: chính sách → dòng chiếu → mapper (lọc
theo chính sách) → DTO công khai → trang `apps/public-trace` → màn admin (nhãn):
| Mã | Nhóm | Lấy từ | Hiện trên trang |
|---|---|---|---|
| `ingredient_summary` | PRODUCT_CONTENT | nội dung công khai SKU đã duyệt (tóm tắt thành phần) | "Thành phần" |
| `usage_instructions` | PRODUCT_CONTENT | nội dung công khai (hướng dẫn sử dụng) | "Hướng dẫn sử dụng" |
| `product_positioning` | PRODUCT_CONTENT | nội dung công khai (định vị) | "Định vị sản phẩm" |
| `benefit_statement` | PRODUCT_CONTENT | nội dung công khai (câu lợi ích) | "Lợi ích" |
| `production_journey` | PRODUCTION | công đoạn của mẻ đã hoàn thành (tên công đoạn + NGÀY hoàn thành; KHÔNG người, thiết bị, số lượng, hao hụt, giờ, mã nội bộ) | "Hành trình sản xuất" |
| `qc_release_summary` | QC_RELEASE | KCS thành phẩm của mẻ đã hoàn tất ĐẠT (chữ "Đạt" + ngày; KHÔNG chi tiết lỗi, chỉ tiêu, người ký) | "Kiểm tra thành phẩm" |
- Chữ hiện ra phải qua cùng bộ lọc an toàn như mô tả (`SafeDescription`/`IsSafe`, tiền tố số chứng từ nội bộ, độ dài giới hạn).
- Seed/migration thêm 6 dòng chính sách `is_public=false`, `ACTIVE`; **seed chạy lại không được ghi đè lựa chọn bật/tắt của người dùng**
  trên các dòng không khoá (chỉ chèn khi chưa có). Cập nhật `public_trace_policy.csv` cho khớp.
- Bộ 16 trường đã chốt: không đổi trạng thái. Nhóm cấm và `ForbiddenFieldCodes`: không đổi.
- Không đụng luồng bật/tắt QR công khai, không thêm tự bật.

## Ngoài phạm vi (đợt 2, gói riêng)
Ảnh/video (công đoạn + bằng chứng nguồn gốc vùng nguồn): cần chỗ chứa/phục vụ tệp công khai dưới `trace.ginsengfood.vn` và màn chọn tệp công khai —
xem `wp/BAN-GIAO-ANH-NGUON-GOC.md`. Không làm trong gói này.

## Xong khi
- Test lọc xanh: mapper (trường tắt thì không lộ, bật thì hiện; `CountLeakage` tính trường mới), khoá (6 mã mới không khoá; nhóm cấm vẫn khoá),
  writer (dòng chiếu có 6 khoá mới, chữ không an toàn bị bỏ), seed (chèn 6 dòng tắt, chạy lại không đè), trang public-trace (mục chỉ hiện khi có giá trị),
  admin (nhãn tiếng Việt cho mã/nhóm mới).
- `dotnet build` + `pnpm` typecheck/lint phần đã đổi đạt. Diff gọn, không đổi hành vi 16 trường cũ.
- Báo lại: danh sách tệp đổi, lệnh test đã chạy + kết quả, việc cần khi lên `.99` (migration? seed? build lại public-trace/admin-web?).
