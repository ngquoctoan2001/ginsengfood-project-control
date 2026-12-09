# Trạng thái — m9

Mốc: 07/12/2026 10:02 (+07) · BP `gitlab/dev` = `origin/dev` `ad3c7a68e` (07/12, GitLab là remote chính, GitHub nhận qua gương) · `dev015` `8a560d8b8`
· `PhucApu` `de1f7ae1d` (05/12) · `toandeptrai` `72fe06840` (05/12) · M4-PLAN `ebe9da565` (27/11). Migration `dev` tới V465.
Sẵn sàng: chưa chấm (`SAN_SANG.md` vẫn bản nháp 17/11, lỗi thời). Phiên mở lại 07/12 09:57 sau 19 ngày không có phiên (sidebar dọn, nhật ký lead 07/12).

## Từ 18/11 tới giờ (923 commit trên `dev`, 54 chạm `finance/`, `commission/`, `docs/m9/`)

- **Nhánh gộp chú đã vào `dev`:** Phúc gộp 19/11 07:55 (`04a01d4e6`, V361–V391), đúng hạn D-m9-002. Tài liệu MISA bản 2 (`a3458abd5`) vào `dev` 30/11 (`832f6dd19`, `0331d7f71`).
- **MISA: chưa có dòng mã nào của Tài.** `dev` chỉ có khung cũ của anh Mạnh (06–09/11): cổng `none|fake|file`, `FINANCE_MISA_GATEWAY=none`, không bộ gửi `api`.
  Báo cáo tuần Tài 30/11–05/12: chưa xin chị Giang, chưa nộp ClientID, tự dời MISA-01…07 tới **18/12**. Sổ M4-PLAN không nhắc MISA sau 18/11.
- Phúc 01–04/12: tích điểm theo hạng (V439), công nợ NPP một người duyệt (V441), màn cấu hình nhà khởi nghiệp, thuế TNCN vòng đời nháp/lên lịch
  (V451, `6a4caac7e` ghi "đang dở", thiết kế `docs/m9/chinh-sach-thue-tncn-vong-doi-thiet-ke.md`, làm như màn VAT, đúng D-lead-071).
- Chú Dũng: 1 commit [M9] từ 30/11 (`1a4791e82` 04/12, voucher đã dùng/còn/hết hạn trên báo cáo); nhánh `chudung/m9-04122026-…` trùng nội dung, khỏi gộp.
  `docs/quy-tac/` chưa có tệp M9 nào.
- 08–09/12: Tài mở nhánh `m9/MISA-01-cong-api-amis` (chưa vào `dev`); kế toán cấp AMIS (tài khoản Phúc, giới hạn 3); Toàn lập nhóm Zalo MISA (chú Dũng, chị Giang, chị Lan, Tài).
  D-m9-008: M9 thử trên bộ AMIS "testing" (dùng chung M1–M2), Tài tự quyết trong bộ đó, câu AMIS hỏi chị Giang trong nhóm, câu M1–M2 đọc repo trước.
- Sheet: không có tab M9 (0 task); việc M9 nằm rải: M3-262 TA-08 (Chờ review), M6-134/137 (Chờ review), M12-012 (Bị chặn). Từ D-lead-069 Sheet chỉ theo dõi.

## Việc giao đang mở (sổ `modules/lead/viec-giao.md`)

| Mã | Người | Việc | Hạn | Thực tế 07/12 10:02 |
|---|---|---|---|---|
| G-019 | Tài | bảng ngày MISA-00…08 + xin chị Giang AMIS + nộp ClientID | 05/12 | trễ 2 ngày; bảng ngày có (18/12), tài khoản/ClientID chưa |
| G-004 | Tài | MISA-00 rồi PR MISA-01 (bộ gửi `api`, WireMock) vào `dev` | 07/12 | 09/12: đã có nhánh `m9/MISA-01-cong-api-amis` (`f0c394521` 08/12, có WIP), chưa vào `dev` |
| G-055 | Phúc | token M9 ↔ M6 trong `deploy/m34/compose.yml`, đặt trên .99 | 06/12 | trễ 1 ngày, compose `dev` chưa có biến |

## Việc chặn

1. MISA không có ClientID + tài khoản AMIS (Tài xin, chị Giang cấp) → MISA-08 và mọi thử trên dữ liệu thử AMIS đứng.
2. M9 chưa kéo được chi phí quảng cáo từ M6 (.98) vì compose thiếu token (G-055, Phúc).
3. Hợp đồng callback M9 → M12 (`hop-thu/lead-2026-11-17-m9-misa-cham-m12.md`) phiên lead chưa xử lý; M12 MISA hoãn (D-m12-002) → chỉ cần khi MISA-03 bắt đầu.

## Cần bạn quyết

- m9.10, m9.11 đóng: Phúc đã gộp nhánh gộp 19/11.
- **m9.12** Hạn MISA của Tài? A (đề xuất): G-019 và PR MISA-01 giữ hạn hôm nay 07/12; ngày 18/12 cho MISA-02…07 là đổi hạn lần 2 → đưa họp thứ 6 11/12 với chú (luật ép hạn §9).
  B: nhận 18/12 cho cả lô, chỉ đòi ClientID nộp hôm nay. Hạn trả lời: hôm nay. B thì MISA trễ thêm 11 ngày, D-m9-003 ("chạy thật 30/11") đã lỡ.

## Kế tiếp

- Soạn tin nhắc Tài (G-019, G-004) và Phúc (G-055) theo m9.12, Toàn gửi.
- `/ke-hoach m9`: dựng lại `SAN_SANG.md` theo mã thật trên `dev` (hoa hồng, kế toán nội bộ, NPP công nợ, tích điểm, TNCN, khung MISA).
- `/ra-soat phuc-m9`: các commit tài chính của Phúc 01–04/12 (vùng tiền, Nguy hiểm) trước khi lên .99.
- Khi có PR MISA-01: `/ra-soat tai-misa`.
