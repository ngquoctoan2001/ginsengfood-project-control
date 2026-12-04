# WP-TRUY-XUAT-DAY-DU — trang truy xuất công khai đầy đủ: ảnh/video SKU, thành phần có ảnh + %, vùng trồng, công đoạn

Lập 03/12/2026 · phiên m12 fork 2 · tiếp D-m12-185 (Toàn 03/12: "sếp muốn hiển thị video hình ảnh của nguồn gốc, vùng trồng, các hình ảnh QC
của các công đoạn sơ chế, chế biến, cấp đông, sấy thăng hoa … quản lý thêm hình ảnh của nguyên liệu … hàm lượng là tỉ lệ % trong công thức …
phải có thêm chỗ để quản lý hình ảnh của sku … nên có vài chỗ để video … trang trace hiện tại xấu quá … cứ làm đại đi").
Repo `C:\Projects\ginsengfood-ops-core`, nhánh `main`. Mức kiểm: Thường. Bật QR công khai vẫn bấm tay (D-m12-185).

## Đích
1. **Kho ảnh/video công khai** trong ops-core: tải tệp lên, duyệt, gỡ; phục vụ cho khách qua `https://trace.ginsengfood.vn/media/<id>`
   (cùng tên miền trang truy xuất, khớp D-m12-106; video phát được trên điện thoại: hỗ trợ Range).
2. **Bốn chỗ quản lý trên admin** (mỗi chỗ: danh sách, tải lên ảnh/video, tiêu đề + mô tả ảnh (alt), thứ tự, đánh dấu "ảnh minh hoạ",
   duyệt/gỡ, xem trước):
   - Ảnh/video **SKU** (từng SKU: ảnh hộp, gói, món đã pha, video).
   - Ảnh **nguyên liệu** (từng mã nguyên liệu; có thêm "tên hiển thị công khai" tuỳ chọn).
   - Ảnh/video **vùng nguồn** (vùng trồng): tải tệp lên thay cho việc nhập đường link (API link cũ giữ chạy được).
   - Ảnh/video **công đoạn** (Sơ chế, Chế biến, Cấp đông, Sấy thăng hoa; thêm KCS thành phẩm): bộ dùng chung + bộ riêng từng SKU đè lên.
3. **Thành phần có ảnh và hàm lượng** trên trang: lấy từ công thức đang dùng của SKU (G1): 4 nhóm theo `group_code`
   (SPECIAL_SKU_COMPONENT, NUTRITION_BASE, BROTH_EXTRACT, SEASONING_FLAVOR), mỗi nguyên liệu: tên, ảnh nguyên liệu, **% = `ratio_percent`
   của dòng công thức** (làm tròn 2 số lẻ). Tên hiển thị 4 nhóm **cấu hình trên giao diện** (D-m12-177), mặc định theo trang M3:
   "Quân thần tá sứ", "Nền dinh dưỡng", "Nước hầm và chiết dịch", "Gia vị nêm".
4. **Trang truy xuất làm lại cho đẹp** (di động trước): đầu trang ảnh/video SKU + tên + lô/NSX/HSD + trạng thái; rồi Nguồn gốc & vùng trồng
   (thư viện ảnh/video), Thành phần (4 tab, thẻ ảnh + %), Hành trình sản xuất (dòng thời gian 4 công đoạn + ngày + ảnh/video), Kiểm tra
   thành phẩm, Hướng dẫn sử dụng, Mô tả. Ảnh đánh dấu minh hoạ hiện nhãn nhỏ "Ảnh minh hoạ".
5. **Bật/tắt trên "Trường hiển thị"**: thêm dòng chính sách cho `sku_media`, `ingredient_composition`, `production_stage_media`,
   `source_zone_media` (mặc định TẮT trong seed; sau khi lên bản, phiên chính bật theo lời Toàn). 16 trường cũ + 6 trường đợt 1 giữ nguyên.

## Quyết định kỹ thuật (phiên tự chọn, D-lead-069)
- Một bảng ảnh/video công khai dùng chung cho 4 loại chủ (SKU, nguyên liệu, vùng nguồn, công đoạn), lưu tệp bằng hạ tầng lưu tệp sẵn có
  của ops-core (giới hạn kích thước, kiểm loại tệp thật bằng chữ ký tệp, không tin phần mở rộng). Ảnh: jpg/png/webp; video: mp4/webm.
- Chỉ tệp ĐÃ DUYỆT và của chủ đang dùng trên trang mới phục vụ công khai; id không đoán được (UUID); không lộ tên tệp gốc, người tải, mã nội bộ.
- Trang công khai lấy tệp qua route của chính app public-trace (`/media/[id]`) chuyển tiếp tới API nội bộ, giữ Range/Content-Type/cache;
  KHÔNG mở thêm đường `/api` ra ngoài, KHÔNG sửa Caddyfile.
- % và nhóm lấy từ công thức đang dùng (`ACTIVE_OPERATIONAL`/đã duyệt) của SKU — số trên trang M3 hiện là số mẫu, không dùng.
- Ảnh công đoạn hiện tại là ảnh minh hoạ (AI) → luôn gắn nhãn minh hoạ; khi có ảnh thật của lô sẽ làm đợt sau (chọn bằng chứng thật của phiếu công đoạn).

## Chia việc
- **Phần A — máy chủ** (coder 1): bảng + migration, API admin (tải lên / danh sách / sửa thông tin / duyệt / gỡ / thứ tự cho 4 loại chủ, nhãn
  nhóm thành phần), API công khai phục vụ tệp (Range), dòng chiếu + mapper + DTO công khai cho 4 mục mới (lọc theo chính sách), seed chính
  sách (tắt) + nhãn nhóm mặc định, quyền (dùng quyền sẵn có PUBLIC_TRACE_MANAGE / PRODUCT_PUBLIC_CONTENT_MANAGE, không tạo vai mới nếu được),
  test lọc, xuất OpenAPI + sinh lại types 3 app + danh mục API.
- **Phần B — giao diện** (coder 2, sau A): 4 màn admin + màn nhãn nhóm thành phần; trang public-trace làm lại + route `/media/[id]`; test.
- **Phần C — dữ liệu** (phiên chính, sau khi lên `.99`): tải 54 ảnh nguyên liệu lấy từ M3 (`modules/m12/ra-soat/anh-nguyen-lieu-m3/ban-do-anh.json`,
  ngoài git), ảnh hộp/gói A1 (`Downloads\anh-san-pham`), bật 4 dòng chính sách, "Làm mới" 2 QR A1.
  Vùng nguồn GIỮ NGUYÊN SZ-20112026-000001 "Biển Thạnh Phú" (Vĩnh Long): bao bì thật A1 ghi "Vietnam Ocean Ginseng — tinh hoa dược liệu
  vùng cát biển Việt Nam" ⇒ sâm Savigin trồng trên cát ven biển, khớp vùng này (Toàn 03/12 cho phiên chọn; bỏ phương án Măng Đen).
  Ảnh vùng trồng phải là cảnh cát ven biển. Ảnh công đoạn dùng bộ chung (Toàn 03/12); % theo công thức G1, M3 tạm lệch (Toàn 03/12).

## Ảnh cần Toàn tạo thêm
Xem tin trả lời Toàn 03/12 và `modules/m12/wp/ANH-CAN-TAO.md`.
