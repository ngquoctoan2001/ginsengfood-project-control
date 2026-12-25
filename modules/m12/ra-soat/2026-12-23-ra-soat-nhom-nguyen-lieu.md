# Rà soát cách chia nhóm nguyên liệu và công thức (M1–M2)

23/12/2026 · Mã rà: ops-core `main` `18133f8db` · Dữ liệu: `.99` (bản `9e3e08c22`), chỉ đọc. Chưa sửa dòng mã nào.

## 1. Trả lời ngắn

Bạn thấy đúng. Phần mềm đang có **4 cách chia nhóm** chạy song song, và cùng một nhóm mang tới **6 tên khác nhau** tuỳ chỗ. Có ba nguyên nhân:

1. **Nhiều bảng tên.** Mỗi phiếu tự giữ một bảng tên riêng, sửa chỗ này thì chỗ kia không đổi theo.
2. **Hai cách chia hiện chung một màn.** Có màn vừa ghi «Gia vị, tạo hương» vừa ghi «A2 – Nền dinh dưỡng, nước hầm» cho cùng một dòng tỏi nướng.
3. **Nhóm A1, A2, A3 được tính ở 4 chỗ, theo 4 cách khác nhau.**

Có một lỗi sai hẳn nghĩa: **phiếu nhập nguyên liệu (phiếu 09) ghi A3 là «Cao chiết / nước hầm»**. A3 là nhóm nêm (muối, tiêu, hành lá…), nước hầm thuộc A2. Lỗi này đang có trên `.99`.

**Chuẩn để thống nhất đã có sẵn**, không cần nghĩ ra cái mới:

- Danh mục phân loại V1.2 chia nguyên liệu thành A1, A2, A3 và dặn: mỗi nguyên liệu quản một mã, còn **từng dòng công thức** phải ghi rõ vai trò A1/A2/A3.
- Chú Dũng chốt ngày 19/12 (M12-QT-028): xuất theo nhóm của công thức, gồm «dược liệu và thành phần riêng, nguyên liệu nền, nước hầm, nêm».

Hai nguồn này khớp nhau. Bốn nhóm công thức chính là A1, A2, A3, trong đó A2 tách làm hai.

## 2. Chuẩn đề xuất

| Nhóm lớn (mua hàng, kế hoạch) | Nhóm công thức (công thức, sản xuất) | Ví dụ |
|---|---|---|
| **A1 – Dược liệu, thành phần riêng** | Dược liệu, thành phần riêng | sâm, hạt sen, cá hồi, hoài sơn |
| **A2 – Nền dinh dưỡng, nước hầm** | Nền dinh dưỡng | gạo, bí đỏ, cà rốt |
| | Nước hầm, chiết xuất | củ cải trắng, nước dừa, xương gà |
| **A3 – Gia vị, tạo hương** | Gia vị, tạo hương | muối, tiêu, hành lá, tỏi nướng |
| **B1 – Bao bì cấp 1 (màng)** | không có | cuộn màng |
| **B2 – Bao bì cấp 2 (hộp, thùng)** | không có | hộp, thùng |
| **B3 – Vật tư phụ dùng chung** | không có | tem, băng keo |

Bốn luật đi kèm:

1. **Một màn chỉ dùng một cách chia.** Màn công thức và sản xuất dùng 4 nhóm. Màn mua hàng, kế hoạch và danh mục dùng A1–B3, luôn ghi mã kèm tên.
2. **Dòng công thức quyết định nhóm.** Tỏi nướng nằm ở phần nêm của món này thì dòng đó là A3. Nếu món khác dùng tỏi để hầm thì dòng đó là A2.
3. **Danh mục giữ một nhóm chính cho mỗi nguyên liệu**, lấy theo V1.2 và do người quản danh mục sửa được. Không để máy tự đoán.
4. **Tên nằm ở một chỗ.** Mọi màn, phiếu và lời báo đọc từ đó.

## 3. Bốn cách chia đang chạy song song

| Cách chia | Dùng để làm gì | Vấn đề |
|---|---|---|
| **Nhóm công thức** (4 nhóm, `group_code`) | Chia dòng công thức; công thức phải đủ cả 4 nhóm | Nhiều bộ tên (mục 4) |
| **Nhóm A1–B3** (`material_group`) | Mua hàng, tính nhu cầu, tồn, cảnh báo | Nhiều bộ tên, 4 chỗ tính khác nhau |
| **Vai trò** (`usage_role`, 5 giá trị) | Gần như lặp lại nhóm công thức, chỉ thêm dấu «nguyên liệu neo» | Có hai bảng tên khác nhau, nên tiêu đề nhóm và cột Vai trò trong cùng bảng ghi khác nhau |
| **Loại nguyên liệu** (`ingredient_type`, 7 giá trị) | Kiểm mặn/chay, chặn nguyên liệu chưa phân loại | Trùng hai mã với nhóm công thức nhưng khác nghĩa; không màn nào cho xem hay sửa |

«Mua riêng theo SKU» hay «mua chung» là chuyện khác, do chính sách mua quyết định. Vì vậy tên «Thành phần **riêng của SKU**» cho A1 dễ gây hiểu lầm: hoài sơn, kỷ tử, gừng, táo tàu… đều là A1 nhưng dùng chung nhiều SKU, còn sâm có trong mọi món.

## 4. Cùng một nhóm, mỗi chỗ gọi một tên

### Bốn nhóm công thức

| Chỗ hiện | Nhóm 1 | Nhóm 2 | Nhóm 3 | Nhóm 4 |
|---|---|---|---|---|
| Trang quản trị (bảng tên chung) | Thành phần riêng của SKU | Nền dinh dưỡng | Nước hầm, chiết xuất | Gia vị, tạo hương |
| Cột «Vai trò» trên cùng màn | Thành phần đặc biệt SKU | Dinh dưỡng cơ bản | Nước hầm / chiết xuất | Gia vị / hương liệu |
| App xưởng | Thành phần riêng của SKU | Nền dinh dưỡng | Nước dùng / dịch chiết | Gia vị / hương vị |
| Phiếu 03, câu nhắc | thành phần SKU | nền dinh dưỡng | cốt nước dùng | gia vị/hương |
| Chạy thử, câu báo lỗi | thành phần đặc biệt | nền dinh dưỡng | nước hầm | gia vị |
| Trang truy xuất cho khách, web bán hàng | Quân thần tá sứ | Nền dinh dưỡng | Nước hầm và chiết dịch | Gia vị nêm |
| Cơ sở dữ liệu (không màn nào đọc) | Thành phần đặc thù SKU | Nguyên liệu nền dinh dưỡng | Rau củ chiết dịch tạo nước hầm (dùng chung) | Nguyên liệu nêm & tạo hương vị (dùng chung) |

### Nhóm A1–B3

| Chỗ hiện | A1 | A2 | A3 | B2 | B3 |
|---|---|---|---|---|---|
| Bảng tên chung | Thành phần riêng của SKU | Nền dinh dưỡng, nước hầm | Gia vị, tạo hương | Hộp, thùng | Vật tư phụ dùng chung |
| Phiếu 04 kế hoạch, các phiếu mua | Thành phần đặc thù (Quân-Thần-Tá-Sứ) | Nền dinh dưỡng / nước hầm | Nêm & tạo hương vị | Bao bì cấp 2 (hộp / thùng) | Vật tư dùng chung |
| **Phiếu 09 nhập nguyên liệu** | Thành phần SKU đặc thù | Nền dinh dưỡng (thiếu nước hầm) | **Cao chiết / nước hầm (SAI)** | Bao bì cấp 2 | Vật tư phụ |
| Phiếu 10 nhập bao bì | – | – | – | Bao bì cấp 2 | Vật tư phụ |
| Ngưỡng cảnh báo, chính sách vật tư, bản chụp lệnh sản xuất, dòng phụ của cảnh báo tồn | chỉ ghi «A1» | chỉ ghi «A2» | chỉ ghi «A3» | chỉ ghi «B2» | chỉ ghi «B3» |

Tên cột cũng lệch: «Nhóm», «Nhóm phân loại», «Nhóm nguyên liệu», «Nhóm nguyên vật liệu» và «Nhóm vật tư» đều chỉ cùng một ô.

## 5. Chỗ sai và chỗ gây rối, xếp theo mức cần sửa

| # | Ở đâu | Thấy gì | Mức |
|---|---|---|---|
| 1 | Phiếu 09 nhập nguyên liệu | A3 ghi thành «Cao chiết / nước hầm» | Sai nghĩa |
| 2 | Danh mục trên `.99` | **Tỏi nướng** và **rễ cần tây** đang là A2, V1.2 ghi A3. 32 nguyên liệu A1 đều khớp V1.2 | Sai dữ liệu. Không đổi ngưỡng mua, vì cả hai nhóm này cùng chính sách mua chung 20 mẻ |
| 3 | Thêm nguyên liệu mới trên màn | Không có ô chọn loại nên máy để «chưa phân loại», rồi chặn khi đưa vào công thức. Lời báo lại bảo nhờ quản trị cập nhật, mà quản trị không có chỗ sửa | Kẹt việc (đọc mã thấy, chưa bấm thử) |
| 4 | Thêm nguyên liệu mới trên màn | Ô nhóm chọn sẵn A1, quên đổi là vào nhầm nhóm mà không ai biết | Dễ sai |
| 5 | Phiếu 04 kế hoạch | Tiêu đề 4 nhóm bọc ngoài, tiêu đề A1–A3 bọc trong | Rối nhất với người dùng |
| 6 | Trang hàng bán | Một dòng hiện cả tên nhóm, nhóm A và vai trò | Rối |
| 7 | Công thức, phiếu 12, kết quả chạy thử, bản chụp lệnh | Cột «Vai trò» lặp lại tiêu đề nhóm bằng tên khác | Rối |
| 8 | Bảng gom nhóm khi không rõ dòng công thức | Gừng nướng nằm ở «Thành phần riêng» vì 1 món, trong khi 17 món dùng để hầm | Dễ hiểu lầm |

**Số đo trên `.99`:** 151 trên 972 dòng lệnh sản xuất (khoảng 15,5%) có nhóm công thức không khớp nhóm A. Trong đó 58 dòng là do tỏi nướng và rễ cần tây. 93 dòng còn lại do gừng nướng, táo tàu, đậu xanh có nhiều vai trò mà dòng lệnh chép nhóm chính của danh mục, thay vì lấy theo phần của công thức như V1.2 dặn.

**Sáu nguyên liệu có nhiều vai trò** (số món):

| Nguyên liệu | Vai trò trong công thức | `.99` | V1.2 |
|---|---|---|---|
| Cà rốt | hầm 19, nền 19 | A2 | A2 |
| Đậu xanh không vỏ | nền 18, hầm 1, riêng 1 | A1 | A1 và A2 |
| Gừng nướng | hầm 17, riêng 1 | A1 | A1 |
| Táo tàu | hầm 16, nền 3, riêng 2 | A1 | A1 và A2 |
| Tỏi nướng | nêm 16, hầm 3 | **A2** | **A3** |
| Rễ cần tây | nêm 16, hầm 2 | **A2** | **A3** |

Năm nguyên liệu đang ở A2 chưa có trong V1.2: lá dứa, mướp, nấm hương khô, xương gà, nước lọc. Nhóm A2 hợp lý, chỉ cần bổ sung vào danh mục.

## 6. Vì sao nhóm A lệch

Bốn chỗ tính nhóm A, mỗi chỗ một cách:

| Chỗ | Cách tính |
|---|---|
| `db/seeds/09_ingredient_master_full.sql` | Theo loại nguyên liệu. Ra đúng A3 cho tỏi và rễ cần tây |
| `db/seeds/31_mat01_material_planning_policy_seed.sql` | Chỉ cần một món dùng ở nhóm cao hơn là kéo cả nguyên liệu lên (A1 trước A2 trước A3) |
| `Application/Services/DemandMrp/MaterialPlanningPolicyRules.cs` | Theo nhóm công thức, rồi danh mục, rồi loại; không rõ thì để trống |
| `Infrastructure/…/DemandMrp/MrpPlanningPolicyValues.cs` | Theo một dòng công thức đầu tiên; không rõ thì **mặc định A1** |

Tệp `db/seeds/33_wrf_imp01_raw_material_master_seed.sql` chạy sau cùng, chép kết quả của tệp 31 đè lên danh mục. Đó là lý do tỏi nướng và rễ cần tây thành A2.

## 7. Cách sửa, chia ba đợt

| Đợt | Làm gì | Xong khi | Đụng dữ liệu? |
|---|---|---|---|
| **1. Tên gọi** | Sửa A3 ở phiếu 09. Bỏ các bảng tên riêng, dùng một bảng chung. Chỗ chỉ ghi «A1» thì thêm tên. Tên cột thống nhất: «Nhóm công thức» và «Nhóm mua hàng» | Mỗi nhóm chỉ còn một tên ở trang quản trị, app xưởng và lời báo; có bài kiểm chặn bảng tên riêng mọc lại | Không |
| **2. Màn hình** | Mỗi màn một cách chia. Bỏ cột «Vai trò», chỉ giữ dấu «neo» ở gạo. Thêm ô «Loại nguyên liệu», bỏ chọn sẵn A1 | Thêm được nguyên liệu mới rồi đưa vào công thức mà không cần sửa tay | Không |
| **3. Cách tính** | Dòng lệnh lấy nhóm theo dòng công thức. Bốn chỗ tính còn một. Đưa tỏi nướng, rễ cần tây về A3 | Dòng lệnh **mới** khớp 100%; danh mục khớp V1.2 | Có, 2 nguyên liệu và chính sách mua của chúng. Lệnh cũ giữ nguyên |

Đợt 1 và 2 làm liền được sau khi bạn chốt tên. Đợt 3 đụng dữ liệu trên `.99` nên cần bạn đồng ý riêng.

## 8. Cần bạn quyết

**m12.325 · Tên nhóm 1 (A1)**
- **A (đề xuất).** «Dược liệu, thành phần riêng». Theo đúng lời chú ngày 19/12, bớt hiểu lầm chữ «riêng của SKU».
- B. Giữ «Thành phần riêng của SKU». Ít sửa nhất nhưng sai nghĩa với các vị dùng chung.
- C. «Quân – Thần – Tá – Sứ» như V1.2 và web. Người ở xưởng khó hiểu, và nhóm này còn có cá, thịt.

**m12.326 · Mức sửa**
- **A (đề xuất).** Làm đợt 1 và 2: một bộ tên, mỗi màn một cách chia, bỏ cột «Vai trò».
- B. Chỉ làm đợt 1. Hết loạn tên, nhưng phiếu 04 và trang hàng bán vẫn hiện hai cách chia chồng nhau.

**m12.327 · Tỏi nướng, rễ cần tây và cách tính (đợt 3)**
- **A (đề xuất).** Đưa về A3 theo V1.2, gộp bốn chỗ tính làm một. Có sửa dữ liệu trên `.99`, sao lưu trước.
- B. Giữ A2 và sửa V1.2 theo phần mềm. Khi đó hai thứ gia vị vẫn nằm chung nhóm với gạo và nước hầm.

**m12.328 · Tên cho khách xem (trang truy xuất, web bán hàng)**
- **A (đề xuất).** Giữ «Quân thần tá sứ…», hỏi chú trước khi đổi. Hai nơi này đang khớp nhau, và đây là lời giới thiệu sản phẩm với khách.
- B. Đổi theo tên nội bộ. Phải sửa cả kho bán hàng, cần Phúc phối hợp.

Trả lời mẫu: `ok m12.325 A, 326 A, 327 A, 328 A`.

## 9. Chưa kiểm

- Chưa mở từng màn trên `.99` để nhìn; các tên ở trên lấy từ mã. Riêng dòng sai của phiếu 09 đã đối chiếu có trong bản đang chạy.
- Dòng 3 ở mục 5 là đọc mã suy ra, chưa thử thêm nguyên liệu thật.
- Chưa chạy bài kiểm hay dựng bản nào, vì lượt này chỉ rà.
- Chú đã chốt bỏ bột ngọt khỏi công thức (QT-CHUNG-086, 21/12). Mì chính vẫn đang hoạt động trong A3 trên `.99`; đây là việc riêng, không gộp vào ba đợt trên.

## Phụ lục: chỗ phải sửa (cho người viết mã)

Đường dẫn tính từ `apps/admin-web/src/` nếu không ghi khác.

- **Bảng tên chung, giữ lại:** `lib/ui/value-labels/catalog.ts:48-55`, `:109-123`.
- **Bảng tên riêng, bỏ:** `features/operational-forms/material-intake/materialIntakeForm.config.ts:79-86` · `…/packaging-intake/packagingIntakeForm.config.ts:71-75` · `…/mrp-run/mrpRunForm.config.ts:122-129` · `lib/status/usage-role-labels.ts` · `apps/shopfloor-pwa/src/lib/pwa/shopfloor-labels.ts:53-58`.
- **Câu chữ viết thẳng:** `…/formula-resolution/formulaResolutionForm.config.ts:218` · `features/recipes/RecipesPage.pilot-errors.ts:20` · `Application/Commands/Production/ExecuteMaterialIssue/ExecuteMaterialIssueHandler.cs:288-295`.
- **Chỉ ghi mã A1–B3:** `lib/ui/status-maps/demand-mrp.ts:61-68` · `MaterialWarningThresholdPage.tsx:149-151` · `material-planning/MaterialPlanningPolicyTab.parts.tsx:257-259` · `ProductionOrderSnapshotPanel.tsx:96-98` · `RawWarehouseStockPage.helpers.tsx`.
- **Hai cách chia chồng nhau:** `…/core/IngredientTableGroups.tsx` (tham số `purchasing`) · `…/mrp-run/MrpRunFormMrpBoardBlock.tsx:189` · `features/sellable/SellablePage.components.tsx:483-508`.
- **Cột «Vai trò»:** `features/recipes/RecipesPage.components.tsx:345-352` · `MaterialIssueRequestFormRequestBlock.tsx:53,71` · `PilotRunResultFormIngredientBlock.tsx:67` · `ProductionOrderSnapshotPanel.tsx:160`.
- **Danh sách viết cứng, sẽ cũ khi công thức đổi:** `lib/ui/ingredient-catalog.ts` (55 mã, hiện khớp 100%).
- **Loại nguyên liệu, chọn sẵn A1:** `features/master-data/screens/IngredientsListPage.tsx:80,96` · `RecipeIngredientPolicyGuard.cs` (`EnsureLinePolicy`).
- **Tên cho khách:** `Application/Mappings/Trace/PublicTraceMediaSections.cs:18-24`, đổi được bằng cấu hình `public_trace.ingredient_group_label.*`.
- **Bài kiểm đang giữ tên cũ:** `operational-forms-sheet-vocabulary.test.ts:114` · app xưởng `evidence-reuse`, `material-groups`, `operator-presentation`, `trace-summary-card` · truy xuất `PublicTraceMediaLibraryTests.cs`, `PublicTraceFieldPolicyWp33P9IntegrationTests.MediaLibrary.cs`, `public-trace-media-sections.test.ts`.
- **Nguồn chuẩn:** `docs/orthers/Danh mục phân loại nhóm nguyên liệu vật tư.md` (V1.2, lưu ý cuối mục 2.3) · M12-QT-028 trong `HO-SO.md` của chú · D-m12-229, D-m12-240, D-m12-243.
