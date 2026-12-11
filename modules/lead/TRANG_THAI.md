# Trạng thái — lead

Mốc dữ liệu: 10/12/2026 13:2x (+07, fetch 13:1x) · lần so Git trước: 09/12 11:06 · ops-core `origin/main 9c6237819` (máy `62e3d1e05`, +1 chưa push) · BP `origin/dev = dev015 = PhucApu 4a1424c0f` (Phúc 10/12 11:49), `toandeptrai` máy `a04b6266e` · module5 `2e36e817` · M7 `163d0aa3` (.63 chạy bản này) · IVR `39d9eb67` (không đổi từ 08/12) · contracts `52a95e1` · hồ sơ chú `ca0611c` (m12 pull 10:0x, lead chưa pull lại) · deploy, M4-PLAN: không fetch được.
Mọi trang và module vẫn dev/test (D-lead-066): lỗi là lỗi thử, không có việc "gấp vì khách". Chưa có mốc mới do Toàn đặt sau 15/11 và 30/11.

## Tình hình M1–M9 (% là lần chấm gần nhất, chưa chấm lại)

| Module | Sẵn sàng theo sổ | Bằng chứng mới và việc còn thiếu |
|---|---|---|
| M1–M2 | M12 48% (01/12) | `.99` chạy `94ee7bb7d` từ 10/12 09:1x (pipeline .66 #79; QĐ-6 mốc hàng theo SKU xong, migration `20261209150000`, seed 02 hai lượt). Máy: `62e3d1e05` sửa tệp luật theo chú (chỉ đăng ký báo lại khi có lệnh, D-m12-218), chưa push. Còn: ký nghiệm thu, đóng 2 MR `chudung/m12-*`, xem màn mốc bằng trình duyệt. |
| M3 | M34 46% (01/12) | Phúc đồng bộ `dev` 10/12 11:49 (26 commit: đợt 24/7, Giờ vàng, storefront, nhật ký khuyến mãi). Chưa thấy cổng đọc mốc hàng (G-075). 5 nhánh `chudung/m3|m4|m9-09122026-*` chưa có MR. Chưa thấy bản mới lên .99. |
| M4 | chưa chấm riêng | 3 cờ M4 trong compose (`27b2d6e2e`); luật YDH + TPCN "Chú duyệt 09/12". G-078 (bật M4 + YDH chat thử, chuyển CSKH) giao 10/12, chưa thấy code mới. |
| M5 | chưa chấm lại | `main 2e36e817` (10/12 00:55): Tài gộp M6-172 (TA-06 cảnh báo RECALL) và 2 nhánh chú m5/m6. Chờ SMK 16 ca .98, App Review, Go/No-go. |
| M6 | chưa chấm lại | cùng kho `module5`: DQ PASS, probe vận hành, khôi phục DB, E2E 5 luồng. Hỏi chú 8 câu luật đo giao Phúc (G-077). |
| M7 | 54% (30/11) | `main 163d0aa3`: nút tạo thành viên/khu vực theo mô tả (WP55, DL-450…453); gia đình chú Tư 5/5 lượt đủ 5 người. Sheet M7-262 chờ Toàn bấm thử. Gộp nhánh chú trần 4 sản phẩm `5d1fe8c1` (D-m7-228). Muse qua proxy Mỹ: Toàn tự mua 1 IP (D-m7-230). Hoãn 70 phút (D-lead-100/104). |
| M8 | 73% (02/12) | `main 39d9eb67`, không commit mới; .99 chạy `103d1e754` (MOCK). X-01 MobiFone đã đóng (D-lead-101), sao lưu ngoài máy gác (D-lead-099). U10 chờ M3. |
| M9 | chưa chấm | D-m9-012: Tài làm MISA phần không cần AMIS thật (MR MISA-01, giả lập) trong lúc chờ chị Giang. Chưa thấy PR MISA-01 vào `dev`. Nhánh chú `chudung/m9-09122026-*` Phúc review. |

## Đang dở và việc chặn

- **10/12 sáng (phiên lead trước, đã ghi D-lead-099…104):** gác sao lưu ngoài máy; hoãn 70 phút, M7 chỉ video ngắn dưới 3 phút đa tỉ lệ (Flow Pro + Muse, không API trả tiền, không phần cứng AI); MobiFone đóng; MISA làm phần không bị chặn; Tài bật M4 + YDH, Phúc lên .99 và hỏi chú 8 câu M6. Báo cáo chức năng M1–M9: `ra-soat/2026-12-10-chuc-nang/`; bản trình chú ĐX-M7-01 (khuyến nghị B) `ra-soat/2026-12-10-trinh-chu/`; phiếu Tài, Phúc `ra-soat/2026-12-10-giao/` chờ Toàn gửi Zalo.
- **14:3x kiểm toàn tuyến bán 4 TPCN (QT-CHUNG-037):** `ra-soat/2026-12-10-tpcn/2026-12-10_kiem-ban-4-tpcn.md`. Chưa bán thật được: .99 web báo mua được 3/4 món (NeuroSAM tồn 80 < ngưỡng 24/7 100), tồn là lô thử, nội dung/ảnh mẫu SsaviMart, M4 chỉ giới thiệu rồi chuyển CSKH, M5 chưa nạp 4 Page TPCN (chú thêm vào tệp danh sách Facebook trên ổ Y 14:23, chưa chốt vai trò) và chặn câu "không phải là thuốc", hoa hồng chưa chi trả. 7 việc cần chú (nguồn tồn TPCN lệch QT-CHUNG-007/M3-QT-022, báo lại khi có hàng, Giờ Vàng, tỷ lệ + trần hoa hồng, QĐ-11/12, trần mua, vai trò 4 Page). Tệp Facebook trên ổ Y có cột mật khẩu ghi thẳng.
- **QĐ-6 (D-lead-095…098):** kho xong và lên .99; Toàn đã gửi Phúc (G-075), Tài (G-076) hai tin + hai phiếu `modules/m12/ra-soat/2026-12-10_phieu-giao-viec_*.md` lúc 09:5x, chưa đặt hạn (sổ việc giao đã trỏ phiếu mới, thư m12 chuyển `hop-thu/xong/`). 10:4x Toàn trả lời 6 câu Phúc và đính chính Tài theo luật chú (D-m12-218). Chờ Phúc báo cổng đọc mốc lên `dev`, rồi Toàn đặt một mốc thử trên .99 (hiện 0 mốc).
- **Máy chú:** chat lại 10/12 09:10 (trả lời QĐ-6..10), ghi QT-CHUNG-037/038, M4-QT-023, M7-QT-004, M12-QT-027; vẫn ghi người gõ là Toàn ("chưa xác minh chú chọn"). Mã API `dungptn` kiểm 08:5x vẫn chưa dùng, chưa kiểm lại từ đó. Nhánh `chudung/*` còn chờ review: m12 ×2 (đóng, trùng main), m3 ×3, m4 ×1, m9 ×1, m7 (đã gộp trên máy Toàn, chưa qua MR). Bản trả lời CC-24..CC-40 `ra-soat/2026-12-09-cc-chu/` chờ Toàn dán.
- **Thư tới phiên khác chờ xử lý:** `hop-thu/m7-2026-12-10-hoan-70-phut-video-ngan.md`, `hop-thu/m8-2026-12-10-dong-x01-mobifone.md` (phiên m8 đã sửa sổ theo thư, chưa chuyển `xong/`).
- **Sổ việc giao:** G-064 của Toàn và G-003 Phúc (lên .99 bản `dev`) trễ; xem bản tin sáng `ban-tin/2026-12-10.md` (Phúc nhiều việc TRỄ 3–5 ngày). Không khoá tệp nào đang giữ; checkout dở: ops-core 2 sửa + 1 chưa theo dõi (m12), BP 2, M7 1, M8 2. Dọn máy 13:12: 0 tiến trình phải dừng.
- GitLab .66: CI ops-core, ivr, golden-hour xanh (D-lead-082); `deploy`, `bao-cao-tuan` chưa chuyển. Rủi ro báo Phúc: M3 compose xin giữ PT26H > 24 giờ của M1–M2 (đã dặn hạ 23 giờ 50, D-m12-218); V472 nhánh chú M9 nhỏ hơn V473–V476, `out-of-order` tắt.

## Cần Toàn quyết

| Mã | Việc và đề xuất | Hạn / ảnh hưởng |
|---|---|---|
| lead.155 | ĐX-M7-01 (tạm bỏ 70 phút): A nêu ở họp thứ 6 11/12 kèm bản trình (đề xuất) · B gửi tin Zalo cho chú ngay | 11/12; trễ thì M7 vẫn làm video ngắn theo lời Toàn, chỉ luật QT-CHUNG-017/018 chưa đổi |
| lead.156 | Hạn cho G-075 (Phúc) và G-076 (Tài), đang trống: A cổng đọc mốc Phúc 12/12, Tài nối ngay sau khi Phúc báo · B để Phúc tự báo ngày | khi chưa có hạn thì bản tin không ép được |
| lead.157 | Bán 4 TPCN: A soạn phiếu giao Phúc, Tài theo mục 5 tệp kiểm + danh sách 6 câu hỏi chú cho họp 11/12 (đề xuất) · B chờ chú trả QĐ-11/12 rồi mới giao | trễ thì ngày bán TPCN lùi theo |
| còn mở từ 07/12 | lead.125 bản khai M6 (A lưu repo); lead.127 DL-122 (A chấp nhận một lần); lead.128 YouTube M5 (A dời sau pilot Messenger); m34.180 route by-code 80 (A gỡ khi log 7 ngày sạch); m7.307–311; m8.170 (nấc 1, đề xuất có); m5.66; m6.21, 6.22; m9.12 (hạn MISA, trước 11/12), m9.14; m12.304–306 (m12.306 Toàn đã hoãn). | các hạn cũ đã qua |

Đã đóng: lead.139–154 (D-lead-082…098), D-lead-099…104 (10/12). Tồn chưa kiểm lại: lead.103–111, 115, 117–119.

## Kế tiếp

- Phiên `lead`: kiểm lại tệp mã API `dungptn`; pull `quan-ly-he-thong` rồi `/ra-soat chudung` khi máy chú đẩy; `SAN_SANG.md` của lead ghi 25/11 (35%), lệch hẳn thực tế: `/ke-hoach` khi Toàn đặt mốc mới.
- Luồng khác: 13:2x mở phiên fork m12, m34, m5, m6, m7, m8, m9 chạy `/phien <mã>`. m12, m34, m5, m6, m8, m9 đã ghi sổ và chờ Toàn (m12.304/305/309/310, m5.66/67, m6.22–24, m9.12/14/16). m7 bị dừng giữa lượt (lỗi đăng nhập khi đổi tài khoản), chưa ghi sổ.
