# M8 · Rà lại V13 và bằng chứng release ngày 08/12/2026

**V13 chưa đủ bằng chứng nghiệm thu.** Hai bản sửa đã có trên GitLab .66. Lượt rà phát hiện đường hủy IVR chưa đưa khoản hoàn mới vào hàng xem xét thanh toán theo KB-22. Cặp máy thử ghi gần nhất còn lệch phiên bản.

## Nguồn đã đối chiếu

| Nguồn | SHA dùng trong lượt rà | Đồng bộ |
| --- | --- | --- |
| M3 `toandeptrai` và `dev` | `5074ce25912bce5c005c8465877b5709654f4a18` | Fetch .66, khớp hai nhánh trên remote. Chưa pull vì checkout có sáu test do phiên m34 đang sửa và khóa bộ kiểm. |
| M8 `main` | `53d02e535a661c4f3ea3c2f5e4da17e1b97b0308` | Fetch .66, khớp `origin/main`. Chưa pull vì checkout có bản thảo và nhật ký tuần đang sửa. |
| Project Control và hồ sơ quy tắc | Project Control `50b92abc` và sổ làm việc ngày 08/12. Hồ sơ quy tắc `3cd92873`. | Project Control fetch, checkout có nhiều phiên đang ghi sổ. Hồ sơ quy tắc pull fast-forward báo đã cập nhật. |

## V13

**P1 · Hàng hoàn tiền sau lần `0` thứ hai.** KB-22 trên bản gộp yêu cầu đơn đã thanh toán bị hủy do khách đổi ý vào hàng xem xét và có hạn hoàn một ngày làm việc. Đường IVR khóa giao dịch và thêm `payment_refunds.PENDING`, nhưng không ghi `payments.review_needed` hay `payments.refund_due_at`. Đường hủy thông thường đã ghi cả hai. Nếu payment chưa có cờ, khoản hoàn từ IVR sẽ không có trong truy vấn `reviewNeeded=true` và thiếu hạn hiển thị. Ca nghiệm thu mới cần chứng minh khoản hoàn xuất hiện đúng hàng, có đúng hạn và callback trùng không thêm khoản hoàn hoặc dời hạn. [Đường IVR](../../../../ginsengfood-business-platform/back-end/src/main/java/com/ginsengfood/project/order/repository/jdbc/OrderIvrResultJdbcRepository.java#L77) · [Đường hủy thông thường](../../../../ginsengfood-business-platform/back-end/src/main/java/com/ginsengfood/project/order/service/impl/OrderStateMachineImpl.java#L412) · [KB-22](../../../../ginsengfood-business-platform/back-end/src/main/resources/db/migration/V465__m3_payment_refund_due.sql#L1).

1. **Cặp .99 ghi theo sổ còn lệch.** M8 `103d1e75` đã có W-0622 và lớp gửi giờ bấm. M3 `d8fdd64b3e9` chưa chứa M3-277. Đọc SHA M3 cũ xác nhận nhánh `IVR_CUSTOMER_CANCELLED` vẫn đi theo `IVR_CUSTOMER_REQUEST`, có thể hủy đơn online ngay lần `0` đầu. Mốc `103d1e75` cũng cũ hơn `53d02e53` của CI. Lượt rà dùng mốc máy đã ghi, chưa đo lại máy. [Sổ M8](../TRANG_THAI.md) · [Sổ M3](../../m34/TRANG_THAI.md).
2. **Bản gộp M3 cần khép hồi quy.** Logic V13 trong các tệp `OrderIvr*` giữ nguyên từ cặp đã kiểm 07/12. `V459__m3_ivr_staff_keypress_reasons.sql` chuyển sang `V476` và có cùng Git blob `26e968d7`. Lượt 4/4 ngày 07/12 ghim `251df81f9` / `a37485dc`. Nhật ký m34 ghi bản gộp `5074ce259` có 12 ca đỏ trong 1.354 ca, gồm 11 IVR và một ca trình tự migration thiếu V467/V472. Phiên m34 giữ khóa sáu tệp test để xử lý. Cần số kiểm sau commit của phiên đó và đối chiếu trình tự Flyway trên ứng viên sẽ dùng. [Phiếu V13](../wp/V13-hai-loi-ket-qua.md) · [Nhật ký m34](../../m34/nhat-ky/2026-12-08.md).
3. **Quy tắc cần đối chiếu khi nghiệm thu.** QT-CHUNG-002 dùng giờ M8 ghi nhận phím. QT-CHUNG-015 giới hạn gọi lại tự động cho khách chưa nghe máy. IVR-17 bổ sung ngoại lệ nhân viên chủ động gọi lại qua IVR sau lần `0` đầu của đơn online đã thanh toán. Hồ sơ quy tắc đã pull chưa có mục chốt ngoại lệ IVR-17. W-0622 bỏ câu báo đã hủy trên đơn online. Clip riêng phân biệt lần đầu và cuộc gọi lại, cùng chứng từ hoàn tất khoản hoàn, vẫn theo mục IVR-17/IVR-04. [Đối chiếu Q2 và IVR-17](2026-12-03-ra-soat-ma-nguon-m8-m3-admin-ivr.md).
4. **Bằng chứng cần lấy kế tiếp.** Ghim M3 có kiểm hồi quy và migration đã khép cùng SHA M8 chọn cho ca E01–E10. Kiểm phím trước/đúng/sau hạn qua callback và GET, callback trùng sau đối soát, lần `0` đầu giữ tiền/hàng, lần `0` hợp lệ qua một cuộc gọi lại khác chỉ tạo một yêu cầu hoàn. V57 còn phụ thuộc xác nhận tồn thử. [Việc còn lại](../VIEC_CON_LAI.md).

## CI và V55

- Hai nhật ký 08/12 ghi pipeline **#62** trên `53d02e53` xanh 9/9 job tự chạy ở .66, gồm `dotnet`, governance, PII và hai job phát hành ảnh. Job `deploy_m8_99` còn ở chế độ bấm tay. Lần lên máy ghi gần nhất là `103d1e75` từ pipeline #31. API CI đọc không xác thực trả 404, dựa vào hai nhật ký cho kết quả pipeline. [Nhật ký m8](../nhat-ky/2026-12-08.md) · [Nhật ký lead](../../lead/nhat-ky/2026-12-08.md).
- V55 vẫn chưa thay hai lá ARI. Hồ sơ đo quyền trên .99 có 345 ca đạt, 0 lỗi, 109 bỏ qua và 3 vắng. Trên 32 tuyến mới đã có bằng chứng 401/403, tầng thấp và thiếu lý do theo nhóm ca. 429 riêng trên .99 còn mở. Chưa tìm thấy khóa ký khớp hai CA trong phạm vi đã tra. V55 còn m8.175 về đường ký hoặc thay CA và m8.172 về giờ bảo trì. [Phiếu V55](../wp/V55-chuan-bi-chung-thu-ari.md).
- V54 vẫn cần ứng viên có digest và cấu hình ghim cùng SHA, cùng bằng chứng quay lui giữ lớp giờ bấm. QĐ-12/V62 vẫn cần khép lịch gọi lại sáng, trần 12 giờ, thao tác với đơn cũ và đặc tả. [Biên bản 07/12](2026-12-07-m8-doi-chieu-truoc-release.md).
