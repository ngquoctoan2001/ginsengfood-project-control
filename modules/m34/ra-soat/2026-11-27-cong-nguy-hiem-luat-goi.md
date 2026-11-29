# Cổng Nguy hiểm — luật gọi M3-02…06 + điều kiện gửi đơn M3-023 (27/11)

Verifier độc lập (D-lead-064 §4), chỉ đọc, HEAD `74b8b5664` (20:54 → 21:04, không đổi). Lý do: Toàn 27/11 20:4x "áp dụng luôn", "bật đi" (D-m34-132/133/135).
Đã chạy: vitest 10 tệp (Luật gọi, Điều kiện gửi đơn, hàng chờ, gọi lại) 156/156. CHƯA CHẠY: mọi test Maven/Postgres (bộ đủ BE đang giữ thư mục build), đột biến, M8 thật, lượt trên .99.

**Kết luận: CẦN SỬA** — ý 1–6 (luật gọi) ĐẠT chờ bộ đủ; T2 phải sửa trước khi bật `M8_RULES`; T1, T3 chỉ chặn khi bật điều kiện gửi đơn (giữ tắt).

| Ý | Kết quả | Bằng chứng chính |
|---|---|---|
| 1 Đổi chế độ / quay lại | ĐẠT | đơn gửi theo luật mới giữ luật mới (`OrderIvrRecallService.java:342-345`, `:380`, V405); quay về `LEGACY_V4` thì hàng giữ luật mới chờ nhân viên quyết tay (`:916`, `:1360`) |
| 2 M8 chưa có luật ACTIVE | ĐẠT | `TASK_HELD_POLICY_MISSING` → hàng chờ `M8_NO_ACTIVE_RULE_SET` (`IvrTaskHttpClient.java:26-29`, `OrderIvrResultServiceImpl.java:141-146`); không huỷ, không tự xác nhận |
| 3 Không nghe / số sai / hết cửa sổ | ĐẠT | vào hàng chờ (`OrderIvrRecallPort.java:200-210`, `OrderIvrLifecycleService.java:248-251`); huỷ sau 24 giờ chỉ với `LEGACY_V4` (`OrderIvrRecallJdbcRepository.java:115`) |
| 4 Hàng chờ nhân viên | ĐẠT trừ T2 | quyền kiểm ở máy chủ (`AdminOrderIvrRecallHoldController.java:190,212`) |
| 5 Gọi lại bằng IVR | ĐẠT trừ T2 | chống trùng, trần 10 lần, trần 48 giờ, bỏ mốc phiên Giờ Vàng (`OrderIvrRecallService.java:903-944,1398,1822`) |
| 6 Trang Luật gọi | ĐẠT | `If-Match`, `Idempotency-Key`, quyền máy chủ (`IvrCallRuleAdminService.java:92-94,204-217`); M8 chặn người duyệt trùng người soạn |
| 7 Điều kiện gửi đơn M3-023 | CHƯA ĐẠT | T1, T3, N1 |
| 8 Nối khi M8 giả lập | NẶNG (cấu hình) | M3 không biết M8 giả lập; kịch bản `"*"` = bấm 1 → đơn thật tự xác nhận → phải đổi `"*"` = không nghe máy (D-m34-135) |
| 9 Test | thiếu | không có test Postgres cho V414–V416; không có test cho T1, T2 |

**Lỗi trung bình**
- **T2** (chặn bật `M8_RULES`): gọi lại + khách bấm 1 + kiểm hàng trả UNKNOWN (ops-core lỗi tạm) → huỷ + hoàn (`OrderIvrRecallService.java:589-595`); cuộc đầu coi UNKNOWN là "cần xem lại". → gói T2-GOI-LAI (đang sửa).
- **T1** (chỉ khi bật điều kiện gửi đơn): đơn Giờ Vàng COD chuyển nhân viên nhận hạn 24 giờ, job hết hạn chỉ quét 24/7, nút Xác nhận chặn khi quá hạn → kẹt. Ngày 30/11 không xảy ra: Giờ Vàng cấm COD và không bán (D-m34-126), điều kiện gửi đơn tắt.
- **T3** (chỉ khi bật điều kiện gửi đơn): không có test Postgres cho V414–V416, sổ suất, `OrderIvrDispatchAdmission`.

**Lỗi nhẹ (Nợ):** N1 bật điều kiện gửi đơn + bằng chứng hạn mức khi M8 chưa có `dial_evidence` → suất không bao giờ nhả · N2 đơn 24/7 COD chuyển nhân viên quá 24 giờ bị job cũ huỷ; hai hàng chờ khác nhau · N3 trần = 0 làm mọi đơn tự xác nhận · N4 không kiểm `APP_IVR_QUOTA_MODE` khớp chế độ gửi · N5 `M8_RULES` + tắt `IVR_RECALL_ENABLED` chỉ ghi WARN (`OrderIvrRulesStartupCheck.java:51-59`) · N6 cùng kiểu T2 ở đường đọc lại khi mất callback (`OrderIvrLifecycleService.java:233-234`) · N7 ca test hết hạn giao dịch 5 giây để nguyên.

**Cấu hình .99 tối thiểu để bật (đã chép vào `wp/LUOT-99.md` mục 10):**
1. Giữ `APP_IVR_DISPATCH_POLICY_ENABLED=false`, `APP_IVR_QUOTA_EVIDENCE_ENABLED=false`, `APP_IVR_QUOTA_MODE=MOCK`.
2. `IVR_RULES_MODE_24_7=M8_RULES`, `IVR_RULES_MODE_GOLDEN_HOUR=M8_RULES` đặt TRƯỚC khi nối; giữ mặc định `HOLD_CEILING=PT48H`, `WATCHDOG_GRACE=PT5M`, `WAITING_WARN_AFTER=PT24H`; T2 đã sửa và lên .99.
3. M8 (phiên m8): giả lập `"*"` = không nghe máy; nhận task theo luật (`IntakeMode=RULES_ALLOWED`); 2 bảng luật ACTIVE.
4. Gán `IVR.RULE.*` và `ORDER.IVR_HOLD.STAFF_OVERRIDE` cho tài khoản trực (V407 không tự gán); có người trực hàng chờ IVR.
5. Cuối cùng `APP_IVR_INTEGRATION_ENABLED=true` bằng một lớp phủ riêng (`compose.yml:232` ghi cứng false). KHÔNG dùng nguyên `compose.m8-that.yml` (bật `OTP_SMS_EXPOSE_MOCK_CODE=true`, `:159`). Đường lùi: `IVR_RULES_MODE_*` về `LEGACY_V4` (đơn mới an toàn), đơn đang chờ nhân viên quyết tay.
