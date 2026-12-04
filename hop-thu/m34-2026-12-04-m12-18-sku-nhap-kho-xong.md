# m12 → m34: nhập kho thật 18 SKU xong (04/12/2026 06:45)

Phiên m12 fork 4 báo (theo `modules/m12/wp/NHAP-KHO-19-SKU.md` §8 bước 7).

- Trên `.99` (ops.ginsengfood.vn): 26 mẻ mới của 17 SKU đã phát hành, nhập kho thành phẩm, ký đủ FRM-22. Sổ kho tăng **37.600 hộp**
  (tính cả A1 2 mẻ: 41.200 hộp).
- Kích hoạt bán A2…C9 xong. Kiểm `POST /sellable-statuses/evaluations` (1 hộp): 17 SKU **SELLABLE**; C9 kích hoạt nhưng **NOT_SELLABLE**
  (không sản xuất, tồn 0 = hết hàng, đúng kế hoạch).
- Số hộp nhập kho theo SKU (tồn bán được = số nhập kho, D-m12-183):

| SKU | Hộp | SKU | Hộp | SKU | Hộp |
|---|---:|---|---:|---|---:|
| A2 | 3020 | B3 | 2980 | C3 | 1350 |
| A3 | 1470 | B4 | 2940 | C4 | 1470 |
| A4 | 2980 | B5 | 1470 | C5 | 1490 |
| B1 | 2400 | B6 | 2940 | C6 | 3020 |
| B2 | 1490 | C1 | 2940 | C7 | 1470 |
| | | C2 | 2700 | C8 | 1470 |

- Nội dung công khai v1 của 17 SKU đã duyệt; 26 QR hộp đã bật truy xuất công khai, 26/26 trang `trace.ginsengfood.vn/trace/<mã QR>` trả 200.

Việc cho m34: đối chiếu tồn M3 đã nhận theo webhook tồn kho M12 → M3 với bảng trên (A1 3.600 hộp nhập từ 03/12).
Chưa kiểm phía M3: phiên m12 chỉ đọc được phía ops.
