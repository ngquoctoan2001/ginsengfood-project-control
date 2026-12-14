# Trạng thái — m34

**14/12/2026, 12 giờ 39** · `origin/dev`, `origin/toandeptrai` và `toandeptrai` trên máy cùng ở `2ad6fa7ab`. Đã ghép phần Luật gọi của Toàn với 9 commit mới trên `dev`. [Nhật ký kiểm](nhat-ky/2026-12-14.md) · [Việc còn lại](VIEC_CON_LAI.md).
**Máy thử .99** · Lúc 12 giờ 36 ngày 14/12, web và backend cùng chạy `7a4125c1e`. Phúc lấy `dev` đã gộp để cập nhật cả hai dịch vụ. Giữ tắt gọi báo quà. Các cấu hình ghi nhận ngày 12/12 chưa kiểm lại trong lượt đồng bộ này.
Sẵn sàng: **46%** (chấm 01/12, chưa chấm lại) · Chạy thật: ĐỎ · Nghiệm thu bản tối thiểu: m34.183 chưa quyết.

## Đã làm 12/12 (phiên lead chuyển việc Toàn giao từ quy tắc chú 11/12; D-m34-185), ĐÃ ĐẨY lên `dev` và `toandeptrai` (`526868bf6`)
- 5 commit M3 → M8 (đã trên `dev`; trước đó dựa `origin/dev 1a09a6e2e`): `228636f8a` WP-A (đơn COD khách chưa xác minh số đi M8, thay D-m34-139; bằng chứng "số tự khai", không migration), `1d3db9a5e` WP-B (gọi người nhận quà M3-QT-056: V498, quét + gửi riêng, callback `IVR_NOTICE_DELIVERED`, danh sách nhân viên + dấu; cờ `APP_IVR_GIFT_NOTICE_ENABLED` MẶC ĐỊNH TẮT), `268a89b63` ghim hợp đồng M8 draft.53 / callback 1.2.0-draft, `d362170cc` thêm cửa sổ xác nhận 86400 giây theo đính chính của m8, `3fb83a7b0` tên người tặng/sản phẩm chỉ còn chữ, số, dấu cách (M8 chỉ đọc được loại này). Test lọc xanh (125 + lượt rộng 1180 ca + ghim 24 ca); CHƯA CHẠY: test finance wiremock (máy thiếu jar), bộ đủ, verifier.
- m8 xong phía M8 của cuộc gọi báo quà trong code (chưa đẩy, cờ `Ivr:GiftNotice:Enabled` tắt); còn âm thanh ba đoạn, duyệt kịch bản, bật cờ .99, chú xác nhận hai mặc định → M3 chưa gửi thật lên .99. Câu đọc đã thêm «đơn đã thanh toán» (theo chú): M8 chỉ nhận đơn ONLINE; M3 đã lọc ONLINE + PAID (commit `77bd4f6c5`) và tên người tặng chỉ đọc tên gọi (commit `d79c1019b`), đã đẩy; đơn COD biếu hiện «Nhân viên gọi» ở danh sách nhân viên; ghim draft.53 đổi SHA `986dddaa…6c86`. Khi lên .99 kiểm cờ `Ivr__CallbackDelivery__IncludeCustomerInputAt`.
- Trước khi bật cờ/go-live (mức Nguy hiểm, gọi khách thật): một verifier độc lập chấm đúng commit `228636f8a` và `1d3db9a5e` một lần.
- Chưa làm (ghi để biết): thu hồi cuộc gọi báo quà khi đơn huỷ sau lúc gửi; `giftNoticeStatus` ở chi tiết đơn; coi `phone_verified` là đủ OLD_IVR (đổi luật miễn gọi, cần chú).
- **WP-C ĐÃ XONG** (`f1481fe4d`, đã có trên `dev`): màn «Luật gọi» giữ khoá limits lạ khi Lưu, thêm `golden_hour_next_morning` + `first_call_deadline_minutes`, ô và công tắc Giờ Vàng V62; vitest 454 + BE ivr 92 ca xanh. Mỗi khoá limits mới của M8 phải thêm vào schema M3 trước (bộ chiếu bỏ khoá lạ). Đã trên `dev` cùng `526868bf6` (sửa liên hệ chưa xác minh + ba test đỏ có sẵn: Phúc gộp bỏ OTP với WP-A, hai cách đọc liên hệ; đã ghi cho Phúc ở tệp task).
- **WP-D ĐÃ XONG** (`fd986a104`, đã vào `dev` qua `2ad6fa7ab`): tuyến đọc mẫu luật `call-rule-templates` ở M3 + nút «Tạo từ mẫu», ba mã lỗi mới bằng tiếng Việt, ô «Cuộc đầu chậm nhất» chỉ phát khi bật gọi lại sáng hôm sau, ghim hợp đồng M8 draft.53 SHA cuối `edda337f…582d` (callback không đổi). Đã chạy `IvrAdminPostgresTest` trên `fd986a104`. Chưa thử trọn luồng trên trình duyệt với bản gộp; còn việc nhỏ: chuyển mẫu thử vào JSON fixture, ghi chú chênh hợp đồng ở `contracts/contract-diff/`, xuất lại `latest.json` một lần.
- **HT-07** (GY-M3-027) và câu trang "Đặt hàng thành công": Toàn giao Phúc (12/12, qua lead); m34 không code. Đã soạn tệp gửi Phúc `ra-soat/2026-12-12_task_Phuc.md` (chỗ nội dung nằm, danh sách lệch, ba điểm cần chốt kèm đề xuất, câu trang cảm ơn) và tin Zalo; Toàn tự gửi.
- Không khoá nào đang giữ. `toandeptrai` còn dở 2 tệp nhật ký tuần của Toàn (bản sao ở `C:\Projects\_wt\_luu\m34\`). Phiếu `wp/` ĐANG LÀM tháng 11 (`M34-VH-LOG`, `M34-VH-OPS`, `M3M8-WP0910`, `NM3-12b`, `NM3-17`, `chuyen-may-99`) → đóng ở `/cuoi-phien`.

## Việc chặn và rủi ro (báo Phúc, Tài qua Toàn)
- **Trùng số migration nếu gộp nhánh chú:** `chudung/m3-09122026-gio-vang-…` có V477 trùng V477 của Phúc; `chudung/m9-08122026-…` có V472 nhỏ hơn số đã có (.99 `out-of-order=false`). Nhánh chú chờ gộp đang dùng V502, V503, V506 (`m3-11122026-giu-dia-chi-cu-…`; `m3-12122026-nap-bang-chuyen-doi-xa-…` chứa luôn nhánh kia, nên V502/V503 là cùng một tệp, không trùng nhau); V498 là của WP-B (đã trên `dev`); số trống V499–V501, V504–V505, từ V507.
- Phần còn lại của !35 (bỏ OTP lúc đăng ký/mua, gỡ tài khoản giữ số: `CheckoutValidationServiceImpl`, `IdentityCheckpointServiceImpl`, `CustomerCheckoutIdentityCheckpointAdapter`) chưa gộp; WP-A không đụng các tệp đó; thứ tự gộp không quan trọng (thiếu bằng chứng thì cầu nối cũ vẫn giữ nhân viên, an toàn).
- GHN/SPX bật trên .99 (sandbox): nút tạo vận đơn hãng gọi hãng thật, không bấm khi chưa có lời Toàn.
- Chờ Phúc: G-003 (đã chạy `71af7a0aa` 11/12, chờ xác nhận), G-075 (QĐ-6 M3; V490 là mầm code), G-077, G-017/018, G-048…057, G-065. Chờ Tài: G-076, G-078, G-030.

## Câu chờ Toàn
- m34.185: ĐÃ CHỐT B (Toàn 12/12): không rà sâu nhánh chú M3/M4; phiên chỉ liệt kê nhánh chú mới để Toàn báo Phúc, Tài (D-lead-105) — danh sách ở mục dưới.
- m34.186, m34.188–190: ĐÃ ĐÓNG "giao Phúc" (Toàn 12/12): HT-07 và câu trang "Đặt hàng thành công", m34 không code phần đó.
- m34.183 (nghiệm thu bản tối thiểu) và m34.180 (gỡ khối by-code cổng 80) còn mở, đề xuất A, chờ Phúc lên bản mới.
- m34.187: ĐÃ ĐÓNG (chú sinh lại `docker-tests.txt`, `docker_tests.py --check` đạt 12/12). m34.184: XONG 11/12.

## Nhánh chú chưa gộp vào `dev` (12/12 14:xx, để Toàn báo Phúc, Tài; theo `CLAUDE.md` §10 và bản tin sáng)
- **Mới từ 10/12:** `m3-11122026-giu-dia-chi-cu-gui-hang-van-chuyen` (QĐ-26: giữ địa chỉ cũ trước sáp nhập, gửi hãng địa chỉ cũ; V502, V503; review: Tài, vận chuyển); `m3-12122026-nap-bang-chuyen-doi-xa-cu-sang-xa-moi` (QĐ-37 A: nạp bảng chuyển đổi xã cũ → mới của Tổng cục Thống kê, chứa luôn nhánh trên, thêm V506; review: Tài).
- **Cũ hơn, còn chờ:** M3 `m3-09122026-gio-vang-tran-mua-som-phien-tao-tay-25-p` (trần mua sớm phiên tạo tay 25 phút; V477 trùng V477 trên `dev` → đổi số trước khi gộp; Phúc) · `m3-09122026-ngay-ky-niem-thanh-lap-ssavigroup` (Phúc) · `m3-08122026-bo-sung-vi-diem-va-doi-voucher-cho-thanh…` (Phúc); M4 `m4-09122026-tu-van-theo-ban-mo-ta-09-12-goi-y-khong…` và `m4-06122026-sua-cham-soc-mua-tiep-qua-messenger` (Tài); M9 `m9-08122026-hoan-thien-quy-tac-m9…` (V472 nhỏ hơn số đã có, .99 `out-of-order=false`) và `m9-04122026-bao-cao-so-du-su-dung-va-hieu-luc-vouche…` (luồng m9, Phúc review); vài nhánh 05/12 phần lớn đã có nội dung trong `dev` (cherry-pick). Số tệp "còn khác" so với `dev` của mỗi nhánh nằm ở bản tin sáng.
- Nhánh M7 mới `m7-12122026-cau-khong-phai-la-thuoc-o-bai-dang-video` (không thuộc repo bán hàng): người review Toàn (luồng m7).

## Quyết định gần nhất (chi tiết `QUYET_DINH.md`)
- D-m34-186 (12/12, Toàn qua lead): HT-07 và câu trang "Đặt hàng thành công" giao Phúc; m34.185 = B (chỉ liệt kê nhánh chú mới).
- D-m34-185 (12/12, từ lead): làm M3-QT-056 và phần nối M8 của M3-QT-057 theo hợp đồng draft.53; D-m34-139 (EMAIL-STAFF) bị thay.
- D-m34-184 (11/12, Toàn): "đồng bộ dev" = làm trọn quy trình và đẩy luôn cả hai lệnh.
- D-m34-183 (10/12) ghi nhận từ sổ lead: D-lead-085, 090, 095–098, 099, 103, D-m12-218.
