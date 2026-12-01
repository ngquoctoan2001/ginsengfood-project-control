# Tin nháp 01/12 — Phúc, Tài (sau bộ đủ trên `5a5bc08dc`) · THAY BỞI `2026-12-01-phuc-tai-tin-nhan-nhap.md` (01/12 chiều), KHÔNG GỬI BẢN NÀY

Chi tiết kỹ thuật: `2026-12-01-bo-du-do.md` (cùng thư mục).

## Phúc

> Phúc ơi, tối qua anh chạy bộ kiểm đủ trên dev mới nhất rồi nha. Phần anh sửa chiều qua (gọi lại, đơn Giờ Vàng, điều kiện gửi đơn, lớp compose của .99) không đỏ ca nào, em lên .99 bản dev mới nhất luôn được. Có hai chuyện của em nghen: migration nhóm sản phẩm em đặt số 430 mà trước đó cao nhất mới 421, nên bài test kiểm thang migration đỏ, em đổi lại số liền kề giùm anh (nếu .99 chưa chạy bản đó). Với 4 bài test giao diện đỏ sẵn từ hôm 28 (trang cộng tác viên, đầu trang cửa hàng, chip hạng ở trang thanh toán, lên lịch ngừng bán 24/7) em rảnh sửa luôn hen. Chi tiết anh để trong file.

Kỹ thuật kèm:
- `GoldenHourRulesPolicyGuardMigrationContractTest.migrationLadderHasNoCollisionAndNoGap` đỏ: V421 (M4 chú Dũng) → V430 (`c11ecd5d0`, M3-069) hở V422–V429. Đổi `V430__m3_product_group_category.sql` thành `V422__…` nếu .99 chưa chạy V430; đã chạy thì xử theo luật repo (không sửa migration đã áp).
- Đỏ BE sẵn của Phúc như 28/11: `SuperAdminRoleApprovalBehaviorPostgresTest` 54, `AuthSessionNoReviveBehaviorPostgresTest` 6 (đăng nhập tài khoản thử), `StagingDataNoProductionLeakBootTesterTest` 3 (cùng Tài).
- FE: `collaborator-center-page.test.tsx` 4, `StorefrontHeader.test.tsx` 1, `storefront-order-pages.test.tsx` 1, `record-dialogs.test.tsx` 1 (giờ Việt Nam; chạy lúc 00:2x, có thể phụ thuộc giờ máy).

## Tài

> Tài ơi, tối qua anh chạy bộ kiểm đủ trên dev, có một lỗi chat em xem gấp giùm anh nha: câu "người già có kỵ món nào không" trước đây chat chuyển cho người tư vấn, giờ chat lại tự gợi ý món. Đây là chặn an toàn bị nới, bài test chặn an toàn món kiêng đỏ 6 ca. Chắc do mấy đợt sửa giữ món, soạn câu cuối tháng hoặc nhánh chăm sóc khách của chú Dũng mới gộp, em dò xem đợt nào rồi sửa trước khi lên .99 nghen. Thêm 3 bài đo thời gian với bài cấu hình AI production đỏ sẵn, em chạy riêng xét lại luôn. Chi tiết anh để trong file.

Kỹ thuật kèm:
- `DietAvoidPhrasesChatTest.aMessageWithoutAFoodOrOnTheSafetyPathIsNotLoosened` [351]–[353]… (6 ca, chuỗi C0–C2 lượt 1): kỳ vọng `HANDOFF_REQUIRED` (như bản gốc), thực tế `ANSWERED|C7,B1,B6,A1|4|Dạ, em gợi ý vài món hợp với điều…`. Lượt 28/11 (`12cae1799`) xanh. `AiInternalInformationalChatHandler` đổi sau đó bởi FIX-CHAT-PRODUCT-FOCUS-001 a1–a6, M4-LLM-COMPOSE-001 a4–a7 (Tài) và gộp nhánh chú Dũng (`a8a52e32f`, `d9998fe92`, `90868e511`, 30/11). Mức Nguy hiểm (câu chat AI về sức khoẻ): cần verifier trước khi lên.
- `ChildGateSymbolAbbrTesterA1Test` 2 (CPU 209/218 ms > 200), `LocalLlmProviderClientTimeoutTesterProbeTest` 1: đo thời gian khi máy bận, chạy riêng xét lại. `AiRuntimeProfileHardDenyTest` 1: như 28/11.
- Đường Page (M5 → M4) không bị: `ChannelChatSafetyStopsTest` 387/387 sau gộp.
