**Kết luận: SO-THU `b92d17034` ĐẠT, chờ bộ đủ · EMAIL-STAFF `19e984c6a` ĐẠT, chờ bộ đủ.** Không có lỗi nặng hay trung bình; 5 mục Nợ nhẹ ở cuối.

# Cổng Nguy hiểm: SO-THU + EMAIL-STAFF (28/11)

Verifier độc lập (D-lead-064), một vòng. Chạy thẳng trong checkout chính `ginsengfood-business-platform`, nhánh `toandeptrai`. HEAD `19e984c6a` giữ nguyên từ 17:1x tới 17:35, `git status` sạch lúc đầu và lúc cuối.
Khoá: `@bo-kiem-du` khi chạy Maven, `@dot-bien` khi thử đột biến. Cả hai đã giải; lúc xong `khoa_tep xem` báo không còn khoá nào.
Phiếu: `modules/m34/wp/SO-THU-EMAIL-STAFF.md`, `modules/m8/wp/so-thu-dat-don-goi-that.md` (Phần M3 · A).

## Lệnh và số thật
- Maven `-P ci-unit -Dtest='CustomerIdentityOtp*Test,PhoneViaEmailOtpPostgresTest,CustomerIvrCheckoutContactPostgresTest,OrderIvrCheckoutBridgeTest,OrderIvrTaskAssembler*Test,OrderCreateServiceImplTest,IdentityCheckpoint*Test'`: 12 lớp, **319/319 xanh**, 0 bỏ qua, chạy 3 phút 14 giây. Testcontainers chạy thật: OTP 20, TestPhonePostgres 3, PhoneViaEmailOtpPostgres 4, AttemptCountPostgres 7, IvrCheckoutContactPostgres 37, Bridge 35, Assembler 11 + 14, OrderCreate 111, IdentityCheckpoint 22, OTP cũ 31 + 24.
- `test_compose.py`: 64 ca, 63 xanh. Ca đỏ duy nhất là `test_gitattributes_ep_lf`, đỏ sẵn do CRLF trên Windows. `test_khuon.py`: 35/35 xanh.

## SO-THU (b92d17034)
| Ý | Kết quả | Bằng chứng |
|---|---|---|
| 1 Rỗng thì như cũ | ĐẠT | `OtpTestPhones.NONE` khiến `deliveryEmailFor` trả rỗng. Hạn mức chỉ đếm hàng có `deliveryEmailHash`, mà hàng đó chỉ có ở PHONE_VIA_EMAIL. Test OTP cũ 31 + 24 + 4 + 7 xanh; ca `otherPhoneWithTheSwitchOffIsUnchanged`. |
| 2 Mã chỉ tới email ghép | ĐẠT | `CustomerIdentityOtpServiceImpl.java:250-258` bỏ qua `fallbackEmail` trong yêu cầu; `mockOtpCode` = null (test bật `exposeMockCode` để thử). Chỉ áp cho CHECKOUT, ca ORDER_LOOKUP đi SMS như cũ. Xác nhận kiểm lại cặp số:email (`:501-505`, `:562-566`). |
| 3 Bằng chứng PHONE | ĐẠT | Bằng chứng có PHONE, PHONE_OTP, provider PHONE_TEST_EMAIL, `OTP-PHONE-…`, đủ hạn, chính sách và băm (`:743-770`). Checkpoint chỉ đặc cách PHONE_VIA_EMAIL (`IdentityCheckpointServiceImpl.java:588-592`). Test Postgres đi đường thật: repo OTP, SQL registrar, resolver ra PHONE_CALL `is_verified` ELIGIBLE rồi ALLOW, đột biến M2 làm đỏ. Checkpoint trong test là hàng dựng sẵn (N2). |
| 4 Production, dòng sai dạng | ĐẠT (N1) | `OtpTestPhones.java:51` bỏ cả danh sách khi chạy hồ sơ production. Log chỉ ghi vị trí và số cặp (`:65`, `:71`), không có số, email hay băm. Riêng dòng nối Spring `:151` chưa có test (đột biến M3 sống). |
| 5 Hạn mức | ĐẠT | `CustomerIdentityOtpVerificationRepository.java:149`: bỏ lọc provider làm số hàng đếm tăng chứ không giảm. Chỉ 2 provider ghi `deliveryEmailHash`, đã grep mã và migration. Còn lọc `verification_type='PHONE_OTP'`; hai provider dùng chung khoá. Ca Postgres 3 + 2 mã → mã thứ 6 bị 429. |
| 6 deploy/m34 | ĐẠT | `compose.yml:381` có `${OTP_TEST_PHONES:-}`, `env.mau:245` để trống, kèm cách băm đúng. `TEN_BIEN` khớp thứ tự. |
| 7 Không số thật | ĐẠT | Hai diff chỉ có số giả (`+8490000000x`, `0901234567`), không có chuỗi hex 64 ký tự nào. |

## EMAIL-STAFF (19e984c6a)
| Ý | Kết quả | Bằng chứng |
|---|---|---|
| 1 Không còn 409 | ĐẠT | `OrderIvrCheckoutBridge.java:68` (record) và `:168` (preview) kiểm trước `select()`. COD 24/7 giữ STAFF_MANUAL, không gọi producer, không lưu, preview báo "nhân viên xác nhận". Giờ Vàng COD/ONLINE trả false, không task. Có ca Postgres bằng chứng PHONE_VIA_EMAIL. |
| 2 Có bằng chứng phone thì như cũ | ĐẠT | Ca `buyerWithAPhoneProofIsCalledAsBefore…`: `proof:40` và `OTP-PHONE-…` đều đi tuyến IVR. `assemble()` vẫn chặn `email:` (`OrderIvrTaskAssembler.java:288`, có ca test). |
| 3 Không đổi tuyến sai | ĐẠT | Chỉ áp cho `callCandidate`, tức NEW_IVR mua COD hoặc Giờ Vàng (`:303`). Khách cũ, hội viên, khách miễn gọi đều là OLD_IVR. Khi có chính sách gửi đơn (`!policyConfigured`) thì giữ hành vi cũ. Có ca khách cũ và ca ONLINE. |
| 4 Hết hạn ⇒ nhân viên | ĐẠT (N4) | Có ca Postgres cho bằng chứng hết hạn. Nhưng điều kiện "không có bằng chứng phone hợp lệ" rộng hơn ca hết hạn: xem N4. |

## Đột biến (5 lần, đã trả lại hết, `git diff --quiet` cho cả 4 tệp đều sạch)
| # | Sửa tạm | Kết quả |
|---|---|---|
| M1 | `OtpTestPhones.java:51` `if (production)` → `if (false)` | đỏ 2 ca (`productionProfileIgnoresTheList`, `confirmUnderProductionIsRefused`) |
| M2 | `requestPhoneOtp` ghi provider PHONE_VIA_EMAIL thay PHONE_TEST_EMAIL | đỏ 4 ca (2 unit, 2 Postgres, có ca ALLOW và ca hạn mức) |
| M3 | `:151` `Profiles.of("prod","production")` → tên hồ sơ không tồn tại | **sống**: 92/92 xanh, gồm cả OtpLifetimeConfigBindingTest (N1) |
| M4 | bỏ nhánh emailOnly ở `record()` (`Bridge:68`) | đỏ 5 ca (COD → staff, Giờ Vàng, log, thiếu tuyến) |
| M5 | `emailOnlyCaller` bỏ điều kiện `callCandidate` | đỏ 2 ca (Assembler `:70`, Bridge khách cũ/ONLINE `:133`) |

## Lỗi
Nặng: không. Trung bình: không.

**Nợ (nhẹ)**
- N1 `CustomerIdentityOtpServiceImpl.java:151`: chưa có test cho chỗ đọc hồ sơ Spring (M3 sống). Sửa: thêm 1 ca dựng service bằng constructor public, truyền `MockEnvironment` có hồ sơ `production`, rồi kiểm số thử đi SMS.
- N2 `CustomerIdentityOtpTestPhonePostgresTest`: checkpoint là hàng dựng sẵn, chưa đi qua `IdentityCheckpointServiceImpl` thật. Đọc mã thì checkpoint chỉ đặc cách provider PHONE_VIA_EMAIL, nên không thấy chỗ chặn. Đường đủ (checkpoint, preview, task M8) cần lượt chạy thật trên .99.
- N3 Chưa có test bắt log cho `OtpTestPhones`; đọc mã thấy chỉ ghi vị trí và số cặp.
- N4 `OrderIvrCheckoutBridge.java:68,168`: mọi trường hợp không có bằng chứng phone hợp lệ đều chuyển nhân viên thay vì từ chối. Ngoài ca hết hạn còn có: bằng chứng của số khác, liên hệ đã OPTED_OUT hoặc bị chặn mà bằng chứng đã hết hạn, và lỗi đọc DB (`CONTACT_SOURCE_UNAVAILABLE`). Cách này khớp chính sách gửi đơn (`OrderIvrDispatchAdmission.java:118-120`, khách không gọi được thì STAFF) và không sinh cuộc gọi tự động. Nếu muốn giữ từ chối cho số đã bị chặn: thêm `s.restriction()!=Restriction.BLOCK` vào `emailOnlyCaller`.
- N5 Chốt chặn production chỉ chạy khi hồ sơ là `prod` hoặc `production`; .99 chạy hồ sơ `demo` (`compose.override.demo.yml:38`). Chốt chặn thật là biến để trống, gỡ khi có brandname. Người gõ số thử sẽ thấy email ghép đã che (`s***@…`).

## CHƯA CHẠY
Bộ đủ BE (phiên chính chạy cuối sóng). Vitest phía frontend (`CheckoutPage.tsx:663-686`: đọc mã thấy phản hồi xác nhận số thử có channel PHONE, không có deliveryChannel, nên được lưu là bằng chứng PHONE). Lượt đặt đơn thật trên .99, M8, tổng đài .64, gửi email thật.
