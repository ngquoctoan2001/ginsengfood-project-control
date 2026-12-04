# Sẵn sàng — M1–M2 Operational Core

## Cổng M12–M3 ngày 04/12/2026

Kho có 41.200 hộp cháo tại 18 SKU bán được, C9 hết hàng theo kế hoạch và bốn mã TPCN có thêm 3.380 hộp. M3 đã nối và đọc cả 23 mã, webhook kho đã tới M3. **Chưa đạt cổng bán thật.** Bản chiếu phục vụ website lệch 23/23 mã và API báo C9 mua được. Phần mã M12 quy đổi khi giữ và thông báo chạm trần đã qua kiểm cục bộ. Cần M3 xử lý đúng tồn và giữ/nhả theo dòng, rồi nghiệm thu đúng cặp. [Bằng chứng và bàn giao](wp/WP-NKB.md) · [Trạng thái phiên](TRANG_THAI.md)

## Bản đánh giá toàn module ngày 01/12/2026

Mốc: 01/12 20:3x (`/ke-hoach`, 4 scout chỉ đọc + phiên chính đọc DB `.99` chỉ đọc; ops-core `main` = origin = `3d2042f14`; `.99` **Production** chạy
`c8977cfe0` từ 01/12 19:04, 167 migration) · % sẵn sàng: **48** (27/11: 48 — mã theo mẻ thêm vào H1–H5 ở bậc 50, chưa hạng mục nào lên 75) ·
Chạy thật 30/11: **ĐỎ (trễ)** — hạ tầng Production đã chạy (HTTPS, khoá JWT mới, sao lưu đêm, M3 gọi kiểm bán được liên tục), nhưng xưởng chưa
chạy: `.99` có 0 lệnh SX, 0 phiếu vận hành, 0 phiếu nhập NL, 0 công thức duyệt chính thức; chỉ có 8 lô TPCN số THỬ và 3 giữ hàng của ca S15–S17.
Chưa giám sát, chưa người trực, chưa tập huấn, biên bản M12-010 0/11. Hypercare (theo sổ) tới 07/12.

## Hạng mục lõi (tổng trọng số 100; giữ trọng số từ 31/10)
| Hạng mục | TL | Bậc | Bằng chứng | Lên bậc kế cần |
|---|---|---|---|---|
| H1 Dữ liệu gốc, công thức, chốt pilot | 10 | 50 | UAT B 311/311; chốt pilot `f69052341` (unit 211, integration 42, SchemaSmoke 248, vitest 141); `.99`: 0 công thức `official_approved_at` | nhập tay NCC, vị trí kho, ca, kích hoạt SKU; 1 mẻ PILOT rồi đề nghị chốt (WP-ME2) |
| H2 Kế hoạch theo mẻ, MRP × mẻ, lệnh SX, công đoạn, app xưởng | 15 | 50 | UAT E 297/298, N 45/46; kế hoạch mẻ `41dd53c81`+`b36573233` (unit 452, integration 18), MRP `930922b09` (unit 1206, integration 11) | kế hoạch PILOT 1 mẻ → lệnh → công đoạn trên điện thoại Sang |
| H3 QC, QTM, phát hành mẻ | 10 | 50 | UAT G 75/75 (trước QTM); QTM `97e537bfc`+`c3e415a53`+`a891c9f5b`: verifier lượt 1–2 CẦN SỬA, đã sửa; đột biến băm phiên chính bắt được (không có verifier lượt 3) | Khánh KCS, ký QTM (Trưởng ngày + Kế toán kho), phát hành R-QA-REL trên mẻ thật |
| H4 Đóng gói, QR, bao bì, gói lẻ FRM-19 | 10 | 50 | UAT D 306/306, F 132 + 43 KAD; FRM-19 `71bc7503e`; đề nghị bao bì tay `fff233963` (sửa POST luôn 409); fixture 'khay' `c8977cfe0` 38 đỏ → 0 | nhập bao bì thật, đóng gói/QR mẻ thật |
| H5 Kho, điều chỉnh tồn, TPCN lô ngoài | 10 | 50 | UAT H 142 + 10 KAD, I 15/15; TPCN: 8 phiếu APPLIED, 320 hộp số THỬ trên `.99` (nhánh này có bằng chứng 75, chưa điều chỉnh giảm); FRM-22 từ mẻ 0 lần | FRM-22 + tồn bán được từ mẻ thật |
| H6 Truy xuất, thu hồi, trang công khai | 10 | 50 | UAT J 29/33 (4 ca camera), K 200/200; icon PWA giữ chờ logo (D-m12-166) | 5 ca thiết bị trên Android (Sang) |
| H7 Cầu nối MISA (hoãn, D-m12-002) | 5 | 30 | UAT L 73/73, M 42/42 lab; `FailClosedMisaProductionAdapter` | hoãn |
| H8 Kết nối M3 | 10 | 50 | token SVC-M3 + kiểm bán được 75 riêng (401 một lần 30/11 rồi 200; 76 lượt/10 phút sau lên bản 01/12, 0 lỗi); giữ hàng S15–S18 4/4 PASS `.99` 01/12 13:35; S01–S14 chưa theo phiếu trên `.99`; ENFORCE, webhook tắt | S02/S03 khi có tồn; M3 nối 4 TPCN (m34 V43); xử lý trần 48 giờ (m12.275) |
| H9 Cổng phát hành, bảo mật | 10 | 50 | Production P0–P7 phần máy ĐẠT 30/11 (D-m12-149); ngoại lệ JWT đóng `b81a08253`, verifier ĐẠT (D-m12-150); không còn ngoại lệ hẹn giờ trong `tools/ci` | 4 việc tay P7 (cookie Secure, OTP mail, tải ảnh + khởi động lại), cất khoá bằng chứng ngoài máy (WP-P7T) |
| H10 Triển khai, sao lưu, vận hành, đào tạo | 10 | 40 | `trien-khai.sh` nhiều lượt có sao lưu trước (gần nhất 01/12 5.505.091 byte); sao lưu đêm `.99` + kéo về máy Lead 15→30/11 đủ đêm; chưa giám sát, chưa người trực, chưa khôi phục thử trên `.99`, chưa tập huấn | WP-HYP2, WP-DR, WP-NT2 |
| **Tổng** | 100 | **48** | | |

Mở rộng (không tính %): in tem tại xưởng, MISA thật (hoãn) · quét image/SBOM/DAST (D-m12-090) · WAL/PITR (D-m12-095, m12.277) · phiếu thiết bị
BD/VS (gộp `a620a96c1`, 3 migration + 31 thiết bị trên `.99`, chưa ai lập phiếu) · principal SVC-M7 (chưa có, m7 WP46 cần) · M6 client tắt.

## Cổng G1–G8
| Cổng | Trạng thái | Thiếu gì |
|---|---|---|
| G1 Chức năng lõi | chưa | H1–H6 ở 50; 0 mẻ thật; ~130–170 ca UAT lỗi thời vì luồng theo mẻ (nhu cầu/FRM-01/02/04, lập lệnh, phát hành); catalog + HDSD chưa có chốt pilot, kế hoạch mẻ, QTM, TPCN |
| G2 Liên module | một phần | M3 quan sát chạy; giữ hàng M12 4/4; M3 chưa link TPCN; ENFORCE/webhook tắt; **xung đột trần 48 giờ** (D-m34-153/D-m8-182 bỏ trần, mã + hợp đồng `a57a11f` M12 còn 48 giờ); M3 ghim `a3b4bbf84`; M7 chưa có principal; M8/M9 không chặn |
| G3 Bảo mật | một phần | JWT xong; còn 4 việc tay P7, khoá bằng chứng ngoài máy, `.env.truoc-*` chưa dọn, allowlist `/v1` chưa đọc lại, 3 nợ S3 (D-m12-145), SEC-11, cổng 80/HSTS (Anh Tuấn), quét image |
| G4 Dữ liệu | một phần | sao lưu đêm + ngoài máy đạt (1 bản ngoài máy, không gồm `evidence/`, `secrets/`); khôi phục thử chỉ 24/11 trên máy Lead; chưa WAL/PITR (RPO ~24 giờ) |
| G5 Triển khai | một phần | Production chạy; quy trình tay D-m12-133 ổn (lượt 01/12 rc=0, 5/5 ảnh khớp); pipeline đủ xanh gần nhất `3e84ab68b` 20/11; chưa pipeline cho `c8977cfe0`; deploy contract chưa ghi ngoại lệ M1–M2 |
| G6 Vận hành | chưa | log/health/cờ tắt đạt; không giám sát sống/chết, đĩa, sao lưu, chứng chỉ (`go m12.242` chưa có); người trực chưa tên; `lui.sh`/khôi phục DB chưa diễn tập |
| G7 Kiểm thử | chưa | UAT lab 2.253/0/5/68 (27/11, 461 ca ghi `d4163331c`); chưa hồi quy sau theo mẻ; CI đêm chưa lịch; thử tải chưa |
| G8 Ngoài code | chưa | biên bản 0/11, tập huấn 0, chữ ký 0/3, dữ liệu nền chưa nhập, Android chưa có, tin chú Dũng/Phúc chưa gửi |

## Gói việc
| WP | Mục tiêu · tiêu chí đạt | Phạm vi / tệp nóng | Mức | Phụ thuộc | Hạn đề xuất | Ước lượng | Trạng thái |
|---|---|---|---|---|---|---|---|
| WP-HDSD-ME | HDSD, sổ tay chức năng (17-10-16-28), giáo án GA-2711, biên bản M12-010 dòng 4/6 sửa theo luồng theo mẻ (chốt pilot, kế hoạch mẻ, MRP × mẻ, gói lẻ FRM-19, QTM, đề nghị bao bì mẻ thử, TPCN, phiếu BD/VS). Đạt: mỗi màn mới có mục HDSD + bước tập huấn | ops-core `docs/runbooks/release/huong-dan-su-dung/**`, sổ tay, giáo án; `wp/M12-010-*` | Thường | — | 02–03/12 | 0,5 ngày (1 coder) | **XONG mã 01/12** `b88006b5a` (sổ tay 1.1 + GA-2711 01/12 + biên bản dòng 4/6; Sheet M12-130); chưa bấm thử trên `.99` |
| WP-UAT-ME | Catalog UAT: phân loại ~170 ca lỗi thời (giữ / sửa / thay), thêm ca mới cho theo mẻ + TPCN + BD/VS, chạy hồi quy lab trên `c8977cfe0`. Đạt: sổ lab không còn ca Đạt theo luật cũ, ca mới có kết quả | `tools/uat/function-catalog/catalog.json`, sổ `results-2710.jsonl`, lab; khoá `@bo-kiem-du` | Thường | WP-HDSD-ME (câu chữ ca) | 02–04/12 | 1–1,5 ngày | **Catalog XONG 01/12** `f724f4d5d` (177 ca: giữ 147, sửa 30; mới 13 chức năng/79 ca; 2.405 ca; Sheet M12-131); **lab chưa chạy**: 109 ca + E2E-01 trong `docs/evidence/27-10-14-30-uat-chay-nhanh/chay-lai-theo-me-01-12.md` |
| WP-ME2 | Mẻ thật đầu tiên đường PILOT: dữ liệu nền (NCC, vị trí 2 kho, ca, kích hoạt SKU, số hộp/thùng thật) → kế hoạch PILOT 1 mẻ → FRM-03 → MRP + đề nghị bao bì tay → lệnh → công đoạn (Sang) → KCS → đóng gói FRM-18/19 + gói lẻ → FRM-30 → QTM + KQCT → phát hành → FRM-22 → tồn bán được → M3 S02/S03. Đạt: biên bản dòng 7 + 9 có số, rồi đề nghị chốt pilot | dữ liệu `.99` qua giao diện (D-m12-092) | Nguy hiểm (dữ liệu thật) | Lan, chú Dũng, Khánh, Sang thao tác; Toàn xác nhận; chú Dũng chốt hộp/thùng + dung sai | 03–04/12 (m12.276) | 1–2 ngày xưởng | CHƯA |
| WP-HYP2 | Giám sát + trực: `go m12.242` (M3), thêm sống/chết, đĩa, hạn sao lưu, chứng chỉ vào cùng lịch; tên người trực hai phía; phiếu trực tới hết hypercare. Đạt: lịch chạy, cảnh báo thử tới tay người trực | `tools/ops/giam-sat*`, lịch máy Lead | Thường | Toàn `go`, Phúc tên người trực | 02/12 | 0,5 ngày | **XONG 02/12** `344199821`, lịch `Ginsengfood-M12-Giam-Sat-99` chạy từ 12:59 (5 nhóm đạt, toast thử Toàn thấy); kênh mail qua SMTP API M12 `ef0b4c97e` 03/12 (D-m12-173, thư thử curl 0, thư tới hộp Toàn 03/12; đã push); tin Phúc đã gửi 03/12, còn: Phúc trả lời nhận trực + gửi mail |
| WP-DR | Khôi phục thử bản 01/12 trên máy sạch (`tools/db/Invoke-DatabaseRestoreDrill.ps1`) đúng 167 migration; cất khoá bằng chứng ngoài máy; dọn `.env.truoc-*`; quyết WAL/PITR. Đạt: số dòng khớp + biên bản | máy Lead, `.99` chỉ đọc + thư mục `secrets/` | Nguy hiểm | Toàn duyệt từng bước (bí mật) | trước mẻ thật đầu | 0,5 ngày | **XONG 02/12**: khôi phục thử bản 20261201T150001Z ĐẠT (RTO CSDL 6,3 giây, 167 migration, 221/221 bảng khớp); khoá bằng chứng Toàn cất ngoài máy; 7 `.env` cũ đã xoá; m12.277 = B (D-m12-172) |
| WP-P7T | 4 việc tay P7 + đọc lại allowlist `/v1` + pipeline tay trên `c8977cfe0`. Đạt: cookie `Secure`, OTP mail tới, ảnh mã hoá đọc lại sau khởi động lại, allowlist hẹp | `.99`, GitLab | Nguy hiểm | Toàn đăng nhập + quyền GitLab | 02/12 | 1–2 giờ | **XONG 02/12**: cookie Secure, mã email (13:05), khoá cất ngoài máy, khởi động lại với ảnh bằng chứng mã hoá (13:50, OPS-01 đạt); allowlist `/v1` đọc lại (nợ: /24 mạng m34_app → /32 khi có IP tĩnh); pipeline tay #3141433412 |
| WP-48H | (D-m12-167: m12.275 = A) Bỏ/nới trần TỔNG 48 giờ: `ExternalAllocationHoldLimits` (`MaximumTotalHoldMinutes`, `ServerMaximumHoldWindowMinutes`), kẹp `ReserveExternalInventoryAllocationHandler.cs:478`, compose, ca S15/S18, unit; chốt thay thế theo m12.284 (đề xuất mặc định 7 ngày, cấu hình) | ops-core Allocation, `deploy/m12/compose.yml`, `tools/integration/m3-acceptance`; hợp đồng do phiên lead | Nguy hiểm (giữ hàng), verifier ở cổng | D-m12-168 (7 ngày + sự kiện + danh sách giữ lâu); phiên lead hợp đồng; Phúc V31 + hạn xử lý hàng chờ | trước bật giữ hàng thật (V26 07/12) | 0,5–1 ngày | **XONG 02/12** `5897cf589` + sửa `9e989c0ad` (verifier 5/6 + lỗi đã sửa), push, `.99` chạy `9e989c0ad` từ 02/12 11:43; M3/M8 theo [WP-48H](wp/WP-48H-giu-hang-7-ngay.md) |
| [WP-NKB](wp/WP-NKB.md) | Tự mở thùng lúc giữ hộp, gửi M3 sự kiện nhả do chạm trần bảy ngày, kiểm phần webhook và 3 nợ S3 (D-m12-145). Nghiệm thu đúng sổ từ giữ đến xuất. | ops-core Allocation, ledger, outbox, Auth và hợp đồng | Nguy hiểm, verifier ở cổng | WP-48H đã lên M12, M3 cần ghim hợp đồng và có ứng viên đồng bộ | các mốc 04/12, trước V26 | 1,5–2 ngày theo ước lượng gốc, chốt theo bằng chứng | **M12 `359346380` đã qua verifier.** Toàn duyệt Phúc bật cờ thử ngay để có bằng chứng đơn M3 dùng tồn thật. Ghim/nhận sự kiện chạy song song. |
| WP-NT2 | Nghiệm thu M12-010 lại sau WP-ME2: tập huấn theo giáo án mới, 11 dòng, 5 ca Android, 3 chữ ký (Khánh, Toàn, chú Dũng); go/no-go chạy thật xưởng | biên bản, HDSD | Nguy hiểm (người thật) | WP-ME2, WP-HDSD-ME; tin mời | 05/12 | 0,5 ngày + buổi | CHƯA |
| WP-UI-ME | Lỗ nhỏ HDSD phát hiện 01/12: (1) **kiểm trước WP-ME2** phiếu nhập bao bì gắn được với đề nghị bao bì nhập tay của mẻ chạy thử — không gắn được thì lập lệnh bị chặn "chưa đủ hồ sơ nhập bao bì"; (2) nhãn màn lẫn "Chốt pilot"/"CHỜ PILOT" với "CHỜ CHỐT CHẠY THỬ"; (3) QTM chưa có nút lập tay trên màn (API generate có); (4) màn TPCN báo chặn "SKU chưa kích hoạt" trái `623a7f51b` | ops-core admin-web + 1 ca integration | Thường | — | (1) trước 03/12 | 0,5 ngày | **XONG mã 02/12** `e54df775f` (chuỗi mẻ chạy thử tới lập lệnh ĐẠT, 71 ca tích hợp) + `8cf0f424b` (nhãn, nút QTM, TPCN, HDSD); phiên wp-ui-me; chưa push/.99 |
| WP-CFG2 | (D-m12-174/175/177) Thùng 10 hộp trong seed thật, seed không ghi đè số sửa ở màn Thương phẩm; số mẻ tối đa/kế hoạch + dung sai mặc định thành cấu hình vận hành trên UI | ops-core seed 12a/24/30/31, validation, `BatchPlanOperationalConfigKeys`, admin-web | Thường | — | 03/12 | 0,5 ngày | **XONG mã 03/12** `2652f48c6` (Sheet M12-137), lên `.99` 03/12 09:55; 19 thùng đổi 6→10 trên màn Thương phẩm (fork-3) |
| WP-TB2 | (D-m12-176) Màn danh mục thiết bị bảo dưỡng (thêm/sửa/ngưng), mã phiếu BD/VS mỗi loại một dãy (tiền tố cấu hình), Sang ghi bắt đầu/xong xử lý; migration 168 nới trần số mẻ 1–100 | ops-core EquipmentMaintenance, migration `20261203090000`, admin-web | Nguy hiểm (phân quyền), verifier trước khi lên | — | 03/12 | 1 ngày | **XONG mã 03/12** `089d4e234` (Sheet M12-138), verifier ĐẠT, lên `.99` 03/12 09:55 |
| WP-CFG3 | (D-m12-177) Đổi quy cách ở màn Thương phẩm ⇒ chính sách vật tư B1/B2 tự tính lại số hộp/thùng mỗi mẻ (+ nhật ký); kèm sửa FRM-29 lưu nháp khi ô chọn trống | ops-core trade item handler, material planning policy, FormEditContainer | Thường | — | 03/12 | 0,5 ngày | **XONG 03/12** `f7b4c70c2` + `5265fd9eb` (Sheet M12-140/139), lên `.99` 10:31 |
| WP-SO2 | Dọn sổ: `TRANG_THAI.md` (còn ghi D-m12-148, `.99` = `dc670ab5f`), chấm 16 việc Chờ review (ưu tiên M12-129/128/127/126/005), Sheet đang làm lâu, hộp thư m12/lead còn ở gốc, trùng số ca S15–S19 Giờ Vàng với S15–S18 kế hoạch | Project Control, Sheet | Thường | Toàn chấm | 02/12 | 2–3 giờ | CHƯA |

Đã xong trong lượt 30/11–01/12 (không còn mở): WP17b Production, WP-JWT, WP-QD quy đổi hộp, WP-TPCN đợt 1+2 (chờ M3 nối), gói "sản xuất theo mẻ" 4 sóng + 2 lượt sửa (`f69052341`…`a891c9f5b`), nhánh chú lần 5 (phiếu BD/VS), fixture 'khay'.

## Đường găng (30/11 đã qua — mốc mới đề xuất, chờ m12.276)
- **02/12:** WP-HYP2 + WP-P7T (Toàn) · WP-SO2 · coder WP-HDSD-ME + WP-UAT-ME bắt đầu · Toàn gửi tin chú Dũng (9 mặc định + 3 câu thiết bị), tin Phúc (TPCN, Giờ Vàng) · quyết m12.275.
- **03/12:** dữ liệu nền trên `.99` (Toàn + Lan) · chú Dũng chốt hộp/thùng, dung sai · WP-DR khôi phục thử · M3 nối 4 TPCN (V43).
- **03–04/12:** WP-ME2 mẻ PILOT đầu đi trọn tới tồn bán được + S02/S03.
- **05/12:** WP-NT2 tập huấn + nghiệm thu + chữ ký → go/no-go chạy thật xưởng.
- **05–07/12:** WP-48H + WP-NKB trước khi bật giữ hàng thật (V26 07/12); hết hypercare 07/12.
- Trượt: không có NCC/NL thật trước 03/12 tối ⇒ WP-ME2 lùi theo, nghiệm thu lùi theo; giữ hàng thật không bật khi chưa có mẻ + WP-NKB.

## Việc ngoài code
| Việc | Ai gỡ | Cần trước | Trạng thái |
|---|---|---|---|
| `go m12.242`; tên người trực 2 phía | Toàn, Phúc | 02/12 | chưa |
| 4 việc tay P7; cất khoá bằng chứng ngoài máy; quyền GitLab (pipeline tay, CI đêm) | Toàn | 02/12 | chưa (GitLab đã có `3d2042f14`) |
| Gửi tin chú Dũng `ra-soat/2026-12-01-tin-chudung.md`; tin mời tập huấn + nghiệm thu mới | Toàn | 02/12 | nháp |
| Gửi tin Phúc TPCN + Giờ Vàng; Phúc nối 4 TPCN (V43), ghim hợp đồng `a57a11f` (M3-131) | Toàn, Phúc | 03/12 | nháp / chưa |
| NCC + NL + bao bì thật có tại kho; nhập giá | Lan, chú Dũng | 03/12 | chưa thấy |
| Vị trí kho, ca, kích hoạt SKU, nội dung trang công khai, ghép máy Sang | Toàn | 03/12 | chưa thấy |
| Số hộp/thùng thật (6 hay 12), dung sai + kg min/max từng SKU, 9 mặc định theo mẻ | chú Dũng | trước lệnh đầu | chưa trả |
| Điện thoại Android có camera + Chrome (5 ca thiết bị) | Sang, Toàn | 05/12 | chưa |
| Buổi tập huấn + nghiệm thu, 3 chữ ký | Lan, chú Dũng, Khánh, Sang; ký Khánh/Toàn/chú Dũng | 05/12 | chưa |
| Cổng 80/HSTS, commit `deploy/edge-98`; ngoại lệ deploy contract M1–M2 | Anh Tuấn, phiên lead | sau 07/12 | chưa hẹn |
| Ghi nhận việc Toàn dùng tài khoản `dung.ptn` duyệt 8 phiếu TPCN 01/12 | Toàn | khi chốt nghiệm thu | chưa |
| SEC-11 xoay token Sheet; DIET-2, lô cũ m12.204 | Toàn; chú Dũng | sau 07/12 | hoãn |

## Kiểm chéo (01/12)
- Hạng mục < 90 có WP: H1–H5 → WP-ME2 (lên 75) + WP-NT2 (lên 90), H3/H2 cần thêm WP-HDSD-ME/WP-UAT-ME cho luồng mới · H6 → WP-NT2 (5 ca Android) · H7 hoãn · H8 → WP-ME2 (S02/S03), WP-48H, WP-NKB · H9 → WP-P7T, WP-DR · H10 → WP-HYP2, WP-DR, WP-NT2.
- Tệp nóng: WP-HDSD-ME (docs) và WP-UAT-ME (catalog/sổ UAT) không chung tệp, chạy cùng sóng được; WP-48H và WP-NKB cùng vùng Allocation ⇒ nối tiếp, không chung sóng; `.99` một lượt một lúc (WP-ME2 qua giao diện không chồng lượt deploy).
- Ước lượng: phần agent ~3,5–4,5 ngày-AI (HDSD 0,5 · UAT 1–1,5 · 48H 0,5–1 · NKB 1,5–2) trên 2 làn — vừa tới 07/12. Nút thắt vẫn là người: dữ liệu nền, mẻ xưởng, chú Dũng trả số, buổi nghiệm thu.

## Không kịp 30/11 + bản tối thiểu chạy được
- **Đã trễ 30/11:** chạy thật xưởng (0 mẻ), nghiệm thu, tập huấn, giám sát + trực. Lý do: dữ liệu nền và người thao tác chưa có; luồng theo mẻ đổi 01/12 nên HDSD/UAT phải làm lại.
- **Sau 07/12 (đã có quyết định):** MISA, in tem tại xưởng (D-m12-002/006/103) · SEC-11, cờ quên mật khẩu (D-m12-140) · quét image/SBOM/DAST (D-m12-090) · DIET-1/2/3 · icon PWA trace (D-m12-166, chờ logo).
- **Chưa có quyết định:** WAL/PITR (m12.277) · thử tải · cổng 80/HSTS · ngoại lệ deploy contract · CI đêm · principal SVC-M7 · WP28 bố cục, WP30 ảnh.
- **Bản tối thiểu chạy được (đề xuất 05/12):** M1–M2 Production `.99` (đã có) + 1 mẻ PILOT đi trọn tới tồn bán được + nghiệm thu có 3 chữ ký (hoặc GO có điều kiện) + giám sát và người trực; M3 chế độ quan sát (giữ hàng thật chỉ bật sau WP-48H/WP-NKB); in tem tay, MISA nhập tay; sao lưu đêm + ngoài máy + 1 lần khôi phục thử.
