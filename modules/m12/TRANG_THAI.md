# Trạng thái: m12

Cập nhật 04/12/2026, giờ Việt Nam. Phiên M1–M2 Operational Core. Verifier chấm đạt phần mã NK-b trên M12 `359346380`. **Cổng bán thật M12–M3 chưa đạt.** [Nhật ký 04/12](nhat-ky/2026-12-04.md) · [Bằng chứng và điều kiện ghép](wp/WP-NKB.md) · [Đường găng đang theo dõi](SAN_SANG.md)

## Mốc kiểm trực tiếp sáng 04/12

- **Mã nguồn** ops-core hai remote ở `b35d2a37d` (câu báo NCC đăng nhập nhầm trang Quản trị; trước đó `d64bcf049` sửa 13–15 cổng NCC, `215703e0e` sửa 9–12, bản gộp chú Dũng `158aca679`). **Máy `.99` chạy `b35d2a37d` từ 05/12 09:55** (Toàn "Commit, push, lên .99"), không migration mới, migration cuối `20261204154500_BPublicTraceCompositionPrivacyLabel`; đường lui `trien-khai.sh d64bcf04979adc031fb8d4fa80c0a8166e2548bc`.
- **Kho thành phẩm** đã nhập 28 mẻ, 41.200 hộp cháo trong sổ kho. 18/19 mã cháo có trạng thái bán được. C9 đã kích hoạt và hết hàng theo kế hoạch. Bốn mã TPCN có 3.380 hộp ở lô nhập ngoài. [Bàn giao nhập kho](../../hop-thu/m34-2026-12-04-m12-18-sku-nhap-kho-xong.md)
- **Kết nối M3** có 23 liên kết SKU hoạt động và một kho mặc định đúng. M3 nhận 28 sự kiện nhập kho, 28 sự kiện tồn đổi và đọc được tồn theo SKU. Bản chiếu phục vụ website lệch 23/23 mã. C9 có 0 hộp theo M12 nhưng API website báo mua được. Cờ giữ hàng và ENFORCE đang tắt, làm mới tồn thử đang bật. Khép các lỗi NK-b và nghiệm thu trên đúng cặp SHA trước khi phục vụ khách. [Bằng chứng và ca kiểm](ra-soat/2026-12-04-m12-m3-san-sang-ban-that.md)
- **Các phiên gần nhất** đã lên Việc cần làm M12-141 tối 03/12. Đợt truy xuất 3 đã chạy ảnh thu nhỏ và 26 QR mới có bằng chứng HTTP 200. Mốc `1a0816d55` bổ sung ảnh KCS trên hành trình. Mốc `da9df69be` đã lên hai remote cho bản sửa FEFO/MRP của fork 4. M12-142 còn Chờ review và kết luận KQCT chờ chú Dũng. [Việc cần làm](wp/WP-VIEC-CAN-LAM.md) · [Bàn giao fork 4](../../hop-thu/m12-2026-12-04-nhap-kho-18-sku-xong.md)

## Mốc và quyết định ngày 03/12
- **Git:** ops-core `main` = `origin` = `gitlab` = `e205426ce` (03/12: luật `7a8da81c0`…`e205426ce`, `672da6ab6` ghim webhook, `2652f48c6` WP-CFG2, `089d4e234` WP-TB2, `5265fd9eb` FRM-29, `f7b4c70c2` WP-CFG3).
  Cây còn 2 tệp dở cố ý giữ: icon PWA trang truy xuất (`apps/public-trace/app/manifest.ts`, `…/pwa-icon.png/route.tsx`) — chờ logo thật (D-m12-166).
- **`.99` Production `089d4e234`** từ 03/12 09:55: 168 migration, health 200, sao lưu trước `ops-pilot-daily-20261203T025245Z-cf794558.dump`. Đường lui
  `trien-khai.sh 9e989c0ad79b22701cd114643c1bcd55c78f210c` (CSDL không tự lùi; Down 168 từ chối khi có dữ liệu). Webhook outbox → M3 bật 09:33.
- **Giám sát:** lịch `Ginsengfood-M12-Giam-Sat-99` trên máy Toàn mỗi 15 phút (5 nhóm: M3, API + 3 trang, đĩa, sao lưu, chứng chỉ), toast +
  mail (người nhận `C:\GinsengfoodMonitor\nguoi-nhan-canh-bao.txt`, hiện chỉ Toàn), nhật ký `C:\GinsengfoodMonitor\m12-giam-sat.jsonl`.
- **Nhập kho theo danh mục 19 SKU** là đầu việc mở sáng 03/12. Kết quả đã cập nhật ở mốc 04/12. [Kế hoạch 19 SKU](wp/NHAP-KHO-19-SKU.md)

## Xong 02–03/12
- Sóng 1: HDSD + giáo án theo mẻ `b88006b5a`; catalog UAT `f724f4d5d` (lab chưa chạy).
- WP-48H lưới giữ hàng 7 ngày (D-m12-168/169) `5897cf589` + `9e989c0ad`, lên `.99`; M3 (phiên m34) và M8 theo kế hoạch WP-48H.
- WP-UI-ME `e54df775f` + `8cf0f424b` (chuỗi mẻ chạy thử tới lập lệnh ĐẠT), lên `.99`.
- Sóng 2: giám sát `344199821` + mail `ef0b4c97e`; khôi phục thử ĐẠT (RTO 6,3 giây, 221/221 bảng); m12.277 = B (chấp nhận mất tới 24 giờ);
  P7 xong (cookie Secure, mã email, khoá cất ngoài máy, khởi động lại có ảnh bằng chứng); 7 `.env` cũ đã xoá.

## Đang chờ
- Mail cảnh báo tới hộp Toàn (Toàn xác nhận 03/12). Tin Phúc + tin chú Dũng **đã gửi 03/12**.
- **Phúc:** trả lời nhận trực tới 07/12 và gửi mail nhận cảnh báo. Backend M3 trên .99 đã có IP cố định `172.24.2.7`; bước siết nguồn M3 trên M12 còn chờ cửa sổ kiểm.
- **Chú Dũng đã trả lời (03/12, D-m12-174…178):** hộp 4 gói, thùng 10 hộp + màn cấu hình; 9 mặc định + 7 ngày giữ nguyên; phiếu BD/VS dãy số riêng,
  màn danh mục thiết bị, Sang ghi xử lý; tập huấn khi xong. Nguyên tắc chung: số có thể đổi phải có màn cấu hình (D-m12-177). Đang khảo sát mã để code.
- **Webhook M12 → M3 (D-m12-179): ĐẠT 03/12 12:58** — nhập kho A1 mẻ 1 sinh 2 sự kiện (receipt + inventory-available-changed), nginx m34 200, be xử lý; lùi = URL chỗ hứng + `.env.truoc-webhook-m3-20261203T023256Z`.
- **Đã lên .99:** WP-TB2 (màn danh mục thiết bị, mã BD/VS, Sang ghi xử lý; verifier ĐẠT) + WP-CFG2 (seed thùng 10, số mẻ tối đa/dung sai trên UI) + WP-CFG3 (đổi quy cách ⇒ chính sách vật tư tự tính số hộp/thùng/mẻ) + sửa FRM-29 lưu nháp. 19 thùng đã đổi 6→10 (10:45–10:50), 19 chính sách B2 thùng tự về 180/mẻ.
- **Luật nghiệp vụ (D-lead-069):** 5 tệp `docs/quy-tac/` ops-core **Chú duyệt 03/12/2026** (D-m12-182, `e205426ce`): KCS hai người (Khánh lập, chú hoàn tất — vai QC đã gán dung.ptn), quy cách 4 gói/10 hộp, phiếu thiết bị, sản xuất theo mẻ, giữ hàng 7 ngày (gồm phần M3). fork-3 cho chú hoàn tất KCS A1.
- **Allowlist `/v1`** ngày 04/12 vẫn có dải M3 `172.24.2.0/24`. M12 và Phúc đối chiếu nguồn thực từ backend M3 trước khi áp `172.24.2.7/32` trong lượt cấu hình được duyệt, kiểm riêng các nguồn tích hợp khác.

## Cần Toàn quyết
- **m12.278** cổng QTM: ghi nhận đủ / chạy verifier lượt 3 trước mẻ thật.
- **m12.279 / V26** Toàn duyệt Phúc bật ngay cờ dev/test theo D-m34-171. Dùng SKU có tồn thực M12 để thử đơn nội bộ, giữ theo dòng và đối soát sổ. C9 là ca đối chiếu phụ. [Hồ sơ nghiệm thu](ra-soat/2026-12-04-m12-m3-nghiem-thu.md)

## Còn lại theo SAN_SANG
- **Nối kho M12–M3** Phúc xác nhận chưa có đơn M3 chạy giữ thật từ kho M12. Toàn đã duyệt bật cờ để Phúc kiểm ngay. Ghim hợp đồng và xử lý sự kiện mới chạy song song. [Đầu vào và SHA M12](../../hop-thu/m34-2026-12-04-m12-nkb-provider.md)
- WP-ME2 đã có bằng chứng mẻ và nhập kho. Còn WP-NT2 nghiệm thu lại, WP-NKB trước giữ hàng thật, lab UAT 109 ca,
  WP-SO2 (chấm 16 việc Chờ review trên Sheet). Sổ tay kiểm thử UI (catalog/Excel) còn chữ "Chốt pilot" và 48 giờ.

## Nợ đã biết (không chặn bản tối thiểu)
- Giám sát: nhóm sao lưu không tách bản lúc deploy với bản đêm; mail theo lịch mới thử máy giả. 3 nợ S3 (D-m12-145), SEC-11, cổng 80/HSTS, quét image.
- QTM: duyệt hai lá bỏ qua kiểm tách người ở lá đầu (cổng vẫn chặn); PRODUCTION thiếu F ⇒ không xét lệch; đề nghị ghi đè trùng băm làm mẻ kẹt.
- Pipeline đủ xanh gần nhất `3e84ab68b` (20/11); CI đêm chưa lịch. Fixture khác còn đơn vị COUNT/WEIGHT (DemandMrp, C37, ExternalFinishedGoods).
