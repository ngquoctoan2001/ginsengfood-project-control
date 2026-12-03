# Tiến độ nhập kho 18 SKU (17 SKU / 26 mẻ + C9 kích hoạt) — bảng nối lại giữa các phiên

Cập nhật sau mỗi lớp. Bước theo §6 `NHAP-KHO-19-SKU.md` (1–26). Cách làm: `BAN-GIAO-18-SKU.md`. Mẫu đủ mã: A1 (dòng cuối).

**Lớp đã xong:** bước 1 (kế hoạch theo mẻ, dung.ptn, 03/12 13:30–13:40): 17 DEM, chạy thử, 195 kg/mẻ, số hộp tham chiếu = tồn đích Phúc.
**Lớp đã xong (2a):** FRM-01 KHSX-20261203-000001…017 ĐÃ XÁC NHẬN (13:45–13:58).
**Lớp đã xong (2b):** FRM-02 BNCSX-20261203-000001…017 ĐÃ XÁC NHẬN (13:58–14:12).
**Lớp đã xong (2c):** FRM-03 CTSX-20261203-000001…017 "Đã chốt công thức" ĐÃ XÁC NHẬN (14:12–14:20).
**Lớp đã xong (2d):** FRM-04 MRP-20261203-000001…017 "Sẵn sàng thu mua" ĐÃ XÁC NHẬN + đề nghị bao bì PQR (14:40–15:10).
**Lớp kế tiếp:** FRM-05 KSMUA "Cần mua bổ sung" → FRM-06 YCMNL / FRM-07 YCTH / FRM-08 YCMBB (xem nhật ký 02/12 dòng 13:00 cho A1) — từ mỗi DEM bấm "Mở PHIẾU 01" → FRM-01 KHSX → FRM-02 BNCSX (lịch mẻ: ngày + ca sáng, "Đẩy lên MRP") → FRM-03 CTSX
→ FRM-04 MRP + đề nghị bao bì (B1 film = gói + 3 %, B2 hộp = hộp + 2, thùng = ⌈hộp ÷ 10⌉ + 1, chọn "Mua") → FRM-05 → FRM-06/07/08 (xem
nhật ký 02/12 dòng 13:00 cho A1). Mẹo màn "Tạo nhu cầu": phải đặt lại "Loại mẻ" (đổi qua Sản xuất rồi về Chạy thử) thì nút lưu mới bật.
**FRM-01 (KHSX) cách điền (dung.ptn):** trên dòng DEM bấm "Mở PHIẾU 01" ⇒ mở `/admin/forms/production-demand-plan/<id>` (bản nháp tự sinh).
"Cập nhật trường nhập/chọn" → Bộ phận phụ trách "Phòng Kế hoạch", Lý do nhu cầu (bắt buộc) "Chạy thử công thức G1 lô đầu để có hàng bán đợt
đầu trên ginsengfood.vn; số hộp tham chiếu theo tồn đích phòng kinh doanh gửi 02/12.", Kết luận "Đưa lên bảng nhu cầu sản xuất" → lưu → Gửi
xác nhận → Xác nhận phiếu (Trưởng ngày) ⇒ ĐÃ XÁC NHẬN. Hai ô chọn mở bằng `pointerdown`. Vòng lặp JS dài hơn 45 giây thì chạy nền
`(async()=>{…})()` ghi kết quả vào `window.__loop`, rồi đọc lại sau. Danh sách phiếu (ví dụ `/admin/forms/production-demand-board`) bấm
dòng là chuyển trang trong ứng dụng (không tải lại) ⇒ vòng lặp sống qua được; `history.back()` để quay về danh sách.
**FRM-02 (BNCSX, tự sinh nháp cho cả 17):** "Cập nhật trường nhập/chọn" → mỗi dòng mẻ: nút "Chọn ngày" → ô ngày aria-label "04/12/2026"
(mẻ 1) / "05/12/2026" (mẻ 2), "Ca mẻ k" = "Ca sáng" → "Lưu lịch chạy từng mẻ" → Trạng thái xử lý "Đẩy lên MRP", Trạng thái rà soát "Đã duyệt",
lý do "Chạy thử công thức G1 theo kế hoạch chủ sở hữu, lịch mẻ ca sáng." → lưu → gửi → ký TN.
**FRM-04 (MRP):** nút "Đề nghị bao bì của đợt" → hộp thoại: ô "Vật tư bao bì" mở ra ô tìm (nằm ngoài hộp thoại, placeholder "Tìm vật tư…"),
gõ `<mã SKU>-FILM` rồi chọn ⇒ Cấp và ĐVT tự điền; số lượng; "Thêm dòng" cho BOX, CARTON; ghi chú → "Tạo đề nghị" ⇒ PQR-03122026-0000NN.
Rồi "Cập nhật trường nhập/chọn" → Kết luận MRP "Sẵn sàng thu mua" → lưu → gửi → ký TN. Danh sách có trang /login trong lịch sử nếu vừa
đăng nhập lại ⇒ đừng `history.back()` đầu vòng lặp, mở thẳng danh sách.

| SKU | Mẻ | DEM | FRM-01/02/03/04 | PO | WO | BATCH | Bước xong tới | Ghi chú |
|---|---|---|---|---|---|---|---|---|
| A2 | 2 | DEM-03122026-000001 | KHSX + BNCSX-20261203-000001 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000001 | | | | 2d | FRM-05 chưa |
| A3 | 1 | DEM-03122026-000002 | KHSX + BNCSX-20261203-000002 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000002 | | | | 2d | FRM-05 chưa |
| A4 | 2 | DEM-03122026-000003 | KHSX + BNCSX-20261203-000003 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000003 | | | | 2d | FRM-05 chưa |
| B1 | 2 | DEM-03122026-000004 | KHSX + BNCSX-20261203-000004 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000016 | | | | 2d | FRM-05 chưa |
| B2 | 1 | DEM-03122026-000005 | KHSX + BNCSX-20261203-000005 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000004 | | | | 2d | FRM-05 chưa |
| B3 | 2 | DEM-03122026-000006 | KHSX + BNCSX-20261203-000006 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000005 | | | | 2d | FRM-05 chưa |
| B4 | 2 | DEM-03122026-000007 | KHSX + BNCSX-20261203-000007 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000006 | | | | 2d | FRM-05 chưa |
| B5 | 1 | DEM-03122026-000008 | KHSX + BNCSX-20261203-000008 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000007 | | | | 2d | FRM-05 chưa |
| B6 | 2 | DEM-03122026-000009 | KHSX + BNCSX-20261203-000009 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000008 | | | | 2d | FRM-05 chưa |
| C1 | 2 | DEM-03122026-000010 | KHSX + BNCSX-20261203-000010 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000009 | | | | 2d | FRM-05 chưa |
| C2 | 2 | DEM-03122026-000011 | KHSX + BNCSX-20261203-000011 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000010 | | | | 2d | FRM-05 chưa |
| C3 | 1 | DEM-03122026-000012 | KHSX + BNCSX-20261203-000012 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000011 | | | | 2d | FRM-05 chưa |
| C4 | 1 | DEM-03122026-000013 | KHSX + BNCSX-20261203-000013 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000012 | | | | 2d | FRM-05 chưa |
| C5 | 1 | DEM-03122026-000014 | KHSX + BNCSX-20261203-000014 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000013 | | | | 2d | FRM-05 chưa |
| C6 | 2 | DEM-03122026-000015 | KHSX + BNCSX-20261203-000015 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000017 | | | | 2d | FRM-05 chưa |
| C7 | 1 | DEM-03122026-000016 | KHSX + BNCSX-20261203-000016 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000014 | | | | 2d | FRM-05 chưa |
| C8 | 1 | DEM-03122026-000017 | KHSX + BNCSX-20261203-000017 xác nhận (mẻ 1 04/12, mẻ 2 05/12, ca sáng) + CTSX cùng số + MRP xác nhận, PQR-03122026-000015 | | | | 2d | FRM-05 chưa |
| C9 | 0 | — | — | — | — | — | 0 | chỉ kích hoạt bán |
| A1 (mẫu) | 2 | DEM-02122026-000001 | KHSX/BNCSX/CTSX/MRP-20261202-000001 | PO-03122026-000001, PO-04122026-000001 | WO-03…/WO-04…-000001 | BATCH-03122026-000001, BATCH-04122026-000001 | 26 | 3.600 hộp bán được 13:05 03/12 |
