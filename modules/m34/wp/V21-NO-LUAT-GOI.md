# V21 — nợ luật gọi phía M3 (sau cổng Nguy hiểm 27/11)

Trạng thái: ĐANG LÀM 30/11 11:1x · Người làm: Toàn (phiên m34) · Repo `ginsengfood-business-platform` nhánh `toandeptrai`
Nguồn: `../ra-soat/2026-11-27-cong-nguy-hiem-luat-goi.md` mục "Lỗi nhẹ (Nợ)", `../VIEC_CON_LAI.md` V21.

## Chọn việc (30/11)

| Nợ | Khi nào xảy ra | Làm hôm nay? | Mức |
|---|---|---|---|
| N6 đọc lại kết quả khi mất callback: khách bấm 1, kiểm kho trả UNKNOWN ⇒ huỷ + hoàn (`OrderIvrLifecycleService.settleExpired`) | Ngay bây giờ: `M8_RULES` bật trên .99 từ 28/11 | CÓ: dưới `M8_RULES` chờ nhân viên như T2; BLOCK và `LEGACY_V4` giữ như cũ | Nguy hiểm ⇒ verifier |
| N3 trần = 0 hoặc "N đơn đầu" = 0 ⇒ mọi đơn khớp tự xác nhận, không gọi (`OrderIvrDispatchPolicy.assess`) | Chỉ khi bật điều kiện gửi đơn (đang tắt trên .99) | CÓ, chỉ cảnh báo trên màn Điều kiện gửi đơn; không đổi nghĩa máy chủ | Thường |
| N2 đơn COD chuyển nhân viên quá 24 giờ thành EXPIRED (job cũ T-781), hai hàng chờ khác nhau | Đơn đi tuyến nhân viên: khi bật điều kiện gửi đơn, hoặc khách chỉ có email | KHÔNG: giữ luật T-781 (24 giờ) làm mặc định; gộp hai hàng chờ khi có khách thật (D-lead-066) | — |
| N1, N4 (điều kiện gửi đơn + bằng chứng hạn mức), N5 (WARN khi tắt gọi lại), N7 (ca test 5 giây), gọi lại `LOCAL_CALLER_RESTRICTED`, đua lúc `settle` | Khi bật điều kiện gửi đơn / hiếm | Dời sau 30/11 | — |

## Khoá tệp
- `m34/V21-N6`: `OrderIvrLifecycleService.java`, test mới `OrderIvrSettleUnknownRevalidationPostgresTest.java`, `back-end/ci/docker-tests.txt`.
- `m34/V21-N3`: `front-end/src/features/ivr/dispatch-rules/{PolicyEditor,Fields,Simulation}.tsx`, `model.ts`, `DispatchRulesPage.test.tsx`.

## Diễn biến
- 30/11 11:15 giao 2 coder song song (N6 máy chủ, N3 giao diện). N6 có verifier độc lập sau khi coder xong (D-lead-064, vùng huỷ/hoàn).
