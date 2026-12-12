# Trạng thái — m34

Mốc: **12/12/2026 11:55 (+07)** · BP `origin/dev = toandeptrai máy = 1a09a6e2e` (Phúc 12/12 10:09 gộp 3 nhánh chú); `origin/toandeptrai = 8e4efc7b7` (trễ 1 lượt, chưa đẩy: chờ Toàn gõ "đồng bộ dev"); `toandeptrai` máy hơn `origin/dev` 4 commit (WP-A, WP-B, ghim draft.53, cửa sổ 86400 giây) · contracts `main 52a95e1`, BP còn ghim `1216e06` · hồ sơ chú `844d2b4` (12/12 10:24) · M4-PLAN: không đọc được. Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md) (cập nhật cuối 05/12) · Phiên chỉ đọc .99 (D-lead-060).
**.99 M3 (đọc 12/12 10:49, chỉ đọc):** be `bp-backend:b0f7482ac` (Phúc tạo lại 11/12 chiều; chưa có `1a09a6e2e`); nối M3 → M8 bật, giữ hàng M12 bật, `MAX_HOLD`/`EXTEND_HOLD` `PT23H50M`, GHN/SPX bật trỏ sandbox; bộ kéo mốc hàng theo SKU chạy 15 phút/lần, 23 SKU, `failed=0` (QĐ-6 M3 phía đọc đã có). m12 đặt lệnh thử PO-14122026-000003 (B1, mốc 17/12, 50 hộp) cho Phúc kiểm M3.
Sẵn sàng: **46%** (chấm 01/12, chưa chấm lại) · Chạy thật: ĐỎ · Nghiệm thu bản tối thiểu: m34.183 chưa quyết.

## Đã làm 12/12 (phiên lead chuyển việc Toàn giao từ quy tắc chú 11/12; D-m34-185), CHƯA đẩy
- `toandeptrai` máy = `origin/dev 1a09a6e2e` + 3 commit: `228636f8a` WP-A (đơn COD khách chưa xác minh số đi M8, thay D-m34-139; bằng chứng "số tự khai", không migration), `1d3db9a5e` WP-B (gọi người nhận quà M3-QT-056: V498, quét + gửi riêng, callback `IVR_NOTICE_DELIVERED`, danh sách nhân viên + dấu; cờ `APP_IVR_GIFT_NOTICE_ENABLED` MẶC ĐỊNH TẮT), `268a89b63` ghim hợp đồng M8 draft.53 / callback 1.2.0-draft, `d362170cc` thêm cửa sổ xác nhận 86400 giây theo đính chính của m8. Test lọc xanh (125 + lượt rộng 1180 ca + ghim 24 ca); CHƯA CHẠY: test finance wiremock (máy thiếu jar), bộ đủ, verifier.
- Chờ m8: kịch bản đọc + kết quả `IVR_NOTICE_DELIVERED` + cờ `Ivr:GiftNotice:Enabled` (đang tắt); M3 chưa gửi thật lên .99 tới khi m8 báo. Khi lên .99 kiểm cờ `Ivr__CallbackDelivery__IncludeCustomerInputAt`.
- Trước khi bật cờ/go-live (mức Nguy hiểm, gọi khách thật): một verifier độc lập chấm đúng commit `228636f8a` và `1d3db9a5e` một lần.
- Chưa làm (ghi để biết): thu hồi cuộc gọi báo quà khi đơn huỷ sau lúc gửi; `giftNoticeStatus` ở chi tiết đơn; coi `phone_verified` là đủ OLD_IVR (đổi luật miễn gọi, cần chú).
- **HT-07** (GY-M3-027): nội dung 4 TPCN nằm trong gói seed (`catalog-tpcn`, `catalog-tpcn-media-sample`), nút Zalo/Facebook ở cấu hình build FE; chờ Toàn trả m34.188–190 rồi làm (một gói coder).
- Không khoá nào đang giữ. `toandeptrai` còn dở 2 tệp nhật ký tuần của Toàn (bản sao ở `C:\Projects\_wt\_luu\m34\`). Phiếu `wp/` ĐANG LÀM tháng 11 (`M34-VH-LOG`, `M34-VH-OPS`, `M3M8-WP0910`, `NM3-12b`, `NM3-17`, `chuyen-may-99`) → đóng ở `/cuoi-phien`.

## Việc chặn và rủi ro (báo Phúc, Tài qua Toàn)
- **Trùng số migration nếu gộp nhánh chú:** `chudung/m3-09122026-gio-vang-…` có V477 trùng V477 của Phúc; `chudung/m9-08122026-…` có V472 nhỏ hơn số đã có (.99 `out-of-order=false`). Nhánh chú chờ gộp đang dùng V502, V503, V506 (`m3-11122026-giu-dia-chi-cu-…`, `m3-12122026-nap-bang-chuyen-doi-xa-…`); số trống V498–V501, V504–V505, từ V507. WP-B lấy **V498** (V499 dự phòng WP-A).
- Phần còn lại của !35 (bỏ OTP lúc đăng ký/mua, gỡ tài khoản giữ số: `CheckoutValidationServiceImpl`, `IdentityCheckpointServiceImpl`, `CustomerCheckoutIdentityCheckpointAdapter`) chưa gộp; WP-A không đụng các tệp đó; thứ tự gộp không quan trọng (thiếu bằng chứng thì cầu nối cũ vẫn giữ nhân viên, an toàn).
- GHN/SPX bật trên .99 (sandbox): nút tạo vận đơn hãng gọi hãng thật, không bấm khi chưa có lời Toàn.
- Chờ Phúc: G-003 (đã chạy `71af7a0aa` 11/12, chờ xác nhận), G-075 (QĐ-6 M3; V490 là mầm code), G-077, G-017/018, G-048…057, G-065. Chờ Tài: G-076, G-078, G-030.

## Câu chờ Toàn
- m34.188 (HT-07 nút liên hệ): A bạn đưa link Facebook trang chính + link Zalo, m34 sửa mặc định mã + `Dockerfile` + `build-args.60.json`, Phúc dựng lại ảnh FE · B chỉ đặt hai biến lúc build ở .99. Đề xuất A.
- m34.189 (HT-07 tỷ lệ thành phần): A cùng hàm lượng cùng tỷ lệ (BojoSAM cả hai 8,79%; sửa luôn NeuroSAM, BeautySAM) · B chỉ BojoSAM · C chờ nhãn. Đề xuất A.
- m34.190 (HT-07 đơn vị): A giữ «Hộp», nhãn «Hộp (1 lọ 60 viên)» · B đổi tạm tính sang «Lọ». Đề xuất A.
- m34.186: sửa câu trang "Đặt hàng thành công" của đơn COD chờ nhân viên (nay chỉ còn cho đơn thiếu phường/xã hoặc M8 không gọi được): A sửa · B để nguyên. Đề xuất A.
- m34.185: rà nhánh chú `m3` ×5 + `m4` ×1 trước khi Phúc/Tài gộp (nay thêm 2 nhánh V502+): A có · B không. Đề xuất A.
- m34.183 (nghiệm thu bản tối thiểu) và m34.180 (gỡ khối by-code cổng 80) còn mở, đề xuất A, chờ Phúc lên bản mới.
- m34.187: ĐÃ ĐÓNG (chú sinh lại `docker-tests.txt`, `docker_tests.py --check` đạt 12/12). m34.184: XONG 11/12.

## Quyết định gần nhất (chi tiết `QUYET_DINH.md`)
- D-m34-185 (12/12, từ lead): làm M3-QT-056 và phần nối M8 của M3-QT-057 theo hợp đồng draft.53; D-m34-139 (EMAIL-STAFF) bị thay.
- D-m34-184 (11/12, Toàn): "đồng bộ dev" = làm trọn quy trình và đẩy luôn cả hai lệnh.
- D-m34-183 (10/12) ghi nhận từ sổ lead: D-lead-085, 090, 095–098, 099, 103, D-m12-218.
