# Trạng thái: m12

Cập nhật 01/12/2026 20:5x (giờ VN). Phiên M1–M2 Operational Core. Quyết định tới **D-m12-166**. Sẵn sàng **48%**, chạy thật 30/11 **ĐỎ (trễ)** —
chi tiết, gói việc và đường găng ở [SAN_SANG.md](SAN_SANG.md) (dựng lại 01/12 bằng `/ke-hoach`).

## Đang chạy ở đâu
- **Git:** ops-core `main` = `origin` = `gitlab` = `3d2042f14` (sổ tuần) trên `c8977cfe0`. Cây còn 2 tệp dở cố ý giữ: icon PWA trang truy xuất
  (`apps/public-trace/app/manifest.ts`, `apps/public-trace/app/pwa-icon.png/route.tsx`) — chờ logo thật (D-m12-166), không commit.
- **`.99` Production `c8977cfe0`** từ 01/12 19:04: 167 migration (thêm 6: 3 phiếu thiết bị của chú, A chốt pilot, B kế hoạch mẻ, D QTM), seed 21
  chạy 2 lần + validation 21 PASS, sao lưu trước `ops-pilot-daily-20261201T120337Z-11cfb391.dump` (5.505.091 byte), live/ready 200, 0 restart,
  0 lỗi log; M3 76 lượt kiểm bán được/10 phút, 0 lỗi. Đường lui `trien-khai.sh dc670ab5fe0ffb8247c42eed4d211c98996d5f88` (CSDL không tự lùi).
- **Dữ liệu `.99` (đọc chỉ đọc 01/12 ~19:30):** 0 lệnh SX, 0 phiếu vận hành, 0 phiếu nhập NL, 0 công thức duyệt chính thức (mẻ đầu phải là
  mẻ chạy thử); 8 lô TPCN số THỬ (320 hộp), 3 giữ hàng của ca S15–S17. Cấu hình giữ hàng bật 13:29 (D-m12-162/163).

## Xong hôm nay (01/12)
- Gói **sản xuất theo mẻ** đủ 4 sóng + 2 lượt sửa sau verifier: `f69052341` chốt pilot · `41dd53c81`+`b36573233` kế hoạch mẻ · `930922b09` MRP × mẻ ·
  `71bc7503e` gói lẻ FRM-19 · `fff233963` đề nghị bao bì mẻ chạy thử (+ sửa lỗi POST luôn 409) · `97e537bfc`+`c3e415a53`+`a891c9f5b` QTM + cổng
  phát hành + duyệt giải trình tách người. Cổng Nguy hiểm: verifier 2 lượt (CẦN SỬA → đã sửa) + đột biến băm phiên chính bắt được.
- Nhánh chú lần 5 (phiếu bảo dưỡng/vệ sinh thiết bị) gộp `a620a96c1` + sửa `f0a5457b6`. Fixture P13C 'khay' `c8977cfe0` (38 đỏ → 0).
- Push GitHub + GitLab; lên `.99`. Sheet M12-128 REVIEW, M12-129 REVIEW 100%.

## Đang làm
- **Sóng 1 (`/ke-hoach` 01/12):** coder WP-HDSD-ME (khoá `m12/s1-hdsd`: HDSD, sổ tay, giáo án GA-2711, biên bản M12-010 dòng 4/6 theo luồng mới)
  + coder WP-UAT-ME (khoá `m12/s1-uat`: catalog UAT phân loại ca lỗi thời, thêm ca mới, danh sách chạy lại; chưa chạy lab). Phiên chính: WP-SO2.

## Cần Toàn quyết (chi tiết + đề xuất ở câu trả lời `/ke-hoach` 01/12)
- ~~m12.275~~ Toàn chọn A 21:05 (D-m12-167): sửa M12 bỏ/nới trần tổng 48 giờ (WP-48H). Hợp đồng: hộp thư `lead-2026-12-01-m12-bo-tran-48-gio.md`.
- **m12.284** chốt thay thế chống giữ vô hạn: đề xuất trần tổng cấu hình, mặc định 7 ngày (cửa sổ mỗi lượt 26 giờ giữ nguyên) / bỏ hẳn trần tổng.
- **m12.276** mốc mới: mẻ chạy thử đầu 03–04/12, nghiệm thu 05/12.
- **m12.277** WAL/PITR: bật / chấp nhận mất tới 24 giờ dữ liệu.
- **m12.278** cổng QTM: ghi nhận đủ / chạy verifier lượt 3 trước mẻ thật.
- **m12.279** thứ tự ENFORCE + giữ hàng thật: cùng V26 khi có tồn / Phúc thử mức 2+3 ngay.

## Cần Toàn làm tay
- `go m12.242` (giám sát) + tên người trực với Phúc · 4 việc tay P7 (cookie Secure, OTP mail, tải ảnh + khởi động lại) · cất khoá bằng chứng ngoài máy.
- Gửi tin: chú Dũng `ra-soat/2026-12-01-tin-chudung.md` (9 mặc định theo mẻ + 3 câu thiết bị), Phúc TPCN + Giờ Vàng, tin mời tập huấn + nghiệm thu mới.
- Dữ liệu nền `.99`: vị trí kho, ca, kích hoạt SKU, trang công khai, ghép máy Sang; Lan + chú Dũng nhập NCC/NL/bao bì thật; chú Dũng chốt hộp/thùng + dung sai.
- Chấm 16 việc Chờ review trên Sheet (ưu tiên M12-129, 128, 127, 126, 005).
- Ghi nhận: 01/12 duyệt 8 phiếu TPCN bằng tài khoản `dung.ptn` do Toàn đăng nhập.

## Nợ đã biết (không chặn bản tối thiểu)
- Trên `.99`: chưa giám sát, chưa người trực, chưa khôi phục thử, chưa WAL/PITR. 3 nợ S3 (D-m12-145), SEC-11, cổng 80/HSTS, quét image.
- QTM: duyệt hai lá bỏ qua kiểm tách người ở lá đầu (cổng vẫn chặn); PRODUCTION thiếu F ⇒ không xét lệch; đề nghị ghi đè trùng băm làm mẻ kẹt.
- Pipeline đủ xanh gần nhất `3e84ab68b` (20/11); CI đêm chưa lịch. Fixture khác còn đơn vị COUNT/WEIGHT (DemandMrp, C37, ExternalFinishedGoods).
