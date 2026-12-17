# M7 · GY-M7-013 và mã sản phẩm thật

- 17/12 · GY-M7-013 đã giao Nguyễn Quốc Toàn. Trên `6fe38351` vừa ghép tại máy, áp cả hai biểu thức ở OpenApiContractTests.cs dòng 573,584 cho api-catalog.md đều được 337. Dòng 486,510 còn đòi 336. Đối chiếu EP-352 với OpenAPI, chỉnh cả hai mốc kiểm và giữ kiểm đủ tập đường. SentenceVideoApiTests.cs xếp T008 trước T047 và T049. Kiểm định dạng và nhóm hợp đồng, ghi lại số lỗi sau sửa. Phiên M7 đang giữ vùng ghép, kiểm lại HEAD trước thao tác.
- N03 · Mã sự kiện dùng được ở M7 nhưng 22/22 mã còn suất bị mẫu nhập video một câu từ chối. Xem SentenceVideoRequestRules.cs, ShortVideoBriefRules.cs:424 và SentenceVideoService.cs:121,205–206. Trên .63 không có mã nào trong 22 mã khớp trực tiếp hồ sơ ACTIVE. Xác minh có ánh xạ hợp lệ trước khi sửa khuôn mã. Không bỏ kiểm nội dung hoặc lấy hồ sơ của mã giả thay sản phẩm thật.
- Dùng bốn mã TPCN trước, kiểm thêm B1/CS/RM/ĐX trong môi trường thử. Kiểm tra đầu M5, chữ Đ, mã không tồn tại, trùng tên, chặn nhập đường dẫn tùy ý. Mỗi mã phải giữ đúng hồ sơ và đúng sản phẩm đến khi nhận kết quả.
- N04 · Yêu cầu mới đúng trang thử, 12:49 vẫn đang dựng với mã giả. Khi có tệp, đối chiếu tải 200/206 và dấu kiểm trước kết quả mô phỏng. Không dùng yêu cầu cũ trỏ trang khác.

[Ca kiểm và bằng chứng](../modules/lead/ra-soat/2026-12-17-ket-qua-trien-khai.md) · [Kế hoạch](../modules/lead/ke-hoach/2026-12-17-van-hanh-toan.md).

**Bổ sung 17/12 · [Đã sửa tại máy](../modules/lead/ra-soat/2026-12-17-sua-va-nghiem-thu.md).** M7-269 sửa GY-M7-013 và nhận mã M3 có / và Đ. Giữ UUID kho riêng, cần hồ sơ duyệt bốn sản phẩm. Cấu hình nháp chỉ bổ sung, không ghi đè bảng. Giữ ca thay đổi cấu hình cần kiểm lại trên CI. Chưa đẩy hoặc triển khai.
