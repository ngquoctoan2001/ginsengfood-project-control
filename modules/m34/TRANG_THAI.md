# Trạng thái — m34

Mốc: **11/12/2026 08:0x (+07)** (đọc lại Git và .99 lúc 07:4x; lần chốt trước 10/12 13:19) · BP `origin/dev = origin/toandeptrai = toandeptrai máy = 8e4efc7b7` (Tài gộp `dev015` → `dev` 11/12 00:53; đồng bộ + đẩy xong 11/12 ~08:00, hết trễ, 0 commit riêng) · `gitlab/dev 45f939fae` (07/12, không dùng) · contracts `main 52a95e1`, BP còn ghim `1216e06` · hồ sơ chú `ca0611c` (10/12 09:33, chưa kéo lại) · M4-PLAN: không đọc được (fetch lỗi). Việc còn lại: [VIEC_CON_LAI.md](VIEC_CON_LAI.md) (cập nhật cuối 05/12) · Phiên chỉ đọc .99 (D-lead-060).
**.99 M3 (đọc 11/12 07:47, chỉ đọc, ssh bằng khoá):** be `m34-be-1` tạo lại 11/12 07:40, ảnh `bp-backend:71af7a0aa` = đúng đầu `dev`, nên Phúc đã lên bản mới (G-003 coi như xong, chờ Toàn/Phúc xác nhận). Cờ: nối M3 → M8 bật, giữ hàng M12 bật, `OPS_CORE_GATE_ENFORCE=true`, `MAX_HOLD`/`EXTEND_HOLD` = `PT23H50M` (D-m12-218 xong), GHN và SPX bật nhưng trỏ sandbox. Log từ 07:40: 0 ERROR; đối soát giữ hàng chạy 5 phút/lần.
Sẵn sàng: **46%** (chấm 01/12, chưa chấm lại) · Chạy thật: ĐỎ · Nghiệm thu bản tối thiểu: mốc 08/12 đã qua, m34.183 dời 10/12 chưa ai quyết; .99 đã có bản `dev` mới nên NT-99 đợt 2, E-M8, V26 chạy được khi Toàn quyết.

## Thay đổi từ 08/12 20:1x (đồng bộ dev `a04b6266e`)
- 10/12 chiều–tối (sau lần chốt 13:19): `dev` thêm 74 commit (Tài +62, Phúc +12), tới `71af7a0aa`; Flyway thêm **V487** (M9 MISA), **V488** (`ydh_settings`), **V490 `m3_ops_core_production_availability_readings`** (mầm code QĐ-6 M3 của Phúc, G-075: chưa đọc nội dung), **V491** (điểm voucher, hoàn tiền); V489 bỏ trống, không trùng số. Số mới từ **V492**.
- Phúc 10/12 11:22–11:49: đợt M3-279 (màn điều chỉnh 24/7, quy luật Giờ vàng, nhật ký hoạt động), M3-281 (quy đổi điểm lúc đặt đơn, giao cho người khác, số người đặt, storefront thanh toán/giỏ), M3-282 (điểm, voucher điểm, màn admin); Flyway **V477–V486**. Chưa thấy code QĐ-6 (cổng đọc mốc, báo khi có hàng, đặt trước): `production-availability` chỉ có trong nhật ký tuần của Phúc.
- Tài 08–10/12 (56 commit): M4 hết "hứa chuyển người" không nêu đường thật, mua tiếp món chay thứ 4 Messenger, thẻ giá Page thử, siết câu công dụng; YDH màn hỏi đáp + quản lý gói (`b6996bf0b`, tải 12 MB); ghi dấu "chú duyệt 09/12 qua Toàn" vào 5 tệp luật (D-lead-090); **`bc202f1f2` (10/12 10:19) khai 7 cờ M4/YDH vào compose be** (G-078 phần compose đã có, chờ Phúc lên).
- Số migration (đọc lại 11/12): dev có V466, V467, V470, V471, **V473–V488, V490, V491**; V468–V469, V472, V489 bỏ trống; không trùng số trên dev.
- Nhánh chú BP: 17 nhánh `chudung/*` còn trên .66 (bản tin sáng 10/12): 09/12 có `m3` ×3, `m4` ×1, `m9` ×1; 08/12 `m3` ×2, `m9` ×1.

## Đang dở
- Checkout `toandeptrai` còn dở 2 tệp nhật ký tuần của Toàn (`nguyen-phat-tai.md` +55, `nguyen-quoc-toan.md` +178), chưa commit; bản vá và bản sao lưu ở `C:\Projects\_wt\_luu\m34\`. Không khoá nào đang giữ.
- Phiếu `wp/` còn ghi ĐANG LÀM nhưng là việc tháng 11, không dở thật: `M34-VH-LOG`, `M34-VH-OPS`, `M3M8-WP0910`, `NM3-12b`, `NM3-17`, `chuyen-may-99` → đóng ở `/cuoi-phien`.
- Sheet (bản tin sáng 10/12, tính mọi module): Phúc 53 mở, 18 quá hạn, 79 chờ duyệt; Tài 95 mở, 71 quá hạn, 107 chờ duyệt; Toàn 236 mở, 219 quá hạn (phần lớn dòng cũ tháng 11).

## Việc chặn và rủi ro (báo Phúc, Tài qua Toàn)
- **Trùng số migration nếu gộp nhánh chú:** `chudung/m3-09122026-gio-vang-…` thêm `V477__m3_golden_hour_session_early_access_default_25.sql`, trùng V477 của Phúc (`…loyalty_voucher_config_screen`); `chudung/m9-08122026-…` thêm V472 nhỏ hơn V473–V486, mà .99 `out-of-order=false`. Cả hai phải đổi ≥ V492 trước khi gộp (bài học 26/11: git không báo, `be` không khởi động). Nhánh Giờ Vàng 39 tệp, cùng vùng với M3-279 của Phúc: dễ xung đột.
- Hạn giữ hàng: **đã xử lý trên .99**: be đang chạy `MAX_HOLD`/`EXTEND_HOLD` = `PT23H50M` (đọc 11/12 07:47). Còn lại ở mã: chưa kiểm `compose.yml:323`, `env.mau`, `application.yml` trên `dev` đã hạ chưa (đọc lại khi đồng bộ).
- **GHN và SPX đang bật trên .99** (`SHIPPING_GHN_ENABLED`, `SHIPPING_SPX_ENABLED` = true), địa chỉ sandbox (`dev-online-gateway.ghn.vn`, `test-stable.spx.vn`). Nút tạo vận đơn hãng (`POST /api/v1/admin/shipping/orders/{id}/carrier-shipment`) gọi hãng thật: không bấm khi chưa có lời Toàn (đã báo m12).
- Ghim contracts BP `1216e06` trễ `52a95e1` (hợp đồng giữ 24/48 giờ, đọc mốc hàng theo SKU): Phúc nâng ghim cùng G-075.
- Chờ Phúc: G-003 (lên .99 bản `dev`: .99 đã chạy `71af7a0aa` lúc 07:40 11/12, chờ Phúc/Toàn xác nhận để đóng), G-075 (QĐ-6 M3, chưa hạn), G-077 (hỏi chú 8 câu M6), G-017/018, G-048…057, G-065 (trễ 3–5 ngày). Chờ Tài: G-076 (QĐ-6 M4), G-078 (bật M4 + YDH, chuyển CSKH G-059), G-030 gỡ SePay (đã quá hạn từ 06/12 theo sổ 07/12, chưa kiểm lại).

## Câu chờ Toàn
- m34.180 (05/12): gỡ khối by-code cổng 80 cho .98 (M3-191)? A gỡ khi log nginx .99 thấy 7 ngày không còn by-code · B giữ. Đề xuất A (cần đọc .99, chờ Phúc lên bản mới).
- m34.182: ĐÃ ĐÓNG theo D-lead-090 (chú duyệt luật YDH + M4 09/12 qua Toàn). m34.181: đóng 08/12.
- m34.183 (07/12, còn mở): nghiệm thu bản tối thiểu: A dời tới sau lượt Phúc lên .99 bản `dev` mới (chưa có ngày) · B giữ 10/12 chạy phần NT-99 làm được trên bản .99 cũ. Đề xuất A.
- m34.184: **XONG 11/12** (đồng bộ dev + đẩy `toandeptrai:dev` và `toandeptrai`, hai ref cùng `8e4efc7b7`; Toàn dặn từ nay "đồng bộ dev" = đẩy luôn, D-m34-184).
- m34.185 (mới): rà nhánh chú `m3` ×5 + `m4` ×1 trước khi Phúc/Tài gộp: A có, chỉ đọc diff, soạn tin nháp Phúc + Tài (nhánh `m9` ×3 để luồng m9 rà, m9.14) · B không. Đề xuất A.
- m34.186 (mới, 10/12 18:0x): sửa câu trang "Đặt hàng thành công" của đơn COD chờ nhân viên (hiện "không yêu cầu cuộc gọi", nên là "nhân viên sẽ xác nhận qua điện thoại"; `OrderIvrConfirmationResponse.from()` nhánh `row==null` + `STAFF_MANUAL`, phần M3 → M8 của Toàn trên `toandeptrai`): A sửa, tự gộp `dev` sau m34.184 · B để nguyên. Đề xuất A. Căn cứ: đơn 621 trên .99 là EMAIL-STAFF chủ ý (D-m34-139), không phải lỗi nối M8.
- m34.187 (mới): `back-end/ci/docker-tests.txt` thiếu 13 lớp test cần Docker (đỏ có sẵn trên `dev`, `docker_tests.py --check` exit 1; chưa chắc CI chạy bước này): A m34 chạy `docker_tests.py --write`, commit riêng một tệp trên `toandeptrai`, đẩy cả hai nhánh (đổi `dev`, nên cần bạn gật) · B báo Tài/Phúc tự cập nhật tệp. Đề xuất A.

## Quyết định gần nhất (chi tiết `QUYET_DINH.md`)
- D-m34-184 (11/12, Toàn): "đồng bộ dev" = làm trọn quy trình và đẩy luôn cả hai lệnh, không hỏi lại; sửa ở `PHIEN.md`.
- D-m34-183 (10/12) ghi nhận từ sổ lead: D-lead-085 (nhánh chú M3 do Phúc review), 090, 095–098 (QĐ-6), 099 (gác sao lưu ngoài máy), 103 (G-077/078), D-m12-218 (giữ hàng 24/48 giờ, đăng ký báo lại chỉ khi có lệnh). D-m34-182 IVR-17 mặc định tắt · 181 đồng bộ dev, V473–V476 · 179 BP chuyển hẳn .66.
