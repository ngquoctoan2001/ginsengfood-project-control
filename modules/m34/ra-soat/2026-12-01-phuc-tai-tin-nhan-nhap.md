# Tin nháp 01/12 chiều — Phúc, Tài (sau rà V37 + chốt D-m34-146…156) · ĐÃ GỬI (Toàn báo 02/12 sáng)

Thay tin nháp sáng `2026-12-01-tin-nhap-phuc-tai.md` (đã gộp vào đây). Gửi kèm mỗi người phần "Kỹ thuật kèm" của mình và bảng rà (`evidence/2026-12-01-phuc-tai/bang-phuc.md`, `bang-tai.md`).
Đoạn về gỡ "chủ hệ thống" và 4 chỗ Phúc tự chốt đã khớp quyết định Toàn (D-m34-162: gỡ là đúng; D-m34-159). Sẵn sàng gửi.

## Phúc

> Phúc ơi, anh rà xong 22 task chờ duyệt của em rồi nha: 12 cái Đạt, 10 cái Cần sửa, việc phải làm anh ghi từng task trên Sheet với trong file. Còn 32 task Cần sửa từ mấy lượt trước em chưa đụng tới, em coi lại luôn nghen.
>
> Sáng nay em lên máy 99 ổn rồi, anh đọc lại cờ khớp hết. Lượt đó còn 3 việc: cài cảnh báo tự động, bật lại cookie bảo mật cho trang quản trị, khoá mấy tài khoản mẫu.
>
> Mấy việc anh chốt hôm nay em làm giùm anh:
> - Giữ hàng đơn chờ xác nhận: bỏ mốc 48 giờ, giữ tới khi có kết quả, cả 24/7 lẫn Giờ Vàng. Bên kho M12 anh cũng đang sửa bỏ trần 48 giờ, em làm phía mình cùng lúc nha.
> - Mật khẩu tối thiểu nâng lên 8 ký tự cho khách với mật khẩu tạm của nhân viên.
> - Hạn em dời trên Sheet anh duyệt hết rồi. Vụ xoá bộ test chạy thật là anh kêu, em khỏi lo.
> - Số migration trống kế tiếp là 444, em nhắn chú đổi số bên nhánh chú luôn; chỗ thang số còn hở em xử theo file.
>
> Có mấy chuyện em xem trước nha:
> - Commit Giờ Vàng nhận COD trưa nay làm đỏ 8 bài test thanh toán của Tài, em sửa giùm.
> - Phần gỡ chủ hệ thống anh coi rồi, em gỡ vậy là đúng, cứ lên 99 bình thường.
> - Còn mấy chỗ em tự chốt (tự duyệt gộp hồ sơ khách, đổi điểm voucher lưu thẳng, đăng nhập mã email bỏ bắt đổi mật khẩu tạm, bỏ mã OTP người nhận khi khách đã đăng nhập) thì giờ để vậy chạy thử, nhưng trước khi có khách thật phải qua người kiểm độc lập. Lần sau đụng mấy chỗ kiểu này em hỏi anh trước nha.
> - Đăng nhập quản trị bằng mã email vẫn báo không có tài khoản khi gõ email lạ, em sửa lại trả lời giống nhau như anh dặn hôm 17.
>
> Chiều nay gọi thật thử trên 99 thấy thêm 3 chuyện bên mình nữa nè:
> - Khách bấm 1 xác nhận mà đơn vẫn rớt vô hàng chờ nhân viên, tại tồn thử của 19 sản phẩm chưa có dữ liệu đồng bộ kho nên máy không dám tự xác nhận. Em cho phần tồn thử ghi luôn dữ liệu đó giùm anh, chỉ trên máy thử thôi.
> - Đặt đơn về Vĩnh Long với Cần Thơ không được, giao nội bộ vùng nhà máy chưa có cấu hình, chắc mất lúc gỡ dữ liệu mẫu. Em nạp lại giùm anh.
> - Cá Basa bị chặn vì giá vốn nhập gấp đôi lên cao hơn giá bán, em coi lại giá vốn với kế toán nghen.
>
> Mốc mới bên mình: ngày 8 nghiệm thu bản tối thiểu (COD, giao nội bộ, gọi xác nhận, hàng chờ nhân viên), nên lượt lên 99 kế tiếp em gom trong ngày 2–3 giùm anh nha.
>
> Với ô Commit trên Sheet em ghi mã thật vô giùm anh, 22 task đều đang ghi chưa commit. Chi tiết anh để trong file.

### Kỹ thuật kèm (Phúc)
- Rà 22 task trên `46f259f29`: Đạt M3-199, 202, 207, 212, 213, 216, 217, 218, 219, 220, 226, 238 · Cần sửa M3-025, 069, 173, 178, 196, 203, 211, 215, 225, 236 (việc từng task: `bang-phuc.md`, ô Ghi chú Lead trên Sheet). Chờ sửa (Cần sửa cũ chưa cập nhật): 32 task, gồm M3-013, 022, 026, 040–047, 049–052, 054–057, 061, 066, 067, 103, 113, 116, 179, 180, 182, 184, 185, 188, 194.
- V13 phần còn lại trên .99: cron `canh-bao.sh` (0 dòng), `AUTH_COOKIE_SECURE=true` (đang false), khoá/đổi mật khẩu tài khoản mẫu.
- V31 (D-m34-153, thay D-m34-111; D-m34-157: M12 sửa trần tổng 2880 phút ở `ExternalAllocationHoldLimits.cs` cùng lúc, chưa sửa thì M12 vẫn tự nhả ở 48 giờ): bỏ trần QT-CHUNG-016 48 giờ từ lần giữ đầu (`OpsCoreReservationServiceImpl.java:334`) cho đơn `M8_RULES` đang chờ, gia hạn tới khi có kết quả; áp cả giữ hàng Giờ Vàng ở M12 (`OPS_CORE_GOLDEN_HOUR_ALLOCATION_ENABLED`). Có test.
- V46 (D-m34-147): `auth.password-policy.customer-min-length` 4 → 8; `AdminTemporaryPasswordPolicy.MIN_LENGTH` 4 → 8; mật khẩu nhân viên tự đặt giữ 15; chỉ áp khi đặt mới.
- V45: dev dùng tới V443; số trống kế V444; thang hở V422–V429, V431 (`GoldenHourRulesPolicyGuardMigrationContractTest`); nhánh M4 chú (`a46b1d3b3`) đang dùng V422.
- Đỏ do `3a778de7a`: `PaymentAttemptWindow.java:108-117` gọi `payment.getOrder()` ngoài phiên Hibernate → LazyInitialization ở `OldUrlCancelTesterT2PostgresTest` 1, `OldUrlWindowPostgresTest` 2, `OldUrlWindowTesterA1PostgresTest` 5 (test gọi reconcile ngoài giao dịch).
- M3-226 (D-m34-162, thay D-m34-158): Toàn công nhận nguyên trạng V440 (DROP `system_owner_audit_log`, bỏ người duyệt ≠ người đề xuất ở 3 luồng) + V441 (tín dụng NPP). `trien-khai.sh` tự dump trước khi chạy. Sheet M3-226 rà lại Đạt.
- D-m34-159: V435 (tự duyệt gộp hồ sơ), V439:9 (điểm đổi voucher lưu thẳng), `115a5a70b` (mã email bỏ cờ bắt đổi mật khẩu tạm), M3-238 (bỏ OTP người nhận) giữ cho dev/test, vào danh sách cổng verifier trước khách thật.
- D-m34-098: `AdminEmailCodeLoginServiceImpl.java:62-66,103-106` còn 404/423 (V29, M3-182).
- V49: đơn 611 (A3/CS/LUON) bấm 1 → `REVIEW_REQUIRED` vì `inventory_wms_stock_snapshots` không có dòng cho 19 SKU chuẩn (chỉ 5 SKU `DEMO/...`) ⇒ `OrderIvrInventoryServiceImpl.java:64` UNKNOWN. Cho tồn thử (`STAGING_TEST_STOCK_REFRESH_ENABLED`) ghi ảnh chụp MATCHED/SYNCED có `valid_until` cho 19 SKU, chỉ môi trường thử; không nới luật UNKNOWN ⇒ chờ nhân viên.
- V50: `POST /api/v1/checkout/shipping-fee/resolve` tới Vĩnh Long, Cần Thơ trả `deliveryAvailable=false`, `shippingSource=INTERNAL`, `blockReason=SHIPPING_STRATEGY_SOURCE_NOT_READY` → nạp lại cấu hình giao nội bộ vùng nhà máy.
- V51: `A2/CS/BASA` `POLICY_RECEIPT_BELOW_FLOOR` (giá vốn 195.920, sàn ×2 = 391.840 > giá trước VAT 273.778; chính sách bản 18 BLOCK, `price_floor_violation_log`).
- Đỏ sẵn từ bộ đủ 01/12 sáng: `SuperAdminRoleApprovalBehaviorPostgresTest` 54, `AuthSessionNoReviveBehaviorPostgresTest` 6, `StagingDataNoProductionLeakBootTesterTest` 3 (cùng Tài); FE `collaborator-center-page.test.tsx` 4, `StorefrontHeader.test.tsx` 1, `storefront-order-pages.test.tsx` 1, `record-dialogs.test.tsx` 1.

## Tài

> Tài ơi, anh rà xong 29 task chờ duyệt của em rồi nha: phần vận chuyển với thanh toán Đạt hết 13 cái, phần M4 Đạt 10, Cần sửa 6. Việc phải làm anh ghi trên Sheet với trong file. Còn 7 task Cần sửa cũ em chưa sửa.
>
> Gấp nhất là chat web: hỏi "người già có kỵ món nào không" giờ chat tự gợi ý món thay vì chuyển người tư vấn, bị từ hai lần gộp hôm 30, bản này lên máy 99 rồi. Em dò ra lần gộp nào rồi sửa, có người kiểm lại rồi mới lên nghen.
>
> Trước khi bật AI tự soạn câu thì em làm giùm anh: lưu trạng thái chuyển người cho bền với bật nhật ký AI; chặn lỗ số nhà tên đường còn gửi qua Claude; vá mấy câu công dụng với giá còn lọt, đưa mấy ca nợ vô repo.
>
> Mấy việc anh chốt hôm nay:
> - Chặn an toàn trên Page anh chốt xong rồi, chữ báo hỏng mới ngoài danh sách thì em theo dõi thêm dần.
> - Câu công dụng 19 món em duyệt thì dùng được lúc chạy thử, có khách thật thì phải Chú duyệt. AI tự soạn câu vẫn tắt tới khi có người kiểm.
> - Khi hãng vận chuyển lỗi hết thì cho rơi về phí giao nội bộ, đừng chặn khách đặt đơn.
> - Phần trả lời Page bên máy 99 Phúc bật xong rồi, em bật phía máy 98 là chạy.
>
> Trước khi bật VNPAY thật hay hãng thật còn mấy chỗ tiền: so chữ ký VNPAY, phí vận đơn qua bước chặn phí lạ, SPX thêm giới hạn thời gian với mở đường nhận tin SPX. Em sửa giùm anh mấy ô commit, bằng chứng lệch trên Sheet với đẩy bằng chứng mấy ngày 28 tới 30 lên repo kế hoạch luôn. Chi tiết anh để trong file.

### Kỹ thuật kèm (Tài)
- Rà 29 task trên `46f259f29` (M4-PLAN `ebe9da565`): Đạt M3-001…005, 017, 166, 167, 174, 176, 177, 209, 210; M4-017, 018, 019, 021, 022, 023, 025, 028, 031, 033 · Cần sửa M4-012, 016, 024, 029, 032, 036 (việc từng task: `bang-tai.md`, ô Ghi chú Lead trên Sheet). Chờ sửa: M3-014, 015, 021, 063, M4-008, 013, 014.
- V44: `DietAvoidPhrasesChatTest` [351]–[356] 6 đỏ trên `46f259f29` (ANSWERED + 4 món thay vì HANDOFF_REQUIRED); xanh ở `12cae1799` (28/11); nghi MR 184 (`14534bf14`, LLM-COMPOSE Q5+Q2) hoặc MR 185 (gộp nhánh chú). Nguy hiểm: verifier trước khi lên. Đã có trên .99 trong `2890157ac`.
- M4-012: trạng thái giữ chuyển người chỉ ở RAM, không TTL (`M4AdvisorTurnService.java:239-258`, `AiAdvisorConversationMemory.java:44-103`); audit AI tắt (`application.yml:111`, `application-production.yml:88-89`).
- M4-016: lỗ J1 `AiLlmSafeTextSanitizer.java:88-89` (số nhà + tên đường viết thường, tên riêng, tỉnh/quận trần). M4-032: 6 câu lọt FinalGuard trong 4 lỗ đã vá, 14 ca `FinalGuardHolesTesterA2Test` không có trong repo. M4-024: FIX-CHAT-W4-OTHER-MEANING-001 BLOCKED từ 15/11. M4-036: hạn trả OWN-473 (bộ gửi chủ động phải sang M5 trước khi bật), `M4CustomerRecognitionScenarioMatrixTest` chạy 0 ca.
- D-m34-146: chữ báo hỏng mới ngoài danh sách đường Page = nợ, theo dõi cùng V35. D-m34-152: `M4_LLM_COMPOSE_ENABLED` false tới verifier; Chú duyệt 19 câu trước khách thật. D-m34-151 (V34): mọi hãng lỗi → phí nội bộ thay chặn (`ShippingFeeResolverServiceImpl.java:663`), mức Nguy hiểm (tiền).
- V25: .99 đã `AUTH_M4_CHANNEL_ADVISE_ENABLED=true`, có khoá riêng, `AI_CHANNEL_ADAPTER_MODE=DEV`; còn phía .98 (`AI_ADVISOR_MODE=real`, URL cửa :8446, token, CA).
- Tiền trước VNPAY/hãng thật: `VnpayGatewayAdapter.java:175` (`equalsIgnoreCase` → so thời gian hằng định); `CarrierShipmentService.java:558` (phí vận đơn qua `usableFee`); SPX `SpxShippingCarrierAdapter.java:674-684` (dùng `CarrierHttp` có trần tổng); `/spx` chưa `permitAll` (`SecurityConfig.java:445-446`); khoá riêng mã truy cập đơn vào compose (.99 đang dẫn xuất từ JWT_SECRET).
- Sheet lệch: M3-002 (commit `6a080d2c3..90c3dbd72`), M3-003 (dòng bị sheet-sync của Phúc ghi đè 27/11), M3-017, M3-166 (`735815f8e`, V400), M4-018 (M4-PLAN `b8cf4b489`). M4-PLAN dừng 27/11 15:43.
- Đỏ sẵn: `ChildGateSymbolAbbrTesterA1Test` 2, `LocalLlmProviderClientTimeoutTesterProbeTest` 1 (đo thời gian khi máy bận), `AiRuntimeProfileHardDenyTest` 1.
