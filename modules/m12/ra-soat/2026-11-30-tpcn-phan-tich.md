# Nhập kho 4 thực phẩm chức năng (và Trà Sâm) vào M12 để M3 bán trước — phân tích 30/11/2026

**Yêu cầu.** Ngày 30/11 Toàn yêu cầu: nhập kho M12 các thành phẩm công ty đã sản xuất trước đây ở nhà máy thuê ngoài, gồm BojoSAM, NeuroSAM, PowerSAM, BeautySAM. Toàn nói "5 sản phẩm" nhưng chỉ kể 4. M3 đọc tồn từ M12 và bán trước trên ginsengfood.vn. Việc này không chờ nhà máy.

**Nguồn đã đọc.**
- ops-core `main` tại `d804d4449`.
- M3 (business-platform) `origin/dev` tại `14534bf14`.
- ssavimart.com, 5 trang sản phẩm.

Hai agent chỉ đọc, không sửa gì.

## 1. Sản phẩm (theo ssavimart, chưa đối chiếu chứng từ)

| Sản phẩm | Quy cách bán | Giá web cũ | Số công bố | Nhà sản xuất | HSD |
|---|---|---|---|---|---|
| BeautySAM | lọ 60 viên nang mềm, 8×8×15 cm | 800.000 | 6375/2019/ĐKSP | Abipha | 36 tháng |
| BojoSAM | lọ 60 viên nang | 640.000 | 5658/2019/ĐKSP | Abipha | 36 tháng |
| NeuroSAM | lọ 60 viên nang mềm | 600.000 | 5660/2019/ĐKSP | Abipha | 36 tháng |
| PowerSAM | lọ 60 viên nang mềm | 800.000 | 6442/2019/ĐKSP | Abipha | 36 tháng |
| Trà Sâm – Sâm Đại Kích Biển (có thể là sản phẩm thứ 5) | 25 g, đơn vị bán không rõ | 600.000 | không thấy; có chứng nhận ATTP 067/2024 | Abipha | 36 tháng |

Chỉ trang PowerSAM có câu "Thực phẩm này không phải là thuốc…". Trên trang không có mã vạch và không có quy cách thùng.

## 2. Hiện trạng code

**M12.** Không có đường nào tạo được tồn bán được cho một SKU không có mẻ sản xuất. Lý do:
- Cổng bán đòi đủ chuỗi: SKU ACTIVE và bản kích hoạt (cần công thức G1), mẻ RELEASED có phát hành, phiếu nhập kho FRM-22 CONFIRMED, sổ `WAREHOUSE_RECEIPT`, truy xuất và QR đủ, HSD tính từ ngày tạo mẻ.
- Phiếu điều chỉnh tồn đầu kỳ (`INV_ADJ_OPENING_BALANCE`) cũng buộc gắn đơn vị đóng gói của một mẻ. Kể cả khi có mẻ, tồn tạo theo cách này vẫn bị cổng bán loại.
- `/v1/skus` trả mọi SKU. Hợp đồng chặn ở hai chỗ:
  - `dietary_type` chỉ nhận VEGAN/SAVORY;
  - `sellable_uoms` chỉ nhận hộp/thùng (D-m12-147).
- Nhóm SKU sửa được trên màn hình. Nhóm FUNCTIONAL hiện có nghĩa là "cháo sâm chức năng", không phải thực phẩm chức năng.

**M3.**
- Theo bản mô tả chính thức 14/11 và quy tắc QT-CHUNG-007 / M3-QT-022 (cùng YC-TK-10 của chú Dũng, M12-QT-001): thực phẩm chức năng là hàng gia công, tồn nhập tay ở M3, M12 chỉ biết SKU sản xuất tại nhà máy.
- Đã có nguồn tồn theo SKU, `M2` hoặc `MANUAL`, chú thích "trước mắt thực phẩm chức năng".
- Còn hai lỗ khi bật chặn bán hoặc giữ hàng:
  - kiểm lúc chốt đơn không bỏ qua SKU MANUAL;
  - đường giữ hàng bỏ qua SKU MANUAL mà cũng không trừ tồn M3, nên bán vượt tồn.
- Chưa có 4 sản phẩm trong catalog.
- Chưa có trường số công bố hay giấy xác nhận quảng cáo.
- Chưa có câu miễn trừ trên trang sản phẩm.
- Giá niêm yết bị tính bằng giá vốn × 4,4, không nhập thẳng được.
- Giỏ hàng có chữ viết cứng "Hộp N gói".
- M4 chặn tư vấn công dụng thực phẩm chức năng ở production.
- Hiện M3 trừ tồn của chính nó khi tạo đơn, vì giữ hàng ở M12 đang tắt.

## 3. Ba hướng

| | A. Qua M12 (Toàn đề nghị) | B. Nhập tay ở M3 (theo luật hiện hành) | C. B trước, A sau |
|---|---|---|---|
| Kho thật | M12 là một nguồn cho mọi tồn của công ty | Hai nơi: cháo ở M12, thực phẩm chức năng ở M3 | Hai nơi tới khi A xong, rồi chuyển nguồn sang M12 |
| M12 phải làm | Loại hàng "thành phẩm nhập ngoài": lô ngoài có số lô/NSX/HSD/nhà sản xuất; phiếu nhập có duyệt; nhánh riêng ở cổng bán, tồn, giữ hàng; đổi hợp đồng; nhập liệu | Không | A, làm sau |
| M3 (Phúc) phải làm | Thêm 4 mã + liên kết, đơn vị, giá, câu miễn trừ | Thêm 4 mã, đánh dấu MANUAL, màn nhập tồn có kế toán xác nhận, vá 2 lỗ, đơn vị, giá, câu miễn trừ | B rồi đổi nguồn |
| Thời gian ước tính | M12 2–3 ngày + kiểm độc lập; M3 1–2 ngày | M3 1–2 ngày | B ngay, A trong tháng 12 |
| Đổi luật | Thay QT-CHUNG-007, M3-QT-022, M12-QT-001 | Không | Thay khi chuyển |

**Đề xuất: A**, kèm hai điều kiện:
1. Tồn trên M12 phải giảm khi web bán, tức phải bật giữ/nhả hàng thật (NK-b) cho các mã này trước khi bán thật.
2. Phải xử lý hàng bán ở kênh khác (Shopee, web cũ).

Website hiện chưa có khách thật (D-lead-066) nên còn thời gian làm A cho đúng.

## 4. Thiết kế M12 nếu chọn A (bản nháp)

1. **SKU mới** tạo bằng API hoặc màn quản trị, không dùng SQL trên production.
   - Nhóm mới "Thực phẩm chức năng".
   - `is_producible=false`, thêm trường nguồn tồn `EXTERNAL`.
   - Không mở truy xuất công khai.
2. **Lô thành phẩm nhập ngoài**: bảng mới gồm SKU, số lô của nhà sản xuất, NSX, HSD, nhà sản xuất, số công bố, chứng từ. Dòng tồn gắn với lô này, không gắn đơn vị đóng gói.
3. **Phiếu nhập hàng ngoài / tồn đầu kỳ**: thủ kho lập, kế toán hoặc quản lý duyệt, ghi sổ nguồn mới, có ảnh chứng từ.
4. **Cổng bán, tồn, giữ hàng**: nhánh EXTERNAL.
   - Bán được khi SKU ACTIVE, dòng AVAILABLE, không giữ/khoá/thu hồi, còn HSD theo lô.
   - Lấy hàng theo HSD gần nhất trước.
   - Hai endpoint `stock-balances` và `availability/check` dùng cùng một luật.
5. **Xuất kho cho kênh khác**: tuỳ câu m12.263.
6. **Hợp đồng**: `dietary_type` thêm giá trị "không áp dụng"; thêm `lọ` vào `sellable_uoms` nếu bán theo lọ. Repo hợp đồng thuộc phiên `lead`, nên phải thả hộp thư hoặc xin lệnh Toàn.
7. **Nạp dữ liệu**: script gọi API tạo SKU, thương phẩm, phiếu nhập với số thật, chạy sau khi Toàn duyệt số.

## 5. Câu hỏi cho Toàn

Ghi ở chat ngày 30/11, đánh số m12.258 – m12.265.
