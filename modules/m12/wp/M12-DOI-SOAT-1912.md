# M12-DOI-SOAT-1912 · Đối chiếu đơn và lô nhập ngoài trên dữ liệu thử

Trạng thái CHỜ RÀ · Mức Thường · Mốc B · Sheet M12-220 · Mẫu cục bộ `46efae63c` · 19/12

## Brief

1. Checkout chính `C:/Projects/ginsengfood-ops-core`, `main` tại `398df8a13`, không đổi nhánh, không triển khai.
2. Chuẩn bị mẫu độc lập theo mục 3. Có hai lô, phân bổ thứ hai, giữ, xuất, giao, trả một phần và thiếu nguồn. Có bảng kết quả chuẩn, kiểm dữ liệu lặp.
3. `tools/uat/lab-fixtures/recall-lot/`. Chỉ dùng mã giả, không đưa quy tắc mới vào ứng dụng hay ghi cơ sở dữ liệu.
4. Đọc AGENTS.md, CLAUDE.md, luật repo và [kế hoạch 19/12](../ke-hoach/2026-12-19-sau-van-de-truoc-phat-hanh.md). Dùng Graphify trước khi tra mã. Xem [biên bản M2-T03](../ra-soat/2026-12-18_thu-hoi-thu-M2-T03.md) và D-m12-238.
5. Dùng `node --test` cho bộ mẫu. Không gọi mạng, không gửi thông báo.
6. Ghi rõ tệp, kết quả trước và sau, trường hợp còn chờ, mã commit do phiên chính giữ.
7. Theo `C:/Projects/Project Control/chung/LUAT_SUBAGENT.md`. Giữ nguyên thay đổi khác. Không đổi quyền hoặc hợp đồng, không gộp, không đẩy.
8. Trả ngắn dưới 25 dòng, dừng đúng tiến trình của gói.

## Diễn biến

- 19/12 · Mở lượt cục bộ, chưa xác nhận máy thử.
- 19/12 · Bộ đầu đạt 23/23. Kiểm thêm bốn ca thì phát hiện hai ca thiếu mã đơn hoặc số dòng vẫn được nhận. Đã chặn và kiểm lại `node --check` ba tệp, `node --test tools/uat/lab-fixtures/recall-lot/reconcile.test.mjs` đạt 27/27. Đã commit riêng `46efae63c`, nhả khóa và ghi Sheet Chờ review.
- Lô A chỉ có 01 đã giao 2, trả 1, còn 1. Đơn 02 giữ 1. Đơn 03 chỉ có B. Mất chứng từ giao phải báo chưa xác định, phục hồi và gửi lặp vẫn chỉ một dòng. Đây là kết quả mẫu tách biệt, chưa kiểm API hoặc danh sách thật.

## Việc chờ

Chú Dũng duyệt cách xác định đơn và phạm vi lô nhập ngoài trước khi đổi hợp đồng hoặc nối nghiệp vụ.

[Kết quả kiểm V1](../ra-soat/2026-12-19-song-1-truoc-phat-hanh.md) đạt 10/10 theo hợp đồng máy chủ hiện có. Tạo hồ sơ với `LOT` vẫn bị từ chối. Mẫu ngoại tuyến chưa giải quyết danh sách trống trong ứng dụng.
