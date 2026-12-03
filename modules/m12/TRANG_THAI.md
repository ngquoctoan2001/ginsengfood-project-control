# Trạng thái: m12

Cập nhật 03/12/2026 07:4x (giờ VN). Phiên M1–M2 Operational Core. Quyết định tới **D-m12-179**. Sẵn sàng **48%**, chạy thật 30/11 **ĐỎ (trễ)** —
chi tiết, gói việc và đường găng ở [SAN_SANG.md](SAN_SANG.md) (dựng lại 01/12 bằng `/ke-hoach`).

## Đang chạy ở đâu
- **Git:** ops-core `main` = `origin` = `gitlab` = `ef0b4c97e` (03/12: `344199821` giám sát .99 + `ef0b4c97e` mail cảnh báo đã lên cả hai remote).
  Cây còn 2 tệp dở cố ý giữ: icon PWA trang truy xuất (`apps/public-trace/app/manifest.ts`, `…/pwa-icon.png/route.tsx`) — chờ logo thật (D-m12-166).
- **`.99` Production `9e989c0ad`** từ 02/12 11:43 (WP-48H + WP-UI-ME). Đường lui: trả `compose.yml.truoc-giu7ngay-20261202T044305Z` rồi
  `trien-khai.sh c8977cfe06dfac4f56dfa6c97d7caca4e960a2a7` (CSDL không tự lùi). Pipeline tay #3141433412 chưa đọc kết quả.
- **Giám sát:** lịch `Ginsengfood-M12-Giam-Sat-99` trên máy Toàn mỗi 15 phút (5 nhóm: M3, API + 3 trang, đĩa, sao lưu, chứng chỉ), toast +
  mail (người nhận `C:\GinsengfoodMonitor\nguoi-nhan-canh-bao.txt`, hiện chỉ Toàn), nhật ký `C:\GinsengfoodMonitor\m12-giam-sat.jsonl`.
- **Nhập kho thật 19 SKU:** phiên m12 fork-3 đang làm qua giao diện ([wp/NHAP-KHO-19-SKU.md](wp/NHAP-KHO-19-SKU.md), nhật ký 03/12).

## Xong 02–03/12
- Sóng 1: HDSD + giáo án theo mẻ `b88006b5a`; catalog UAT `f724f4d5d` (lab chưa chạy).
- WP-48H lưới giữ hàng 7 ngày (D-m12-168/169) `5897cf589` + `9e989c0ad`, lên `.99`; M3 (phiên m34) và M8 theo kế hoạch WP-48H.
- WP-UI-ME `e54df775f` + `8cf0f424b` (chuỗi mẻ chạy thử tới lập lệnh ĐẠT), lên `.99`.
- Sóng 2: giám sát `344199821` + mail `ef0b4c97e`; khôi phục thử ĐẠT (RTO 6,3 giây, 221/221 bảng); m12.277 = B (chấp nhận mất tới 24 giờ);
  P7 xong (cookie Secure, mã email, khoá cất ngoài máy, khởi động lại có ảnh bằng chứng); 7 `.env` cũ đã xoá.

## Đang chờ
- Mail cảnh báo tới hộp Toàn (Toàn xác nhận 03/12). Tin Phúc + tin chú Dũng **đã gửi 03/12**.
- **Phúc:** trả lời nhận trực tới 07/12 + gửi mail nhận cảnh báo (m12 thêm vào tệp người nhận) + lên compose M3 có IP cố định.
- **Chú Dũng đã trả lời (03/12, D-m12-174…178):** hộp 4 gói, thùng 10 hộp + màn cấu hình; 9 mặc định + 7 ngày giữ nguyên; phiếu BD/VS dãy số riêng,
  màn danh mục thiết bị, Sang ghi xử lý; tập huấn khi xong. Nguyên tắc chung: số có thể đổi phải có màn cấu hình (D-m12-177). Đang khảo sát mã để code.
- **Webhook M12 → M3 (D-m12-179):** compose ghim `ginsengfood.vn` → .98 `672da6ab6` (chưa push) đã chép lên `.99` (chưa tạo lại API; lùi
  `compose.yml.truoc-webhook-m3-20261203T013900Z`); khoá để sẵn `/data/ginsengfood-ops-core/ban-giao/`. Chờ Phúc cài khoá M3 + up be ⇒ m12 đổi
  `M12_OUTBOX_WEBHOOK_URL` + tạo lại API + bắn thử. Tin Phúc [ra-soat/2026-12-03-tin-phuc-webhook.md](ra-soat/2026-12-03-tin-phuc-webhook.md) đã gửi 03/12.
- **Đang code (2 coder):** WP-TB2 danh mục thiết bị + mã phiếu BD/VS riêng + Sang ghi xử lý (phân quyền ⇒ verifier trước khi lên .99);
  WP-CFG2 seed thùng 10 không ghi đè số sửa trên UI + op_config số mẻ tối đa, dung sai mặc định. fork-3 đổi 19 thùng 6→10 trên màn Thương phẩm.
- **Allowlist `/v1`:** đang cả dải `172.24.2.0/24`; Phúc lên compose M3 có IP cố định (`8dc39db70`) → báo IP → m12 đổi sang `/32`
  (sửa `.env` `.99`, cần Toàn nói lúc đó), tạo lại API, kiểm M3 200; 403 thì trả `/24`.

## Cần Toàn quyết
- **m12.278** cổng QTM: ghi nhận đủ / chạy verifier lượt 3 trước mẻ thật.
- **m12.279** thứ tự ENFORCE + giữ hàng thật: cùng V26 khi có tồn / Phúc thử mức 2+3 ngay.

## Còn lại theo SAN_SANG
- WP-ME2 mẻ chạy thử đầu (dữ liệu nền, chú Dũng chốt hộp/thùng + dung sai), WP-NT2 nghiệm thu lại, WP-NKB trước giữ hàng thật, lab UAT 109 ca,
  WP-SO2 (chấm 16 việc Chờ review trên Sheet). Sổ tay kiểm thử UI (catalog/Excel) còn chữ "Chốt pilot" và 48 giờ.

## Nợ đã biết (không chặn bản tối thiểu)
- Giám sát: nhóm sao lưu không tách bản lúc deploy với bản đêm; mail theo lịch mới thử máy giả. 3 nợ S3 (D-m12-145), SEC-11, cổng 80/HSTS, quét image.
- QTM: duyệt hai lá bỏ qua kiểm tách người ở lá đầu (cổng vẫn chặn); PRODUCTION thiếu F ⇒ không xét lệch; đề nghị ghi đè trùng băm làm mẻ kẹt.
- Pipeline đủ xanh gần nhất `3e84ab68b` (20/11); CI đêm chưa lịch. Fixture khác còn đơn vị COUNT/WEIGHT (DemandMrp, C37, ExternalFinishedGoods).
