# M7 · Thư viện nhân vật, nhóm, địa điểm: phân tích và kế hoạch

Ngày 09/12/2026 · phiên m7 · gói **WP54** (đề xuất) · trạng thái **ĐÃ CHỐT 09/12 (D-m7-224…227), đang triển khai theo sóng**; khi §0 khác các phần dưới thì §0 thắng.
Nguồn: yêu cầu của Toàn 09/12 (có ảnh chụp popup), ba lượt khảo sát chỉ đọc trên repo M7 `32a47260` (dữ liệu và API; giao diện web; luật, quyết định, đăng ký). Không chạy test, không gọi .63. Kế hoạch không ghi ngày; mỗi gói có "bắt đầu khi" và "xong khi".

## 0. Toàn đã chốt 09/12 (thắng mọi chỗ khác trong phiếu)

| Câu | Toàn trả lời | Đổi so với đề xuất | Sổ |
|---|---|---|---|
| m7.330 | "tạo bình thường nhé, sửa lại dựng khung hình luôn" | Nghề y tế tạo như mọi nghề; sửa bộ chặn dựng khung hình cho nhân vật và bối cảnh y tế chủ ý (vẫn chặn chứng thực, công dụng) | D-m7-224 |
| m7.331 | "thêm con nít luôn" | Có trẻ em (tuổi 0–17); đề xuất cũ "chỉ người lớn" bỏ | D-m7-224 |
| m7.332 | bệnh viện, phòng khám bình thường; lớp học có học sinh cấp 1–3 và sinh viên | Bỏ cấm bệnh viện, phòng khám; lớp học không giới hạn người lớn | D-m7-224 |
| m7.333, 334, 335, 338, 339 | oke | Giữ đề xuất | D-m7-227 |
| m7.336 | "ko duyệt hết luôn, mặc định là duyệt" | Bỏ duyệt cho **mọi** mục, kể cả ảnh tải lên; chỉ còn rào đồng ý người trong ảnh (CHECK 06) | D-m7-225 |
| m7.337 | "tại sao ko, phải mở rộng đa dạng lên chứ" | Làm ngay video về nhóm và bối cảnh từ địa điểm thư viện (T261 vào gói) | D-m7-226 |

Phiên tự chọn mặc định, ghi ở D-m7-224: hư cấu, không tên người nổi tiếng, không tên và logo cơ sở có thật, không nhắm công dụng sản phẩm vào trẻ em và nhóm dễ tổn thương (FR-CLM-010). Luật nghiệp vụ mới (trẻ em, nghề y tế, lớp học) viết `docs/quy-tac/` CHỜ chú Dũng duyệt; dev/test không chặn, không vận hành trên giao diện thật khi chưa duyệt.

## 1. Yêu cầu của Toàn, chia thành sáu nhóm

| # | Yêu cầu | Đối tượng |
|---|---|---|
| Y1 | **Quan hệ nhóm người**: gia đình (bao nhiêu người, có những ai), công ty, lớp học…; vẫn có nhân vật lẻ; có nhóm người nước ngoài làm nghề này nghề kia; để làm video về cả nhóm | Nhân vật |
| Y2 | **Địa điểm có nhiều khu vực**: nhà máy gồm kho lạnh, kho nguyên liệu, kho thành phẩm; nhà riêng gồm phòng khách, bếp, sân vườn; công ty gồm văn phòng, phòng ăn, phòng tie break; bộ ảnh đi với những nhân vật nào; thêm, sửa, xoá linh hoạt; có bộ lọc | Quang cảnh, nhà máy |
| Y3 | **Tạo hàng loạt có ý đồ**: ô tùy chọn ghi yêu cầu ("các nhân vật nước Đức làm nghề gì", "một gia đình gồm những ai"); tạo thông minh theo quan hệ | Nhân vật, bối cảnh |
| Y4 | **Popup xem ảnh**: hết hai dải trống; nút qua trái, qua phải để xem ảnh khác trong bộ | Nhân vật, quang cảnh, nhà máy |
| Y5 | **Bỏ duyệt**: bộ ảnh tạo ra mặc định đã duyệt và kích hoạt; chỉ còn ngừng kích hoạt và kích hoạt lại | Mọi bộ ảnh |
| Y6 | **Giao diện**: khối "Đặc điểm nhận diện" lên bên phải của tên, loại, tuổi; phân trang 24 ảnh (4 dòng × 6); thêm bộ lọc; phần "lời đọc" không dùng thẻ ảnh | Thư viện |

## 2. Hiện trạng

| Mục | Có gì | Bằng chứng |
|---|---|---|
| Nhân vật | Bảng `gh_character` mỗi dòng một phiên bản (mã `character_code`, tên, tuổi, giới tính, nghề là chữ tự do, giọng, ảnh gốc, trạng thái DRAFT/ACTIVE/RETIRED). **Chưa có cột quốc tịch, nhóm, quan hệ.** Quốc tịch (ISO-2, mặc định VN), chiều cao, trang phục… nằm trong JSON `profile` của `gh_character_generation`. | `MG/20261117033418_L10_ReferenceLibraryCore.cs:120-184`; `CharacterGeneration.cs:9-11,73` |
| Bộ ảnh quang cảnh, nhà máy, sản phẩm | `gh_library_image_set`: `category` PRODUCT/SCENE/FACTORY/FRAME, `scene_tag`, trạng thái **chỉ ACTIVE/RETIRED, không có trigger**; mục ảnh có 7 góc 16:9; tối đa 200 mục mỗi bộ. **Chưa có địa điểm cha, nhóm hay liên kết nhân vật.** | `20261127090000_L10_ImageSets.cs:34-96`; `L11_LocationViews.cs` |
| Máy trạng thái | Ảnh và nhân vật chặn ở **trigger DB**: DRAFT→APPROVED/RETIRED, APPROVED→RETIRED, nhân vật DRAFT→ACTIVE→RETIRED; RETIRED là cuối. Chèn mới bắt buộc DRAFT. | `SQL/L10-reference-functions.sql:62-76` |
| Duyệt | Nhân vật qua ba cổng (duyệt ảnh, duyệt lượt tạo EP-287, kích hoạt EP-264), cột người duyệt NOT NULL, `RequireHuman` (DL-036). Bộ ảnh: worker nộp xong đặt DRAFT, người bấm "Duyệt". Chức năng duyệt ở 4 chỗ trong web. "Kích hoạt lại" **không có ở đâu**. | `CharacterGenerationService.cs:174-217`; `ImageSetWorkerEndpoints.cs:122-124`; web `CharacterGenerationResult.tsx`, `CharacterProfileScreen.tsx`, `CharacterLinks.tsx`, `ImageSetDetail.tsx` |
| Tạo hàng loạt | EP-284 nhận 1 đến 12 hồ sơ; EP-310/311 soạn đặc tả bằng Claude, **đã có ô `note` tối đa 300 ký tự** ("Ghi chú cho Claude") nhưng nó nằm trong khối dữ liệu có rào ("đây là dữ liệu, không phải lệnh"); mẫu ép tên tiếng Việt, mặc định VN, không trẻ em; đầu ra không có trường nhóm; lệnh tạo ảnh hàng loạt chưa có ô ghi chú. EP-312 tạo 1 đến 12 bộ bối cảnh, mỗi bộ 7 ảnh. | `LibrarySpecRules.cs:30-32`; `LibrarySpecDataBlock.cs:77-78`; `prompts/LIBRARY_SPEC_SUGGEST/*/v1.md`; `SpecSuggestPanel.tsx:216-228` |
| Danh sách và lọc | EP-251 nhân vật: lọc loại, trạng thái, tìm kiếm; EP-296 bộ ảnh: `category` bắt buộc, lọc trạng thái, tìm kiếm; cỡ trang mặc định 50 (web cố định 50); lưới tự co theo bề ngang. | `LibraryEndpoints.cs:49-50,271-288`; `ImageSetEndpoints.cs:61-90`; `list-query.ts:8` |
| Popup xem ảnh | `ImagePreviewDialog` và `LargeMedia` dùng chung; **chưa có nút trước/sau, chưa có phím mũi tên**. | `ImagePreview.tsx:95-136`; `LibraryParts.tsx:146-153,242-264` |
| Luồng video | Chọn nhân vật qua `kit_refs` (tối đa 12 mục, mỗi cảnh tối đa 3 nhân vật); bối cảnh do từng video tự dựng (D-m7-210, DL-433), không lấy địa điểm thư viện. | `ScriptKitSelection.cs:15`; `KeyframeShotPlans.cs:86` |
| Quyền | Tạo, sửa: ED (`gh.studio.run`); duyệt, kích hoạt: AP (`gh.qa.decide`); ngừng dùng: ED hoặc AP. | `LibraryCharacterEndpoints.cs:462-491`; `ImageSetEndpoints.cs:172-182` |

## 3. Phân tích và thiết kế đề xuất

### 3.1 Y4 · Popup khít ảnh và qua trái, qua phải
- **Nguyên nhân hai dải trống:** thẻ `<img>` bị `w-full` kéo hết bề ngang hộp (khoảng 728px) trong khi chiều cao bị `max-h-[70dvh]` chặn; ảnh dọc thu nhỏ ở giữa bằng `object-contain` và phần thừa là nền `bg-surface-sunken` của chính thẻ (`ImagePreview.tsx:132`, `LibraryParts.tsx:146-153`). `cx` chỉ là `clsx` (không có tailwind-merge) nên phải bỏ `w-full` chứ không chồng `w-auto`.
- **Sửa:** ảnh `w-auto max-w-full max-h-[70dvh]`, ô lỗi `BlockedTile` giữ `w-full` riêng; hộp có thể thêm kích thước ôm ảnh. Cùng lỗi ở `MediaViewerDialog.tsx`, `ReferenceImageTab.tsx` và popup riêng của bộ quang cảnh, nhà máy (`ImageSetItemDialog`).
- **Qua trái, qua phải:** tạo một thành phần xem ảnh dùng chung (`ImageLightbox`) nhận danh sách có thứ tự và chỉ số hiện tại, nút trước/sau, phím ← →, bộ đếm "3 / 12", trả focus khi đóng. Muốn có danh sách thì nâng trạng thái mở lên thành phần cha (bộ ảnh của nhân vật, ảnh bìa, bảng nhân vật, bộ quang cảnh, nhà máy, kho ảnh tham chiếu, media). Trang lượt và Bảng luồng có viewer riêng, không bị ảnh hưởng.

### 3.2 Y6 · Giao diện
- **Thông tin phiên bản:** khối "Đặc điểm nhận diện" hiện nằm ở `ApprovedCharacterImageSet` (`CharacterImageGallery.tsx:153-178`), xếp dọc bên dưới nên bên phải của tên, loại, tuổi trống (`CharacterProfileScreen.tsx:185-239`). Tách khối ra thành thành phần riêng và đặt vào cột phải của lưới `[14rem | 1fr]` trên desktop, dưới cùng cột thông tin khi hẹp.
- **Phân trang 24:** đổi `LIST_PAGE_SIZE` và `page_size` của nhân vật, ảnh tham chiếu, media, bộ ảnh sang 24; lưới 6 cột cố định từ cỡ lg trở lên (4 dòng); các test ghim `page_size=50` sửa theo. Mặc định phía máy chủ EP-251 là 50 và EP-296 là 25: web truyền rõ 24, giữ nguyên mặc định máy chủ.
- **Bộ lọc:** nhân vật thêm quốc tịch, nghề, giới tính, khoảng tuổi, nhóm, "lẻ hay thuộc nhóm"; bộ ảnh thêm địa điểm, loại địa điểm, nhãn quang cảnh, nhân vật hoặc nhóm liên quan. Mở rộng `SPECS`/`ALLOWED` của `library-model.ts` và `FilterBar` (hiện chỉ có ô tìm kiếm và danh sách chọn).
- **Lời đọc:** tab `loi-doc` dùng thẻ ô vuông giống thẻ ảnh dù âm thanh không có ảnh bìa (`LibraryParts.tsx:218-225`, `MediaTab.tsx:75-117`). Đổi sang dòng gọn: tên mục, lượt/cảnh, thời lượng, trình phát `<audio controls>` (đã có trong `MediaFrame mode="full"`), nút tải. Cần một kiểu hàng cho `ListArea`.

### 3.3 Y5 · Tạo là duyệt, ngừng, kích hoạt lại
- **Tạo là duyệt (mọi mục thư viện, D-m7-225):** worker nộp ảnh xong, cùng giao dịch chuyển DRAFT→APPROVED (DB cấm chèn thẳng APPROVED nên đi hai nước). Nhân vật gộp ba cổng thành một bước: duyệt 12 ảnh, lập phiên bản, kích hoạt (các CHECK `ck_gh_character_07/08` và quan hệ lượt tạo ↔ phiên bản buộc đúng thứ tự). Ghi `approved_by_sub`, `activated_by_sub` là **người bấm tạo**, audit ghi lý do `CREATE_IS_APPROVE`; cần DL mới nới DL-036 đúng chỗ này (m7.336).
- **Không giữ bước duyệt nào (D-m7-225):** ảnh tải lên cũng đã duyệt khi tạo. Còn đúng một rào dữ liệu: ảnh có người phải có `consent_id` (CHECK 06, trigger đồng ý, nhân vật REAL theo K.1); đó là đồng ý của người trong ảnh, không phải bước duyệt. Mục DRAFT/REVIEW có sẵn chuyển thành đã duyệt bằng migration.
- **Bỏ nút duyệt** ở bốn chỗ web; bỏ `APPROVE` và cờ `canApprove` ở EP-301 cho bộ ảnh AI. `DISCARD_DRAFT` mất đối tượng (hết ảnh DRAFT): chỗ bỏ ảnh xấu nay là "ngừng từng ảnh".
- **Kích hoạt lại:**
  - Bộ ảnh (không có trigger): đổi nghĩa "ngừng bộ" thành chỉ đổi `status` của bộ (không ngừng từng ảnh, mọi truy vấn chọn ảnh đã lọc bộ ACTIVE); thêm hành động ACTIVATE; chỉ mục duy nhất theo SKU của bộ sản phẩm có thể cản bật lại bộ trùng SKU (trả lỗi rõ).
  - Nhân vật và từng ảnh (trigger cấm quay lại): đề xuất **phương án A**: migration thêm nước RETIRED→ACTIVE (nhân vật) và RETIRED→APPROVED (ảnh), giữ danh tính ảnh và audit. Phương án B: tạo phiên bản mới từ bản ngừng rồi kích hoạt (không đổi trigger, nhưng chỉ mục duy nhất theo tệp buộc sao tệp thành ảnh mới).
  - K.8 giữ nguyên (chặn ngừng dùng khi lượt chưa kết thúc đang dùng); kích hoạt lại không bị chặn. 12 bộ đã ngừng cả loạt ở D-m7-216 sẽ bật lại được.
- **Vùng Nguy hiểm:** bỏ duyệt (đổi ai được tạo ảnh APPROVED, ảnh đi ra ngoài qua `OutboundImageGate`) và migration nới trigger: một verifier độc lập ở cổng (D-lead-064).

### 3.4 Y1 + Y2 · Nhóm nhân vật và địa điểm
Mô hình đề xuất (migration mới, lát L10, sau `20261204080000_L11_ProductVisual`; thêm bảng nên **Thường**):

| Thực thể | Cột chính | Ghi chú |
|---|---|---|
| `gh_character_group` (nhóm) | `group_code` duy nhất, `name` ≤ 120, `group_type` (FAMILY, COMPANY, CLASS, TEAM, FRIENDS, OTHER, danh sách là cài đặt sửa được trên UI), `nationality_code` tùy chọn, `description` ≤ 1000, `status` ACTIVE/INACTIVE (kích hoạt lại được) | Nhóm nước ngoài = `nationality_code` khác VN |
| `gh_character_group_member` | `group_id`, `character_code`, `role_label` ≤ 40 ("bố", "mẹ", "trưởng phòng"), `sort_no`; duy nhất theo (nhóm, mã nhân vật) | Trỏ **mã** nhân vật, không trỏ dòng phiên bản; quan hệ nhiều-nhiều, nhân vật lẻ không có dòng nào |
| `gh_library_venue` (địa điểm) | `venue_code`, `name`, `venue_type` (FACTORY, HOME, OFFICE, SCHOOL, OTHER, cài đặt), `description`, `status` | "Lớp học" chung chung, không tên trường thật |
| cột mới của `gh_library_image_set` | `venue_id` tùy chọn, `space_label` ("kho lạnh"), `sort_no` | Mỗi **khu vực = một bộ ảnh 7 góc có sẵn**; địa điểm chỉ gom các bộ |
| `gh_library_link` | `owner_type` (VENUE, SET), `owner_id`, `target_type` (CHARACTER, GROUP), `target_ref` | "Bộ ảnh này, địa điểm này đi với nhân vật hoặc nhóm nào": liên kết gợi ý để lọc, không bắt buộc |
| cột mới của `gh_character` | `nationality_code` (chép từ `profile` khi kích hoạt, lấp dữ liệu cũ từ JSON) | Cần để lọc; tên thuộc tính JSON chưa kiểm, gói thực hiện phải đọc lại |

- **API mới** (EP đề xuất từ EP-316; quyền dùng lại ED, AP có sẵn, không thêm vai): danh sách và chi tiết nhóm; tạo và sửa nhóm kèm thành viên; ngừng hoặc kích hoạt lại nhóm; danh sách, chi tiết, tạo, sửa, ngừng hoặc kích hoạt địa điểm (chi tiết trả các khu vực và liên kết); đặt liên kết; hành động kích hoạt lại cho nhân vật và ảnh; mở rộng bộ lọc EP-251 và EP-296. Mọi POST có `Idempotency-Key`, mọi đổi có audit. Danh sách lọc phân trang theo cỡ trang 24.
- **"Xoá" linh hoạt (m7.333):** nút "xoá" ở giao diện là **ngừng kích hoạt** (giữ dòng và sha256 theo K.3); xoá thật chỉ với liên kết và dòng thành viên nhóm, không với ảnh.
- **Chống trùng đặc tả** (DL-432: cùng giới, tuổi lệch ≤ 5, cùng nghề, tóc hoặc mặt giống thì loại) sẽ loại nhầm anh chị em hay vợ chồng trong một nhóm: **miễn trong phạm vi một nhóm**, vẫn so với phần còn lại của thư viện.
- **Màn mới:** "Nhóm nhân vật" (SCR-76: danh sách lọc, chi tiết thành viên kèm vai, thêm bớt, đổi vai) và "Địa điểm" (SCR-77: danh sách, chi tiết với các khu vực là bộ ảnh, liên kết nhân vật/nhóm, thêm khu vực bằng luồng tạo bộ có sẵn); thêm hai tab vào `LibraryScreen.tsx`, mở rộng bộ lọc các tab nhân vật và bộ ảnh.

### 3.5 Y3 · Tạo hàng loạt có ý đồ
- **Ô "Yêu cầu thêm" tùy chọn:** hiện `note` ≤ 300 ký tự nằm trong khối dữ liệu có rào nên Claude coi là dữ liệu, không làm theo một câu dài như "một gia đình gồm những ai". Đề xuất đưa vào **lời dặn biên tập** (thêm mục đích `LIBRARY_SPEC_SUGGEST` vào `AiEditorInstruction.Purposes`, tối đa 2.000 ký tự, đi qua bộ chặn như lời dặn biên tập của prompt ảnh) và thêm mục `## Lời dặn biên tập` vào hai mẫu soạn đặc tả. Hai mẫu bị ghim `content_sha256` nên đổi bằng migration (DL-353, miễn eval theo DL-432). Đặt ô cho **cả hai bước**: soạn đặc tả (Claude) và, khi cần, ghi chú đi kèm lượt tạo ảnh.
- **Trường có cấu trúc đi kèm** (dễ kiểm soát hơn chữ tự do): loại nhóm, số người, quốc tịch, danh sách nghề gợi ý. Đầu ra mẫu đổi sang `character-specs-2`: thêm đối tượng `group` (tên, loại, danh sách thành viên có `role_label`) khi yêu cầu là một nhóm. Tạo hàng loạt xong thì lập luôn nhóm và thành viên trong cùng giao dịch.
- **Số lượng:** hiện `count` tối thiểu 6 (`LibrarySpecRules.cs:30`), nên một nhóm 3 đến 5 người chưa soạn được; hạ tối thiểu xuống 1 và tối đa vẫn 12. Nhóm lớn hơn 12 người: gộp nhiều lượt vào cùng nhóm (nhóm được thêm thành viên về sau).
- **Quốc tịch và tên:** mẫu ép tên Việt, mặc định VN; sửa tại chỗ cho phép tên và nét mặt theo quốc tịch được yêu cầu. Giọng đọc hiện chỉ có tiếng Việt: nhân vật nước ngoài vẫn đọc giọng Việt, ghi vào luật.
- **Bối cảnh hàng loạt (EP-312):** đổi thành "địa điểm kèm khu vực": nhập loại địa điểm, tên, danh sách khu vực (hoặc để Claude đề xuất), **ô chọn số góc** (mỗi khu vực tốn 7 ảnh, tối đa 12 bộ một lượt, hạn mức ảnh trong ngày của Codex chưa đo). Cùng ô yêu cầu thêm. Chống bấm hai lần theo mẫu DL-438.

### 3.6 Luật và nội dung bị chạm
- **Nghề y tế (m7.330, D-m7-224):** tạo như mọi nghề. Sửa bộ chặn dựng khung hình (nhóm `IMG_VI_MEDICAL_PERSONNEL`, gói EN y tế: áo blouse, ống nghe, tổ hợp doctor/nurse/hospital + hành động) để không chặn nhân vật và bối cảnh y tế chủ ý, vẫn chặn lời chứng thực và công dụng (VN-FOOD-07, DL-049). Bỏ ví dụ "bác sĩ thú y" thành ghi chú đã hợp lệ. Vùng Nguy hiểm vì chạm bộ chặn nội dung.
- **Trẻ em (m7.331, D-m7-224):** có trẻ em, tuổi 0–17 theo nhóm tuổi (sơ sinh, mầm non, cấp 1, cấp 2, cấp 3). Đồng bộ miền tuổi EP-284 (hiện ≥ 18) và EP-262 (0–120), bỏ câu "không trẻ em" ở mẫu soạn đặc tả, prompt ảnh vẫn "fictional". Giữ FR-CLM-010 và `EN_SENSITIVE_TARGETING`: không nhắm công dụng sản phẩm vào trẻ em. Rủi ro nhà cung cấp ảnh từ chối đã được Toàn nhận.
- **Lớp học, công ty, bệnh viện (m7.332, D-m7-224):** lớp học có học sinh cấp 1–3 và sinh viên; bệnh viện, phòng khám làm bối cảnh được. Bỏ cấm cơ sở y tế và trường học ở `boi-canh-video.md` luật 3 và mẫu `LIBRARY_SPEC_SUGGEST_SCENE`. Giữ mặc định: không tên và logo cơ sở có thật.
- **Người thật và nhãn AI:** K.1, DL-308, M7-QT-001: mọi nhân vật nhóm hay nước ngoài đều hư cấu, không dùng tên người nổi tiếng. Nhãn AI chỉ ở caption và manifest (DL-332, DL-368). Bỏ duyệt đồng nghĩa không còn mắt người soát nét mặt giống người thật; rủi ro tương tự đã được chấp nhận ở DL-332 và D-m7-213, ghi lại một lần.
- **Bài học lỗi hình** (bao bì giả D-m7-217, logo "Kraft", nhân vật lệch giữa các cảnh D-m7-167): bộ kiểm `CHARACTER_MISMATCH` giữ nguyên; nhóm nhiều người làm tăng nguy cơ lệch gương mặt giữa các cảnh.
- **Phải sửa lời luật:** FR-STU-016 (tiêu chí 2, 3) và SCR-71, SCR-72 (bỏ nút duyệt); FR-STU-019 tiêu chí 3 và DL-435 (nhắc ảnh DRAFT, ngoại lệ D-m7-213 thành luật chung; mã nhánh `RunVideoSetting` và cổng `IRunSettingImages` thành thừa); `boi-canh-video.md` lên v1.2 (luật 5 còn ghi "4 ảnh 9:16", luật 6); K.2 (vai duyệt) và K.6 (đủ 6 cảm xúc) hết nghĩa; `data-catalog.md:1195,1219` (nước chuyển trạng thái). `OutboundImageRules` và FR-STU-017 (6) "chỉ ảnh APPROVED" giữ nguyên.

### 3.7 Làm video về một nhóm và bối cảnh từ địa điểm thư viện (làm ngay, m7.337, D-m7-226)
Nằm trong gói (T261, sóng 3, sau T253–T255). Cần năm việc

## 4. Câu đã chốt (bảng đề xuất gốc, giữ để tra; §0 thắng khi khác)

| Câu | Nội dung | Đề xuất | Hệ quả nếu khác |
|---|---|---|---|
| m7.330 | Nghề y tế khi tạo nhân vật | Không tạo nhân vật nghề y tế người; danh sách nghề cấm là cài đặt sửa trên UI | Cho phép thì phải sửa bộ chặn video (Nguy hiểm) hoặc nhân vật tạo được mà không dùng được |
| m7.331 | Trẻ em trong gia đình | Chỉ người lớn từ 18; đồng bộ EP-262 | Có trẻ em: cần nguồn pháp lý và luật riêng |
| m7.332 | Lớp học, công ty | Cho lớp học chung chung, người lớn, không tên trường thật; cấm bệnh viện, phòng khám | Giữ cấm cứng: bỏ ví dụ lớp học |
| m7.333 | "Xoá" | Ngừng kích hoạt (giữ dòng, sha256); xoá thật chỉ liên kết và thành viên nhóm | Xoá thật ảnh: vi phạm K.3, cần luật lưu giữ |
| m7.334 | Kích hoạt lại nhân vật và ảnh | A: migration nới trigger (giữ danh tính, audit) | B: tạo phiên bản mới, không đổi trigger nhưng sao tệp |
| m7.335 | Mô hình quan hệ | Nhiều-nhiều (một nhân vật thuộc nhiều nhóm); vai theo từng nhóm; bộ ảnh gắn địa điểm; "đi với nhân vật nào" là liên kết gợi ý | Một-một: đơn giản hơn nhưng không linh động |
| m7.336 | Bỏ duyệt | Chỉ ảnh AI không có người: tạo là duyệt, người bấm tạo ghi làm người duyệt (nới DL-036 đúng chỗ này); ảnh tải lên và ảnh có người vẫn duyệt tay | Bỏ duyệt cả ảnh tải lên: mất mắt người soát bao bì, logo, người thật |
| m7.337 | Video về một nhóm, địa điểm thư viện làm bối cảnh | Giai đoạn sau; giữ D-m7-210 | Làm ngay: gói lớn, phải sửa D-m7-210, DL-433(4) |
| m7.338 | Ô yêu cầu thêm | Lời dặn biên tập (≤ 2.000 ký tự) cộng trường có cấu trúc (loại nhóm, số người, quốc tịch) | Chỉ giữ `note` 300 ký tự: nhóm và nghề kém chính xác |
| m7.339 | Nơi làm mã | Trên checkout Windows (build và test chạy được, đẩy `origin`), .63 chỉ kéo về sau | Trên .63: cần Toàn cho chạm .63 cho từng đợt |

## 5. Kế hoạch triển khai

Gói **WP54 Thư viện nhóm và địa điểm** (số đề xuất: task từ M7-T248, EP từ EP-316, SCR từ SCR-76, FR-STU-022, TC-STU-033, RU-49, DL-443; D-m7-224 trở đi lấy lúc ghi quyết định). Một làn sửa mã tại một thời điểm cho tệp nóng: migration, `M7DbContext.cs`, `api-catalog.md`, `screens.ts`, `library-model.ts`, i18n.

| Task | Nội dung | Vùng | Bắt đầu khi | Xong khi |
|---|---|---|---|---|
| T248 | Popup khít ảnh, `ImageLightbox` qua trái, qua phải (Y4) | Thường | Ngay (không phụ thuộc câu nào) | Ảnh chụp popup không còn dải trống ở ảnh dọc và ngang; ← → và nút chạy ở nhân vật, quang cảnh, nhà máy; test `kho-image-preview` đạt |
| T249 | Bố cục thông tin phiên bản, dòng "lời đọc" gọn (Y6 c, e) | Thường | Ngay | "Đặc điểm nhận diện" ở cột phải trên desktop; tab lời đọc một dòng có trình phát; ảnh chụp 1920, 1366, 390 |
| T250 | Phân trang 24 và lưới 6 cột (Y6 d) | Thường | Ngay, sau T248 nếu chung tệp | 24 mục mỗi trang ở các tab thư viện; test `page_size` sửa theo |
| T251 | Kích hoạt lại: hành động bộ ảnh, migration nới trigger nhân vật và ảnh (Y5) | **Nguy hiểm** | m7.334 | Kích hoạt lại chạy cho bộ, ảnh, nhân vật; bộ trùng SKU báo lỗi rõ; test trigger và audit đạt |
| T252 | Tạo là duyệt cho **mọi** mục thư viện (nhân vật, bộ ảnh, ảnh tải lên), gộp ba cổng nhân vật, migration chuyển DRAFT/REVIEW có sẵn thành đã duyệt, bỏ nút duyệt ở bốn chỗ web, sửa FR-STU-016/019 (Y5) | **Nguy hiểm** | T251 | Tạo xong là ACTIVE/APPROVED ngay, người duyệt ghi là người tạo, audit `CREATE_IS_APPROVE`; ảnh có người không có `consent_id` vẫn bị CHECK 06 chặn; test tích hợp đạt |
| T253 | Bảng nhóm và thành viên, cột quốc tịch, API nhóm, lọc EP-251 theo quốc tịch, nghề, nhóm (Y1) | Thường | m7.335; sau T251 nếu chung migration | Tạo, sửa, ngừng, kích hoạt lại nhóm; thành viên kèm vai; lọc nhân vật theo nhóm; migration có Down; `data-catalog` cập nhật |
| T254 | Bảng địa điểm, cột `venue_id`, `space_label`, liên kết, API địa điểm, lọc EP-296 (Y2) | Thường | m7.335; sau T253 (cùng tệp nóng) | Địa điểm có khu vực là bộ ảnh; liên kết nhân vật, nhóm; lọc bộ ảnh theo địa điểm |
| T255 | Ô yêu cầu thêm làm lời dặn biên tập, `character-specs-2` có nhóm, `count` từ 1, miễn chống trùng trong nhóm, quốc tịch và tên, bối cảnh hàng loạt thành địa điểm kèm khu vực và ô chọn số góc (Y3) | Thường (mẫu, API) | m7.338 và T253, T254 xong | Tạo "một gia đình 4 người" và "các nhân vật nước Đức" cho ra nhóm và nhân vật đúng yêu cầu; không tạo trẻ em; mẫu đổi bằng migration, hạt giống ghim sha khớp |
| T256 | Nội dung (D-m7-224): nghề y tế tạo bình thường và sửa bộ chặn dựng khung hình cho nhân vật, bối cảnh y tế chủ ý; trẻ em tuổi 0–17 (EP-284, EP-262, mẫu, prompt); lớp học cấp 1–3 và sinh viên; bỏ cấm bệnh viện, phòng khám ở luật bối cảnh; viết `docs/quy-tac/` (CHỜ chú Dũng); giữ FR-CLM-010 | **Nguy hiểm** (chạm bộ chặn nội dung) | Ngay, sau T252 cùng làn backend | Nhân vật "bác sĩ", "học sinh cấp 1" tạo được và qua bước dựng khung hình; câu chứng thực, công dụng nhắm trẻ em vẫn bị chặn; test bộ chặn đạt |
| T257 | Màn Nhóm nhân vật (SCR-76), bộ lọc nhóm ở tab nhân vật | Thường | T253 | Danh sách, chi tiết, thêm bớt thành viên, đổi vai, ngừng, kích hoạt lại |
| T258 | Màn Địa điểm (SCR-77), liên kết, bộ lọc ở các tab bộ ảnh | Thường | T254 | Địa điểm với các khu vực, thêm khu vực, liên kết nhân vật hoặc nhóm |
| T259 | Form tạo hàng loạt: ô yêu cầu thêm, trường nhóm, hiển thị nhóm kết quả, địa điểm kèm khu vực | Thường | T255 | Luồng tạo đầu-cuối trên dev; chống gửi trùng |
| T260 | Tài liệu và đăng ký: FR-STU-022, TC, SCR, EP, `api-catalog` (sửa dòng EP-312 còn ghi "4 ảnh 9:16"), `data-catalog` (thiếu `gh_library_spec_suggestion`, `scene_tag`), `DATABASE_DESIGN`, `docs/quy-tac/nhom-nhan-vat.md` (CHỜ chú Dũng), `boi-canh-video.md` v1.2, DL-443…, dòng danh sách cổng, `gen_traceability` | Thường | Cùng các gói trên, hoàn tất sau T259 | `check_docs` 0 lỗi, `gen_traceability --check` đạt |
| T261 | Video về một nhóm và bối cảnh từ địa điểm thư viện (D-m7-226): `kit_refs`/EP-315 nhận mã nhóm, tập con ≤ 3 nhân vật mỗi cảnh và xoay vòng, mẫu giọng từng thành viên, quan hệ trong khối dữ liệu gửi Claude, khoá phiên bản thành viên, chọn khu vực địa điểm làm bối cảnh | **Nguy hiểm** (ảnh gửi ra ngoài) | Sau T253–T255 | Một video mẫu về một gia đình dùng đúng thành viên và đúng khu vực; AUTO_CHECK không báo `CHARACTER_MISMATCH` |

**Thứ tự và làn:**
1. **Sóng 1** (đang làm): làn web T248 → T249 → T250 (giao diện thuần); làn backend T251 → T252 → T256 (tuần tự vì cùng migration và dịch vụ).
2. **Sóng 2:** làn backend T253 → T254 → T255 (cùng migration); làn web T257, T258, T259 từng màn khi API của nó vào `main`; T260 chạy cùng.
3. **Sóng 3:** T261 video về nhóm và bối cảnh từ địa điểm.
4. **Cổng:** gom T251, T252, T256, T261 vào **một lượt verifier** (D-lead-064), mỗi gói commit riêng để chấm đúng commit.
5. Khoá tệp: mỗi coder khai `tools/khoa_tep.py` trước khi sửa; chỉ phiên chính commit theo đường dẫn.

**Cách kiểm:** coder chạy test lọc theo tệp của mình một lần (Domain, Integration theo lớp, vitest `--maxWorkers=2`), lệnh nặng qua cửa `m7-heavy.ps1`; ảnh chụp trước và sau bằng `tools/dev/ui-shot.mjs` (thêm `/thu-vien?tab=nhan-vat`, popup bằng `--eval`; mặc định chưa có `/thu-vien`); CI .66 chạy bộ đủ khi đẩy. Test cần sửa theo: `kho-image-preview`, `kho-character-profile`, `kho-character-create`, `kho-scene-create`, `library-image-sets`, `library-screen` (ghim `page_size=50` và lời đọc), `library-model`; phía máy chủ `ImageSetApiTests`, `T198/CharacterGenerationApiTests`, `T227/ScriptStoryboardKitSourceTests`, `SceneKitRulesTests`, `LocationViewsMigrationTests`.

**Nghiệm thu (Toàn xem ở màn thật):** (1) mở một nhân vật, bấm ảnh: popup ôm ảnh, bấm trái phải qua hết bộ; (2) thư viện nhân vật hiện 24 ảnh mỗi trang, lọc được theo quốc tịch, nghề, nhóm; (3) tạo hàng loạt với yêu cầu "một gia đình 4 người", ra nhóm đủ thành viên có vai; (4) tạo địa điểm "nhà máy" với ba khu vực, gắn nhân vật; (5) bộ ảnh vừa tạo đã kích hoạt, chỉ có ngừng và kích hoạt lại.

## 6. Rủi ro và nợ phát hiện
- **Bỏ duyệt** làm mất mắt người soát hình trước khi ảnh đi ra ngoài; giảm bằng giữ duyệt cho ảnh tải lên và ảnh có người, bộ kiểm khung hình và `CHARACTER_MISMATCH` vẫn chạy.
- **Migration nới trigger** động vào lưới bất biến; đi cùng cổng verifier.
- **Chi phí ảnh:** mỗi khu vực 7 ảnh, mỗi nhân vật 12 ảnh; nhóm và địa điểm nhân số lượng ảnh; hạn mức ảnh Codex trong ngày chưa đo; có ô chọn số góc và số thành viên mỗi lượt.
- **Giới hạn luồng video:** 12 mục `kit_refs`, 3 nhân vật mỗi cảnh: nhóm đông chưa dùng hết được ở T261.
- **Chưa kiểm được:** bộ luật tiếng Việt có chặn "bác sĩ thú y" lúc tạo hay không; tên thuộc tính JSON của `profile` để lọc quốc tịch; có sửa được chiều RETIRED→ACTIVE bằng đối số của `tg_library_row_guard` không; nguồn pháp lý về ảnh trẻ em; mọi nhận định bố cục web suy từ mã, chưa có ảnh chụp.
- **Tài liệu lệch mã cần vá ở T260:** `api-catalog.md` EP-312 ghi "4 ảnh 9:16" (mã là 7 ảnh 16:9); mẫu `LIBRARY_SPEC_SUGGEST_SCENE` mục 5 còn "9:16"; `data-catalog.md` thiếu `gh_library_spec_suggestion` và ba cột của `gh_library_image_set`; `DATABASE_DESIGN.md` thiếu bốn migration L10, L11 gần đây.
