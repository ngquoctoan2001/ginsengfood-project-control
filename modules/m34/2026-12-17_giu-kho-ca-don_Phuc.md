# Giữ kho M1–M2 cả đơn trong một lần gọi · 17/12/2026

Task của Phúc · từ Toàn. Em rà giùm anh phần M3 nối M1–M2 này trước khi gộp vào `dev`, theo phiếu YC-M3-008 (QĐ-113 C của chú).

## Anh đã làm gì

- Nhánh riêng `toan/m34-giu-kho-ca-don` (commit `fefd06c5f`, đã gộp `dev` `25cb02274`), yêu cầu gộp **!62** vào `dev` trên GitLab .66. Gói thuộc loại 2 (kho, migration): AI máy chú gộp sau khi anh kiểm thử Đạt, và chỉ gộp sau phần ops-core.
- Trước đây M3 giữ kho từng dòng: mỗi order item một lần `POST /v1/inventory/allocations`, dòng sau hỏng thì tự nhả các dòng trước. Bây giờ cả đơn giữ một lần `POST /v1/inventory/allocations/batch` (được hết hoặc không giữ gì) và nhả một lần `POST /v1/inventory/allocations/release/batch`. Hợp đồng ở `ginsengfood-contracts` commit `1a68cf7`, submodule đã ghim lên commit này.
- Sổ `ops_core_reservations` vẫn **một dòng cho mỗi order item**: khoá riêng, nhả, gia hạn và bộ đối soát chạy theo từng dòng như cũ.
- Migration **V531** thêm hai cột (lúc đầu là V530, đổi số tối 17/12 vì `dev` đã có V530 khác):
  - `batch_idempotency_key`: khoá của lần gọi cả đơn. Bán lẻ là `m3:rsvb:<đơn>:<lần>`, đại lý là `m3:dppb:…`.
  - `allocations` (JSONB): đủ các lô ops-core giữ cho dòng. `allocation_id` và `expires_at` vẫn ghi lô đầu và hạn sớm nhất như cũ cho các màn hiện có.
- Khoá nhả cả đơn là `m3:rlsb:…` (đại lý `m3:dpp:rlsb:…`), ghi vào cột `release_idempotency_key` có sẵn.
- **Mất câu trả lời:** M3 gửi lại đúng thân cũ dưới khoá cũ. Nếu các dòng cần gửi đã khác lần trước thì dùng khoá mới, không bao giờ gửi một phần dưới khoá cũ.
- **Đơn dài:** đơn quá 200 dòng (`OPS_CORE_ALLOCATION_BATCH_MAX_LINES`) thì chia thành nhiều phần. Phần sau hỏng thì nhả các phần trước.
- **Mức chờ:** mỗi lần gọi cả đơn có mức chờ riêng, `OPS_CORE_ALLOCATION_BATCH_READ_TIMEOUT` (25 giây), luôn cắt theo thời gian còn lại của đơn: 7 giây cho bán lẻ, 30 giây cho đại lý.
- **Lỗi đọc theo từng dòng:**
  - 409 có cả dòng thiếu hàng lẫn dòng vướng trần thì mỗi dòng đọc theo mã riêng của nó.
  - `LOT_SPLIT_LIMIT_REACHED` (dòng cần quá 20 lô) tính là hết hàng.
  - `SOURCE_SCOPE_MISMATCH` là lỗi hợp đồng.
  - Các dòng không hỏng trong một lần gọi bị lùi thì ghi `RELEASED` kèm lý do `BATCH_ROLLED_BACK`, để lần giữ sau mở lượt mới.
- Trần số dòng mỗi đơn (`OPS_CORE_ALLOCATION_MAX_LINES_PER_ORDER`) vẫn là 20 tới khi có số đo trên đường mới. Anh chỉ sửa phần giải thích: gia hạn và giữ lại dòng hết hạn vẫn gọi từng dòng.
- Kiểm: 136 test có Postgres (Testcontainers) và 241 test unit/kiến trúc xanh. Có test riêng cho:
  - hỏng giữa lượt thì không giữ dòng nào;
  - mất câu trả lời thì giữ đúng một lần;
  - ops-core chậm vẫn nằm trong 7 giây;
  - 3 đơn cùng lúc;
  - chia phần;
  - cùng SKU hai dòng;
  - kênh đại lý;
  - nhả cả đơn.
- Kiểm độc lập: ĐẠT cả 8 tiêu chí, 652 ca trong 43 lớp test xanh, 5 lần cố ý làm hỏng mã thì cả 5 bị test bắt. Gitleaks sạch. Bộ kiểm đủ BE/FE CHƯA CHẠY.
- Năm lỗi nhẹ còn ghi trong mô tả !62. Chỗ em nên biết nhất: khi nhả cả đơn mà chỉ một phần dòng ghi được khoá nhả, lần gửi lại sau khi mất câu trả lời có thể bị ops-core trả 422. Dòng đó đứng ở `RELEASING` tới khi job đối soát tự sửa.

## Em rà giùm mấy chỗ

- Các chỗ chỉ đọc sổ giữ kho, như chặn giao hàng, IVR, cổng thanh toán Giờ Vàng, thu hồi, tab «Đơn chờ kho»: có chỗ nào hiểu sai dòng `RELEASED` + `BATCH_ROLLED_BACK` không.
- Luồng đại lý: anh không sửa `DistributorStockHoldAdapter` hay `DistributorFulfillmentServiceImpl`. Luồng này dùng đường mới qua cùng service, khoá `m3:dppb:` / `m3:dpp:rlsb:`.
- `application.yml` có hai khoá mới. Chúng có mặc định nên không phải thêm vào `.env` trên .99.

Gói này chỉ lên .99 sau khi bản M1–M2 có hai route mới đã lên trước.

## Thêm 18/12: gộp dòng cùng mã, trần 25 dòng

Chú lo đơn đã có 20 dòng mà máy tách thêm dòng vì vượt suất giá sự kiện thì thành 21 dòng và bị từ chối. Anh đã thêm ba commit vào !62 (nay ở `b1d07ded0`), không viết lại lịch sử:

- `c54b626e7`: khi giữ kho ở M1–M2, các dòng đơn cùng mã hàng (dòng tách vượt suất, quà cùng mã) gộp thành một dòng giữ. Số hộp cộng lại, nguồn là mã dòng đơn nhỏ nhất. Trần dòng đếm theo mã hàng; trần hộp vẫn xét từng dòng đơn (100). Hàng chờ kho coi dòng có phiếu cùng mã là đủ phiếu. Dòng đơn, giá, hoá đơn khách thấy giữ nguyên.
- `c49df839b` nâng trần lên 35, rồi `b1d07ded0` hạ về **25**: M1–M2 đo lại khi 3 đơn giữ, gia hạn và nhả đan nhau thì 25 dòng chậm nhất 5,44 giây, không đơn nào quá 7 giây; 30 dòng đã quá 6 giây. `compose.yml` và `env.mau` mặc định 25. Trên .99 nếu `.env` đang ghi `OPS_CORE_ALLOCATION_MAX_LINES_PER_ORDER=20` thì em đổi thành 25 khi bản này lên.

Em rà thêm giùm anh:

- Chỗ nào ở M3 còn hiểu «một dòng giữ = một order item» theo mã dòng đơn, ngoài hàng chờ kho (anh đã sửa `WarehouseQueueRules` và `OrderWarehouseQueueServiceImpl` để nhận phiếu theo mã hàng).
- Gia hạn giữ kho vẫn một lệnh cho mỗi dòng giữ. 3 đơn gia hạn cùng lúc thì quá 7 giây từ 20 dòng; anh để gia hạn cả đơn (gửi lại route batch bằng khoá mới) sang sau, vì hai chỗ gọi đều chạy nền theo lịch, lượt sau hỏi lại. Em thấy chỗ nào có người chờ bước gia hạn thì báo anh.
