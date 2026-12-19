# M12-CACH-LY-1912 · Kiểm đóng hồ sơ và nhả cách ly

Trạng thái ĐẠT CỤC BỘ · Mức Nguy hiểm ở cổng quyền · Mốc B · M12-219 · `0503f171f` · 19/12

## Brief

1. Checkout chính `C:/Projects/ginsengfood-ops-core`, `main` tại `398df8a13`, không đổi nhánh, không triển khai.
2. Tiếp nhận hai tệp WP14 mục 10, kiểm đúng lô khi có hồ sơ, không đổi điều kiện người duyệt. Đóng qua nghiệp vụ và kiểm lô cũ, lô mới, hàng trả.
3. `EfInventoryRestrictionReader.cs`, `ExternalFinishedGoodsLotIntegrationTests.RecallScope14.cs`, `ExternalFinishedGoodsLotIntegrationTests.RecallClosure.cs`. Không chạm phần phát lại, tệp khác hay dữ liệu thật.
4. Đọc AGENTS.md, CLAUDE.md, luật repo và [kế hoạch 19/12](../ke-hoach/2026-12-19-sau-van-de-truoc-phat-hanh.md). Dùng Graphify trước khi tra mã. Xem [kết quả WP14](../../lead/ra-soat/2026-12-18-wp14-ket-qua.md) và D-m12-207.
5. Build và chạy bộ lọc tích hợp PostgreSQL riêng, kiểm cả ca đối chứng đã ghim. Không tự cấp quyền và không cập nhật DB chung.
6. Ghi rõ tệp, kết quả trước và sau, trường hợp còn chờ, mã commit do phiên chính giữ.
7. Theo `C:/Projects/Project Control/chung/LUAT_SUBAGENT.md`. Giữ nguyên thay đổi khác. Không đổi quyền hoặc hợp đồng, không gộp, không đẩy.
8. Trả ngắn dưới 25 dòng, dừng đúng tiến trình của gói.

## Diễn biến

- 19/12 · Mở lượt cục bộ, chưa xác nhận máy thử.
- 19/12 · Đối chứng trên mã kho `398df8a13` và PostgreSQL tạm. Trượt 18 trong 41 ca, gồm 12 trong 28 ca C1–C7 nhân bốn mã và 6 trong 11 ca phạm vi. Hai ca khóa bán hiện hữu đều đạt.
- 19/12 · Đã đối chiếu từng dòng C1–C7 với bản sửa WP14. 12 dòng thay đổi đúng dự kiến, 16 dòng không thay đổi. Gỡ khóa bán chưa đủ để áp dụng phiếu nhả. Đã thêm kiểm bút toán, nhật ký và đường đóng hồ sơ qua API.
- 19/12 · [Kết quả](../ra-soat/2026-12-19-song-1-truoc-phat-hanh.md) `0503f171f` đạt 51/51, gồm hai lần đóng qua API có tải và duyệt bằng chứng. Lô mới B bán được 3. Với hồ sơ thứ hai mở ngay trước lúc áp dụng, A vẫn bị chặn. Giữ vai duyệt theo quy tắc hiện có, đã nhả khóa và đọc lại M12-219 Đang làm.

## Việc chờ

Chú Dũng chốt vai duyệt nhả cách ly. Còn kiểm độc lập, kiểm quyền theo vai và thử liên thông với M3. M12-219 còn phần WP12 riêng.
