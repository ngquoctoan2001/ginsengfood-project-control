# WP-48H-M3-GIU — Giữ hàng tới khi có kết quả, phía M3 (Sheet M3-240)

Trạng thái: XONG mã `63343332e` + `d8081422b` (V445→V448), đã lên `dev` 02/12 11:xx, CHỜ verifier ở cổng + lên .99 · Mức: Nguy hiểm (giữ hàng), verifier một lần ở cổng CONG-NH-2 trước khi bật giữ hàng · Nền: `toandeptrai` `ce501dde2`
Căn cứ: D-m34-153/157/168/169, D-m12-168/169; kế hoạch chung `../../m12/wp/WP-48H-giu-hang-7-ngay.md` §1, §3.

## Brief (tóm tắt — bản giao coder ở diễn biến)
M3-1 bỏ kẹp 48 giờ trong `OpsCoreReservationServiceImpl.extend` + `OpsCoreReservationPort.MAX_HOLD_SINCE_FIRST_HOLD` · M3-2 bỏ `MAX_STOCK_HOLD` ở `OrderIvrRecallService` (`stockHoldCeiling`, `keepStock`), hold M8_RULES xin giữ tới now + longestAsk, LEGACY_V4 giữ nguyên · M3-3 kho cắt hạn ⇒ một cảnh báo `STOCK_HOLD_CAPPED`, backoff, không coi lỗi kết nối · M3-4 cảnh báo CRITICAL ở `waitingCriticalAfter` (6 ngày) · M3-5 kiểm nhả ngay khi Không xác nhận/huỷ; điều tra phía xác nhận (không có lệnh chốt M12) · M3-6 test đồng hồ giả lập (+ lớp `OrderIvrStockHoldSevenDayPostgresTest`, `docker-tests.txt`).
Phạm vi ghi: 5 tệp main + test inventory/service/impl, `OrderIvrKeyPressNoRecallAndStockCeilingTest`, lớp Postgres mới, `back-end/ci/docker-tests.txt`. Lệnh kiểm: `OpsCoreReservation*Test,OrderIvrKeyPressNoRecallAndStockCeilingTest,OrderIvrStockHoldSevenDayPostgresTest,OrderIvrRecall*Test,OrderIvrM8RulesStaffQueue*Test,OrderIvrSettleUnknownRevalidationPostgresTest`, rồi `OrderIvr*Test,OpsCore*Test`.

## Diễn biến
- 02/12 09:0x · bước cấu hình `ce501dde2` (phiên chính): `waiting-warn-after` PT48H, `waiting-critical-after` P6D; OrderIvrRules* 68/68. Khoá m34/WP-48H-M3-GIU; giao coder.
- 02/12 ~10:5x · coder xong: M3-1…M3-6 (đỏ trước 10/38, xanh sau 385/385; rộng 2219 ca, 1 đỏ có sẵn = thang migration hở V444); V445 nới CHECK. Phiên chính thêm câu tiếng Việt 2 cảnh báo (`OrderIvrExpiryAlertServiceImpl`) + sửa javadoc `OpsCoreOrderHoldQueryPort`; chạy lại 38/38; commit `63343332e`. Sheet M3-240 Chờ review (Nguy hiểm). Báo cáo coder `ra-soat/evidence/2026-12-02-wp48h-giu.md`.

## Còn lại / CẦN QUYẾT
- N-1 (nợ, cho verifier ở cổng): `OpsCoreReservationReconciler` (~dòng 127–129) có thể ghi đè mã dấu trần `TOTAL_HOLD_CEILING` khi đối soát ⇒ M3 có thể giữ lại bằng khoá mới, mở 7 ngày mới ở M12. Khả năng thấp; sửa: bộ đối soát giữ mã dấu trần.
- N-2 (m34.176 → V68): m12 trả 02/12: hợp đồng `bbf480e` KHÔNG có lệnh chốt cho M3 (M3 chỉ giữ/gia hạn, nhả, đọc trạng thái); CONFIRMED do KHO bấm khi soạn hàng (`POST /api/v1/admin/inventory/allocations/{id}/confirm`), đã CONFIRMED thì không tự hết hạn. Đề xuất m12: sau khi đơn xác nhận M3 TIẾP TỤC gia hạn tới khi đọc thấy CONFIRMED/ISSUED hoặc đơn huỷ; trần tổng 7 ngày là lưới an toàn. Lưu ý: mỗi lần giữ thường chỉ `OPS_CORE_ALLOCATION_MAX_HOLD` (mặc định 55 phút) ⇒ khoảng trống áp cho MỌI đơn đã xác nhận, không riêng luồng gọi xác nhận. Làm trước V26.
- Hai thứ nhớ trong RAM (lịch gia hạn nửa chừng, chống ghi trùng CRITICAL) mất khi khởi động lại: chỉ thêm một lượt gọi mỗi hold.
- 02/12 11:xx · "đồng bộ dev": gộp `dev` (Tài YDH V444; Phúc V445–V447) → trùng số V445 → đổi migration m34 thành V448 (`d8081422b`, chưa chạy ở đâu); stale `target/` bản V445 xoá; Seven-day + Settle Postgres 26/26; đẩy GitLab `dev` + `toandeptrai` = `d8081422b`.

## Cổng CONG-NH-2 (02/12 13:3x)

Verifier độc lập ĐẠT (HEAD `9649794ad` không đổi suốt lượt): unit 61/0, Postgres 37/0, OrderIvr* + OpsCoreReservation* 483/0, đột biến 5/5 chết. Nợ: N1 (đối soát xoá dấu `TOTAL_HOLD_CEILING`) SỬA `f92f88c1f`; N2 (giai đoạn đang gọi chưa ai gia hạn, đã đỡ bởi V52 + `keepStock`), N3 (LEGACY gặp kho trả hạn sớm thành CAPPED), N4 (`stockHoldCapped` không kiểm lại `eligible`/`businessVersion`) nhẹ, để khi đụng tới. Chưa chạy bộ đủ, chưa thử trên .99.

## Verifier lượt 2 (02/12 16:xx)

M3-252 `e9c51a479`: CẦN SỬA 1 lỗi trung bình — dòng RESERVED có dấu `TOTAL_HOLD_CEILING` còn hạn vẫn bị gửi gia hạn, `LIMIT_REACHED` ghi đè dấu, qua mốc cắt bị giữ lại bằng khoá mới (gốc từ `63343332e`). Sửa `e42f78965`: không hỏi lại dòng đã chạm trần còn hạn. 1503/0 (lượt 2) + 1249/0 sau sửa; đột biến 6/6 + 1. V57 `7979b0ed6` ĐẠT. Nợ nhẹ còn: (1) hàng chờ M8_RULES dừng khi trạng thái OUT_OF_STOCK (dòng REFUSED) — chỉ ENDED mới gia hạn dòng sống; (2) keeper không log CAPPED khi đơn có dòng mất + dòng bị cắt, gần mốc cắt gọi kho mỗi 60 s; (3) LEGACY ghi `null` vào `last_error_code`; (4) nginx cho thân 13 MB tới `/spx` (be 413 sau khi đọc hết); (5) SPX không kiểm tuổi timestamp.

## Nợ nhẹ lượt 2 — xử lý 03/12 (`df6e59708`, Sheet M3-254)

(1) SỬA: hàng chờ M8_RULES có dòng hết hàng vẫn giữ dòng sống, hỏi lại trước khi dòng sống hết hạn (tối đa 1 giờ). (2) SỬA: hàng chờ + keeper hỏi kho cách nhau tối thiểu 5 phút. (3) ĐÃ HẾT từ `e42f78965`. (4) SỬA: nginx `/spx` chỉ POST, thân ≤ 64 KiB. (5) GIỮ NGUYÊN: SPX phát lại chỉ lặp sự kiện đã xử lý trùng; SPX không công bố cách gửi lại nên chặn theo tuổi có thể làm rơi tin thật. 580/0 không Postgres, 2 ca mới đột biến đỏ. Chưa chạy lại Postgres, chưa verifier lại (thay đổi nhỏ trên gói đã ĐẠT).
