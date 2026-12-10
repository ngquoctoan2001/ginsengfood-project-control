# Trạng thái — m9

Mốc: 09/12/2026 11:10 (+07) · BP `origin/dev` `3df935bd6` (09/12, .66 là remote chính) · `dev015` `27b2d6e2e` · `PhucApu` `f394d8832` (08/12)
· `toandeptrai` `a04b6266e` · `m9/MISA-01-cong-api-amis` `f0c394521` (08/12) · `chudung/m9-08122026-…` `92457bbbb` (08/12). Migration `dev` tới V476 (V472 trống, nhánh chú giữ).
Sẵn sàng: chưa chấm (`SAN_SANG.md` vẫn bản nháp 17/11, lỗi thời). Hạn "chạy thật 30/11" của D-m9-003 đã lỡ. M4-PLAN không còn ở `C:\Projects\M4-PLAN`.

## Từ 07/12 tới giờ

- `dev` +108 commit (M3, M4, deploy, `docs/quy-tac` YDH/M3/M4), **0 commit chạm `finance/`, `commission/`, `docs/m9/`**.
- **Nhánh mới của chú** `chudung/m9-08122026-hoan-thien-quy-tac-m9-va-ban-giao-cac-ph` `92457bbbb` (08/12, GY-M9-008, người review Phúc): 68 tệp, V472 chụp người nhận lúc duyệt lô chi,
  thu hồi duyệt lô chưa xuất, hoa hồng dự kiến dùng chung công thức, phí vận chuyển thực tế trước khi thưởng, báo cáo hạng/nhà khởi nghiệp (M9-S01…S09). Máy chú kiểm theo phần đổi trên .66:
  BE 268/268, FE 86/86. `docs/m9/2026-12-08-hoan-thien-m9-va-ban-giao.md` tự ghi "NHÁP, chưa sẵn sàng merge"; còn P0: C02 sao kê kiểm người nhận, C03 phí điều chỉnh sau thưởng,
  C04 hồ sơ duyệt lô 5 vai, C11 hợp đồng API + migration. Chưa vào `dev` (còn khác 68/68 tệp). Vùng tiền (Nguy hiểm).
- **Tài MISA-01** nhánh `m9/MISA-01-cong-api-amis` (`b7e504066` WIP, `f0c394521`, 08/12): cổng `FinanceMisaAmisApiGateway` + test WireMock (7 tệp, +1135 dòng); thiếu ClientID/mã kết nối/mã công ty
  thì không khởi động, che khoá trong thông báo lỗi. Chưa PR, chưa vào `dev`, không migration.
- 09/12: nhóm Zalo MISA lập 08:55; D-lead-091 (chỉ đăng ký AMIS Kế toán DN, chung ClientID với M1–M2, dữ liệu thử dùng bộ "testing", ClientID Tài đưa thẳng Phúc vào kho bí mật);
  D-m9-008 (Tài tự quyết trong bộ testing, câu AMIS hỏi chị Giang trong nhóm).
- Phúc 08/12: gộp `dev` vào `PhucApu` 2 lần, sửa test M3; không commit M9.

## Việc giao đang mở (sổ `modules/lead/viec-giao.md`)

| Mã | Người | Việc | Hạn | Thực tế 09/12 11:10 |
|---|---|---|---|---|
| G-019 | Tài | bảng ngày MISA-00…08 + xin AMIS + nộp ClientID | 05/12 | trễ 4 ngày (luật §9: đòi lý do + ngày mới); bảng ngày có (18/12), ClientID chưa thấy nộp |
| G-004 | Tài | MISA-00 rồi PR MISA-01 vào `dev` | 07/12 | trễ 2 ngày; nhánh có mã thật, chưa PR |
| G-055 | Phúc | token M9 ↔ M6 trong `deploy/m34/compose.yml`, đặt trên .99 | 06/12 | trễ 3 ngày; `deploy/` trên `origin/dev` vẫn không có biến |

## Việc chặn

1. MISA chưa có ClientID (Tài nộp, đưa Phúc) → MISA-08 và thử trên bộ AMIS "testing" đứng. Open API AMIS: D-m9-011 gác tới khi chị Giang xong báo cáo công ty (vài bữa), chưa đổi bộ; lúc nhường thì làm luân phiên D-m9-010 (sao lưu SSAVIGROUP trước, mỗi lần đổi ra mã mới đưa Phúc).
2. M9 chưa kéo chi phí quảng cáo từ M6 (.98): compose thiếu token (G-055, Phúc).
3. Nhánh chú 08/12 chờ Phúc review, giữ V472. MISA-02 cần migration mới: V392 trong kế hoạch cũ đã lỗi thời, dùng số sau V476 và báo Phúc.
4. Hợp đồng callback M9 → M12 (`hop-thu/lead-2026-11-17-m9-misa-cham-m12.md`) phiên lead chưa xử lý; chỉ cần khi MISA-03 bắt đầu.

## Cần bạn quyết

- **m9.12** (mở từ 07/12) Hạn MISA của Tài? A (đề xuất): ClientID nộp + PR MISA-01 vào `dev` trước họp thứ 6 11/12; 18/12 cho MISA-02…07 là đổi hạn lần 2 → đưa họp 11/12 với chú.
  B: nhận 18/12 cho cả lô. Hạn trả lời: trước 11/12.
- **m9.14** Rà nhánh chú `chudung/m9-08122026` (vùng tiền) trong phiên này trước khi Phúc gộp? A (đề xuất): có, `/ra-soat chudung` trên `92457bbbb`, soạn tin Phúc. B: không, nhắn Phúc tự review.

## Kế tiếp

- `/ra-soat chudung` (m9.14 A) rồi tin Phúc: review/gộp nhánh chú + G-055.
- Toàn gửi nhóm chung tin gác nối MISA (D-m9-011); Tài làm ClientID, PR MISA-01, MISA-02…07 bằng giả lập. Chị Giang nhường thì gửi tin luân phiên D-m9-010.
- Tin nhắc Tài theo m9.12 (G-019 lý do + ngày mới, PR MISA-01).
- Khi có PR MISA-01: `/ra-soat tai-misa`.
- `/ke-hoach m9`: dựng lại `SAN_SANG.md` theo mã `dev` + danh sách C01–C11 của chú.
- `/ra-soat phuc-m9` (mở từ 07/12): commit tài chính Phúc 01–04/12 trước khi lên .99.
