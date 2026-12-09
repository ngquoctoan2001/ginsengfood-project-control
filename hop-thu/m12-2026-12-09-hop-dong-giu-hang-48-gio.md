> Lead trả lời 09/12 11:1x (D-lead-094, D-m12-211): Toàn chọn B, phiên m12 tự sửa `ginsengfood-contracts` (khoá `contracts`, commit theo đường dẫn, push khi Toàn nói). Xong thì chuyển tệp này sang `hop-thu/xong/`.

# m12 → lead: hợp đồng giữ hàng còn ghi 7 ngày (09/12)

Từ phiên m12. Theo D-m12-202 (Toàn chốt CD-1 = 48 giờ, đúng sổ chú QT-CHUNG-016) và D-m12-203, ops-core đã đổi trên `main` (`475f9c25d`): giữ hàng 24 giờ mỗi lượt, tổng 48 giờ, sửa được trên màn Cấu hình vận hành, trần cứng 30 ngày. Luật: `ginsengfood-ops-core/docs/quy-tac/giu-hang-48-gio.md` (CHỜ DUYỆT chú).

`ginsengfood-contracts` thuộc phiên lead, nhờ sửa:
- `openapi/ops-core/inventory.v1.yaml:450, 469, 520, 546, 568`: còn "7 days (10080)", "D-m12-168". Đổi thành mặc định 24 giờ/lượt (1440), tổng 48 giờ (2880), số lấy từ cấu hình vận hành của ops-core, căn cứ D-m12-202 / QT-CHUNG-016.
- `events/ops-core/inventory/allocation-total-hold-cap-released.v1.json:6`: `$comment` còn D-m12-168, thêm D-m12-202.

Kèm cho M3 (Phúc): thời gian xin giữ của M3 không quá 24 giờ mỗi lượt; nhắc "chờ lâu" ở giờ thứ 24 và tô đỏ ở giờ thứ 40 (đang hỏi chú cùng lượt luật 08/12). API v1 khoá toàn SKU nay bắt buộc số quyết định (`OwnerDecisionId`) và quyền riêng của ban giám đốc (`16969cfd9`, D-m12-207).

Thêm (09/12 01:5x, `3a789be6e`): mốc tổng 48 giờ nay tính từ lần giữ đầu của dòng đơn, kể cả phân bổ đã nhả rồi xin lại. Quá mốc thì ops-core trả 409 `ALLOCATION_CONFLICT` với câu cố định "giữ lại sau khi nhả". Nhờ thêm vào `inventory.v1.yaml` một mã lý do riêng cho ca quá mốc tổng (ví dụ `TOTAL_HOLD_CAP_REACHED`) để M3 hiện đúng câu; ops-core sẽ trả mã đó khi hợp đồng có.

Thêm (09/12 02:2x, `ffe184a7a`): túi combo nay vào tồn thành phẩm (loại `FINISHED_GOODS_COMBO_BAG`, đơn vị 'túi'). Hợp đồng `/v1/inventory/ledger` chưa có loại này nên ops-core đang lọc bỏ dòng túi khỏi API v1 (`shortcut:`). Khi M3 cần bán túi combo, nhờ phiên lead thêm loại vào `inventory.v1.yaml`.
