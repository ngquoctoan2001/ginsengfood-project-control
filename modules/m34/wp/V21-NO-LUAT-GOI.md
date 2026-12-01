# V21 — nợ luật gọi phía M3 (sau cổng Nguy hiểm 27/11)

Trạng thái: XONG MÃ 30/11 12:0x (N6 `af0e68d16` verifier ĐẠT, N3 `d7fd5e4fe`) · chờ đẩy GitLab + Phúc lên .99 (V13) · Người làm: Toàn (phiên m34) · Repo `ginsengfood-business-platform` nhánh `toandeptrai`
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
- 30/11 11:2x N3 coder ĐẠT: cảnh báo dưới ô trần, dưới dòng "Gọi N đơn đầu", cảnh báo tổng trước khối lưu (`InlineBanner`, không CSS mới); vitest 11/11, tsc sạch; phiên chính đọc diff, commit `d7fd5e4fe` (chưa đẩy). CHƯA CHẠY: xem trên trình duyệt.
- 30/11 11:3x N6 coder ĐẠT (lớp mới 6/6, đỏ 2/6 trên mã cũ; T2 3/3; vòng đời 46/46; đột biến 4 đỏ; rà 5 chỗ gọi `revalidation.assess`: không còn chỗ huỷ khi UNKNOWN dưới `M8_RULES`). Phiên chính đọc diff, commit `af0e68d16` (chưa đẩy). 11:38 giao verifier độc lập chấm `af0e68d16`, khoá `@dot-bien` (m34/V21-N6-kiem).
- 30/11 12:0x verifier độc lập chấm `af0e68d16`: **ĐẠT** 6/6 tiêu chí; test lớp mới 6/6, T2 3/3, vòng đời 46/46 (XML); đột biến 4/4 bị bắt (bỏ loại BLOCK, bỏ `m8Rules`, đổi chờ thành huỷ, đổi lý do chờ); HEAD + diff sạch đầu/cuối; khoá `@dot-bien` đã giải. CHƯA CHẠY: đột biến `m8Rules(program)` thay `m8Rules(program,c)` (hết giờ), bộ đủ, M8 thật.
- Nợ nhẹ verifier ghi (dời sau 30/11, chấp nhận như T2): (1) dưới `M8_RULES` + UNKNOWN vẫn huỷ khi tắt `app.ivr-recall.enabled` (có WARN lúc khởi động) hoặc khi đơn từng có hàng chờ LEGACY đã đóng (`startHold` rỗng ⇒ huỷ mã `RECONCILED_CANCELLED`, nên giữ `RECONCILED_CONFIRM_BLOCKED` + thêm test); (2) chưa có test phân biệt `m8Rules(program,c)` với `m8Rules(program)`; (3) test chỉ 24/7 ONLINE PAID, chưa COD/Giờ Vàng, chưa khẳng định `ORDER_CONFIRMED` sau nhân viên xác nhận.
- 30/11 14:06 gộp dev `0331d7f71` (test sau gộp 672/672), Sheet M3-230, tracking `aef4c27e5`; đẩy `gitlab dev` + `gitlab toandeptrai` = `aef4c27e5`. Lên .99 cùng V13 (Phúc).
- 30/11 14:4x giao coder 3 nợ nhẹ verifier (khoá m34/V21-NO-NHE: `OrderIvrLifecycleService.java`, lớp test N6).
- 30/11 15:1x 3 nợ nhẹ verifier XONG `23d1d336c`: tách `held()`, đường N6 không giữ được đơn thì huỷ với `RECONCILED_CONFIRM_BLOCKED` như trước N6; test nhãn luật `rules` khi cờ về LEGACY_V4 (vẫn chờ nhân viên), ca 24/7 COD + Giờ Vàng ONLINE/COD, `ORDER_CONFIRMED` sau nhân viên xác nhận. Lớp Settle 15/15 (đỏ 1/15 trước sửa), T2 3/3, vòng đời 46/46; đột biến 3/3 bị bắt. Kết cục huỷ không đổi, chỉ mã cảnh báo ⇒ không verifier vòng mới. Đẩy `gitlab dev` + `toandeptrai` = `23d1d336c` (không ra pipeline); Sheet M3-230 cập nhật bằng chứng. Còn dời: đột biến dòng 261 (đường kết quả khác "1"), N1/N4/N5/N7.
