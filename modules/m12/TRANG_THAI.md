# Trạng thái: m12

Cập nhật rà trước release ngày 07/12/2026. Các bằng chứng trước đó ghi theo thời điểm quan sát. Phiên M1–M2 Operational Core. **Cổng bán thật M12–M3 chưa đạt.**
Sẵn sàng **53%** (chấm lại 07/12, từ 48% ngày 01/12). Đóng gói chuẩn và kho thành phẩm lên bậc 75 sau 28 mẻ dữ liệu thử. Chạy thật 30/11: ĐỎ (trễ, xưởng chưa nghiệm thu).
[Nhật ký 07/12](nhat-ky/2026-12-07.md) · [Dữ kiện báo cáo tuần 30/11–05/12](ra-soat/2026-12-05-du-kien-bao-cao-tuan.md) · [Đường găng](SAN_SANG.md)

## Mốc dữ liệu 07/12 09:57
- **Git:** ops-core `main` = `origin` = `gitlab` = `980984e66` (07/12 07:49). Từ mốc 05/12 15:33: 6 commit (Toàn/Codex 5, chú Dũng 1 `123d15b04`
  bỏ số hộp điền sẵn khi tạo thùng, nhánh `chudung/m12-05122026-…` đã gộp). Không khoá tệp, 0 tệp stage.
- **Tệp dở ops-core:** `apps/public-trace/app/manifest.ts` + `app/pwa-icon.png/` (icon PWA giữ chờ logo, D-m12-166, không commit);
  `docs/weekly-tracking/nguyen-quoc-toan.md` +180 dòng sổ tuần 04–07/12 của các phiên cũ, chưa commit.
- **`.99` chạy `df6cbf04c` từ 05/12 21:36** (theo sổ ops-core `docs/plans/2026-12-05-theo-doi-yeu-cau-chu-dung.md` và nhật ký lead 07:43):
  pipeline GitLab 3157882970 kiểm nguồn + DB + dựng ảnh đạt, job deploy sao lưu + migrate. Theo dõi TO-01…11 trong hồ sơ riêng của M12, M7 và M8. Đọc lại 07/12:
  4 dịch vụ khoẻ, `ready` 200, QR 4/4 đúng lô, dung sai ±2% 4/4 ca. Màn dung sai/quy cách thùng trên `.99` chưa mở bằng tài khoản có quyền.
- **CI bộ đủ: XANH trên .66 #46 `cf3c277ee` (08/12 03:49, 13/13 job, 3 giờ 7 phút)** sau 1 lượt đỏ (#35, 4 lỗi đã sửa gốc). Lịch đêm trên .66 chưa tạo.
- Dọn máy đầu phiên: không dừng gì.

## Kho và nối M3
- Kho thành phẩm: 28 mẻ chạy thử, 41.200 hộp cháo / 18 mã bán được; C9 0 hộp; 4 TPCN 3.380 hộp.
- M3 trên `.99` vẫn `d8fdd64b3e9`. Phúc đưa bản M3 mới lên rồi ghép U05 (phân phối), U06 (giữ/nhả đối chiếu hai sổ), U08 (thu hồi), U10 (IVR + tin huỷ).
  Bản chiếu website phía M3 lệch 23/23 mã (đọc 04/12). [Hồ sơ nghiệm thu](ra-soat/2026-12-04-m12-m3-nghiem-thu.md) · [WP-NKB](wp/WP-NKB.md)
- Webhook M12 → M3 bật từ 03/12 (D-m12-179). Giữ hàng 26 giờ mỗi lượt, trần tổng 7 ngày. Allowlist `/v1` còn `172.24.2.0/24`, siết `/32` khi được duyệt.

## Đang chờ
- **Phúc:** lên M3 + U05/U06/U08/U10; nhận trực + mail cảnh báo (mail hiện chỉ tới Toàn).
- **Xưởng / chú Dũng:** chốt quy cách thùng sau Pilot, GTIN, tem, số gói cấp theo lô (TO-03, TO-08), kết luận KQCT của WP-ME2, mẫu giao nhận, mã máy và đơn vị áp suất (TO-06).
- **Trưởng ngày:** xác nhận FRM-01 ca A1 `DEM-01012027-000001` để kiểm MRP/QR/đơn ngoài kế hoạch trên `.99` (M12-145 Bị chặn).
- **Phúc/Tài:** lịch sử bán đã xác minh cho tồn mục tiêu (TO-09, U12).
- Hypercare theo sổ hết hôm nay 07/12: phiên giữ lịch giám sát 15 phút chạy tiếp tới nghiệm thu xưởng (kỹ thuật, tự chọn).

## Sóng 1 ngày 07/12
- m12.289 · Pipeline bộ đủ `3162170462` trên `980984e66` kết thúc 13:56, 3 đạt, 7 lỗi, 4 bỏ qua, gồm `deploy-99`. Cả 9 lỗi Governance còn lại đã qua kiểm lọc trên bản sửa, 58/58 ca. Bộ đủ còn chờ ứng viên trên GitLab. [WP-CI](wp/WP-CI.md)
- m12.290 · Toàn chọn API nếu có quyền. API trả 403 với quyền Git hiện có. Form lịch 01:30 Asia/Bangkok trên `main` đã điền sẵn trong Chrome.
- WP-TO · Đã đọc hai màn bằng quyền Quản trị hệ thống. Dung sai mặc định ±2%, ngưỡng 20 mẻ; mở form yêu cầu lý do và form tạo thùng ô số hộp để trống. Đã hủy form, chờ quy cách xưởng cho lượt lưu. [WP-TO](wp/WP-TO.md)

## UI 07/12
- Rà UI toàn diện tại `b569d24b6`: 13 Cao, 47 Vừa, 35 Thấp. [Bản rà](ra-soat/2026-12-07-ra-soat-ui-toan-dien.md)
- UI1–UI3 (D-m12-190) và UI4–UI6 (D-m12-195) xong phần mã. **Đã push** (`6f020db5b`, rồi `bca0803e3`).
  [UI4](wp/WP-UI4.md) `ed36c201e` `92e8524f7` `2c1d329c7` `cf5b9234d` · [UI5](wp/WP-UI5.md) `b8f46733c` `11b3d9626` · [UI6](wp/WP-UI6.md) `22ae4bffa`
- Trọn bộ test trên cây đủ: admin 6939/6940, ca đỏ do quá giờ, chạy riêng 42/42 đạt; app xưởng 1600/1604, 4 ca do test giả camera, đã sửa ở `f367724cc`; trang truy xuất 420/423, 3 ca do tệp icon dở của phiên khác; typecheck 3 app đạt.
- Governance đã kiểm lọc 58/58 trên `7c88ee9b6`. Chưa có kết quả bộ đủ trên ứng viên.
- **Remote (D-lead-076, D-lead-081):** `origin` fetch .66, push .66 + GitHub; gitlab.com thôi đẩy. **WP-CI66 xong (D-m12-197):** CI/CD chạy trên .66, runner `may-63-docker`, kho image `192.168.1.66:5050` ([SAN_SANG](SAN_SANG.md)).
- Đã push `2352b16b4` lên .66 + GitHub (gitlab.com lần cuối), gồm 5 commit rà release: hạn giữ hàng, seed 45 vai QC (chú Dũng đã có sẵn 2 vai trên .99), fixture UAT, tài liệu.
- **.99 chạy `2352b16b4`** từ 21:26 (lần đầu deploy từ .66, #33): sao lưu CSDL, 0 migration, 4 container healthy, ready 200, `trace-contact` 200. Bản trước `bca0803e3` đã gắn tên kho .66 để lui.
- Seed 48 đã chạy trên .99 (D-m12-196, 20:5x, hai lượt, 76 dòng menu): 3 màn phiếu thiết bị ACTIVE + 3 mục menu Sản xuất, nhãn "Kế hoạch / MRP".
- **Mốc release:** `bca0803e3` được rà cục bộ. Bản chỉnh sau rà `4095c572a` đã lên remote và chạy trên .99 trong `2352b16b4`. Còn bộ đủ đúng ứng viên, diễn tập phục hồi và nghiệm thu xưởng/M3. [Đối chiếu trước release](ra-soat/2026-12-07-m12-doi-chieu-truoc-release.md).
- m12.292 · Cần người nhập hotline/Zalo/mail ở Cấu hình vận hành › Truy xuất công khai; chưa nhập thì khối liên hệ ẩn.
- 08/12 · Toàn duyệt triển khai NSX, cảnh báo thu hồi và phiếu chạy thử theo D-m12-199–201. Mã cục bộ đến `88cb0f4d2`. Tích hợp PostgreSQL 11/11. Xưởng và KCS đối chiếu tem, ký kết quả Pilot thật. QR đã công khai cảnh báo đúng lô. Phần combo chờ QR gắn với lô thực cấp theo TO-08. Chưa deploy.
- Còn: A10 thẻ việc app xưởng cần API thêm trường; HDSD + catalog UAT còn tên "Nhu cầu / MRP"; WP-CI66 dọn chỗ cũ gitlab.com 14/12; ApiContract 84 phút (tìm ca chậm).

## Còn lại theo SAN_SANG
- Cổng bán M12–M3 (đơn giữ thật + đối chiếu sổ) — chờ Phúc lên M3.
- WP-NT2 tập huấn + nghiệm thu M12-010 (0/11, 0/3 chữ ký) kèm mẻ chạy thử (D-m12-178, không hẹn ngày cứng); 5 ca camera Android.
- WP-UAT-ME: 16 UI đạt, 1 UI lỗi, 7 API đạt, 19 API một phần, 16 bị chặn và 50 chưa chạy. E2E-01 A1 đến quyết toán 12 hộp, dừng tại FRM-20. [WP-UAT-ME](wp/WP-UAT-ME.md)
- WP-SO2 đã rà 7 task ưu tiên và ghi M12-142 Đạt. Đã cập nhật 5 phiếu tháng 11. Còn WP12g, WP24, WP27 và WP30–33 theo phạm vi còn mở trong [WP-SO2](wp/WP-SO2.md).

## Nợ đã biết (không chặn bản tối thiểu)
- QTM: duyệt hai lá bỏ kiểm tách người ở lá đầu (cổng vẫn chặn); PRODUCTION thiếu F ⇒ không xét lệch; đề nghị ghi đè trùng băm làm mẻ kẹt.
- Fixture còn đơn vị COUNT/WEIGHT (DemandMrp, C37, ExternalFinishedGoods). Giám sát: nhóm sao lưu không tách bản deploy với bản đêm.
- 3 nợ S3 (D-m12-145), SEC-11, cổng 80/HSTS, quét image. TO-08 combo + TO-09 tồn mục tiêu vướng dữ liệu.
