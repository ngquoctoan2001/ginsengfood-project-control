# Tổng hợp việc còn lại · 02/12/2026 · ĐÃ CHỐT 08:24

Phiên m34 soạn. Nguồn: xem trực tiếp trang quản trị trên .99 lúc 08:0x (Toàn đăng nhập trong khung trình duyệt của app), đọc chỉ đọc dữ liệu .99, sổ m8/m12/m34 và mã repo bán hàng (`dev` = `01fbf078b`). Không bấm gửi thao tác nào làm đổi đơn.

**Toàn chốt 02/12 08:24:** m34.170–173 theo đề xuất · m34.174 sao lưu M3 kéo về **máy Phúc**, Phúc làm · m34.175 theo quyết định vừa chốt ở phiên m12 (D-m12-168: lưới an toàn 7 ngày). Ghi D-m34-163…168.

## Tóm tắt nhanh

| Việc | Tình hình | Ai làm tiếp |
|---|---|---|
| V15 hàng chờ nhân viên | Hàng chờ chạy đúng: 4 đơn thử 606–609 nằm đúng lý do, nút bấm hiện đủ. Đơn 611 (khách bấm 1) nằm ở "Ngoại lệ cần rà soát" vì 19 sản phẩm thiếu dữ liệu đồng bộ kho; bản sửa V52 đã trên `dev`, chờ Phúc lên máy. Tiêu đề mục hàng chờ sẽ sửa (D-m34-163) | Toàn + Phúc gán quyền cho nhau, Toàn bấm thử (mục 1.4); Phúc lên .99; m34 sửa tiêu đề |
| V17 → V20 bộ tình huống + ký hợp đồng | Chỉ chờ lượt .99 của Phúc và quyền hàng chờ. E04, E09 ghi "không áp dụng cho bản tối thiểu" (D-m34-164) | Sau lượt .99: Toàn nửa buổi đặt đơn + ký |
| V23 thử màn quản trị IVR | Hướng dẫn từng màn ở mục 3. Toàn thiếu 3 quyền IVR | Phúc gán quyền; Toàn làm theo mục 3 |
| V16 phiếu nghiệm thu | Chạy ngay phần chạy được 03/12, phần còn lại sau lượt .99 (D-m34-165) | m34 sửa phiếu 03/12 sáng; Toàn chạy |
| V14 người trực hàng chờ | Toàn + Phúc, gán chéo | Toàn ↔ Phúc |
| V43 4 thực phẩm chức năng | Kho M12 đã nạp; Phúc đã làm phần mã; kẹt ở AI M4 chỉ chịu đúng 19 sản phẩm (V65, Tài). Giá theo giá web cũ (D-m34-166) | Tài sửa V65, rồi Phúc làm tiếp |
| V39 sao lưu | Máy Toàn có M1–M2. M3 sẽ kéo về **máy Phúc** mỗi đêm (D-m34-167) | Phúc (tin ở mục 9) |
| V64 trần giữ hàng | Phiên m12 đã chốt lưới an toàn 7 ngày và lập kế hoạch WP-48H; phía M3 có 6 việc cho Phúc (V31) | m12 code M12; Phúc làm M3; m12 báo chú Dũng |

Việc gửi đi: **một tin cho Phúc** (mục 9, gồm cả V14, V15, V16, V31, V39). Tin Anh Tuấn để sau, không gấp. Tin chú Dũng do phiên m12 gửi kèm tin chú của m12.

---

## 1. V15 — Vì sao đơn rơi vào hàng chờ nhân viên, giao diện đã đúng chưa

### 1.1 Hàng chờ nhân viên nằm ở đâu
Quản trị → **Vận hành bán hàng → Quản trị đơn hàng** → kéo xuống mục **"Đơn đang giữ chờ gọi lại (khách không nghe máy)"** (sẽ đổi tên cho đúng nghĩa, D-m34-163). Đơn nào có nhãn **"Chờ nhân viên"** là đơn đang chờ người quyết.

### 1.2 Năm đơn thử hôm qua đi đâu, vì sao

| Đơn | Đặt lúc (01/12) | Chuyện gì xảy ra | Nằm ở đâu | Đúng thiết kế? |
|---|---|---|---|---|
| **606** | 10:57 | Tổng đài giả lập gọi 3 lần, khách "không nghe máy" | Hàng chờ, lý do "Khách không bắt máy… (tính vào khách)" | **Đúng.** Luật gọi mới: không nghe hết lượt thì chờ nhân viên gọi tay, không tự huỷ |
| **607** | 13:43 | M8 từ chối nhận việc gọi vì một lỗi nối dây bên M8 (chế độ gọi thật nội bộ thiếu bộ dựng giọng). m8 đã sửa lúc 15:20 | Hàng chờ, lý do "Tổng đài không nhận việc gọi… (lỗi kỹ thuật, không tính vào khách)" | **Đúng.** M8 không nhận thì M3 đưa đơn cho nhân viên ngay, không bắt khách chịu lỗi |
| **608** | 13:50 | Như 607 | Như 607 | **Đúng** |
| **609** | 15:27 | M8 đã sửa nên nhận việc, nhưng cuộc gọi dừng trước khi quay số vì máy tổng đài .64 chưa nhận đủ tệp giọng đọc (đồng bộ xong 15:39). Hết khung giờ mà chưa gọi được | Hàng chờ, lý do "Hết hạn cửa sổ xác nhận mà tổng đài chưa gọi được khách hoặc mọi cuộc gọi đều lỗi kỹ thuật" | **Đúng** |
| **611** | 16:15 | Gọi thật tới số thử, **khách bấm 1**. M3 kiểm hàng trước khi xác nhận nhưng 19 sản phẩm chưa có "dữ liệu đồng bộ kho" (chỉ 5 sản phẩm mẫu `DEMO` có), nên không dám tự xác nhận | **Không** ở hàng chờ: nằm ở Quản trị IVR → **"Ngoại lệ cần rà soát"**; trang đơn vẫn "Chờ xác nhận", khung IVR ghi "Đang gọi" | **Chưa ổn.** Bản đang chạy trên .99 để đơn đứng 48 giờ không ai bấm được. Bản sửa **V52** (đã lên `dev` 01/12 17:3x) đưa đơn kiểu này vào hàng chờ ngay; **V49** (Phúc) bổ sung dữ liệu kho để bấm 1 là tự xác nhận |

Tóm lại: 4 đơn vào hàng chờ là **đúng luật**; chỉ đơn 611 là chỗ hở, đã có bản sửa chờ lên máy.

### 1.3 Giao diện hàng chờ đã đúng chưa (xem lúc 08:0x)
**Đúng:**
- 4 dòng 606–609 hiện đủ: nhãn "Chờ nhân viên", lý do giữ, đã chờ bao lâu (16–20 giờ), số lần đã gọi, "Không tự hủy".
- Mỗi dòng có 3 nút bấm được: **Gọi lại bằng IVR**, **Xác nhận**, **Không xác nhận**.
- Bấm "Xác nhận" mở hộp hỏi lý do (bắt buộc, tối đa 500 ký tự), nói rõ hậu quả. Tôi đã bấm "Đóng", không gửi.

**Chưa đúng / chưa kiểm:**
1. **Chưa ai bấm gửi thật**, nên chưa biết máy chủ có cho tài khoản Toàn làm không. Quyền cần là `ORDER.IVR_HOLD.STAFF_OVERRIDE` (V14).
2. **Tiêu đề mục gây hiểu nhầm** ("khách không nghe máy" nhưng chứa cả đơn lỗi kỹ thuật) → m34 sửa (D-m34-163, V67).
3. **Không ai biết có đơn đang chờ:** 4 đơn nằm 16–20 giờ không có thông báo → cảnh báo qua email (V54) + người trực (V14).
4. **Đơn 611:** không có nút, khung IVR ghi "Đang gọi". V52 sửa cho đơn mới; đơn 611 tự vào hàng chờ lúc 16:20 ngày 03/12.

### 1.4 Kế hoạch khắc phục V15

| Bước | Ai | Khi | Xong là |
|---|---|---|---|
| 1. Gán quyền hàng chờ cho nhau (mục 5) | Toàn + Phúc | hôm nay | bấm nút trong hàng chờ không bị từ chối |
| 2. Bấm thử trên 4 đơn thử: **606 Xác nhận** (lý do "đơn thử, đã gọi tay"), **607 Gọi lại bằng IVR** (M8 đã sửa, xem tổng đài gọi lại thật), **608 Không xác nhận** (lý do "đơn thử"), **609** để nguyên làm mẫu | Toàn (m34 đọc lại kết quả) | sau bước 1 | 606 → "Đã xác nhận"; 607 → M8 gọi lại; 608 → "Đã huỷ"; ghi NT-99 ô C2 |
| 3. Phúc lên .99 bản `dev` mới (V52) + dữ liệu kho cho 19 sản phẩm (V49) | Phúc | 02–03/12 | m34 đọc lại cờ |
| 4. Đặt lại 1 đơn số thử, bấm 1 | Toàn + m8 | sau bước 3 | đơn tự "Đã xác nhận"; còn thiếu dữ liệu kho thì vào hàng chờ ngay |
| 5. Sửa tiêu đề mục hàng chờ (V67) + cảnh báo email (V54) | m34 (báo Phúc) | 03–04/12 | tiêu đề đúng; có email khi có đơn chờ |

**m34.170 — ĐÃ CHỐT (D-m34-163):** đổi tiêu đề thành chữ đúng nghĩa (ví dụ "Đơn chờ nhân viên hoặc chờ gọi lại"), m34 làm, báo Phúc trước.

---

## 2. V17 → V20 — Bộ tình huống nối M3 → M8 rồi ký hợp đồng

### 2.1 Còn chờ gì
Chỉ chờ **lượt lên .99 của Phúc** (V52 + V49) và **quyền hàng chờ** (V14). Phía M8 đã sẵn sàng (M8 trên .99 `769b28a0`, lịch gọi bật thường trực theo D-m8-183). m8 hẹn lượt bấm 1 với người giữ số MobiFone ngày 02/12.

### 2.2 Bộ E01–E10

| Ca | Nói dễ hiểu | Kết quả gần nhất | Lượt này |
|---|---|---|---|
| E01 | Kẻ lạ gọi API không có khoá / khoá rác / sai nguồn thì bị chặn | ĐẠT 14/11 | Chạy lại (m8) |
| E02 | Một đơn, khách bấm 1 → đơn xác nhận | ĐẠT 14/11 bằng script, luật cũ | **Toàn đặt đơn thật trên web, ký** |
| E03 | Hai đơn: một bấm 1, một bấm 0 → xác nhận / huỷ | ĐẠT 14/11 bằng script, luật cũ | **Toàn đặt, ký** |
| E04 | Gửi lại việc gọi cùng một mã thì không gọi trùng | Chưa chạy được | **Không áp dụng cho bản tối thiểu** (D-m34-164) |
| E05 | Kết quả gọi bị từ chối tạm rồi gửi lại vẫn vào đơn đúng một lần | ĐẠT 14/11 | Chạy lại (m8) |
| E06 | Thu hồi việc gọi trước khi gọi; đơn đổi trước khi có kết quả | ĐẠT 14/11 | Chạy lại (m8) |
| E07 | Ba vai trò đăng nhập quản trị M3 xem đúng phần của mình | ĐẠT 17/11 | Không (thuộc V23) |
| E08 | Màn giám sát IVR thấy lỗi giả rồi hồi phục | ĐẠT 17/11 | Không (thuộc V23) |
| E09 | Dừng gửi, chuyển máy, quay lui | Chưa chạy được | **Không áp dụng cho bản tối thiểu** (D-m34-164) |
| E10 | Dọn dẹp và biên nhận cuối buổi | ĐẠT 14/11 | Chạy lại |
| + | Không nghe → hàng chờ; sai phím; nhân viên bấm "Gọi lại bằng IVR" | 606 ĐẠT 01/12; còn lại chưa chạy | Toàn đặt |

### 2.3 Cách triển khai (một buổi sáng sau lượt .99)
1. **Chuẩn bị (m34 + m8, 15 phút):** m34 đọc lại cờ .99; m8 xác nhận lịch gọi bật, số thử sẵn.
2. **Toàn đặt đơn trên web (khoảng 1 giờ):** E02 (1 đơn bấm 1), E03 (2 đơn: bấm 1 và bấm 0), 1 đơn không nghe, 1 đơn sai phím; trong hàng chờ bấm "Gọi lại bằng IVR" cho đơn không nghe.
3. **m8 chạy các ca kỹ thuật (song song):** E01, E05, E06, E10.
4. **Ký:** Toàn ký ô E02/E03 trong bảng ký của m8 (`modules/m8/wp/huong-dan-bac-90-noi-m3.md`).
5. **V20 ký hợp đồng (1 giờ):** m34 soạn biên bản (hai mã băm hợp đồng khớp hai phía + ca đạt + E04/E09 không áp dụng) → Toàn ký phía M3 → m8 đổi hợp đồng từ "nháp" sang "đã duyệt".

Lịch: lượt .99 02–03/12 → buổi chạy E sáng 04/12 → ký hợp đồng 04–05/12 (hạn V20 05/12).

---

## 3. V23 — Hướng dẫn tự thử màn quản trị IVR

**Trước khi thử:** Phúc gán thêm cho Toàn 3 quyền: `IVR.DANGER` (nút điều khiển an toàn), `IVR.AUDIT` (xem nhật ký), `IVR.EXPORT` (xuất báo cáo, tải bảng cước). Không có 3 quyền này vẫn xem được hầu hết các màn.

Vào **Quản trị → Quản trị IVR**. Mỗi bước ghi Đ (đạt) / K (không đạt, chụp màn hình + giờ):

| # | Màn | Làm gì | Mong đợi |
|---|---|---|---|
| 1 | Tổng quan IVR | mở | hiện số liệu, không lỗi 403/500 |
| 2 | Danh sách xác nhận | tìm đơn 611 hoặc 606, bấm vào | thấy từng lượt gọi, phím khách bấm, giọng đã dùng, kết quả gửi về M3 |
| 3 | Giám sát hệ thống | mở, xem "Tình trạng tổng thể" và 18 mục | hiện trạng thái; 3 mục "Mất mẫu đo" (Sao lưu, Nhật ký xoá dữ liệu, Khôi phục chứng thực) là đúng hiện trạng, ghi lại |
| 4 | (cùng màn) Điều khiển an toàn | **chỉ xem**, đừng bấm khi m8 đang gọi thật | thấy 3 nút: Tạm dừng hàng đợi, Cắt tất cả cuộc đang diễn ra, Ngừng cuộc gọi mới. Thiếu `IVR.DANGER` thì máy báo "chưa được cấp quyền". Màn này **cố ý không có** nút mở lại hàng đợi |
| 5 | (chỉ khi hẹn với m8) Thử "Tạm dừng hàng đợi" | báo phiên m8 trước, bấm, rồi nhờ m8 mở lại | trạng thái hàng đợi đổi; m8 xác nhận bên M8 dừng nhận việc |
| 6 | Kênh gọi | mở | danh sách kênh/số gọi ra |
| 7 | Ngoại lệ cần rà soát | mở, bấm biểu tượng mắt ở đơn 611 | thấy lý do "M3 yêu cầu rà soát"; rà soát ở đây chỉ ghi nhận, không đổi đơn |
| 8 | Báo cáo xác nhận → thẻ Tổng hợp, Theo thời gian, Phân nhóm, Chất lượng nghe, **Cước gọi** | đổi khoảng ngày 01/12–02/12 | có số các cuộc 610/611; thẻ Cước gọi hiện số phút/tiền (hoặc 0); nút xuất cần `IVR.EXPORT` |
| 9 | Cấu hình đang áp dụng | mở | thấy luật gọi 24/7 và Giờ Vàng đang dùng |
| 10 | Luật gọi | mở danh sách, mở bản đang ACTIVE | đúng 2 bảng luật soạn 28/11 (24/7 3 cuộc, Giờ Vàng 2 cuộc) |
| 11 | Điều kiện gửi đơn | mở | hiện cấu hình; đang TẮT (đúng, chưa bật trước khi có verifier) |
| 12 | Giọng đọc | chọn miền Nam, bấm **Nghe thử** | nghe được giọng; thấy bản đang kích hoạt; **không** bấm Kích hoạt bản nháp khi chưa nói với m8 |
| 13 | Cụm tên địa bàn | mở, tìm "Chánh Hưng" | thấy cụm tên đã dựng giọng |
| 14 | Tỉnh–Vùng | mở | danh sách tỉnh, không lỗi 502 (lỗi cũ đã sửa 27/11) |

Ghi kết quả vào NT-99 mục D (D1 = các màn mở được, D2 = Cước gọi, D3 = Giọng đọc/Trần/Luật gọi). Khoảng 30–40 phút.

---

## 4. V16 — Phiếu nghiệm thu NT-99

**ĐÃ CHỐT (D-m34-165):** chạy ngay phần chạy được (03/12, khoảng 2 giờ) trên bản hiện tại; phần còn lại chạy lại sau lượt .99 (khoảng 1 giờ). m34 sửa phiếu cho bản tối thiểu 08/12 sáng 03/12 (bỏ chữ "30/11", thêm ô đăng nhập khách + tra cứu đơn V61, khách mới/Silver/Gold V62, ghi M8 nay gọi thật số thử).

| Phần | Chạy ngày 03/12 trên bản hiện tại | Chờ |
|---|---|---|
| A Chuẩn bị | A1 (trang sống), A3 (chỉ 19 sản phẩm), A5 (quyền của Toàn), A6 (phí giao nội bộ: TP HCM có) | A4 tài khoản mẫu khoá → Phúc; A6 Vĩnh Long/Cần Thơ → Phúc (V50) |
| B Khách đặt COD | B1–B5 (đặt COD, OTP email), B6 VNPAY sandbox, B7 báo phí hãng | B8 Giờ Vàng nhận COD → lượt .99 |
| C Nhân viên xử lý | C1 xem đơn, C2 hàng chờ (đơn 606), C3 huỷ tay, C4 vận đơn tay, C5 COD đã giao | C2 nhánh "bấm 1 → xác nhận" → lượt .99 (V52, V49) |
| D Quản trị IVR | cả phần (mục 3) | 3 quyền IVR (mục 5) |
| E M4 | — | E1 chat web: Tài sửa chặn an toàn (V44); E2 Page: Tài bật .98 (V25) |
| F Vận hành | F2 sao lưu: có bản `m34-20261201.dump` (22:30 01/12); F3 đọc cách lùi bản | F1 cron cảnh báo → Phúc |

---

## 5. V14 — Người trực hàng chờ: Toàn + Phúc

Máy chặn tự cấp quyền cho chính mình, nên làm chéo:
1. **Toàn gán cho Phúc:** Quản trị → Nền tảng & quản trị → IAM & RBAC → Tài khoản nội bộ → tài khoản Phúc → thẻ "Quyền trực tiếp" → Thêm quyền → `ORDER.IVR_HOLD.STAFF_OVERRIDE` (+ `IVR.VIEW` nếu chưa có) → lý do "trực hàng chờ IVR" → Lưu.
2. **Phúc gán cho Toàn:** cùng đường, tài khoản Toàn: `ORDER.IVR_HOLD.STAFF_OVERRIDE`, `IVR.DANGER`, `IVR.AUDIT`, `IVR.EXPORT`.
3. Kiểm: bước 2 của mục 1.4.

---

## 6. V43 — 4 thực phẩm chức năng nhập ngoài (BojoSAM, NeuroSAM, PowerSAM, BeautySAM)

- **Kho M12 (.99): xong.** 4 sản phẩm hoạt động, nguồn nhập ngoài, 8 lô thử, tổng 320 hộp, duyệt bằng tài khoản quản đốc 01/12 sáng. Mã định danh đã có trong tin m12 gửi Phúc; Phúc đã đọc lúc 08:48 ngày 01/12. (Dòng "Toàn nạp số thử" trong sổ cũ đã lỗi thời.)
- **M3 (Phúc): làm một phần.** Commit `d6db1d89f`: migration V437 thêm 4 mã gốc + tài liệu. **Chưa lên .99** vì AI M4 khoá cứng "đúng 19 sản phẩm"; thêm thành 23 thì máy chủ không khởi động.
- **Giá ĐÃ CHỐT (D-m34-166):** BojoSAM 800.000 · NeuroSAM 640.000 · PowerSAM 600.000 · BeautySAM 800.000 đồng (giá web cũ); Phúc đặt ngoại lệ luật giá vốn × 4,4, kiểm chặn sàn giá khi nhập.

| Còn phải làm | Ai |
|---|---|
| AI M4 bỏ khoá "đúng 19 sản phẩm" (V65) | Tài |
| Tạo 4 sản phẩm trên M3 (trạng thái Ngưng trước): đơn vị Hộp, nhãn "Lọ 60 viên", giá như trên | Phúc |
| Nạp liên kết với M12, nguồn tồn lấy từ kho M2 (không nhập tay) | Phúc |
| Trang sản phẩm có câu "không phải là thuốc" + số công bố (cần người giữ giấy công bố đưa số) | Phúc |
| Bật bán; m34 đọc .99 kiểm liên kết | Phúc, m34 |

---

## 7. V39 — Sao lưu

| Dữ liệu | Sao lưu trên .99 | Ra ngoài .99 |
|---|---|---|
| M1–M2 (kho, nhà máy) | mỗi đêm 22:00 | **Có**, máy Toàn kéo về mỗi đêm 23:30 (`C:\GinsengfoodBackups`, công cụ `ginsengfood-ops-core/tools/db/Invoke-OpsPilotOffhostBackupPull.ps1`) |
| **M3 bán hàng** | mỗi đêm 22:30, giữ 14 bản (khoảng 4 MB mỗi bản), bản mới nhất 01/12 "Đạt" | **Chưa** → **ĐÃ CHỐT (D-m34-167): Phúc kéo về máy Phúc mỗi đêm** |
| M8 tổng đài | mỗi đêm 02:30, giữ 16 bản | Chưa (việc của m8) |

Không gấp vì đang chạy thử. Chỗ cất lâu dài nhờ Anh Tuấn sau, trước khi bán thật (tin ở mục 9, gửi khi tiện).

---

## 8. V64 — Trần giữ hàng: đã chốt ở phiên m12

**ĐÃ CHỐT (D-m12-168, Toàn "oke" m12.284 sáng 02/12; m34 ghi D-m34-168):**
1. Mỗi lượt giữ hàng vẫn tối đa **26 giờ**; M3 im lặng thì kho tự nhả.
2. Trần tổng (trước là 48 giờ) thành **lưới an toàn 7 ngày**, đặt bằng cấu hình; trần cứng máy chủ 30 ngày (Tết nâng cấu hình, không sửa mã).
3. Tới trần, kho vẫn nhả nhưng **ghi sự kiện**, và màn kho có danh sách **"giữ hàng lâu"** (quá 48 giờ, quá 5 ngày).
4. **Hạn xử lý đơn chờ nhân viên ở M3:** quá 48 giờ thì nhắc; quá 6 ngày thì cảnh báo đỏ "kho nhả sau 24 giờ", buộc chốt. **ĐÃ CHỐT (D-m12-169)**; hai mốc cấu hình theo chương trình.
5. **Báo chú Dũng:** phiên m12 thêm đoạn vào tin chú của m12 (luật 48 giờ chú chọn 16/11 nay thành lưới an toàn 7 ngày). m34 không gửi tin riêng.

**Kế hoạch (phiên m12 lập, `modules/m12/wp/WP-48H-giu-hang-7-ngay.md`, Toàn đã duyệt D-m12-169):** mốc đề xuất Phúc làm 03/12, lên .99 04–05/12, nghiệm thu chung trước V26 07/12.

| Bên | Làm gì | Ai |
|---|---|---|
| M12 | 7 việc: tách trần, cấu hình 7 ngày, sự kiện tới trần, danh sách giữ lâu, test, tài liệu quyết định, lên .99; mức Nguy hiểm, có verifier | phiên m12 (Toàn code) |
| **M3** | **6 việc (V31):** M3-1 bỏ kẹp 48 giờ khi gia hạn (chỉ đơn đang chờ) · M3-2 bỏ mốc 48 giờ ở vòng giữ hàng của luồng gọi xác nhận · M3-3 kho cắt hạn thì báo nhân viên "kho sắp nhả" · M3-4 hạn xử lý hàng chờ (nhắc 48 giờ, buộc chốt 6 ngày) · M3-5 có kết quả thì nhả/chốt giữ hàng ngay · M3-6 test với đồng hồ giả lập | **m34 làm** (D-m34-169, gói M3-240, M3-241), Phúc lên .99 04–05/12 |
| M8 | không sửa mã; kiểm kết quả cuối trả đúng lúc | phiên m8 |
| Hợp đồng | trần tổng 2880 → 10080 phút | phiên lead |

Thứ tự lên máy không bắt buộc: bên nào lên trước cũng an toàn (số nhỏ hơn thắng). Giữ hàng phía M3 trên .99 vẫn **tắt**, chỉ bật cùng V26/NK-b khi kho có tồn thật.

---

## 9. Tin nháp — ĐÃ THAY: Toàn gửi bản mới 03/12 (`2026-12-03-gui-phuc.md`, `2026-12-03-gui-tai.md`)

### Gửi Phúc (gộp V14, V15, V16, V31, V39)
> Phúc ơi, sáng nay anh coi hàng chờ nhân viên trên máy 99 rồi, 4 đơn thử hôm qua nằm đúng chỗ, nút bấm hiện đủ. Mấy chuyện em làm giùm anh nha:
> - Lượt lên 99 bản dev mới nhất em làm trong hôm nay hoặc mai giùm anh, có bản sửa đơn khách bấm 1 vô hàng chờ ngay, anh cần để chạy nghiệm thu ngày 8. Cùng lượt đó em làm luôn phần tồn thử có dữ liệu đồng bộ kho cho 19 sản phẩm, khoá tài khoản mẫu, cài cảnh báo tự động.
> - Hàng chờ thì anh với em trực. Máy không cho tự cấp quyền nên anh gán cho em, em gán cho anh, thêm cho anh quyền điều khiển, xem nhật ký với xuất báo cáo bên IVR luôn nha.
> - Sao lưu dữ liệu bán hàng: trên 99 mỗi đêm có rồi nhưng chỉ nằm trên máy đó. Em làm cái tự động mỗi đêm kéo bản sao lưu về máy em, kiểm đủ tệp, giữ ít nhất 14 bản. Bên kho anh đang kéo về máy anh rồi, em coi cách làm đó làm theo cho nhanh.
> - Giữ hàng: bên kho chốt rồi, mỗi đơn giữ được tối đa 7 ngày chứ không phải 48 giờ nữa. Phần mã bên mình anh làm xong và đẩy lên dev rồi (bỏ mốc 48 giờ, nhắc nhân viên khi đơn chờ quá 2 ngày, đỏ khi quá 6 ngày), em chỉ cần lên 99 bản dev mới nhất thôi nha. Migration của anh lấy số 448 vì số 445 em dùng rồi, em lấy tiếp từ 449.
> - Hợp đồng nối với kho mới lên rồi (trần giữ hàng 7 ngày), em nâng ghim hợp đồng bên mình lên bản mới trong cùng lượt đó giùm anh.
> - Cảnh báo: anh sửa xong cái script cảnh báo rồi, giờ có đơn nằm hàng chờ là nó báo, gửi email cho anh với em luôn. Cùng lượt đó em chép bản mới lên, điền email anh với em vô cấu hình trên máy, cài cron 5 phút, rồi chạy tay một lần coi có thư về hông nha.
> - Anh soạn sẵn phiếu diễn tập công tắc tắt khẩn (VNPAY, mấy hãng ship, AI, nối gọi). Lên bản xong em chọn buổi tối vắng người chạy theo phiếu, ghi kết quả từng bước giùm anh.
> - Anh mới mở đường nhận tin trạng thái của SPX trong cấu hình bảo mật, nằm ngay chỗ GHN với VTP. Em đang sửa phần đăng nhập cũng trong file đó, lúc gộp dev em coi giùm, có đụng thì giữ cả hai nha.
> - Máy 99 đang dev test nên anh chốt bật hết cờ để test luôn. Trong lượt lên này em bật giùm anh mấy cờ anh ghi trong file (điều kiện gửi đơn, AI soạn câu trả lời, vòng đời sản phẩm bên kho, cookie bảo mật). Riêng giữ hàng bên kho thì đợi kho có tồn đủ 19 sản phẩm rồi mới bật, bật trước là khách đặt đơn nào cũng báo hết hàng.
> - Lên xong em báo anh giờ để anh chạy phiếu nghiệm thu.
>
> Chi tiết anh để trong file.

Kỹ thuật kèm cho Phúc:
- **Lượt .99 (LUOT-99-B, `modules/m34/SAN_SANG.md`):** `dev` ≥ `01fbf078b` (V52, M3-218, Giờ Vàng COD với giữ hàng tắt, V440/V441 nguyên trạng theo D-m34-162; V437 4 TPCN chỉ lên sau khi Tài sửa V65) · V49 `inventory_wms_stock_snapshots` MATCHED/SYNCED có `valid_until` cho 19 SKU, chỉ môi trường thử · V13: `AUTH_COOKIE_SECURE=true`, cron `canh-bao.sh`, khoá/đổi mật khẩu tài khoản mẫu · V50 giao nội bộ Vĩnh Long, Cần Thơ · V51 giá vốn Basa · V43 giá 4 TPCN theo D-m34-166.
- **V49 (m8 nhắc 15:3x):** .99 bảng `inventory_wms_stock_snapshots` mới có 5 dòng `DEMO/...`; cần tối thiểu A3/CS/LUON còn `valid_until` để đơn thử bấm 1 tự xác nhận. Xong báo Toàn để m34 báo m8.
- **V14:** Toàn ↔ Phúc `ORDER.IVR_HOLD.STAFF_OVERRIDE`; thêm cho Toàn `IVR.DANGER`, `IVR.AUDIT`, `IVR.EXPORT` (`back-end/.../ivr/domain/IvrAdminOperation.java`).
- **V39 (D-m34-167):** nguồn `ssv@192.168.1.99:/data/sao-luu/ginsengfood-business-platform/hang-ngay/m34-YYYYMMDD.dump` + `.sha256` (tạo lúc 22:30 giờ VN, cron `/data/ginsengfood-business-platform/sao-luu/sao-luu.sh`, nhật ký `/data/ginsengfood-business-platform/nhat-ky/sao-luu-cron.log`). Tác vụ hẹn giờ trên máy Phúc mỗi đêm sau 23:00: kéo bản mới nhất, so `sha256`, giữ ≥ 14 bản, ghi một dòng nhật ký mỗi lần, báo lỗi khi thiếu bản. Mẫu đang chạy cho M1–M2 trên máy Toàn: `ginsengfood-ops-core/tools/db/Invoke-OpsPilotOffhostBackupPull.ps1` (tác vụ "Ginsengfood-Ops-Pilot-Offhost-Daily", 23:30). Không chép `.env`, không để khoá ssh trong repo.
- **Số migration (02/12 11:xx):** `dev` có V444 (Tài, YDH), V445–V447 (Phúc, cộng tác viên), V448 (m34, nới CHECK cảnh báo giữ hàng — đổi từ V445 vì trùng số). Số trống kế tiếp cho Phúc: **V449**.
- **Mã giữ hàng m34 đã lên `dev` (02/12 11:xx, `d8081422b`):** `ce501dde2` (mốc 48 giờ / 6 ngày, biến `IVR_RULES_WAITING_CRITICAL_AFTER`), `a56bbecdb` (màn hàng chờ), `63343332e` + `d8081422b` (giữ hàng + migration V448 nới 2 CHECK bảng cảnh báo). Thêm `9649794ad` (12:3x, V68): việc định kỳ gia hạn giữ hàng cho đơn đã xác nhận tới khi kho chốt/xuất (biến `ORDER_CONFIRMED_STOCK_KEEP_POLL_DELAY_MS`, `ORDER_CONFIRMED_STOCK_KEEP_BATCH_SIZE`, có mặc định). Lên .99 bản `dev` ≥ `9649794ad`, chạy V437–V448 theo thứ tự. Giữ hàng phía M3 vẫn tắt.
- **Ghim hợp đồng (M3-131):** `ginsengfood-contracts` `main` = `bbf480e` (phiên lead 02/12: WP-48H trần tổng giữ hàng 10080 phút, trần cứng 43200, cửa sổ mỗi lượt 1560 như cũ; D-m12-151 hỏi tồn theo `hộp` gộp thùng, giữ hàng không quy đổi — số `hộp` hỏi tồn trả về có thể lớn hơn số một lệnh giữ `hộp` giữ được; ops-core đã nâng gitlink lên `bbf480e`). Nâng ghim M3 từ `a3b4bbf84` lên `bbf480e` cùng lượt V31.
- **V31 (D-m34-168, D-m34-169 — m34 làm, Phúc chỉ lên .99):** 6 việc M3-1…M3-6 ở `modules/m12/wp/WP-48H-giu-hang-7-ngay.md` §3. Hai chỗ 48 giờ: `OpsCoreReservationPort.java:69` + `OpsCoreReservationServiceImpl.java:334-348` (`MAX_HOLD_48H_REACHED`) và `OrderIvrRecallService.java:271` `MAX_STOCK_HOLD` (`:723-726`, `keepStock` `:1285-1295`). Hạn xử lý hàng chờ (D-m12-169): quá 48 giờ nhãn "chờ lâu" + nhắc; quá 6 ngày đỏ "kho nhả sau 24 giờ", buộc chốt; hai mốc cấu hình theo chương trình (cạnh cài đặt Giờ Vàng/24/7). Kho trả `expires_at` sớm hơn hạn xin ⇒ báo nhân viên "kho sắp nhả", không vòng hỏi lại mỗi phút. Có kết quả ⇒ chốt CONFIRMED hoặc nhả M12 ngay (kiểm đường Không xác nhận/huỷ). Test đồng hồ giả lập; cập nhật `modules/m34/wp/luat-goi-m3.md` §5a. Hợp đồng `x-provider-limits` 2880 → 10080 do phiên lead sửa, sau đó nâng ghim M3-131. Giữ hàng phía M3 trên .99 vẫn tắt tới V26/NK-b. Mốc: làm 03/12, lên .99 04–05/12, nghiệm thu chung trước 07/12.

- **Cảnh báo + email (V54, V56, `99642a49e`, 02/12 chiều, chưa đẩy tới khi Toàn "đồng bộ dev"):** chép `deploy/m34/canh-bao.sh` lên `/data/ginsengfood-business-platform/`; thêm dòng `M34_CANH_BAO_EMAIL_TO=<email Toàn>,<email Phúc>` vào `.env` (không cần tạo lại container); `.env` phải có `MAIL_HOST`, `MAIL_USERNAME`, `MAIL_PASSWORD` (cổng 587 STARTTLS; `OTP_EMAIL_FROM` trống thì gửi bằng `MAIL_USERNAME`); chạy tay `bash canh-bao.sh; echo $?`; cài dòng cron trong `crontab.mau`, thay `/home/ssv/m34` bằng `/data/ginsengfood-business-platform`. Mã mới: `HANG_CHO_NV`, `IVR_CANH_BAO`, `IVR_CANH_BAO_KHAN`, `GIU_HANG_DA_XN`, `EMAIL_LOI`; bỏ `IVR_SAP_HET_HAN`. Mỗi mã tối đa 1 email/giờ.
- **Diễn tập công tắc khẩn (V55, `7e180a81e`):** `deploy/m34/DIEN_TAP_CONG_TAC_KHAN.md`, chạy sau lượt .99, ghi kết quả vào phiếu (NT-99 F5).
- **Giới hạn tần suất (V58, `c1f9778cf`):** `nginx/m34.conf` thêm vùng `m34_bieu_mau`, `m34_su_kien`; lượt .99 cần `docker compose restart nginx` (hoặc `trien-khai.sh` tạo lại nginx); chạy `nginx -t` trong container trước khi restart. Job gitleaks (V59, `620fb3bab`) chỉ bấm tay/lịch, không ảnh hưởng lượt .99.
- **Cổng giữ hàng (02/12 13:3x):** verifier độc lập ĐẠT cho V52, M3-240, M3-242; nợ N1 sửa ở `f92f88c1f`. Giữ hàng M12 trên .99 vẫn tắt tới khi Toàn bật.

- **V57 (`7979b0ed6`, 02/12 chiều):** `SecurityConfig.java` thêm `.requestMatchers(HttpMethod.POST, "/api/v1/shipping/webhooks/spx").permitAll()` ngay dưới GHN/VTP (~dòng 445–448) + sửa chú thích; V29 của Phúc sửa cùng tệp — gộp giữ cả hai. Test `SpxWebhookSecurityTesterA1Test` đổi theo.
- **V69 (`15c8492fe`):** `nginx/m34.conf` thêm `referral-owner-phone-check` vào `m34_bieu_mau`, vùng mới `m34_media` (download-url media công khai); cùng lượt restart nginx với V58.

### Gửi Tài (V57 — SPX)
> Tài ơi, anh mới mở đường nhận tin trạng thái của SPX bên bán hàng rồi, giống GHN với VTP, chữ ký vẫn kiểm như em viết. Phía SPX em đăng ký giùm anh địa chỉ nhận tin bản https khi có tài khoản thử, rồi bắn thử một tin coi đơn có đổi trạng thái hông nha. Có gì vướng em nhắn anh.
>
> Chi tiết anh để trong file.

Kỹ thuật kèm cho Tài: commit `7979b0ed6`; đường `POST /api/v1/shipping/webhooks/spx` (không JWT), kiểm `check-sign` ở `CarrierWebhookService.spx`; 401 khi SPX tắt/chưa cấu hình/chữ ký sai, 413 khi thân > 64 KB; việc còn của Tài: M3-168 đăng ký URL HTTPS ở SPX, thử một push sandbox.

- **Bật cờ (D-m34-171, 03/12):** danh sách đủ ở `modules/m34/wp/BAT-CO-99.md` — mục A bật trong lượt LUOT-99-B; mục B phần kho đợi m12 nhập kho 19 SKU; mục C giữ tắt. Lên xong m34 đọc lại cờ.

### Gửi Anh Tuấn (V39 lâu dài — gửi khi tiện, chỉ tin, không tệp kèm)
> Anh Tuấn ơi, em nhờ anh chuyện này không gấp nha. Dữ liệu bán hàng với dữ liệu kho trên máy 99 mỗi đêm có sao lưu, tụi em đang kéo bản sao lưu về máy cá nhân của tụi em. Lâu dài em muốn có một chỗ cất riêng trong công ty, như ổ mạng hay một máy khác, mỗi đêm chỉ vài chục MB thôi. Tụi em còn đang chạy thử, chưa bán thật, nên anh sắp xếp trong tuần sau hoặc trước khi mở bán cũng được. Anh coi được hông anh?

### Chú Dũng
Không gửi từ m34: phiên m12 thêm đoạn báo đổi luật giữ hàng vào tin chú của m12 (D-m12-168 (5)).
