# Trạng thái — m9

Mốc: 10/12/2026 13:17 (+07, fetch 13:1x) · BP `origin/dev` = `dev015` = `PhucApu` `4a1424c0f` (Phúc 10/12 11:49, migration `dev` tới V486, V472 trống) · `toandeptrai` máy `a04b6266e`
· `m9/MISA-01-cong-api-amis` `f0c394521` (08/12, không đổi) · `chudung/m9-08122026-…` `92457bbbb` (08/12) · `chudung/m9-09122026-…` `84675d920` (09/12, mới) · `chudung/m9-04122026-…` `ba6ebd165`.
Sẵn sàng: chưa chấm (`SAN_SANG.md` vẫn bản nháp 17/11, lỗi thời). Hạn "chạy thật 30/11" của D-m9-003 đã lỡ, chưa có mốc mới. Sổ Tài `M4-PLAN` không đọc được trên máy này (CHƯA ĐỌC). Sheet: `sheet-sync list --module M9` trả 0 task (CHƯA KIỂM lý do).

## Từ 09/12 11:10 tới giờ

- `dev` +26 commit (Phúc, M3 đợt 24/7, Giờ vàng, loyalty, storefront), **chỉ 1 commit chạm vùng M9:** `dfd1f11f3` (M3-282 điểm/voucher) sửa 5 tệp `commission/` (điều kiện link giới thiệu, quyền lợi hạng) + 1 test. 0 commit chạm `finance/`, `docs/m9/`. Phúc không sửa M9 chi trả/MISA.
- **Nhánh chú mới** `chudung/m9-09122026-bao-cao-don-theo-nhom-kem-gia-tri-va-nha` `84675d920` (09/12 04:42, review Phúc): 11 tệp, báo cáo đơn theo nhóm kèm giá trị + nhãn thuế TNCN ở trung tâm nhà khởi nghiệp + sửa test `AdminReportCenterAndPnlControllerTest`; 0 tệp `finance/`/`commission/`, 0 migration. Chưa MR.
- Nhánh chú 08/12 `92457bbbb` (68 tệp, vùng tiền, V472) và 04/12 `ba6ebd165` (3 tệp, báo cáo voucher) không đổi, chưa vào `dev`, chưa MR; bản tin sáng ghi cả 3 còn khác toàn bộ tệp so `dev`, review Phúc.
- D-m9-012 (10/12 09:1x, D-lead-102): Tài làm trước phần MISA không cần AMIS thật (PR MISA-01, bộ lập chứng từ, màn đối chiếu, ánh xạ tài khoản bằng giả lập); chị Giang xong báo cáo trên db SSAVIGROUP thì thử AMIS và nối. Chưa thấy commit mới của Tài: nhánh MISA-01 còn +2 commit so `dev` (7 tệp, +1135 dòng), không kiểm được MR trên .66 (không dùng mã API).
- Bản tin sáng 10/12: G-004 (Tài, PR MISA-01) trễ 3 ngày, G-019 (Tài, ClientID) trễ 5 ngày, G-055 (Phúc) trễ 4 ngày.

## Việc giao đang mở (sổ `modules/lead/viec-giao.md`)

| Mã | Người | Việc | Hạn | Thực tế 10/12 13:17 |
|---|---|---|---|---|
| G-019 | Tài | bảng ngày MISA-00…08 + xin AMIS + nộp ClientID | 05/12 | trễ 5 ngày; ClientID chưa thấy nộp |
| G-004 | Tài | MISA-00 rồi PR MISA-01 vào `dev` | 07/12 | trễ 3 ngày; nhánh có mã thật, chưa vào `dev`; phiếu Tài 10/12 mục 5 (D-lead-102) chờ Toàn gửi |
| G-055 | Phúc | token M9 ↔ M6 trong `deploy/m34/compose.yml`, đặt trên .99 | 06/12 | trễ 4 ngày; `deploy/` trên `origin/dev` vẫn không có `FINANCE_AD_COST_SOURCE`, `M6_BASE_URL`, `M9_M6_SERVICE_TOKEN`, `FINANCE_SYNC_SCHEDULER_ENABLED` |

## Việc chặn

1. MISA chưa có ClientID → MISA-08 và thử trên bộ AMIS "testing" đứng. Open API AMIS gác tới khi chị Giang xong báo cáo (D-m9-011); lúc nhường thì làm luân phiên D-m9-010 (sao lưu SSAVIGROUP trước, mã mới đưa Phúc cất kho bí mật).
2. M9 chưa kéo chi phí quảng cáo từ M6 (.98): compose thiếu biến (G-055, Phúc).
3. **Số migration V472 của nhánh chú 08/12 thấp hơn V473…V486 đã có trên `dev`.** `application.yml` đặt `out-of-order: true` nhưng `deploy/compose.lan.yml:107` và `deploy/m34/compose.yml:135` đặt `SPRING_FLYWAY_OUT_OF_ORDER: "false"` → gộp nguyên số rồi lên .99 thì Flyway từ chối (đọc code, CHƯA thử): cần đổi sang số sau V486. MISA-02 cũng dùng số sau V486 (V392 của kế hoạch cũ đã lỗi thời), báo Phúc.
4. Nhánh chú 08/12 còn P0 theo tệp tự ghi "NHÁP, chưa sẵn sàng merge": C02 sao kê kiểm người nhận, C03 phí điều chỉnh sau thưởng, C04 hồ sơ duyệt lô 5 vai, C11 hợp đồng API + migration. Vùng tiền (Nguy hiểm). Chưa ai rà (m9.14).
5. Hợp đồng callback M9 → M12 (`hop-thu/lead-2026-11-17-m9-misa-cham-m12.md`) phiên lead chưa xử lý; chỉ cần khi MISA-03 bắt đầu.

## Cần bạn quyết

- **m9.12** (mở từ 07/12; hạn trả lời trước 11/12) Hạn MISA của Tài, nay đã có D-m9-012 nhưng chưa có hạn? A (đề xuất): ClientID nộp + PR MISA-01 vào `dev` trước họp thứ 6 11/12; 18/12 cho MISA-02…07 là đổi hạn lần 2 → đưa họp 11/12 với chú. B: nhận 18/12 cho cả lô.
- **m9.14** (mở từ 08/12) Rà nhánh chú vùng tiền trước khi Phúc gộp? A (đề xuất): có, `/ra-soat chudung` trên `92457bbbb`, đọc nhanh `84675d920` và `ba6ebd165` cùng lượt, soạn tin Phúc. B: không, nhắn Phúc tự review.
- **m9.16** (mới) V472 của chú: A (đề xuất) nhắn Phúc đổi V472 sang số sau V486 ngay trong MR khi gộp, ghi lý do, và Toàn dặn máy chú dùng số từ V487 cho migration M9 mới · B chờ chú tự đổi rồi mới gộp. Hạn: trước khi Phúc gộp.

## Kế tiếp

- `/ra-soat chudung` (m9.14 A) rồi tin Phúc: V472, P0 C02–C04/C11, G-055, review 3 nhánh chú M9.
- Tin nhắc Tài: G-019 (lý do + ngày mới), PR MISA-01, hạn cho phần giả lập (theo m9.12); không nhắc trùng phiếu lead 10/12 nếu Toàn chưa gửi.
- Khi có PR MISA-01: `/ra-soat tai-misa`. `/ke-hoach m9`: dựng lại `SAN_SANG.md` theo mã `dev` + C01–C11 của chú. `/ra-soat phuc-m9` (mở từ 07/12): commit tài chính Phúc 01–04/12 trước khi lên .99.
