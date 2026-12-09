# Giữ hàng M3 ↔ M1–M2: 24 giờ mỗi lượt, tổng 48 giờ

Từ Toàn, 09/12/2026. Gửi Phúc.

## Bên kho đã đổi gì (chạy trên `.99` từ 09/12 11:00)

| Mục | Trước | Nay |
|---|---|---|
| Hạn tối đa của một lượt giữ (`expires_at` tính từ lúc kho nhận lệnh, gia hạn cũng vậy) | 26 giờ | **24 giờ**, sửa được trên màn Cấu hình vận hành của kho, trần cứng 48 giờ |
| Tổng thời gian giữ của một dòng đơn | 7 ngày | **48 giờ**, tính từ **lần giữ đầu** của dòng đơn (cặp `source_object_type` + `source_object_id`), **kể cả lượt đã nhả rồi xin lại** |
| Không gửi `expires_at` | 30 phút | 30 phút (không đổi) |
| Số lượt giữ, trần 80%/50, 1000/dòng | | không đổi |

Hợp đồng `ginsengfood-contracts` (`openapi/ops-core/inventory.v1.yaml`, `docs/m3-allocation-integration-notes.md` mục 2 và 7, `CHANGELOG.md` mục đầu) đã sửa theo các số trên. Anh đẩy bản hợp đồng lên .66 rồi báo em.

## M3 cần làm

1. **Hạ thời gian xin giữ xuống dưới 24 giờ.** Gửi `expires_at` xa hơn 24 giờ kể từ lúc kho nhận thì kho trả `422 VALIDATION_FAILED`, `details[].reason = EXPIRES_AT_LIMIT_EXCEEDED`, không giữ gì (gia hạn thì lượt giữ cũ vẫn nguyên).
   - Nếu `.env` trên `.99` đang đặt `OPS_CORE_ALLOCATION_EXTEND_HOLD` hoặc `OPS_CORE_ALLOCATION_MAX_HOLD` là `PT26H`, đổi xuống `PT23H50M` (chừa 10 phút lệch đồng hồ giữa hai máy). `OPS_CORE_ALLOCATION_RECONCILE_PENDING_AGE` vẫn phải dài hơn, ví dụ `PT25H`.
   - Mặc định trong mã M3 (`PT55M`) không bị ảnh hưởng.
2. **Hết 48 giờ thì đơn hết giữ hàng.**
   - Gia hạn vượt mốc 48 giờ: kho không từ chối mà cắt về đúng mốc, trả `200 ALREADY_RESERVED` với `expires_at` đã cắt. M3 phải đọc `allocations[].expires_at` của câu trả lời, không lấy số mình gửi.
   - Tới mốc, kho tự nhả và gửi sự kiện `ops-core.inventory.allocation-total-hold-cap-released.v1` (đã có từ trước).
   - Nhả rồi xin giữ lại cùng dòng đơn sau mốc: kho trả `409 ALLOCATION_CONFLICT`. Hợp đồng mới thêm `details[0].reason = TOTAL_HOLD_CAP_REACHED` cho ca này; bên kho trả mã đó ngay sau khi hợp đồng lên .66. M3 hiện câu "Đơn đã hết thời gian giữ hàng 48 giờ", không thử lại bằng khoá mới.
3. **Nhắc đơn chờ lâu.** Màn đơn nhắc "chờ lâu" ở giờ thứ 24 và tô đỏ ở giờ thứ 40 kể từ lần giữ đầu. Hai mốc này đang chờ chú Dũng chốt cùng bộ luật 08/12, nên em làm thành cấu hình đổi được trên màn, đừng ghi cứng.
4. **Túi combo.** Hợp đồng thêm loại `FINISHED_GOODS_COMBO_BAG` (đơn vị túi) vào `item_type` của sổ kho `/v1/inventory/ledger`. Kho chưa gửi dòng loại này cho tới khi em báo parser M3 nhận được giá trị mới.
5. **Khoá toàn SKU qua API v1** nay bắt buộc số quyết định (`OwnerDecisionId`) và quyền riêng của ban giám đốc. M3 có gọi đường này thì thêm trường đó.

## Xong khi

- `.99` chạy bản M3 với hạn giữ ≤ 23 giờ 50 phút.
- Em chạy thử một dòng đơn trên `.99`: giữ → gia hạn → nhả, gửi anh **mã phân bổ (allocation id)** và giờ từng bước để anh đối chiếu sổ kho.
- Màn đơn có câu báo hết giữ hàng 48 giờ và hai mốc nhắc đổi được.
