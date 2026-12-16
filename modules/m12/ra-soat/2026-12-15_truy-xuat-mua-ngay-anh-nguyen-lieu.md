# Trang truy xuất: nút "Mua ngay", ảnh nguyên liệu, câu chuyện từ M3 · 15/12/2026 (CHƯA GỬI)

Căn cứ: Toàn 15/12 "thêm đường link dẫn tới sản phẩm… hình ảnh nguyên liệu bên m3… câu chuyện, text… lấy nội dung về rồi nhập vô luôn,
không đọc api"; D-lead-116 (máy Toàn không code, AI máy chú làm phần phát triển); D-lead-069 (luật nghiệp vụ chú duyệt trước khi vận hành).
Tệp luật ops-core `docs/quy-tac/truy-xuat-cong-khai.md` mục "Nút Mua ngay, ảnh nguyên liệu và câu chuyện sản phẩm lấy từ M3" (commit `af19a4473` + `ca0ee3083`, CHỜ DUYỆT). Chỉ 19 SKU cháo; 4 TPCN không có trang truy xuất (Toàn 15/12).

---

## Tin gửi chú (dán Zalo)

Dạ chú, con muốn trang truy xuất khi khách quét mã có thêm nút "Mua ngay" dẫn thẳng qua trang sản phẩm trên web bán hàng, có thêm hình nguyên liệu lấy từ web bán hàng chép qua, để khách quét xong mua được liền. Đường dẫn mua mỗi sản phẩm sửa được trên màn để sau này đổi cho SEO. Phần chữ (câu chuyện, cách dùng, bảo quản) con nhập lên máy rồi.

Mấy câu nói công dụng thì con chưa đưa lên, chừng nào duyệt riêng mới hiện. Chú đồng ý thì chú giao phiếu cho máy chú làm giúp con nha, con để sẵn luật với ghi chú kỹ thuật trong file rồi chú.

---

## Ghi chú kỹ thuật cho AI máy chú (gửi kèm phiếu)

### Hiện trạng `.99` (15/12)
- **Phần chữ đã nhập 15/12 (Toàn giao, hồ sơ Chrome toan.nq):** 19 SKU cháo có bản nội dung công khai mới đã duyệt (A1 v3, C9 v1 mới, còn lại v2): mô tả từ M3, định vị + đối tượng + thời điểm dùng, cách dùng + bảo quản + lưu ý dị ứng; bỏ 10 câu có chữ công dụng. 28 QR đang công khai đã bấm làm mới, trang hiện nội dung mới.
- Trang công khai chưa có khoá cho ảnh hay đường dẫn mua: `PublicTraceProjectionKeys` chỉ có chữ (mô tả, thành phần, hướng dẫn, định vị, câu lợi ích, hành trình, KCS, nguồn gốc).

### Việc cần làm
1. **Nút "Mua ngay"** (19 SKU cháo): (a) khoá cấu hình vận hành `public_trace.buy_url_template` (nhóm "Truy xuất công khai", D-m12-177),
   mặc định `https://ginsengfood.vn/vi/product_detail?skuCode={skuCode}`, thay `{skuCode}` bằng mã SKU mã hoá URL đầy đủ (`/` → `%2F`, `Đ` → `%C4%90`);
   (b) ô **"Đường dẫn mua" riêng từng SKU** (trên nội dung công khai hoặc SKU, có nhật ký đổi) để đổi sang đường dẫn SEO mà không sửa phần mềm;
   có ô riêng thì dùng, trống thì theo mẫu; chỉ nhận `https://` thuộc tên miền web bán hàng cấu hình; không có cả hai thì ẩn nút.
   Đã kiểm 19 mã có trong bộ M3: `A1%2FCS%2FDM%2FHS`, `A2%2FCS%2FBASA`, … `B1%2FCS%2FRM%2F%C4%90X`, … `C9%2FCS%2FTHITBO`.
2. **Ảnh nguyên liệu**: chép một lần ảnh + tên nguyên liệu từ kho bán hàng `back-end/seed-packs/catalog-ingredients-sample`
   (`sku-images.json`, 627 dòng cho 19 SKU, khoảng 33 ảnh mỗi SKU, 66 tệp ảnh ~10 MB, có `sha256`, `alt` "Nguyên liệu: …"), chỉ 19 SKU cháo
   (TPCN không có trang truy xuất), vào kho bằng chứng/ảnh công khai của M1–M2. Khoá công khai mới (ví dụ
   `ingredient_images`, mặc định tắt theo luật 3 của tệp luật) + chỗ hiện trên `apps/public-trace`. Không gọi M3 lúc khách quét.
3. **Câu chuyện, chữ**: ĐÃ NHẬP 15/12 (xem Hiện trạng). Khi nội dung M3 đổi: tạo bản mới cho 19 SKU từ `catalog-content/sku-content.json`
   (trường `vi`): `description` → mô tả công khai; `audience`, `usageTime` → định vị; cách pha + `storageInstruction` →
   hướng dẫn dùng; `allergenNote` → lưu ý; thành phần giữ bản đang có. `tagline` có câu công dụng ("hỗ trợ chuyển hóa…") → **không chép** vào
   câu lợi ích; chỉ đưa lên khi có danh sách câu được phép (luật 4). Nội dung M3 đang `reviewStatus: DRAFT`: tạo bản mới ở trạng thái chờ duyệt,
   người có quyền duyệt trên màn "Nội dung công khai".
4. Thêm test cho mã hoá đường dẫn (mã có `/` và chữ có dấu), ẩn nút khi mẫu trống, ảnh chỉ hiện khi khoá bật.

### Xong khi
Quét QR A1 trên `.99` thấy nút "Mua ngay" mở đúng trang A1; đổi ô đường dẫn riêng của A1 thì lượt quét sau mở đường dẫn mới; bật mục ảnh nguyên liệu thấy ảnh sâm Savigin….
