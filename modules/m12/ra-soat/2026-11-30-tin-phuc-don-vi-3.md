# Tin trả Phúc lần 3 — đơn vị, mã sau khi chuyển Production, cách hỏi (30/11/2026, CHƯA GỬI)

Đây là tin trả lời Phúc ngày 30/11, sau khi Phúc hỏi 4 câu: tệp hợp đồng chưa tới, xin một mã có tồn trong thùng, mã SKU/kho có đổi không, 6 hay 12 hộp một thùng. Toàn gửi.

Toàn dặn: trả lời xong thì nói thẳng, có phần gắt, rằng Phúc đừng hỏi qua lại nữa mà tự clone repo, pull code mới về rồi tự đọc; câu nào repo ops-core không trả lời được thì mới hỏi.

**Dữ kiện đã đọc chỉ-đọc trên `.99` lúc 30/11 khoảng 10:1x:**
- `ref_sku` có 19 dòng, sửa lần cuối 20/11.
- `op_warehouse` có 2 kho.
- `op_trade_item` có BOX ACTIVE 19 mã, `units_per_box`=4; CARTON ACTIVE 19 mã, `boxes_per_carton`=6; sửa lần cuối 20/11.
- Container `m12-pg-ops-1` chạy liên tục 4 ngày, tức đợt chuyển Production (fork m12, 08:53, P0–P7) không tạo lại CSDL.
- Kho chưa có tồn nào: 0 mẻ, 0 dòng nhập kho, 0 sổ kho (đọc lúc 08:3x).

## Tin Zalo

```text
Phúc, anh trả lời 4 câu rồi nói luôn chuyện cách làm nha.
1. File hợp đồng em khỏi chờ anh gửi lại. Em clone repo hợp đồng về, pull nhánh main mới nhất, file schema đơn vị bán nằm sẵn trong đó, em tự mở ra coi.
2. Lên máy xong anh báo em một câu. Còn mã có tồn trong thùng thì hiện kho chưa có tồn nào hết, chưa chạy mẻ thật nên chưa có mã nào để so. Khi có phiếu nhập kho đầu tiên thì em tự vô màn tồn kho M12 hoặc gọi API mà coi, khỏi hỏi anh.
3. Sáng nay chuyển chạy thật không đụng gì tới dữ liệu: 19 mã SKU với 2 kho y nguyên, cơ sở dữ liệu không bị tạo lại. Chỉ đổi khoá ký token nên rớt token một lần rồi tự xin lại, vậy là đúng.
4. Đúng, số thật lấy theo màn Thương phẩm từng mã. Hiện cả 19 mã là 6 hộp một thùng, 4 gói một hộp, con số 12 là anh ví dụ thôi. Em đọc số đó từ M12, đừng tự giữ số bên em.

Còn chuyện này anh nói thẳng nha: từ giờ em đừng hỏi qua hỏi lại từng chút nữa, anh trả lời không xuể, mệt lắm. Em clone repo ops-core với repo hợp đồng về, pull code mới nhất, rồi tự đọc code, đọc hợp đồng mà trả lời. Mấy câu như hôm nay em tự coi là ra hết. Cái nào đọc trong repo ops-core rồi mà vẫn không có câu trả lời thì hẵng hỏi anh, mà gom lại hỏi một lần. Chưa có quyền vô repo thì nhắn anh cấp.
```
