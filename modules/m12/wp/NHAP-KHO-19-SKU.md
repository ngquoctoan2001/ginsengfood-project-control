# Nhập kho thật 19 SKU — dữ liệu và kịch bản thao tác đủ luồng trên `.99`

Lập 02/12/2026 · phiên m12 gốc · nguồn: DB `.99` chỉ đọc 02/12, repo ops-core `13f4f1867` (bản `.99` = `c8977cfe0`), seed `40_supplier_master_real.sql`,
`05d_production_shift_master.sql`, CSV `docs/software-specs/data/csv/` (skus, g1_recipe_headers, g1_recipe_lines), scout luồng màn hình 02/12.
Mục đích (Toàn 02/12): có tồn bán được thật cho cả 19 SKU để M3 thử bán trên ginsengfood.vn, đi trọn luồng vận hành từ nguồn nguyên liệu tới nhập kho.
Dữ liệu viết như dữ liệu thật (tên công ty, người, địa chỉ, số lô, lý do…), **không** chữ "mẫu/test/thử nghiệm". Trước khi công khai sẽ dọn theo §9.
Số tồn đích: theo tin Phúc 02/12 (§4); kg gạo/mẻ: 195 (Toàn 02/12).

## 1. Hiện trạng `.99` (02/12, chỉ đọc)
| Có sẵn | Chưa có (phải tạo) |
|---|---|
| 19 SKU sản xuất + 4 SKU TPCN; 19 công thức chạy thử `ACTIVE_OPERATIONAL` (chưa công thức nào duyệt chính thức ⇒ mọi mẻ là **mẻ chạy thử**) | 0 nhà cung cấp, 0 liên kết nhà cung cấp – vật tư |
| 121 nguyên liệu/vật tư (A1 32 · A2 19 · A3 5 · B1 19 · B2 38 · B3 8), 42 thương phẩm (hộp 4 gói, thùng 6 hộp) | 0 ca sản xuất |
| 2 kho: nguyên liệu `WH-20112026-000001`, thành phẩm `WH-20112026-000002` | 0 vị trí kho |
| 5 tài khoản: toan.nq, dung.ptn, khanh.nk, lan.vnm, sang.pv | vùng trồng + nguồn gốc sâm Savigin (tự trồng, có trong 19/19 công thức) |
| 8 lô TPCN 320 hộp (WP-TPCN) | kích hoạt bán 19 SKU |

## 2. Chặn và cạm bẫy phải xử lý trước
1. **CHẶN — ký FRM-08 (mua bao bì) của mẻ chạy thử.** Đề nghị bao bì nhập tay lưu dòng không có trạng thái ngưỡng, mà lúc ký FRM-08 hàm
   `ValidateEligibleThreshold` (`PackagingPurchaseFormPackagingRequirementGuards.cs:121-127`) đòi `PROCUREMENT_REQUIRED`/`APPROVED_EXCEPTION`
   ⇒ báo `G08-NO-SUPPRESSED`; không có phiếu nhập bao bì gắn đợt ⇒ **không mở được lệnh sản xuất**. Sửa nhỏ ở M12 (đặt ngưỡng
   `PROCUREMENT_REQUIRED` cho dòng đề nghị tay của đợt chạy thử) + 1 test đi tới phiếu nhập bao bì, rồi lên `.99` (cần lệnh Toàn).
   **02/12: đã sửa ở ops-core `e54df775f` (m12 gốc, chưa push, chưa lên `.99`)**: ca chuỗi PILOT 1 mẻ Testcontainers đạt tới lập lệnh "Mẻ 1".
   `main` xếp `5897cf589` (WP-48H, mức Nguy hiểm, verifier đang chấm) trước `e54df775f` ⇒ lên `.99` là kéo theo WP-48H: đợi verifier ĐẠT rồi xin
   Toàn lên một lượt. Vật tư bao bì phải có liên kết nhà cung cấp được duyệt (bước §3 liên kết 111 dòng), thiếu thì không ký được FRM-08.
   **02/12 trưa:** cổng Nguy hiểm WP-48H coi như qua (verifier 5/6, lỗi trung bình sửa ở `9e989c0ad`, còn cục bộ chờ Toàn cho push);
   origin/main `8cf0f424b` có WP-48H + WP-UI-ME. Từ `c8977cfe0` (.99) lên: 0 migration, 0 seed, nhưng `deploy/m12/compose.yml` đổi mặc định
   trần tổng `:-10080` mà `trien-khai.sh` không chép compose ⇒ muốn .99 giữ 7 ngày phải chép compose (kiểm băm) hoặc thêm
   `M12_ALLOCATION_MAX_TOTAL_HOLD_MINUTES=10080` vào `.env` — cả hai cần lời Toàn. m12 gốc đang trình Toàn lên một lượt.
   **HẾT CHẶN 02/12 11:43:** Toàn cho push + lên; `.99` chạy `9e989c0ad` (sửa mẻ chạy thử + nhãn/nút QTM/TPCN + WP-48H), compose mới đã chép
   (trần tổng 10080 = 7 ngày), không migration/seed, live/ready 200 (m12 gốc làm).
2. **Sâm Savigin tự trồng:** cần vùng trồng + nguồn gốc **đã xác minh** trước FRM-07 (yêu cầu thu hoạch); không mua ngoài.
3. **Đề nghị bao bì tay chỉ đưa B1 (film) và B2 (hộp, thùng)** — đưa B3 sẽ lệch SKU. **Thùng chọn "Mua"** (chọn "Không mua" vẫn bị cổng mở lệnh tính thiếu).
   Hai bẫy này hết sau khi `e54df775f` lên `.99` (hàng rào bỏ so SKU với B3, cổng 5b bỏ dòng thùng "Không mua") — **đã lên 02/12 11:43**;
   mẻ đầu vẫn làm như trên cho chắc, mẻ sau mới thử bỏ.
4. Tạo nhà cung cấp **luôn tạo kèm tài khoản cổng nhà cung cấp** (tên đăng nhập + mật khẩu ≥ 12 ký tự): Claude không gõ mật khẩu ⇒ Toàn tự gõ
   ô mật khẩu cho 10 nhà cung cấp. Mail liên hệ: đề xuất hộp thư thuộc tên miền công ty (§10 câu 2) để hệ thống không gửi thư ra ngoài.
5. Đăng nhập từng tài khoản (toan.nq, dung.ptn, khanh.nk, lan.vnm, sang.pv): Toàn tự đăng nhập; Claude làm hết khúc việc của tài khoản đó rồi
   mới nhờ đổi (§8).

- **Thùng 10 hộp (D-m12-174) — XONG 03/12 ~10:45–10:50 (toan.nq): 19/19 TI-*-CARTON = 10 hộp/thùng, sau bản f7b4c70c2 (chính sách vật tư tự về 180 thùng/mẻ).**
- **Mẫu in hộp/thùng — XONG 02/12 (toan.nq khai đủ 38 mã, 19/19 'Đủ GTIN'):** 19 SKU 'Thiếu mẫu in' ⇒ hộp/thùng in sẵn không nhận đạt được. toan.nq khai 'Mã mẫu in đã duyệt' cho TI-<SKU>-BOX và TI-<SKU>-CARTON (38 mã, dạng `DHM-<SKU>-BOX-R01`) ở `/admin/packaging/trade-items/<sku>` → 'Sửa cấu hình'. Film cấp 1 không cần.

## 3. Dữ liệu nền (làm một lần, tài khoản toan.nq trừ khi ghi khác)
**3.1 Ca sản xuất** (`/admin/production/shifts`) — theo seed `05d`:

| Mã | Tên | Giờ |
|---|---|---|
| CA_SANG | Ca sáng | 06:00–14:00 |
| CA_CHIEU | Ca chiều | 14:00–22:00 |
| CA_DEM | Ca đêm | 22:00–06:00 |
| CA_HANH_CHINH | Ca hành chính | 08:00–17:00 |

**3.2 Vị trí kho** (`/admin/master-data/warehouses` → "+ Thêm vị trí"):

| Kho | Vị trí |
|---|---|
| Nguyên liệu `WH-20112026-000001` | Khu tiếp nhận nguyên liệu · Kho khô nguyên liệu · Kho mát rau củ (2–8 °C) · Kho đông thủy hải sản & thịt (−18 °C) · Kho bao bì |
| Thành phẩm `WH-20112026-000002` | Khu nhập thành phẩm · Kệ thành phẩm A |

**3.3 Nhà cung cấp (10)** — bảng B phụ lục. Mã số thuế để trống (không bắt buộc, không bịa mã số thuế). Tên đăng nhập cổng: `ncc_<tên ngắn>`
(vd `ncc_dongbangxanh`), mail `ncc.<tên ngắn>@ginsengfood.vn`. **XONG 02/12 11:06**: `SUP-02122026-000001…000010` theo đúng thứ tự bảng B
(SUP_001 → …000001), đều Đang hoạt động + tài khoản cổng Đang hoạt động; địa chỉ theo phường/xã mới (Sa Đéc, Sơn Trà, Ba Vì, Đông Anh, Mộc Châu,
Quan Triều, 1 Bảo Lộc, Tây Thạnh, Từ Sơn, Đông Hải). Toàn tự gõ mật khẩu cổng.

**3.4 Liên kết nhà cung cấp – vật tư** (`/admin/master-data/suppliers/<id>/ingredients`, mỗi lần một vật tư): 54 nguyên liệu nhóm A mua ngoài
(bảng C) + 19 film B1 (SUP_009) + 38 hộp/thùng B2 (SUP_010) = **111 liên kết**. B3 (vật tư chung) chưa cần cho mẻ chạy thử.
**XONG 02/12 11:50: 110 liên kết** (đếm lại: nhóm A mua ngoài là 53, không phải 54; sâm tự trồng không cần nhà cung cấp) = 53 + 19 + 38, đều
Đang hoạt động, hiệu lực 02/12/2026, không yêu cầu bằng chứng; ĐVT theo đơn vị gốc (kg, lít cho Nước lọc/Nước dừa, g cho Hương sâm, gói/hộp/thùng
cho bao bì). Bí đỏ lần đầu chọn nhầm ĐVT "%" ⇒ đã Ngừng hợp đồng dòng đó và thêm lại đúng kg (dòng ngừng chỉ hiện khi bỏ lọc "đang dùng").
Mẹo ô chọn vật tư: tìm theo tên (không theo mã), kết quả xếp theo mã (B1 < B2 < ING) ⇒ tên trùng phần SKU thì nguyên liệu nằm cuối danh sách.

**3.5 Sâm Savigin:** vùng trồng "Vùng trồng sâm Savigin Măng Đen" (xã Đắk Long, huyện Kon Plông, tỉnh Kon Tum) — toan.nq tạo vùng; lan.vnm tạo
nguồn gốc, thêm bằng chứng (ảnh vườn, biên bản thu hoạch), gửi xác minh; khanh.nk "Xác nhận hợp lệ".

**3.6 Kích hoạt bán 19 SKU** (`/admin/sellable` → "Tạo kích hoạt", dung.ptn hoặc khanh.nk): trạng thái "Đã kích hoạt", mã duyệt owner
`QD-KH-0212-<mã SKU ngắn>`, mã bằng chứng `HS-CL-0212-<mã SKU ngắn>` (hồ sơ chất lượng lô đầu), người kiểm toán Khánh. Chỉ cần cho "bán được".

## 4. Kế hoạch sản xuất (Toàn 02/12: **195 kg gạo/mẻ**; tồn đích theo tin Phúc 02/12)
- Mỗi mẻ **195 kg gạo** (mẻ chuẩn của công thức) ⇒ đầu ra như thật **≈ 1.800 hộp/mẻ** (7.200 gói + gói lẻ lưu mẫu), ghi số thực tế dao động
  1.780–1.820 hộp ở FRM-18/19. SKU tồn đích > 1.800 chạy **kế hoạch 2 mẻ** (2 lệnh "Mẻ 1/2", "Mẻ 2/2" — thử luôn tính năng nhiều mẻ).
- Cân đối gói ở QTM: gói đạt = hộp × 4 + gói lẻ lưu mẫu (2) + mẫu KCS (4) + huỷ (0) ⇒ chênh = 0. Thùng = ⌊hộp ÷ 6⌋, hộp lẻ ghi ở FRM-30.
- Nhập kho FRM-22 **đủ số sản xuất**, tồn **bán được = đúng số đã nhập kho** (D-m12-183, thay phần khớp số của D-m12-171): không giữ
  nội bộ, không điều chỉnh giảm. Lý do (kiểm .99 03/12, A1): "Giữ hàng" chỉ giữ tối đa 24 giờ và bắt buộc gắn đơn hàng ngoài; "Ghi giảm"
  bắt buộc phiếu yêu cầu huỷ có bằng chứng, tức hồ sơ huỷ hàng giả. SKU Phúc cần số nhỏ (A3, B2, B5) vẫn hiện ≈ 1.800; muốn thử "sắp hết
  hàng" thì M3 dùng giữ hàng 24 giờ. Tồn đích chỉ còn dùng để chọn số mẻ.
- C9 tồn 0 ⇒ không sản xuất, vẫn kích hoạt bán để M3 thấy "hết hàng". Tổng **28 mẻ / 18 kế hoạch**.

| # | SKU | Tồn đích (hộp) | Số mẻ | Kg/mẻ | Nhập kho (≈) | Khớp tồn đích (bỏ theo D-m12-183: bán được = số nhập kho) |
|---|---|---|---|---|---|---|
| 1 | `A1/CS/DM/HS` Cháo Sâm – Diêm mạch & Hạt sen | 2.500 | 2 | 195 | 3.600 | nhập 3.600 → giữ/điều chỉnh xuống 2.500 |
| 2 | `A2/CS/BASA` Cháo Sâm – Cá Basa | 2.500 | 2 | 195 | 3.600 | nhập 3.600 → giữ/điều chỉnh xuống 2.500 |
| 3 | `A3/CS/LUON` Cháo Sâm – Lươn đồng | 120 | 1 | 195 | 1.800 | nhập 1.800 → giữ/điều chỉnh xuống 120 |
| 4 | `A4/CS/CUU` Cháo Sâm – Thịt cừu & Táo tàu | 2.500 | 2 | 195 | 3.600 | nhập 3.600 → giữ/điều chỉnh xuống 2.500 |
| 5 | `B1/CS/RM/ĐX` Cháo Sâm – Rau má & Đậu xanh | 2.500 | 2 | 195 | 3.600 | nhập 3.600 → giữ/điều chỉnh xuống 2.500 |
| 6 | `B2/CS/DHA` Cháo Sâm – DHA Não bộ | 11 | 1 | 195 | 1.800 | nhập 1.800 → giữ/điều chỉnh xuống 11 |
| 7 | `B3/CS/CACOM` Cháo Sâm – Cá cơm & Vừng | 2.500 | 2 | 195 | 3.600 | nhập 3.600 → giữ/điều chỉnh xuống 2.500 |
| 8 | `B4/CS/COLAGEN` Cháo Sâm – Thịt heo & Da heo | 2.500 | 2 | 195 | 3.600 | nhập 3.600 → giữ/điều chỉnh xuống 2.500 |
| 9 | `B5/CS/SINHLUC` Cháo Sâm – Hàu biển | 1 | 1 | 195 | 1.800 | nhập 1.800 → giữ/điều chỉnh xuống 1 |
| 10 | `B6/CS/GAAC` Cháo Sâm – Gà ác | 2.500 | 2 | 195 | 3.600 | nhập 3.600 → giữ/điều chỉnh xuống 2.500 |
| 11 | `C1/CS/BAONGU` Cháo Sâm – Bào ngư | 2.500 | 2 | 195 | 3.600 | nhập 3.600 → giữ/điều chỉnh xuống 2.500 |
| 12 | `C2/CS/DONGTRUNG` Cháo Sâm – Đông trùng hạ thảo | 2.000 | 2 | 195 | 3.600 | nhập 3.600 → giữ/điều chỉnh xuống 2.000 |
| 13 | `C3/CS/NAMDONGCO` Cháo Sâm – Nấm đông cô | 1.500 | 1 | 195 | 1.800 | nhập 1.800 → giữ/điều chỉnh xuống 1.500 |
| 14 | `C4/CS/CUABIEN` Cháo Sâm – Cua biển | 299 | 1 | 195 | 1.800 | nhập 1.800 → giữ/điều chỉnh xuống 299 |
| 15 | `C5/CS/CANGU` Cháo Sâm – Cá ngừ | 300 | 1 | 195 | 1.800 | nhập 1.800 → giữ/điều chỉnh xuống 300 |
| 16 | `C6/CS/TOM/RONGBIEN` Cháo Sâm – Tôm & Rong biển | 2.500 | 2 | 195 | 3.600 | nhập 3.600 → giữ/điều chỉnh xuống 2.500 |
| 17 | `C7/CS/THITGA` Cháo Sâm – Thịt gà | 500 | 1 | 195 | 1.800 | nhập 1.800 → giữ/điều chỉnh xuống 500 |
| 18 | `C8/CS/THITHEO` Cháo Sâm – Thịt heo | 499 | 1 | 195 | 1.800 | nhập 1.800 → giữ/điều chỉnh xuống 499 |
| 19 | `C9/CS/THITBO` Cháo Sâm – Thịt bò | 0 | 0 | 195 | 0 | không sản xuất (tồn 0 = hết hàng) |

**TPCN (WP-TPCN, phiếu điều chỉnh tăng có lý do, không qua sản xuất):** BOJOSAM 2.500 (2 lô hạn dùng khác nhau, xuất lô hạn gần trước) · NEUROSAM 80 (= 50 HSD 01/06/2028 + 30 HSD 01/09/2028, đang đúng) · POWERSAM 500 · BEAUTYSAM 300. Hiện mỗi mã 80 hộp (lô `…-THU-01/02`).

## 5. Mua nguyên liệu và bao bì
- **Nguyên liệu nhóm A:** bảng C phụ lục (nhà cung cấp, SKU dùng, lượng cần cho 19 mẻ, lượng mua dư 5%). Mỗi đợt MRP sinh FRM-06 riêng; phiếu
  nhận nguyên liệu lập **theo nhà cung cấp × đợt** (số lô NCC dạng `<mã NCC>-<ngày>-<số>`, HSD theo loại hàng: rau củ 5 ngày, thịt/cá đông
  6 tháng, hạt/khô 12 tháng, dược liệu khô 18 tháng).
- **Bao bì (đề nghị tay ở FRM-04, mỗi SKU 3 dòng):** film cấp 1 `B1-<SKU>-FILM` = gói đạt + 3% hao hụt; hộp `B2-<SKU>-BOX` = hộp + 2;
  thùng `B2-<SKU>-CARTON` = ⌈hộp ÷ 10⌉ + 1 (D-m12-174, 03/12: thùng 10 hộp; A1 đã mua 601 thùng theo ÷ 6 ⇒ dư ~240 thùng để tồn).
  Film mua của SUP_009, hộp và thùng của SUP_010, chọn "Mua".

## 6. Chuỗi thao tác một mẻ (26 bước — scout 02/12; T=toan.nq, D=dung.ptn, K=khanh.nk, L=lan.vnm, S=sang.pv)
| # | Việc | Màn | Làm | Ký |
|---|---|---|---|---|
| 1 | Kế hoạch theo mẻ (chạy thử, 1 mẻ, kg) | `/admin/demand-mrp-stock-alert` "Tạo nhu cầu" | D | — |
| 2 | FRM-01, FRM-02 (lịch mẻ: ngày + ca, "Đẩy lên MRP"), FRM-03 | `/admin/forms` | D | TN D |
| 3 | FRM-04 + **Đề nghị bao bì của đợt** (B1 + B2, trước khi ký FRM-04/05) | trong phiếu | D | TN D |
| 4 | FRM-05 "Cần mua bổ sung" → sinh nháp FRM-06/07/08 | `/admin/forms` | D | TN D |
| 5 | FRM-06 mua nguyên liệu (ngày cần hàng, SL duyệt, NCC từng dòng) | `/admin/forms` | D | TN D |
| 6 | FRM-07 yêu cầu thu hoạch sâm (vùng + lịch) | `/admin/forms` | D | TN D |
| 7 | FRM-08 mua bao bì (mỗi dòng "Mua" + NCC) — **chặn §2.1 tới khi sửa** | `/admin/forms/packaging-purchase-request/<id>` | D | TN D |
| 8 | Phiếu nhận nguyên liệu + tiếp nhận (vị trí, SL thực nhận, HSD; "Xác nhận hộ NCC") | `/admin/raw-material/intakes` | L | —  A1 xong 02/12 14:06 (26 lô chờ KCS); xác nhận hộ NCC phải có ảnh trước |
| 9 | Ký KCS lô → Đánh dấu sẵn sàng (cùng ngăn chi tiết lô) | `/admin/raw-material/lots` | K | — A1 xong 02/12 14:34 (26 lô sẵn sàng) |
| 10 | Từng dòng 'Xử lý KCS' → Chấp nhận (giá tự chốt); dòng không giá thì 'Nhập giá'; Đóng phiếu (ghi chú đóng ĐÈ ghi chú phiếu) | `/admin/raw-material/intakes/<id>` | L | — A1 xong 02/12 |
| 11 | FRM-09 (bằng chứng nhập nguyên liệu) | `/admin/forms` | D lập/gửi, K duyệt | TN D · QC K · KTK L |
| 12 | Phiếu nhập bao bì → nhận hàng đạt → chốt → nhận vào kho; FRM-10 | `/admin/raw-material/packaging-intakes` | D tạo; S quyết dòng (hộp/thùng: ảnh dòng + quét GTIN + mẫu in + 7/7) + nhập kho (không cần D chốt trước) — A1 xong 02/12 | TN D · QC K · KTK L |
| 13 | Lệnh sản xuất "Mẻ 1/1" + FRM-11 "Mở lệnh sản xuất" | `/admin/production/orders` | D | TN D |
| 14 | Phiếu kiểm tra thiết bị (khu vực → Đạt) | `/admin/forms` | S hoặc D | TN D |
| 15 | Lệnh công việc (sinh lô BATCH, 4 công đoạn) | `/admin/production/work-orders` | D | — |
| 16 | Yêu cầu cấp → FRM-12 → FRM-13 (chọn lô FEFO) | `/admin/material/requests` | S tạo, D duyệt | FRM-12 TN D · FRM-13 TN D + QC K |
| 17 | Xuất kho + FRM-14 (bằng chứng) | `/admin/material/issues` | L xuất; D tải, K duyệt | TN D |
| 18 | Nhận nguyên liệu tại xưởng | `/admin/material/receipts` | S | — |
| 19 | Sơ chế → Chế biến → Cấp đông → Sấy thăng hoa (+ QC sau sấy: ≥ 1 ảnh + 1 video) | `/admin/production/process-execution` | S/D ghi; D tải, K duyệt | TN D + QC K |
| 20 | Đóng gói cấp 1 (FRM-18), cấp 2 (FRM-19 + gói lẻ lưu mẫu), sinh QR | `/admin/packaging/jobs`, `/admin/printing/qr-registry` | S; D tải, K duyệt | TN D + QC K |
| 21 | Đóng thùng FRM-30 → tự sinh QTM | cùng | S | TN D + QC K |
| 22 | QTM (hoàn trả, phế phẩm, mẫu KCS, huỷ, "Đồng ý quyết toán"; cân đối = 0) | `/admin/forms` | D | TN D + KTK L |
| 23 | FRM-20 KCS thành phẩm → KQCT (sản lượng, cảm quan, độ ẩm, kết luận Đạt) | `/admin/forms` | D lập, K nhập chỉ tiêu + ảnh | TN D + QC K |
| 24 | Phát hành mẻ FRM-21 | `/admin/release/batches` | D lập/gửi, K duyệt | TN D + QA K |
| 25 | Nhập kho thành phẩm FRM-22 (kho TP, hộp) | `/admin/warehouse/receipts/new` | L lập; D tải, K duyệt | TN D · QC K · KTK L |
| 26 | Kiểm tồn bán được | `/admin/finished-goods-warehouse/stock`, `/admin/sellable` "Chạy kiểm tra" | L/D | — |

Tách người bắt buộc: KCS (kể cả KCS sau sấy) = K lập + gửi, D hoàn tất (D-m12-180, D đã có thêm R-QC-PROD + R-QC-RAW 03/12; chú duyệt luật docs/quy-tac/ky-kcs-hai-nguoi.md 03/12, `e205426ce`); người tải bằng chứng không tự duyệt; QA phát hành khác người lập yêu cầu; chỉ L nhập giá/đóng phiếu nguyên liệu và xuất kho;
chỉ T tạo nhà cung cấp; chỉ D tạo/chốt phiếu nhập bao bì, S quyết dòng + nhập kho; chỉ K ký KCS lô. Người lập được tự ký ô của mình.

## 7. Nội dung ghi như thật (thống nhất)
- Bằng chứng: ảnh cân, ảnh nhãn lô nhà cung cấp, ảnh khu sơ chế, video sấy thăng hoa 10–20 giây — dùng tệp ảnh/video thật của xưởng Toàn đưa;
  Claude chỉ tải tệp có sẵn, không bịa ảnh.
- **Nhắc (m12 gốc, P7 sóng 2):** khi tải ảnh bằng chứng ĐẦU TIÊN lên `.99` ở bất kỳ phiếu nào ⇒ nhắn m12 gốc (`local_d233361a…`) một dòng
  "phiếu nào, giờ" và dừng thao tác ~2 phút để m12 gốc khởi động lại API (`p7-kiem-sau.sh --thu-khoi-dong-lai`).
- Cảm quan KQCT: "Màu vàng kem đều, mùi sâm và gạo rang rõ, không mùi lạ; hoàn nguyên 3 phút đạt độ sệt". Độ ẩm ≤ 5%.
- Lý do chênh tiêu hao: "Hao hụt sơ chế rau củ (gọt vỏ, bỏ cuống) cao hơn định mức".

## 8. Thứ tự làm (gom theo tài khoản, sóng 4–5 SKU)
1. **T:** ca, vị trí kho, 10 nhà cung cấp (Toàn gõ mật khẩu cổng), 111 liên kết, vùng trồng sâm.
2. **L → K:** nguồn gốc sâm, bằng chứng, xác minh.
3. **(chờ sửa §2.1 lên `.99`)**
4. Mỗi sóng 4–5 SKU: **D** bước 1–7 → **L** bước 8 + D tạo phiếu bao bì → **S** quyết dòng bao bì, nhập kho bao bì → **K** KCS lô, sẵn sàng →
   **L** chấp nhận, giá, đóng phiếu → **D** chốt bao bì, lệnh sản xuất, FRM-11, lệnh công việc → S/D/K/L luân phiên bước 14–26.
5. Sóng 1 = **1 SKU đi trọn trước** (A1) để lộ hết chặn còn lại; sau đó 4 sóng × 4–5 SKU.
6. **A1 nhận thành phẩm vào kho (FRM-22) và tồn bán được đổi ⇒ nhắn phiên m12 gốc một dòng kèm giờ** (lần thử thật đầu của webhook `ops-core.inventory.inventory-available-changed.v1` M12 → M3, bật từ 09:33 03/12).
7. **Xong 19 SKU và M3 đã thấy tồn bán được ⇒ báo phiên m34 một dòng** (bên đó bật giữ hàng M3 theo D-m34-171 rồi đặt đơn thử trọn vòng).

## 9. Dữ liệu sinh ra (để dọn trước khi công khai)
10 nhà cung cấp + 10 tài khoản cổng, 111 liên kết, 1 vùng trồng + nguồn gốc, 19 kế hoạch + ~25 phiếu vận hành mỗi SKU, phiếu nhận nguyên liệu/bao bì,
lô nguyên liệu, 19 lệnh sản xuất + lô BATCH, QR, 19 phiếu nhập kho thành phẩm, kích hoạt bán 19 SKU, sổ kho. Ca và vị trí kho có thể giữ lại dùng
thật. Danh sách ID ghi ở nhật ký m12 từng ngày khi tạo.

## 10. Câu hỏi cho Toàn
1. ~~Tồn đích~~ đã có (tin Phúc 02/12). Chốt cách khớp số (m12.287) ở §4.
2. Mail liên hệ nhà cung cấp: đề xuất `ncc.<tên ngắn>@ginsengfood.vn` (thư không ra ngoài) — hay địa chỉ khác?
3. Duyệt sửa chặn §2.1 (code M12 nhỏ + lên `.99`).
4. ~~Ảnh bằng chứng~~ Toàn 02/12: lấy ảnh trong `Downloads\ingredients-pilot-19sku`. **Còn thiếu video** (bước 19 QC sau sấy ≥ 1 video).
5. Ước lượng: dữ liệu nền ~2–3 giờ (111 liên kết là phần dài); mỗi SKU ~26 bước, 5 lần đổi tài khoản ⇒ SKU đầu ~3–4 giờ, các sóng sau
   ~1,5–2 giờ/SKU ⇒ tổng ~30–40 giờ thao tác, chia nhiều ngày.

---

# Phụ lục — bảng dữ liệu (sinh tự động từ CSV repo + DB `.99`; 195 kg/mẻ, 28 mẻ / 18 SKU)

<!-- sinh tự động bởi gen_seed_md.py, kg gạo/mẻ mặc định = 195 -->

### A. 19 SKU sản xuất

| # | Mã SKU | Tên sản phẩm | Công thức | Gạo nền (kg) | Số dòng NL | Mã hộp (gói/hộp) | Mã thùng (hộp/thùng) |
|---|---|---|---|---|---|---|---|
| 1 | `A1/CS/DM/HS` | Cháo Sâm – Diêm mạch & Hạt sen | FML-A1-G1 G1 | 195 | 30 | TI-A1-BOX (4) | TI-A1-CARTON (6) |
| 2 | `A2/CS/BASA` | Cháo Sâm – Cá Basa | FML-A2-G1 G1 | 195 | 31 | TI-A2-BOX (4) | TI-A2-CARTON (6) |
| 3 | `A3/CS/LUON` | Cháo Sâm – Lươn đồng | FML-A3-G1 G1 | 195 | 29 | TI-A3-BOX (4) | TI-A3-CARTON (6) |
| 4 | `A4/CS/CUU` | Cháo Sâm – Thịt cừu & Táo tàu | FML-A4-G1 G1 | 195 | 31 | TI-A4-BOX (4) | TI-A4-CARTON (6) |
| 5 | `B1/CS/RM/ĐX` | Cháo Sâm – Rau má & Đậu xanh | FML-B1-G1 G1 | 195 | 26 | TI-B1-BOX (4) | TI-B1-CARTON (6) |
| 6 | `B2/CS/DHA` | Cháo Sâm – DHA Não bộ | FML-B2-G1 G1 | 195 | 31 | TI-B2-BOX (4) | TI-B2-CARTON (6) |
| 7 | `B3/CS/CACOM` | Cháo Sâm – Cá cơm & Vừng | FML-B3-G1 G1 | 195 | 30 | TI-B3-BOX (4) | TI-B3-CARTON (6) |
| 8 | `B4/CS/COLAGEN` | Cháo Sâm – Thịt heo & Da heo | FML-B4-G1 G1 | 195 | 30 | TI-B4-BOX (4) | TI-B4-CARTON (6) |
| 9 | `B5/CS/SINHLUC` | Cháo Sâm – Hàu biển | FML-B5-G1 G1 | 195 | 29 | TI-B5-BOX (4) | TI-B5-CARTON (6) |
| 10 | `B6/CS/GAAC` | Cháo Sâm – Gà ác | FML-B6-G1 G1 | 195 | 29 | TI-B6-BOX (4) | TI-B6-CARTON (6) |
| 11 | `C1/CS/BAONGU` | Cháo Sâm – Bào ngư | FML-C1-G1 G1 | 195 | 29 | TI-C1-BOX (4) | TI-C1-CARTON (6) |
| 12 | `C2/CS/DONGTRUNG` | Cháo Sâm – Đông trùng hạ thảo | FML-C2-G1 G1 | 195 | 27 | TI-C2-BOX (4) | TI-C2-CARTON (6) |
| 13 | `C3/CS/NAMDONGCO` | Cháo Sâm – Nấm đông cô | FML-C3-G1 G1 | 195 | 27 | TI-C3-BOX (4) | TI-C3-CARTON (6) |
| 14 | `C4/CS/CUABIEN` | Cháo Sâm – Cua biển | FML-C4-G1 G1 | 195 | 29 | TI-C4-BOX (4) | TI-C4-CARTON (6) |
| 15 | `C5/CS/CANGU` | Cháo Sâm – Cá ngừ | FML-C5-G1 G1 | 195 | 31 | TI-C5-BOX (4) | TI-C5-CARTON (6) |
| 16 | `C6/CS/TOM/RONGBIEN` | Cháo Sâm – Tôm & Rong biển | FML-C6-G1 G1 | 195 | 30 | TI-C6-BOX (4) | TI-C6-CARTON (6) |
| 17 | `C7/CS/THITGA` | Cháo Sâm – Thịt gà | FML-C7-G1 G1 | 195 | 29 | TI-C7-BOX (4) | TI-C7-CARTON (6) |
| 18 | `C8/CS/THITHEO` | Cháo Sâm – Thịt heo | FML-C8-G1 G1 | 195 | 29 | TI-C8-BOX (4) | TI-C8-CARTON (6) |
| 19 | `C9/CS/THITBO` | Cháo Sâm – Thịt bò | FML-C9-G1 G1 | 195 | 29 | TI-C9-BOX (4) | TI-C9-CARTON (6) |

### B. 10 nhà cung cấp

| Mã gợi ý | Tên nhà cung cấp | Người liên hệ | Địa chỉ | Tỉnh/thành | Nhóm hàng | Cung cấp |
|---|---|---|---|---|---|---|
| SUP_001 | Công ty TNHH Lương thực & Nông sản Đồng Bằng Xanh | Trần Văn Hoà | Khu công nghiệp Sa Đéc, Lô A12 | Đồng Tháp | GRAIN_SEED | Gạo, ngũ cốc, hạt và đậu |
| SUP_002 | Công ty TNHH Thủy sản Duyên Hải Miền Trung | Nguyễn Thị Bích Ngọc | Cảng cá Thọ Quang, Đường Vân Đồn | Đà Nẵng | SEAFOOD | Thủy hải sản (cá, tôm, cua, hàu, bào ngư, lươn) |
| SUP_003 | Công ty TNHH Thực phẩm Chăn nuôi Ba Vì Sạch | Lê Quang Đạt | Xã Tản Lĩnh, huyện Ba Vì | Hà Nội | RED_MEAT | Thịt gia súc: bò, heo, cừu, da heo, xương heo |
| SUP_004 | Hợp tác xã Gia cầm Sạch Đông Anh | Phạm Thị Hồng Vân | Xã Nguyên Khê, huyện Đông Anh | Hà Nội | POULTRY | Gia cầm và trứng: gà, gà ác, lòng trắng trứng |
| SUP_005 | Hợp tác xã Rau củ An toàn Mộc Châu | Vũ Đình Khoa | Tiểu khu Bó Bun, thị trấn Nông Trường Mộc Châu | Sơn La | VEGETABLE | Rau củ và gia vị tươi |
| SUP_006 | Công ty TNHH Dược liệu Việt Bắc | Hoàng Minh Tuấn | Cụm công nghiệp Sơn Cẩm, Lô C5 | Thái Nguyên | HERBAL | Dược liệu: bạch linh, hoài sơn, kỷ tử, táo tàu, quế chi, trần bì, đông trùng hạ thảo |
| SUP_007 | Công ty TNHH Nấm & Rong biển Bảo Lộc | Đặng Thu Trang | Phường Lộc Sơn, Đường Trần Phú | Lâm Đồng | MUSHROOM_SEAWEED | Nấm, rong biển và thảo mộc |
| SUP_008 | Công ty TNHH Gia vị & Phụ gia Thực phẩm Nam Việt | Bùi Thanh Sơn | Khu công nghiệp Tân Bình, Lô D7 | Hồ Chí Minh | SEASONING | Gia vị khô, phụ gia và nguyên liệu lỏng |
| SUP_009 | Công ty TNHH Bao bì Màng ghép Việt Thành Đạt | Ngô Hải Đăng | Khu công nghiệp VSIP, Lô 21-3 | Bắc Ninh | PACKAGING_FILM | Màng ghép phức hợp cấp 1 (B1) tiếp xúc trực tiếp thực phẩm |
| SUP_010 | Công ty TNHH Bao bì Giấy Carton Đông Hải Minh | Trịnh Thị Mai Lan | Khu công nghiệp Đình Vũ, Lô B9 | Hải Phòng | PACKAGING_PAPER | Hộp giấy, thùng carton (B2) và vật tư đóng gói dùng chung (B3) |

### C. Nguyên liệu nhóm A — nhà cung cấp và lượng mua cho 28 mẻ chạy thử / 18 SKU (195 kg gạo/mẻ; 10 SKU 2 mẻ, C9 không sản xuất, mua dư 5%)

| Mã NL | Tên | Nhóm | Nguồn | Nhà cung cấp | Dùng cho SKU | Cần (28 mẻ) | Mua | ĐVT |
|---|---|---|---|---|---|---|---|---|
| `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | A1 | PURCHASED | SUP_001 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 840.000 | 882.000 | kg |
| `ING_DIEM_MACH` | Diêm mạch | A1 | PURCHASED | SUP_001 | A1 | 136.500 | 143.326 | kg |
| `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | A2 | PURCHASED | SUP_001 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 5460.000 | 5733.000 | kg |
| `ING_HAT_SEN` | Hạt sen | A1 | PURCHASED | SUP_001 | A1 | 108.000 | 113.400 | kg |
| `ING_VUNG` | Vừng | A1 | PURCHASED | SUP_001 | B2, B3 | 18.000 | 18.901 | kg |
| `ING_BAO_NGU_HALIOTIS_SPP` | Bào ngư – Haliotis spp. | A1 | PURCHASED | SUP_002 | C1 | 31.000 | 32.551 | kg |
| `ING_CA_BASA` | Cá Basa | A1 | PURCHASED | SUP_002 | A2 | 44.000 | 46.200 | kg |
| `ING_CA_COM` | Cá cơm | A1 | PURCHASED | SUP_002 | B3 | 31.000 | 32.551 | kg |
| `ING_CA_HOI` | Cá hồi | A1 | PURCHASED | SUP_002 | B2 | 15.500 | 16.276 | kg |
| `ING_CA_NGU` | Cá ngừ | A1 | PURCHASED | SUP_002 | C5 | 15.500 | 16.276 | kg |
| `ING_CUA_BIEN` | Cua biển | A1 | PURCHASED | SUP_002 | C4 | 15.500 | 16.276 | kg |
| `ING_HAU_BIEN` | Hàu biển | A1 | PURCHASED | SUP_002 | B5 | 15.500 | 16.276 | kg |
| `ING_LUON_DONG` | Lươn đồng | A1 | PURCHASED | SUP_002 | A3 | 15.500 | 16.276 | kg |
| `ING_TOM` | Tôm | A1 | PURCHASED | SUP_002 | C6 | 31.000 | 32.551 | kg |
| `ING_DA_HEO` | Da heo | A1 | PURCHASED | SUP_003 | B4 | 10.000 | 10.500 | kg |
| `ING_THIT_CUU` | Thịt cừu | A1 | PURCHASED | SUP_003 | A4 | 31.000 | 32.551 | kg |
| `ING_THIT_HEO` | Thịt heo | A1 | PURCHASED | SUP_003 | C8 | 15.500 | 16.276 | kg |
| `ING_THIT_HEO_NAC` | Thịt heo nạc | A1 | PURCHASED | SUP_003 | B4 | 21.000 | 22.050 | kg |
| `ING_GA_AC` | Gà ác | A1 | PURCHASED | SUP_004 | B6 | 31.000 | 32.551 | kg |
| `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | A2 | PURCHASED | SUP_004 | A2, A3, A4, B2, B3, B4, B5, B6, C1, C4, C5, C6, C7, C8 | 447.300 | 469.666 | kg |
| `ING_THIT_GA` | Thịt gà | A1 | PURCHASED | SUP_004 | C7 | 15.500 | 16.276 | kg |
| `ING_XUONG_GA` | Xương gà | A2 | PURCHASED | SUP_004 *(bổ sung)* | A2, A3, A4, B2, B3, B4, B5, B6, C1, C4, C5, C6, C7, C8 | 1155.000 | 1212.750 | kg |
| `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | A2 | PURCHASED | SUP_005 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 924.000 | 970.200 | kg |
| `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | A2 | PURCHASED | SUP_005 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 575.100 | 603.855 | kg |
| `ING_CA_ROT` | Cà rốt | A2 | PURCHASED | SUP_005 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 2419.200 | 2540.161 | kg |
| `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | A2 | PURCHASED | SUP_005 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 1479.200 | 1553.161 | kg |
| `ING_GUNG_NUONG` | Gừng nướng | A1 | PURCHASED | SUP_005 | A1, A2, A3, A4, B1, B2, B3, B4, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 20.240 | 21.253 | kg |
| `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | A3 | PURCHASED | SUP_005 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 61.320 | 64.386 | kg |
| `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | A2 | PURCHASED | SUP_005 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 596.400 | 626.220 | kg |
| `ING_LA_DUA` | Lá dứa thơm tươi | A2 | PURCHASED | SUP_005 *(bổ sung)* | A1 | 1.000 | 1.050 | kg |
| `ING_LA_THOM` | Lá thơm | A2 | PURCHASED | SUP_005 | A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 34.320 | 36.037 | kg |
| `ING_MUOP` | Mướp | A2 | PURCHASED | SUP_005 *(bổ sung)* | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 1400.000 | 1470.000 | kg |
| `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | A2 | PURCHASED | SUP_005 | A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 32.500 | 34.125 | kg |
| `ING_TOI_NUONG` | Tỏi nướng | A2 | PURCHASED | SUP_005 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 20.160 | 21.168 | kg |
| `ING_BACH_LINH` | Bạch linh | A1 | PURCHASED | SUP_006 | A1, A2, C5 | 53.000 | 55.651 | kg |
| `ING_DONG_TRUNG_HA_THAO` | Đông trùng hạ thảo | A1 | PURCHASED | SUP_006 | C2 | 31.000 | 32.551 | kg |
| `ING_HOAI_SON` | Hoài sơn | A1 | PURCHASED | SUP_006 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 434.000 | 455.701 | kg |
| `ING_KY_TU` | Kỷ tử | A1 | PURCHASED | SUP_006 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 88.000 | 92.400 | kg |
| `ING_QUE_CHI` | Quế chi | A1 | PURCHASED | SUP_006 | A4 | 0.500 | 0.525 | kg |
| `ING_TAO_TAU` | Táo tàu | A1 | PURCHASED | SUP_006 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 188.400 | 197.821 | kg |
| `ING_TRAN_BI` | Trần bì | A1 | PURCHASED | SUP_006 | A2, B2, B5 | 2.000 | 2.100 | kg |
| `ING_NAM_DONG_CO` | Nấm đông cô | A1 | PURCHASED | SUP_007 | C3 | 15.500 | 16.276 | kg |
| `ING_NAM_HUONG` | Nấm hương khô | A2 | PURCHASED | SUP_007 *(bổ sung)* | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 196.000 | 205.800 | kg |
| `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | A2 | PURCHASED | SUP_007 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 518.000 | 543.900 | kg |
| `ING_RAU_MA` | Rau má | A1 | PURCHASED | SUP_007 | B1 | 31.000 | 32.551 | kg |
| `ING_RONG_BIEN` | Rong biển | A1 | PURCHASED | SUP_007 | C6 | 31.000 | 32.551 | kg |
| `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | A2 | PURCHASED | SUP_007 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 196.000 | 205.800 | kg |
| `ING_HUONG_SAM` | Hương sâm | A3 | PURCHASED | SUP_008 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 280.000 | 294.000 | g |
| `ING_MI_CHINH` | Mì chính | A3 | PURCHASED | SUP_008 | A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 49.400 | 51.870 | kg |
| `ING_MUOI_BIEN_RANG` | Muối biển rang | A3 | PURCHASED | SUP_008 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 359.520 | 377.496 | kg |
| `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | A2 | PURCHASED | SUP_008 | A1, A2, A3, A4, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 1514.900 | 1590.645 | lít |
| `ING_NUOC_LOC` | Nước lọc | A2 | PURCHASED | SUP_008 *(bổ sung)* | A1 | 1700.600 | 1785.630 | lít |
| `ING_TIEU_DEN_RANG` | Tiêu đen rang | A3 | PURCHASED | SUP_008 | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 36.300 | 38.116 | kg |
| `HRB_SAM_SAVIGIN` | Sâm Savigin | A1 | SELF_GROWN | tự trồng (vùng trồng nội bộ) | A1, A2, A3, A4, B1, B2, B3, B4, B5, B6, C1, C2, C3, C4, C5, C6, C7, C8 | 252.000 | 264.600 | kg |

Tổng: 54 nguyên liệu nhóm A dùng trong 19 công thức; thiếu nhà cung cấp: 0 .

### D. Bao bì nhóm B (theo SKU) — nhà cung cấp

| Mã vật tư | Tên | Nhóm | Nhà cung cấp |
|---|---|---|---|
| `B1-A1/CS/DM/HS-FILM` | Film cấp 1 - Cháo Sâm – Diêm mạch & Hạt sen | B1 | SUP_009 |
| `B1-A2/CS/BASA-FILM` | Film cấp 1 - Cháo Sâm – Cá Basa | B1 | SUP_009 |
| `B1-A3/CS/LUON-FILM` | Film cấp 1 - Cháo Sâm – Lươn đồng | B1 | SUP_009 |
| `B1-A4/CS/CUU-FILM` | Film cấp 1 - Cháo Sâm – Thịt cừu & Táo tàu | B1 | SUP_009 |
| `B1-B1/CS/RM/ĐX-FILM` | Film cấp 1 - Cháo Sâm – Rau má & Đậu xanh | B1 | SUP_009 |
| `B1-B2/CS/DHA-FILM` | Film cấp 1 - Cháo Sâm – DHA Não bộ | B1 | SUP_009 |
| `B1-B3/CS/CACOM-FILM` | Film cấp 1 - Cháo Sâm – Cá cơm & Vừng | B1 | SUP_009 |
| `B1-B4/CS/COLAGEN-FILM` | Film cấp 1 - Cháo Sâm – Thịt heo & Da heo | B1 | SUP_009 |
| `B1-B5/CS/SINHLUC-FILM` | Film cấp 1 - Cháo Sâm – Hàu biển | B1 | SUP_009 |
| `B1-B6/CS/GAAC-FILM` | Film cấp 1 - Cháo Sâm – Gà ác | B1 | SUP_009 |
| `B1-C1/CS/BAONGU-FILM` | Film cấp 1 - Cháo Sâm – Bào ngư | B1 | SUP_009 |
| `B1-C2/CS/DONGTRUNG-FILM` | Film cấp 1 - Cháo Sâm – Đông trùng hạ thảo | B1 | SUP_009 |
| `B1-C3/CS/NAMDONGCO-FILM` | Film cấp 1 - Cháo Sâm – Nấm đông cô | B1 | SUP_009 |
| `B1-C4/CS/CUABIEN-FILM` | Film cấp 1 - Cháo Sâm – Cua biển | B1 | SUP_009 |
| `B1-C5/CS/CANGU-FILM` | Film cấp 1 - Cháo Sâm – Cá ngừ | B1 | SUP_009 |
| `B1-C6/CS/TOM/RONGBIEN-FILM` | Film cấp 1 - Cháo Sâm – Tôm & Rong biển | B1 | SUP_009 |
| `B1-C7/CS/THITGA-FILM` | Film cấp 1 - Cháo Sâm – Thịt gà | B1 | SUP_009 |
| `B1-C8/CS/THITHEO-FILM` | Film cấp 1 - Cháo Sâm – Thịt heo | B1 | SUP_009 |
| `B1-C9/CS/THITBO-FILM` | Film cấp 1 - Cháo Sâm – Thịt bò | B1 | SUP_009 |
| `B2-A1/CS/DM/HS-BOX` | Hộp sản phẩm - Cháo Sâm – Diêm mạch & Hạt sen | B2 | SUP_010 |
| `B2-A1/CS/DM/HS-CARTON` | Thùng carton - Cháo Sâm – Diêm mạch & Hạt sen | B2 | SUP_010 |
| `B2-A2/CS/BASA-BOX` | Hộp sản phẩm - Cháo Sâm – Cá Basa | B2 | SUP_010 |
| `B2-A2/CS/BASA-CARTON` | Thùng carton - Cháo Sâm – Cá Basa | B2 | SUP_010 |
| `B2-A3/CS/LUON-BOX` | Hộp sản phẩm - Cháo Sâm – Lươn đồng | B2 | SUP_010 |
| `B2-A3/CS/LUON-CARTON` | Thùng carton - Cháo Sâm – Lươn đồng | B2 | SUP_010 |
| `B2-A4/CS/CUU-BOX` | Hộp sản phẩm - Cháo Sâm – Thịt cừu & Táo tàu | B2 | SUP_010 |
| `B2-A4/CS/CUU-CARTON` | Thùng carton - Cháo Sâm – Thịt cừu & Táo tàu | B2 | SUP_010 |
| `B2-B1/CS/RM/ĐX-BOX` | Hộp sản phẩm - Cháo Sâm – Rau má & Đậu xanh | B2 | SUP_010 |
| `B2-B1/CS/RM/ĐX-CARTON` | Thùng carton - Cháo Sâm – Rau má & Đậu xanh | B2 | SUP_010 |
| `B2-B2/CS/DHA-BOX` | Hộp sản phẩm - Cháo Sâm – DHA Não bộ | B2 | SUP_010 |
| `B2-B2/CS/DHA-CARTON` | Thùng carton - Cháo Sâm – DHA Não bộ | B2 | SUP_010 |
| `B2-B3/CS/CACOM-BOX` | Hộp sản phẩm - Cháo Sâm – Cá cơm & Vừng | B2 | SUP_010 |
| `B2-B3/CS/CACOM-CARTON` | Thùng carton - Cháo Sâm – Cá cơm & Vừng | B2 | SUP_010 |
| `B2-B4/CS/COLAGEN-BOX` | Hộp sản phẩm - Cháo Sâm – Thịt heo & Da heo | B2 | SUP_010 |
| `B2-B4/CS/COLAGEN-CARTON` | Thùng carton - Cháo Sâm – Thịt heo & Da heo | B2 | SUP_010 |
| `B2-B5/CS/SINHLUC-BOX` | Hộp sản phẩm - Cháo Sâm – Hàu biển | B2 | SUP_010 |
| `B2-B5/CS/SINHLUC-CARTON` | Thùng carton - Cháo Sâm – Hàu biển | B2 | SUP_010 |
| `B2-B6/CS/GAAC-BOX` | Hộp sản phẩm - Cháo Sâm – Gà ác | B2 | SUP_010 |
| `B2-B6/CS/GAAC-CARTON` | Thùng carton - Cháo Sâm – Gà ác | B2 | SUP_010 |
| `B2-C1/CS/BAONGU-BOX` | Hộp sản phẩm - Cháo Sâm – Bào ngư | B2 | SUP_010 |
| `B2-C1/CS/BAONGU-CARTON` | Thùng carton - Cháo Sâm – Bào ngư | B2 | SUP_010 |
| `B2-C2/CS/DONGTRUNG-BOX` | Hộp sản phẩm - Cháo Sâm – Đông trùng hạ thảo | B2 | SUP_010 |
| `B2-C2/CS/DONGTRUNG-CARTON` | Thùng carton - Cháo Sâm – Đông trùng hạ thảo | B2 | SUP_010 |
| `B2-C3/CS/NAMDONGCO-BOX` | Hộp sản phẩm - Cháo Sâm – Nấm đông cô | B2 | SUP_010 |
| `B2-C3/CS/NAMDONGCO-CARTON` | Thùng carton - Cháo Sâm – Nấm đông cô | B2 | SUP_010 |
| `B2-C4/CS/CUABIEN-BOX` | Hộp sản phẩm - Cháo Sâm – Cua biển | B2 | SUP_010 |
| `B2-C4/CS/CUABIEN-CARTON` | Thùng carton - Cháo Sâm – Cua biển | B2 | SUP_010 |
| `B2-C5/CS/CANGU-BOX` | Hộp sản phẩm - Cháo Sâm – Cá ngừ | B2 | SUP_010 |
| `B2-C5/CS/CANGU-CARTON` | Thùng carton - Cháo Sâm – Cá ngừ | B2 | SUP_010 |
| `B2-C6/CS/TOM/RONGBIEN-BOX` | Hộp sản phẩm - Cháo Sâm – Tôm & Rong biển | B2 | SUP_010 |
| `B2-C6/CS/TOM/RONGBIEN-CARTON` | Thùng carton - Cháo Sâm – Tôm & Rong biển | B2 | SUP_010 |
| `B2-C7/CS/THITGA-BOX` | Hộp sản phẩm - Cháo Sâm – Thịt gà | B2 | SUP_010 |
| `B2-C7/CS/THITGA-CARTON` | Thùng carton - Cháo Sâm – Thịt gà | B2 | SUP_010 |
| `B2-C8/CS/THITHEO-BOX` | Hộp sản phẩm - Cháo Sâm – Thịt heo | B2 | SUP_010 |
| `B2-C8/CS/THITHEO-CARTON` | Thùng carton - Cháo Sâm – Thịt heo | B2 | SUP_010 |
| `B2-C9/CS/THITBO-BOX` | Hộp sản phẩm - Cháo Sâm – Thịt bò | B2 | SUP_010 |
| `B2-C9/CS/THITBO-CARTON` | Thùng carton - Cháo Sâm – Thịt bò | B2 | SUP_010 |
| `B3-001` | Tem dùng chung | B3 | SUP_010 |
| `B3-002` | Tem kiểm soát nội bộ / QC / release | B3 | SUP_010 |
| `B3-003` | Băng keo đóng thùng | B3 | SUP_010 |
| `B3-004` | Mực in date/lot/HSD dùng chung | B3 | SUP_010 |
| `B3-005` | Ribbon/mực in mã vạch/QR | B3 | SUP_010 |
| `B3-006` | Decal/nhãn dùng chung | B3 | SUP_010 |
| `B3-007` | Dung môi vệ sinh máy in | B3 | SUP_010 |
| `B3-008` | Dao cắt/keo/vật tư phụ đóng gói khác | B3 | SUP_010 |

### E. Công thức từng SKU (lượng ở mẻ chuẩn = gạo nền; mẻ chạy thử nhân hệ số kg/gạo nền)


**A1/CS/DM/HS — Cháo Sâm – Diêm mạch & Hạt sen** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_DIEM_MACH` | Diêm mạch | 68.25 | 68.250 | kg |
| 3 | `ING_HAT_SEN` | Hạt sen | 54 | 54.000 | kg |
| 4 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 5 | `ING_BACH_LINH` | Bạch linh | 15 | 15.000 | kg |
| 6 | `ING_KY_TU` | Kỷ tử | 5 | 5.000 | kg |
| 7 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 8 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 9 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 10 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 11 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 12 | `ING_TAO_TAU` | Táo tàu | 28.8 | 28.800 | kg |
| 13 | `ING_CA_ROT` | Cà rốt | 80 | 80.000 | kg |
| 14 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 100 | 100.000 | kg |
| 15 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 16 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 17 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 18 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 7 | 7.000 | kg |
| 19 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 20 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 10.65 | 10.650 | kg |
| 21 | `ING_LA_DUA` | Lá dứa thơm tươi | 0.5 | 0.500 | kg |
| 22 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 23 | `ING_GUNG_NUONG` | Gừng nướng | 0.72 | 0.720 | kg |
| 24 | `ING_NUOC_LOC` | Nước lọc | 850.3 | 850.300 | lít |
| 25 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 70 | 70.000 | lít |
| 26 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 27 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 0.99 | 0.990 | kg |
| 28 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 29 | `ING_MI_CHINH` | Mì chính | 0 | 0.000 | kg |
| 30 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**A2/CS/BASA — Cháo Sâm – Cá Basa** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_CA_BASA` | Cá Basa | 22 | 22.000 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_BACH_LINH` | Bạch linh | 9 | 9.000 | kg |
| 5 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 6 | `ING_GUNG_NUONG` | Gừng nướng | 0.4 | 0.400 | kg |
| 7 | `ING_TRAN_BI` | Trần bì | 0.4 | 0.400 | kg |
| 8 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 9 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 10 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 11 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 12 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 13 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 14 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 15 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 16 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 17 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 18 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 19 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 20 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 21 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 22 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 23 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 24 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 25 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 26 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 27 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 28 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 29 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 30 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 31 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**A3/CS/LUON — Cháo Sâm – Lươn đồng** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_LUON_DONG` | Lươn đồng | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 5 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 6 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 7 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 8 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 9 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 10 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 11 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 15 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 16 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 17 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 18 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 19 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 20 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 21 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 22 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 23 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 24 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 25 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 26 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 27 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 28 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 29 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**A4/CS/CUU — Cháo Sâm – Thịt cừu & Táo tàu** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_THIT_CUU` | Thịt cừu | 15.5 | 15.500 | kg |
| 3 | `ING_TAO_TAU` | Táo tàu | 6 | 6.000 | kg |
| 4 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 5 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 6 | `ING_QUE_CHI` | Quế chi | 0.25 | 0.250 | kg |
| 7 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 8 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 9 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 10 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 11 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 12 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 13 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 14 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 15 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 16 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 17 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 18 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 19 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 20 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 21 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 22 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 23 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 24 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 25 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 26 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 27 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 28 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 29 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 30 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 31 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**B1/CS/RM/ĐX — Cháo Sâm – Rau má & Đậu xanh** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_RAU_MA` | Rau má | 15.5 | 15.500 | kg |
| 3 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 4 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 5 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 6 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 7 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 8 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 9 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 10 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 11 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 15 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 16 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 17 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 18 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 19 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 20 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 21 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 22 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 23 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 24 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 25 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 26 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**B2/CS/DHA — Cháo Sâm – DHA Não bộ** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_CA_HOI` | Cá hồi | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_VUNG` | Vừng | 6 | 6.000 | kg |
| 5 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 6 | `ING_TRAN_BI` | Trần bì | 0.4 | 0.400 | kg |
| 7 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 8 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 9 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 10 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 11 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 12 | `ING_GUNG_NUONG` | Gừng nướng | 0.4 | 0.400 | kg |
| 13 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 14 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 15 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 16 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 17 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 18 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 19 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 20 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 21 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 22 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 23 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 24 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 25 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 26 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 27 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 28 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 29 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 30 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 31 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**B3/CS/CACOM — Cháo Sâm – Cá cơm & Vừng** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_CA_COM` | Cá cơm | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_VUNG` | Vừng | 6 | 6.000 | kg |
| 5 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 6 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 7 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 8 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 9 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 10 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 11 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 12 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 13 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 14 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 15 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 16 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 17 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 18 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 19 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 20 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 21 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 22 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 23 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 24 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 25 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 26 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 27 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 28 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 29 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 30 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**B4/CS/COLAGEN — Cháo Sâm – Thịt heo & Da heo** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_THIT_HEO_NAC` | Thịt heo nạc | 10.5 | 10.500 | kg |
| 3 | `ING_DA_HEO` | Da heo | 5 | 5.000 | kg |
| 4 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 5 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 6 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 7 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 8 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 9 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 10 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 11 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 12 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 13 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 14 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 15 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 16 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 17 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 18 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 19 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 20 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 21 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 22 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 23 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 24 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 25 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 26 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 27 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 28 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 29 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 30 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**B5/CS/SINHLUC — Cháo Sâm – Hàu biển** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_HAU_BIEN` | Hàu biển | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 5 | `ING_TRAN_BI` | Trần bì | 0.8 | 0.800 | kg |
| 6 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 7 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 8 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 9 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 10 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 11 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 15 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 16 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 17 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 18 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 19 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 20 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 21 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 22 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 23 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 24 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 25 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 26 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 27 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 28 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 29 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**B6/CS/GAAC — Cháo Sâm – Gà ác** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_GA_AC` | Gà ác | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 5 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 6 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 7 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 8 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 9 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 10 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 11 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 15 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 16 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 17 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 18 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 19 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 20 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 21 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 22 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 23 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 24 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 25 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 26 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 27 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 28 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 29 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**C1/CS/BAONGU — Cháo Sâm – Bào ngư** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_BAO_NGU_HALIOTIS_SPP` | Bào ngư – Haliotis spp. | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 5 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 6 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 7 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 8 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 9 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 10 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 11 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 15 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 16 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 17 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 18 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 19 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 20 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 21 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 22 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 23 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 24 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 25 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 26 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 27 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 28 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 29 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**C2/CS/DONGTRUNG — Cháo Sâm – Đông trùng hạ thảo** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_DONG_TRUNG_HA_THAO` | Đông trùng hạ thảo | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 5 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 6 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 7 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 8 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 9 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 10 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 11 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 15 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 16 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 17 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 18 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 19 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 73.3 | 73.300 | lít |
| 20 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 21 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 22 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 23 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 24 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 25 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 26 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 27 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**C3/CS/NAMDONGCO — Cháo Sâm – Nấm đông cô** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_NAM_DONG_CO` | Nấm đông cô | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 5 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 6 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 7 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 8 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 9 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 10 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 11 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 15 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 16 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 17 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 18 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 19 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 73.3 | 73.300 | lít |
| 20 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 21 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 22 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 23 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 24 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 25 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 26 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 27 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**C4/CS/CUABIEN — Cháo Sâm – Cua biển** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_CUA_BIEN` | Cua biển | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 5 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 6 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 7 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 8 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 9 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 10 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 11 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 15 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 16 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 17 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 18 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 19 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 20 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 21 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 22 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 23 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 24 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 25 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 26 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 27 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 28 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 29 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**C5/CS/CANGU — Cháo Sâm – Cá ngừ** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_CA_NGU` | Cá ngừ | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_BACH_LINH` | Bạch linh | 5 | 5.000 | kg |
| 5 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 6 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 7 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 8 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 9 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 10 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 11 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 12 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 13 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 14 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 15 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 16 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 17 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 18 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 19 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 20 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 21 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 22 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 23 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 24 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 25 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 26 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 27 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 28 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 29 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 30 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 31 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**C6/CS/TOM/RONGBIEN — Cháo Sâm – Tôm & Rong biển** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_TOM` | Tôm | 15.5 | 15.500 | kg |
| 3 | `ING_RONG_BIEN` | Rong biển | 15.5 | 15.500 | kg |
| 4 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 5 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 6 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 7 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 8 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 9 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 10 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 11 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 12 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 13 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 14 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 15 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 16 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 17 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 18 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 19 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 20 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 21 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 22 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 23 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 24 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 25 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 26 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 27 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 28 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 29 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 30 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**C7/CS/THITGA — Cháo Sâm – Thịt gà** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_THIT_GA` | Thịt gà | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 5 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 6 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 7 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 8 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 9 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 10 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 11 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 15 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 16 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 17 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 18 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 19 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 20 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 21 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 22 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 23 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 24 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 25 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 26 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 27 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 28 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 29 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**C8/CS/THITHEO — Cháo Sâm – Thịt heo** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_THIT_HEO` | Thịt heo | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 5 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 6 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 7 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 8 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 9 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 10 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 11 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 15 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 16 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 17 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 18 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 19 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 20 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 21 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 22 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 23 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 24 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 25 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 26 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 27 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 28 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 29 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |

**C9/CS/THITBO — Cháo Sâm – Thịt bò** (gạo nền 195 kg; mẻ 195 kg ⇒ hệ số 1.0000)

| # | Mã NL | Tên | Mẻ chuẩn | Mẻ chạy thử | ĐVT |
|---|---|---|---|---|---|
| 1 | `HRB_SAM_SAVIGIN` | Sâm Savigin | 9 | 9.000 | kg |
| 2 | `ING_THIT_BO` | Thịt bò | 15.5 | 15.500 | kg |
| 3 | `ING_HOAI_SON` | Hoài sơn | 15.5 | 15.500 | kg |
| 4 | `ING_KY_TU` | Kỷ tử | 3 | 3.000 | kg |
| 5 | `ING_GAO` | Gạo (lúa – tôm, rửa sạch) | 195 | 195.000 | kg |
| 6 | `ING_CA_ROT` | Cà rốt | 35 | 35.000 | kg |
| 7 | `ING_BI_DO_THAI_HAT_LUU` | Bí đỏ thái hạt lựu | 33 | 33.000 | kg |
| 8 | `ING_DAU_XANH_KHONG_VO` | Đậu xanh không vỏ | 29.5 | 29.500 | kg |
| 9 | `ING_NAM_KIM_CHAM_CAT_KHUC_20_30_MM` | Nấm kim châm cắt khúc 20–30 mm | 18.5 | 18.500 | kg |
| 10 | `ING_GUNG_NUONG` | Gừng nướng | 0.8 | 0.800 | kg |
| 11 | `ING_TAO_TAU` | Táo tàu | 4.4 | 4.400 | kg |
| 12 | `ING_CA_ROT` | Cà rốt | 49.2 | 49.200 | kg |
| 13 | `ING_CU_CAI_TRANG_THAI_KHUC` | Củ cải trắng thái khúc | 49.2 | 49.200 | kg |
| 14 | `ING_RONG_BIEN_KOMBU_WAKAME` | Rong biển kombu / wakame | 7 | 7.000 | kg |
| 15 | `ING_NAM_HUONG` | Nấm hương khô | 7 | 7.000 | kg |
| 16 | `ING_HANH_TAY_CHE_4` | Hành tây chẻ 4 | 21.3 | 21.300 | kg |
| 17 | `ING_CAN_TAY_THAI_NHUYEN` | Cần tây thái nhuyễn | 21.3 | 21.300 | kg |
| 18 | `ING_LA_THOM` | Lá thơm | 1.32 | 1.320 | kg |
| 19 | `ING_NUOC_DUA_NGUYEN_CHAT` | Nước dừa nguyên chất | 55 | 55.000 | lít |
| 20 | `ING_LONG_TRANG_TRUNG` | Lòng trắng trứng | 21.3 | 21.300 | kg |
| 21 | `ING_XUONG_GA` | Xương gà | 55 | 55.000 | kg |
| 22 | `ING_MUOP` | Mướp | 50 | 50.000 | kg |
| 23 | `ING_MUOI_BIEN_RANG` | Muối biển rang | 12.84 | 12.840 | kg |
| 24 | `ING_TIEU_DEN_RANG` | Tiêu đen rang | 1.32 | 1.320 | kg |
| 25 | `ING_TOI_NUONG` | Tỏi nướng | 0.72 | 0.720 | kg |
| 26 | `ING_HANH_LA_THAI_KHUC` | Hành lá thái khúc | 2.19 | 2.190 | kg |
| 27 | `ING_RE_CAN_TAY_THAI_NHUYEN` | Rễ cần tây thái nhuyễn | 1.25 | 1.250 | kg |
| 28 | `ING_MI_CHINH` | Mì chính | 1.9 | 1.900 | kg |
| 29 | `ING_HUONG_SAM` | Hương sâm | 10 | 10.000 | g |
