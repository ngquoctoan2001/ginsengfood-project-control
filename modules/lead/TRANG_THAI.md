# Trạng thái — lead

Mốc dữ liệu: 09/12/2026 11:05 (+07, fetch 11:0x) · lần so Git trước: 07/12 09:40 · ops-core `main 196453cd0` · BP `origin/dev 3df935bd6`, `dev015 27b2d6e2e`, `PhucApu f394d8832`, `toandeptrai` máy `a04b6266e` · module5 `573ee322` · M7 `bcd38f20` · IVR `39d9eb67` · contracts `8447884` · deploy, M4-PLAN: không fetch được.
Mọi trang và module vẫn dev/test (D-lead-066): lỗi là lỗi thử, không có việc "gấp vì khách". Mốc 15/11 và 30/11 đã qua, chưa có mốc mới do Toàn đặt; mốc theo sổ M3: nghiệm thu bản tối thiểu 08/12, giữ hàng 10/12 (chưa thấy quyết đổi).

## Tình hình M1–M9 (% là lần chấm gần nhất, chưa chấm lại)

| Module | Sẵn sàng theo sổ | Bằng chứng mới và việc còn thiếu |
|---|---|---|
| M1–M2 | M12 48% (01/12) | .99 chạy `196453cd0` từ 09/12 10:58 (pipeline .66 #77 xanh 95 giây; D-m12-210, seed 02 hai lượt rc 0). `main` có 96 commit mới từ 07/12: giữ hàng 48 giờ (D-m12-202), cấu hình vận hành, túi combo vào tồn. Còn: ký nghiệm thu, quy cách sau Pilot. |
| M3 | M34 46% (01/12) | `origin/dev 3df935bd6` (Tài gộp `dev015`, +108 commit), Phúc gộp `dev` vào `PhucApu f394d8832` 08/12 22:05. MR !5 (4 tệp luật chú duyệt 09/12) Tài gộp. Chưa thấy bản mới lên .99. |
| M4 | chưa chấm riêng | 3 cờ M4 khai vào compose be (`27b2d6e2e`), luật YDH + TPCN có dòng "Chú duyệt 09/12" (D-lead-090). Chưa thấy kiểm .99 bản mới. |
| M5 | chưa chấm lại | `main 573ee322`: M5-190 xin quyền báo giá, G-067 Page Hub, DL-269. Chờ SMK 16 ca .98, App Review, Go/No-go. |
| M6 | chưa chấm lại | chưa thấy commit mới từ 07/12 (cùng kho `module5`); chờ S4 .98, nguồn doanh thu M3, Go/No-go. |
| M7 | 54% (30/11) | `main bcd38f20`; CI .66 xanh 11/11 (#21, #23), còn việc riêng migration xoá dữ liệu (Nguy hiểm, T178). Mốc 1, UAT chờ Toàn. |
| M8 | 73% (02/12) | `main 39d9eb67`: xoay CA ARI, ký lá chứng chỉ, ghim ảnh; CI .66 xanh. Cờ gọi khách thật tắt; U10 chờ M3. |
| M9 | chưa chấm | D-m9-008: thử trên bộ AMIS "testing" có sẵn chung với M1–M2 (đã sửa D-lead-091). Chưa thấy PR MISA-01 vào `dev`. |

## Đang dở và việc chặn

- **Bàn giao 11:00 (đổi tài khoản), kiểm 11:0x:** (1) tệp mã API `~chudung/.gitlab66_token` **còn nguyên** (52 byte, 600), token `may-chu-dung-102_pc` của `dungptn` **chưa dùng lần nào** (`last_used` rỗng) → Toàn chưa dán câu vào máy chú. dungptn: Developer 7 kho code, Maintainer `quan-ly-he-thong`, 0 MR (D-lead-092/093). (2) Máy chú chưa đẩy nhánh `chudung/*` mới. (3) Trả lời CC-24..CC-40 (phần Toàn trong bản tổng hợp 09/12 của chú): chờ Toàn muốn. (4) Tin Tài (luật + MISA): Toàn tự gửi. (5) Sổ lead đã sửa D-lead-091 theo m9; QUYET_DINH, nhật ký còn chưa commit.
- **Thư m12 → lead (`hop-thu/lead-2026-12-09-m12-giu-hang-48-gio.md`), chưa làm:** sửa `ginsengfood-contracts` `openapi/ops-core/inventory.v1.yaml` (dòng 450, 469, 473, 520, 531, 546, 568: "7 ngày/10080" → 24 giờ mỗi lượt, tổng 48 giờ, D-m12-202/QT-CHUNG-016) + `events/ops-core/inventory/allocation-total-hold-cap-released.v1.json:6` + thêm mã `TOTAL_HOLD_CAP_REACHED` + loại `FINISHED_GOODS_COMBO_BAG`. Kho contracts sạch, `main 8447884`. Phần cho Phúc (xin giữ ≤ 24 giờ, nhắc giờ 24, đỏ giờ 40) đưa vào tin Phúc.
- Sổ việc giao 09/12 08:02: Phúc 21 việc, Tài 40 việc, G-064 của Toàn trễ 3 ngày (cổng 8446 .99 cho .98, gộp hợp đồng doanh thu, tên CRM/Diamond, câu hotline, token .98 ↔ .99). Phúc G-003 trễ 4 ngày (lên .99 bản `dev`). Sheet: Phúc 18 quá hạn, Tài 74. Phiên app: m12, m7, m8 vẫn chạy trong ngày (có commit 09/12); m5, m6, m9 không có phiên mới.
- GitLab .66: CI ops-core, ivr, golden-hour xanh (D-lead-082), .63 dọn xong (D-lead-086, còn 2,8 GB tệp root chờ Toàn gõ sudo; lưu ý `ssv@192.168.1.66` nay NOPASSWD, đã sửa `chung/MAY_CHU.md`). `deploy`, `bao-cao-tuan` chưa chuyển.
- Checkout dở khi fetch: ops-core 2 sửa + 1 chưa theo dõi (phiên m12 đang làm), BP 2 sửa, M7 1, M8 2; không khoá tệp. Sổ lead: `QUYET_DINH.md`, `nhat-ky/2026-12-09.md`, `chung/MAY_CHU.md` chưa commit. Hộp thư lead: 1 tệp mới chưa làm (m12), 1 đã xử lý (m9, chuyển `xong/`).

## Cần Toàn quyết

| Mã | Việc và đề xuất | Hạn / ảnh hưởng |
|---|---|---|
| lead.151 | Sửa hợp đồng giữ hàng 48 giờ trong `ginsengfood-contracts` theo thư m12 (7 chỗ + mã `TOTAL_HOLD_CAP_REACHED` + loại túi combo): A làm và commit trên máy, push khi Toàn nói (đề xuất); B để m12 tự sửa. | M3 ghim hợp đồng sai 7 ngày |
| lead.152 | Dán câu mã API vào máy chú (việc của Toàn): A dán rồi phiên kiểm lại tệp đã xoá + `last_used` (đề xuất); B hoãn. | Máy chú chưa tạo được MR |
| lead.153 | Có soạn trả lời CC-24..CC-40 (phần kỹ thuật của Toàn trong bản tổng hợp 09/12 của chú) không: A có, soạn vào `ra-soat/` rồi Toàn đọc (đề xuất); B không. | Chú đối chiếu mô tả hệ thống |
| còn mở từ 07/12 (chưa thấy quyết) | lead.125 bản khai M6 (A lưu repo); lead.127 DL-122 (A chấp nhận một lần); lead.128 YouTube M5 (A dời sau pilot Messenger); m34.180 route by-code 80 (A gỡ khi log 7 ngày sạch); m7.307–311; m8.170 (nấc 1, đề xuất có). | các hạn cũ đã qua |

Đã đóng: lead.139 (BP chuyển hẳn .66 08/12), lead.140–150 (D-lead-082…093). Tồn chưa kiểm lại: lead.103–111, 115, 117–119.

## Kế tiếp

- Phiên `lead`: lead.151 (sửa contracts, khoá `contracts`), rà `chudung/*` khi máy chú đẩy, tin Phúc gộp phần M3 giữ hàng. `SAN_SANG.md` của lead ghi 25/11 (35%), lệch hẳn thực tế: nên `/ke-hoach` dựng lại theo mốc mới Toàn đặt.
- Luồng khác: `/phien m34` (bản + lịch .99 với Phúc), `/phien m5`, `/phien m6` (SHA mới, bằng chứng .98), `/ke-hoach m9` khi có mốc MISA.
