# SO-THU + EMAIL-STAFF — số thử đặt đơn gọi thật và khách chỉ có email đi tuyến nhân viên (28/11)

Quyết định: D-m34-140 (SO-THU, D-m8-172: "mình làm luôn. ko cần gửi phúc") · D-m34-139 (EMAIL-STAFF, D-m8-171, nhịp thường).
Phiếu M8: [modules/m8/wp/so-thu-dat-don-goi-that.md](../../m8/wp/so-thu-dat-don-goi-that.md) phần "Phần M3 · A".
Repo `ginsengfood-business-platform`, nhánh `toandeptrai`, checkout chính (D-lead-063). Mức: **Nguy hiểm** cả hai (xác minh danh tính; xác nhận đơn/gọi khách) → verifier độc lập ở cổng trước khi đặt biến trên .99.
Trạng thái: ĐẠT CỔNG (verifier 28/11: 319/319 test, đột biến 4/5 đỏ, nợ nhẹ N1–N5) · trên GitLab `dev` `19e984c6a` · CHỜ lên .99 (Phúc).

## SO-THU (A) — tiêu chí đạt
1. Biến `OTP_TEST_PHONES` = danh sách `<sha256 hex của số E.164 +84…>:<email>` cách nhau dấu phẩy; rỗng = tắt (mặc định). Không lưu số thô ở đâu (repo, log, sổ).
2. Số khớp băm: OTP checkout gửi tới email ghép (không tới email người nhập); bước xác nhận tạo bằng chứng `channel_type=PHONE`, `verification_method` nhóm phone (PHONE_OTP/SMS_OTP), đủ `verified_at`, `expires_at`, `policy_version_id`, `evidence_payload_hash`; `proof_ref` không bắt đầu `email:`; provider riêng (không `PHONE_VIA_EMAIL`, vì `IdentityCheckpointServiceImpl.java:588-592` coi đó là chỉ email).
3. Từ đó luồng có sẵn chạy: registrar `CustomerIvrCheckoutContactJdbcRepository` tạo PHONE_CALL `is_verified` ELIGIBLE; `CustomerIvrContactQueryServiceImpl.resolve` ra Restriction.ALLOW; preview không 409; đơn COD khách mới tạo task M8.
4. Số khác: y như cũ (email fallback / nhánh B). `OTP_SMS_EXPOSE_MOCK_CODE` không đổi. Hồ sơ production: biến bị bỏ qua (đóng an toàn).
5. `deploy/m34`: `compose.yml` khai `OTP_TEST_PHONES: ${OTP_TEST_PHONES:-}` cho `be`; `env.mau` dòng trống + chú thích cách băm; `tests/test_compose.py` danh sách `TEN_BIEN` khớp thứ tự `env.mau`.

## EMAIL-STAFF (B) — tiêu chí đạt
1. Khách chỉ có bằng chứng email (`phoneProofRef` bắt đầu `email:` hoặc không có bằng chứng phone) + nối M3 → M8 bật: không còn 409 ở `/orders/preview` và tạo đơn.
2. COD 24/7: giữ tuyến `STAFF_MANUAL` gán lúc tạo (`OrderCreateServiceImpl.java:1658`), không task M8, không decision; preview trả "Đơn hàng sẽ được nhân viên xác nhận qua điện thoại."; log `IVR_PHONE_PROOF_EMAIL_STAFF_HOLD`.
3. ONLINE / Giờ Vàng: không từ chối; xác nhận theo thanh toán như khi chưa nối (không task M8).
4. Có bằng chứng phone (SMS hoặc số thử A): như cũ. `assemble()` vẫn chặn `email:`.

## Diễn biến
- 28/11 16:1x giao coder (A rồi B).
- 28/11 17:1x coder xong (A rồi B), test lọc xanh. Phiên chính đọc diff, sửa ghi chú `OrderCreateServiceImpl` (lý do chung), nhận hệ quả bằng chứng SĐT hết hạn ⇒ tuyến nhân viên. 7 lớp 246 ca xanh. Commit SO-THU `b92d17034`, EMAIL-STAFF `19e984c6a` (+ nhãn chính sách M8 `d89c6f6bd`), CHƯA ĐẨY. Verifier cổng Nguy hiểm đang chấm (`ra-soat/2026-11-28-cong-nguy-hiem-so-thu-email-staff.md`); M4 vòng 7 chạy sau.

## Lên .99 (khi verifier ĐẠT; Phúc lên theo D-lead-060, hỏi Toàn)
- Bản: `dev` gồm `b92d17034` (SO-THU), `19e984c6a` (EMAIL-STAFF), `d89c6f6bd` (nhãn `pilot-noi-bo-2811` trong configs `m8that-be-ivr`).
- `.env`: `OTP_TEST_PHONES=<sha256 số 1>:<email>,<sha256 số 2>:<email>` (băm số E.164 +84…: `printf '%s' '+84…' | sha256sum`; Toàn hoặc m8 đưa băm, không số thô).
- GIỮ lớp nối + `IVR_RULES_MODE_24_7/GOLDEN_HOUR=M8_RULES` (m8: M8_RULES ⇒ M3 không gửi attempt policy, M8 đi RULES_ALLOWED). Không đổi execution-mode/attempt-policy (MOCK/mock-lab-v4).
- Sau lượt: m34 nhắn m8 giờ lên + SHA.
- 28/11 17:3x verifier cổng ĐẠT cả hai (`ra-soat/2026-11-28-cong-nguy-hiem-so-thu-email-staff.md`); nợ: N1 thiếu test hồ sơ production, N2 checkpoint dựng sẵn, N4 số bị chặn + bằng chứng hết hạn cũng chuyển nhân viên, N5 .99 hồ sơ demo ⇒ chốt chặn là để trống biến. Đẩy GitLab `dev` = `toandeptrai` = `19e984c6a`.
