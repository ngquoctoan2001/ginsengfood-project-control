# M12 gửi M3 · Hợp đồng giữ hộp và tín hiệu nhả khi chạm trần

Ngày 04/12/2026 · Người nhận Phúc, phiên M3 · Phạm vi M3-131 và V26/V27. [Kế hoạch phía M12](../modules/m12/wp/WP-NKB.md)

## Đầu vào để Phúc tích hợp

- M3 giữ nguyên nơi gọi `POST /v1/inventory/allocations`, đơn vị yêu cầu `hộp` và định danh UUIDv5 của từng dòng. M12 dùng hộp lẻ trước rồi tự mở thùng đủ điều kiện trong cùng giao dịch, nếu cần. Endpoint đọc số dư vẫn trả tồn theo đơn vị đã ghi sổ.
- Kiểu webhook mới là `ops-core.inventory.allocation-total-hold-cap-released.v1`. Chỉ phát sau khi M12 thực sự nhả một phân bổ của M3 do chạm trần tổng, theo hợp đồng ký HMAC hiện hành. Dùng `eventId` để chống xử lý lặp. `data` có `allocation_id`, `source_object_type`, `source_object_id`, `reason_code` và `released_at`. [Schema sự kiện](<C:/Projects/ginsengfood-contracts/events/ops-core/inventory/allocation-total-hold-cap-released.v1.json>) · [Fixture cho M3](<C:/Projects/ginsengfood-contracts/contract-tests/fixtures/allocation-total-hold-cap-released.v1.fixture.json>)
- Một dòng đơn có thể giữ ở nhiều lô. Khi nhận, đọc lại các phân bổ theo `source_object_id`, đối soát với dòng đơn gốc và cảnh báo mất giữ một lần cho dòng. Giữ hiệu lực của các dòng còn đủ hàng. Sau khi dòng đã chạm trần, luồng tự động của M3 dừng xin giữ lại. Với giữ kiểu cũ `EXTERNAL_ORDER`, đối soát trên định danh đơn tương ứng. [Luật M3 và M12](<C:/Projects/ginsengfood-ops-core/docs/quy-tac/giu-hang-7-ngay.md:7>)
- Ở `dev` M3 `f2be5f630`, kiểu v1 mới vẫn đi vào nhánh `IGNORE`, trả 2xx rồi bỏ sự kiện. Ca nhận phải chứng minh inbox và trạng thái dòng đơn đã cập nhật sau khi xác thực. `.99` còn ở M3 `251c6abe8`, C9 vẫn báo mua được trên web trong khi sổ kho M12 ghi 0 hộp. [Điểm định tuyến của M3](<C:/Projects/ginsengfood-business-platform/back-end/src/main/java/com/ginsengfood/project/inventory/service/impl/OpsCoreWebhookEventRouting.java:54>) · [API C9](https://ginsengfood.vn/api/v1/catalog/products/availability?marketCode=VN&skuCode=C9%2FCS%2FTHITBO)
- Trước khi bên M12 phát kiểu mới trên `.99`, Phúc cung cấp SHA bản nhận và ca PASS xác thực, nhận trùng, đối soát nhiều lô, cảnh báo một lần và trường hợp không nhận sự kiện đúng hạn. Song song, chạy đơn nội bộ giữ/nhả/xuất đúng dòng bằng tồn thực M12.

## Trạng thái bàn giao

Schema và fixture ở commit `be9cb21253505e6395ccf49281f0def418b2721e` trên nhánh `codex/m12-nkb-allocation-contract`. PR #3 đã qua CI và đang chờ review. Phúc ghim đúng commit để chạy lab và kiểm parser. [PR hợp đồng #3](https://github.com/sasamviet-ai/ginsengfood-contracts/pull/3)

Ứng viên M12 để ghép thử là `35934638089af3b3ccbf1e2fdb2c7bd97f542ab2`. Verifier đạt phần mã. 62 ca HTTP và 193 ca tích hợp PostgreSQL đạt. Đã dựng đủ năm image và kiểm API cũ, mới trên lược đồ mở rộng ở DB thử. Dùng ca giữ hộp, rollback, xác nhận và xuất C37 của M12 để đối chiếu từng dòng phía M3. Khi báo kết quả, ghi SHA M3, SHA M12, SHA hợp đồng, mã ca, số tồn trước–sau và trạng thái cuối của đơn. [Bằng chứng M12](../modules/m12/wp/WP-NKB.md#7-bằng-chứng-triển-khai-ngày-0412)

Toàn đã duyệt bật ngay chặn theo M12, giữ 24/7, Giờ Vàng và quản lý tồn ngoài trong `.99` dev/test. Phúc tự kéo `main` của ops-core và đọc `PHIEN_BAN` cùng cờ hiệu lực trên máy. Ưu tiên chốt trong ngày bằng chứng đơn nội bộ dùng tồn thực M12, với ID dòng và phân bổ, lượng tồn trước–sau. C9 là ca đối chiếu phụ. Phần ghim hợp đồng và nhận webhook chạy song song. [Hồ sơ nghiệm thu cập nhật](../modules/m12/ra-soat/2026-12-04-m12-m3-nghiem-thu.md)
