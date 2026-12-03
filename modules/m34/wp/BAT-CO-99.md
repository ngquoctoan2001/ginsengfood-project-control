# Bật hết cờ để test trên .99 (D-m34-171)

Lập 03/12/2026 07:5x · phiên m34 · nguồn: cờ `be` đọc trên .99 lúc 07:44 (bản `c6a5200f9`, ssh chỉ đọc, chỉ tên + bật/tắt:
`ra-soat/evidence/2026-12-03-co-99.log`, không vào git), `deploy/m34/compose.yml`, CSDL .99 chỉ đọc (0 SKU nguồn tồn "nhập tay",
bảng tồn 5 dòng `DEMO/...`).
Toàn 03/12: "đang dev test mà thì cứ bật hết đi để test chứ". Ai làm: Phúc sửa `.env` / lớp phủ trên .99 (D-lead-060), phía M12 là phiên m12,
phía M4/M5 là Tài. Sửa `.env` xong chạy `./trien-khai.sh <bản>` hoặc `docker compose up -d --no-build --wait`, rồi m34 đọc lại cờ (như V19).

## A. Bật ngay trong lượt LUOT-99-B (không chờ ai)

| Cờ (`.env`) | Đang | Bật thành | Để test gì | Ghi chú |
|---|---|---|---|---|
| `APP_IVR_DISPATCH_POLICY_ENABLED` | false | true | Điều kiện gửi đơn sang M8 (tỉnh, giờ, khách cũ, trần cuộc/ngày) | Mã T1+T3 xong (V22); verifier dời tới trước khách thật |
| `M4_LLM_COMPOSE_ENABLED` | false | true | AI soạn câu trả lời bằng Claude thay câu mẫu | Phải lên cùng bản có sửa chặn an toàn của Tài (`dev` `962bcd349`) |
| `OPS_CORE_STOCK_BALANCES_ENABLED` | false | true | 3 màn quản trị đọc kho/tồn theo lô/đối chiếu SKU từ M12 | Chỉ đọc |
| `OPS_CORE_LIFECYCLE_ENABLED` | false | true | Kéo vòng đời SKU từ M12 (khoá bán, thu hồi) | Chỉ ghi log khi ENFORCE còn false |
| `OPS_CORE_LIFECYCLE_ENFORCE` | false | true | Khoá bán / thu hồi ở M12 thì M3 dừng bán SKU đó | Chỉ chặn SKU M12 đang khoá |
| `AUTH_COOKIE_SECURE` | false | true | Cookie chỉ đi qua https | Việc còn của lượt 01/12 |
| `M34_CANH_BAO_EMAIL_TO` | (mới) | email Toàn, Phúc | Email cảnh báo hàng chờ (V54) | + cài cron 5 phút |

## B. Bật được khi có điều kiện

| Cờ | Đang | Điều kiện | Ai lo điều kiện |
|---|---|---|---|
| `OPS_CORE_ALLOCATION_ENABLED` (giữ hàng đơn thường: V31, V68) | false | Luật đã **Chú duyệt 03/12** (ops-core `docs/quy-tac/giu-hang-7-ngay.md` `e205426ce`). Còn: **M12 có tồn bán được cho 19 SKU.** Bật trước thì mọi đơn bị từ chối "hết hàng": M3 không có SKU nào "nhập tay", M12 đang 0 tồn (chỉ 8 lô TPCN) | m12 (nhập kho 19 SKU, `../m12/wp/NHAP-KHO-19-SKU.md`) |
| `OPS_CORE_GOLDEN_HOUR_ALLOCATION_ENABLED` (giữ hàng Giờ Vàng) | false | như trên | m12 |
| `OPS_CORE_GATE_ENFORCE` (chặn bán theo tồn M12) | false | như trên; lệnh lên phải có `M34_CONFIRM_ENFORCE=1` | m12 → Phúc |
| `INVENTORY_EXTERNAL_MANAGEMENT_ENABLED` (kho do M12 quản) + tắt `STAGING_TEST_STOCK_REFRESH_ENABLED` (tồn thử) | false / true | như trên | m12 → Phúc |
| Phía M12: giữ/gia hạn/nhả qua `/v1` | **đã bật sẵn** (m12 đọc 03/12 08:00: tự nhả, 1560 phút/lượt, tổng 10080) | chỉ thiếu tồn | — |
| Webhook M12 → M3 (bên nhận M3 có sẵn: `POST /internal/ops-core/events`, HMAC `v1=`) | tắt (không khoá, be 503; URL M12 còn trỏ chỗ hứng của M12) | không phụ thuộc tồn: sinh khoá → Phúc cất `secrets/ops_core_webhook_secret` + `up -d be` → m12 cất khoá, đổi `M12_OUTBOX_WEBHOOK_URL`, tạo lại API → bắn thử, đo IP nguồn ở nginx m34 (allow đang `.99`, chưa đo) | Phúc + m12 — **Toàn duyệt D-m12-179 (03/12)**; m12 đo: qua .98 ra 503 (chưa khoá), allow `.99` đúng; khoá để sẵn ở thư mục bàn giao của ops-core (V72) |
| `AUTH_M5_ORDER_STATE_ENABLED` + `M5_ORDER_STATE_SERVICE_TOKEN` | false | sinh token trên máy, Toàn đưa Tài cùng giá trị cho M5 | Phúc + Tài |
| `GOOGLE_LOGIN_ENABLED` + Client ID | false | tạo OAuth client trên Google Cloud với tên miền https | Toàn (Google Cloud) → Phúc |
| `APP_IVR_QUOTA_MODE` MOCK → thật, `APP_IVR_QUOTA_EVIDENCE_ENABLED` | MOCK / false | M8 sẵn sàng trả hạn mức thật | hỏi phiên m8 |
| `AI_CHANNEL_ADAPTER_MODE` | DEV | đã là mức cao nhất cho máy thử; REAL bị chặn trong mã tới pha M4 sau; Page trả lời người lạ cần Meta duyệt app | Tài (Meta) |
| `PAYMENT_SEPAY_ENABLED`, `PAYMENT_STATIC_QR_ENABLED` | false (ghi cứng) | có tài khoản SePay thử | Tài |

## C. Giữ tắt dù đang dev/test (luật an toàn, D-m34-171)

| Cờ | Vì sao |
|---|---|
| `SEED_*`, `APP_SEED_*` | bật lại là có lại sản phẩm `DEMO/...` và tài khoản mẫu (NT-99 A3, A4 đòi không có) |
| `PAYMENT_MOCK_ENABLED` | đã có VNPAY sandbox |
| `AI_GEMINI_REAL_PROVIDER_ENABLED`, `AI_ADVISOR_PRODUCTION_MODE`, `AI_ADVISOR_GATEWAY_DELIVERY_ENABLED` | chế độ sản xuất / nhà cung cấp thật khác; M4 chạy bằng Claude (`M4_CLAUDE_ENABLED=true`) |
| `CRM_WORKER_DISPATCH_ENABLED` | gửi tin chủ động tới khách (nợ OWN-473): có thể nhắn người thật |
| `OTP_SMS_PROVIDER=MOCK` | chưa có brandname SMS; OTP đi email (`OTP_PHONE_EMAIL_FALLBACK_ENABLED=true`) |

## Thứ tự

1. Phúc: lượt LUOT-99-B (`dev` `962bcd349`) + mục A trong cùng lượt; `up -d` đủ bộ (IP `be` cố định, V70). m34 đọc lại cờ.
2. m12: nhập kho 19 SKU xong → báo m34 → Phúc bật mục B phần kho (giữ hàng, chặn theo tồn, tắt tồn thử), m12 bật giữ hàng + webhook phía M12.
   m34 đặt một đơn thử giữ hàng trọn vòng (đặt → hàng chờ → xác nhận → kho chốt) để thấy V31, V68 chạy.
3. Các cờ còn lại của mục B theo người lo điều kiện.
