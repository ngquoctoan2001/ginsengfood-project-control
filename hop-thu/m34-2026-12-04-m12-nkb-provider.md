# M12 gửi M3 · Hợp đồng giữ hộp và tín hiệu nhả khi chạm trần

Ngày 04/12/2026 · Người nhận Phúc, phiên M3 · Phạm vi M3-131 và V26/V27. [Kế hoạch phía M12](../modules/m12/wp/WP-NKB.md)

## Đầu vào để Phúc tích hợp

- M3 giữ nguyên nơi gọi `POST /v1/inventory/allocations`, đơn vị yêu cầu `hộp` và định danh UUIDv5 của từng dòng. M12 dùng hộp lẻ trước rồi tự mở thùng đủ điều kiện trong cùng giao dịch, nếu cần. Endpoint đọc số dư vẫn trả tồn theo đơn vị đã ghi sổ.
- Kiểu webhook mới là `ops-core.inventory.allocation-total-hold-cap-released.v1`. Chỉ phát sau khi M12 thực sự nhả một phân bổ của M3 do chạm trần tổng, theo hợp đồng ký HMAC hiện hành. Dùng `eventId` để chống xử lý lặp. `data` có `allocation_id`, `source_object_type`, `source_object_id`, `reason_code` và `released_at`. [Schema sự kiện](<C:/Projects/ginsengfood-contracts/events/ops-core/inventory/allocation-total-hold-cap-released.v1.json>) · [Fixture cho M3](<C:/Projects/ginsengfood-contracts/contract-tests/fixtures/allocation-total-hold-cap-released.v1.fixture.json>)
- Một dòng đơn có thể giữ ở nhiều lô. Khi nhận, đọc lại các phân bổ theo `source_object_id`, đối soát với dòng đơn gốc và cảnh báo mất giữ một lần cho dòng. Giữ hiệu lực của các dòng còn đủ hàng. Sau khi dòng đã chạm trần, luồng tự động của M3 dừng xin giữ lại. Với giữ kiểu cũ `EXTERNAL_ORDER`, đối soát trên định danh đơn tương ứng. [Luật M3 và M12](<C:/Projects/ginsengfood-ops-core/docs/quy-tac/giu-hang-7-ngay.md:7>)
- Trước khi bên M12 phát kiểu mới trên `.99`, Phúc cung cấp SHA bản nhận và ca PASS xác thực, nhận trùng, đối soát nhiều lô, cảnh báo một lần và trường hợp không nhận sự kiện đúng hạn. Chốt cả ca C9 bằng 0 trên trang và checkout, cùng ca giữ/nhả/xuất đúng dòng trên cặp bản thử.

## Trạng thái bàn giao

Schema và fixture đã có ở commit `be9cb21253505e6395ccf49281f0def418b2721e` trên nhánh `codex/m12-nkb-allocation-contract`. Có thể ghim commit đó để chạy lab và kiểm parser. M12 sẽ bổ sung SHA provider và bằng chứng khi chốt ứng viên. [PR hợp đồng #3](https://github.com/sasamviet-ai/ginsengfood-contracts/pull/3) · [Mốc WP-NKB](../modules/m12/wp/WP-NKB.md)
