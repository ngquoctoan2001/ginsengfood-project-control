# Dữ kiện M1–M2 cho báo cáo tuần của Toàn, kỳ 14/11 → 29/11/2026

Phiên `m12` trả phiên M8 ngày 29/11 lúc 21:3x, vì phiên M8 ghép báo cáo theo D-lead-045. Số liệu đã đếm lại hoặc đọc lại cùng ngày, mỗi số có bằng chứng ở mục cuối.

## Trả lời (≤ 30 dòng, đã gửi phiên M8)

1. **Đã làm từ 25/11 đến 29/11.** Có 41 commit, đều của Toàn, gồm 24 ngày 25/11, 1 ngày 26/11, 15 ngày 27/11 và 1 ngày 28/11. Cả kỳ 14/11 → 29/11 có 217 commit (Toàn 207, chú Dũng 10), tất cả đã lên GitHub và GitLab.
   - **Cổng Nguy hiểm (24/11 tối và 25/11).** Verifier độc lập đã chấm đủ 7 vùng: #17 và P13, P10, P14, VAT P1b, WP31, WP32.
     - Lỗi bắt được và đã sửa: phân quyền, gồm F1 mức S2 (`fdba2a1ad`) và F2/F3 (`397fefb24`); P10 (`03158964c`); P14 (`497019c07`).
     - WP32 được chấm CẦN SỬA và đã sửa (`007cea669`). Lượt 2 bắt thêm một lỗi S3, cũng đã sửa (`c4381dcbf`).
     - WP31 và VAT P1b ĐẠT. **Toàn chưa ký duyệt cổng.** Tính năng quên mật khẩu vẫn TẮT.
   - **Gói chuyển Production P0–P7** (`710b89a01`). Verifier bắt 6 lỗi S2 và 11 đột biến lọt, đã sửa (`1472c5a5a`, `7c7d07234`). Gói này CHƯA CHẠY trên .99.
   - **Sửa lỗi nghiệm thu, 25–27/11.**
     - Phiếu cấp đông và phiếu sấy thăng hoa tự sinh bị để trống (`85d56310f`).
     - Vai phát hành chất lượng không bật được trang truy xuất công khai (`4226499b9`).
     - Hai lỗi MRP (`466245762`, `4b3655cc3`).
     - Lỗi 500 khi giờ gửi kèm +07:00 (`d4163331c`). Bộ unit đủ 10.766 đạt, Governance 1130/1130, 4 ca chạy lại đạt.
     - 27/11 thêm 15 commit sửa kho, dashboard, audit, app xưởng và sổ tay (tới `4bb29f8df`). Đợt này chỉ chạy test lọc.
   - **Hợp đồng nối M3.** Nhánh chính lên `a57a11f` ngày 25/11 (D-m12-136), ops-core ghim theo (`e98aa9458`, Governance 1128/1128).
   - **Quy đổi thùng ra hộp (28/11).** Màn tồn thành phẩm có quy đổi chỉ để xem, tắt mặc định (`d9bc85b2b`). Test lọc đạt; Governance có 7 ca đỏ ngoài gói, chưa rõ nguồn. Đã có trên GitHub và GitLab, CHƯA lên .99.
   - **Lên .99 từ 25/11 đến 29/11:** 4 lượt, lúc 25/11 10:31 (`a0ccc740e`), 25/11 21:09 (`7c7d07234`, kèm P0 chỉ đọc), 26/11 09:16 (`d4163331c`) và 27/11 20:08 (`4bb29f8df`). Bản `4bb29f8df` đang chạy; 29/11 có 4 container healthy. Cả kỳ có 9 bản mới, tính cả lần đổi DB sạch 20/11.
   - *Đính chính 29/11:* tin gửi phiên M8 trước đó ghi 3 lượt và cả kỳ 8, vì bỏ sót lượt 25/11 21:09. Auditor của phiên M8 đã chỉ ra chỗ này (`nhat-ky/2026-11-25.md:69-70`, `nhat-ky/2026-11-26.md`: đường lui là `7c7d07234`).
2. **Sổ nghiệm thu, đếm lại 29/11** (dòng cuối của mỗi ca trên 2.326 mã):
   - Kết quả: 2.253 đạt · 0 không đạt · 5 bị chặn · 68 không áp dụng · 0 chưa chạy.
   - So với 24/11: kỳ trước báo 1.737 · 10 · 53 · 58 · 468. Đếm lại tại mốc 24/11 22:30 ra khớp, nên **kỳ trước báo đúng**.
   - Các lượt chạy: 25/11 (90 dòng), 26/11 (491 dòng), 27/11 (29 dòng). Toàn dừng lúc 27/11 10:28.
   - **Lưu ý:** các lượt chạy trên máy thử với dữ liệu mẫu, do agent và Toàn thao tác, không phải trên .99 cùng nhân viên.
   - **Bị chặn, 5 ca:** 4 ca quét bằng camera và 1 ca cài trang truy xuất trên điện thoại. Lý do: máy Windows không nhận camera. Cách xử lý: Sang và Toàn chuẩn bị điện thoại thật rồi chạy lại khi Toàn mở lượt, sau 30/11.
   - **Buổi nghiệm thu và tập huấn 27/11:** không có ghi nhận nào. Biên bản trống, chưa có chữ ký nào trong 3 chữ ký (Khánh, Toàn, chú Dũng). Coi là CHƯA CHẠY, chờ Toàn xác nhận.
3. **Phiếu thật: CHƯA.** Đọc chỉ-đọc .99 lúc 29/11 21:1x: 0 mẻ, 0 phiếu nhập nguyên liệu, 0 phiếu nhập bao bì, 0 dòng nhập kho thành phẩm, 0 dòng sổ kho, 0 tồn lô.
   - **Chế độ chạy thật: CHƯA BẬT**, .99 vẫn ở Development. P0–P7 chờ xác nhận mẻ thật và giờ Toàn chốt (D-m12-144).
   - Kiểm độc lập 7 vùng: xem mục 1.
4. **Nối M1-2 ↔ M3.**
   - **Đã bật ở chế độ quan sát.** Log API 48 giờ tính tới 29/11 có 13.661 lượt M3 gọi kiểm tồn, tất cả trả 200. Kết quả đều là "chưa có tồn" vì kho chưa có tồn.
   - **Giữ/nhả hàng thật và webhook M12 → M3:** tắt, dời sau 30/11 (D-m12-145).
   - **Chạy đầu-cuối có hàng thật trên .99: CHƯA CHẠY.** Bộ nghiệm thu M3 chạy cục bộ 25/25 đạt (`f6b2b5399`).
   - 28/11 đã trả lời Phúc về đơn vị: M3 chỉ bán hộp, kho nhập cả hộp và thùng, M12 không bán lọ/hũ (D-m12-147/148). M3 còn ghim bản hợp đồng cũ.
5. **Còn lại tới 30/11:**
   - Ghi mẻ thật đầu tiên. Vì sao chưa xong: chưa có người thật thao tác trên .99. Cách giải quyết: chạy một mẻ trọn chuỗi cùng xưởng. Người làm: Toàn, Sang, Lan, Khánh, chú Dũng. Hạn 30/11.
   - Chuyển Production P0–P7, Toàn làm, hạn 30/11. Điều kiện: có xác nhận mẻ và có giờ cửa sổ.
   - **Đóng ngoại lệ khoá ký đăng nhập.** Hết hạn 30/11 23:59 giờ Việt Nam. Hồ sơ nháp và script tự kiểm đã có, nhưng chỉ điền được sau P2 (bước sinh khoá mới). Trước P2 cần chạy pipeline tay trên GitLab; việc này bị chặn vì phiên đăng nhập GitLab đã hết và có trang chống bot. Toàn phải đăng nhập GitLab, chạy P2 rồi ký. Nếu P0–P7 không kịp, Toàn quyết gia hạn.
   - Toàn ký duyệt cổng Nguy hiểm.
   - Nghiệm thu, tập huấn và 3 chữ ký sau mẻ thật.
   - Xác định 7 ca Governance và 2 ca giao diện đỏ: có từ trước hay không. Phiên `m12` làm.
6. **Kế hoạch 30/11 → 05/12:**
   - Chạy thật và trực, theo lịch giám sát đang chờ Toàn ra lệnh.
   - Giữ/nhả hàng thật và webhook nối M3, hạn 07/12.
   - Thao tác "Tách thùng" thật để M3 bán được hộp đang nằm trong thùng (chờ Toàn duyệt).
   - Trả 3 nợ S3.
   - Khôi phục thử sao lưu, cảnh báo, thử tải.
   - Lịch kiểm đêm.
   - Chạy lại 5 ca thiết bị.
7. **Khó khăn:**
   - **Chưa có người thật dùng .99.** Hệ quả: 0 mẻ, nối M3 chỉ quan sát được, nghiệm thu chưa ký. Cách giải quyết: Toàn hẹn xưởng chạy một mẻ.
   - **Ngoại lệ khoá ký phụ thuộc P2.** Cách giải quyết: chạy P0–P7 sớm hoặc gia hạn.
   - **GitLab cần đăng nhập và qua chống bot,** agent không vượt được. Toàn phải tự đăng nhập.
   - **Từ 21/11 chỉ kiểm nhẹ.** 16 commit ngày 27–28/11 chỉ chạy test lọc, và còn 7 ca Governance đỏ. Cách giải quyết: chạy bộ test đủ trước Production.

## Bằng chứng

- **Commit:** `git log --since="2026-11-14 15:30" main` trong ops-core, đọc 29/11 21:0x.
  - Có 217 commit, chia theo người: Toàn 207, chú Dũng 10.
  - Kỳ 14/11 15:30 → 24/11 22:30 có 176 commit, khớp báo cáo kỳ trước.
  - `origin/main` = `gitlab/main` = `d9bc85b2b`. Fetch 29/11 21:05 thấy fast-forward; phiên `m12` không push (ghi SHA, không coi là bất thường).
- **Sổ nghiệm thu:** `ginsengfood-ops-core/docs/evidence/27-10-14-30-uat-chay-nhanh/results-2710.jsonl`, 3.390 dòng, 2.326 mã. Dòng cuối ghi lúc 27/11 10:28:52 +07.
  - 5 ca bị chặn: `J03-F02-T01..T03`, `J03-F04-T01`, `N07-F02-T01`.
  - Đếm lại tại các mốc:

    | Mốc | Đạt | Không đạt | Bị chặn | Không áp dụng | Chưa chạy |
    |---|---|---|---|---|---|
    | 14/11 15:30 | 1.643 | 14 | 121 | 58 | 490 |
    | 17/11 | 1.737 | 10 | 53 | 58 | 468 |
    | 24/11 22:30 | 1.737 | 10 | 53 | 58 | 468 |
    | 29/11 | 2.253 | 0 | 5 | 68 | 0 |

  - Lệch nhỏ cần biết: kỳ trước ghi số chưa chạy tại 14/11 là 466; đếm theo mốc giờ ra 490.
- **.99:** đọc chỉ-đọc 29/11 21:1x qua SSH.
  - Container `m12-*` chạy ảnh `4bb29f8df`, healthy từ 2 ngày.
  - Đếm `count(*)` trong DB M12, phiên giao dịch chỉ-đọc: `op_batch`, `op_warehouse_receipt_line`, `op_raw_material_receipt`, `op_packaging_intake_receipt`, `op_inventory_ledger`, `op_inventory_lot_balance` đều bằng 0.
  - Log API 48 giờ: 13.661 dòng "Request finished … /v1/availability/check", tất cả `StatusCode 200`.
- **Biên bản 27/11:** `wp/M12-010-bien-ban-27-11.md`, 3 ô ký trống, dòng 47–48 (Production, cổng Nguy hiểm) chưa đánh dấu.
- **Cổng Nguy hiểm:** `nhat-ky/2026-11-24.md` (22:56–23:5x, #17 + P13) và `nhat-ky/2026-11-25.md` (lượt 2–4).
