# WP-QT-HOI — Tệp luật cho các thay đổi D-m12-202

Trạng thái XONG · Tài liệu · Sóng 1 · Sheet M12-165 · D-m12-202 · Nền `3c543edeb`.

## Brief

1. Repo `C:\Projects\ginsengfood-ops-core`, checkout chính `main`, chỉ sửa tài liệu, **không commit**. Chủ khoá `m12/WP-QT-HOI`: khai `docs/quy-tac` và `docs/software-specs/modules/10_PACKAGING_PRINTING.md` trước khi sửa (`python "C:\Projects\Project Control\tools\khoa_tep.py" khai --repo ops-core --chu m12/WP-QT-HOI --tep docs/quy-tac docs/software-specs/modules/10_PACKAGING_PRINTING.md`).
2. Mục tiêu: viết luật bằng lời thường cho chú Dũng đọc (máy chú kéo `main` về), theo mẫu `C:\Projects\Project Control\chung\MAU_QUY_TAC.md` (Luật (backend) có con số · Luồng trên giao diện · Ví dụ bình thường/biên/lỗi · Ảnh hưởng). Nội dung lấy đúng từ bản đối chiếu `C:\Projects\Project Control\modules\m12\ra-soat\2026-12-08-doi-chieu-quy-tac-chu-dung.md` mục 3b (Toàn trả lời + đề xuất, kèm lời chú và nguồn) và mục 2. Dòng trạng thái mỗi tệp mới/sửa: `Trạng thái: CHỜ DUYỆT · Toàn duyệt triển khai 08/12/2026 (D-m12-202)`. Dẫn lời chú (ngày, nguồn) ở mục riêng "Căn cứ".
   Tệp phải có (tên ASCII, giữ đúng tên vì code dẫn tới):
   - `giu-hang-48-gio.md` **thay** `giu-hang-7-ngay.md` (CD-1): 24 giờ/lượt, 48 giờ tổng, đổi trên Cấu hình vận hành, trần cứng 30 ngày; giữ phần luật M3 còn đúng, sửa các mốc 7 ngày/6 ngày/26 giờ; ghi phần M3 phải đổi (Phúc). Đổi tên bằng `git mv` (được phép cho tệp tài liệu này) và sửa mọi liên kết tới tệp cũ trong `docs/` (grep).
   - `thu-hoi-cach-ly-khoa-sku.md` (K3, K4/CD-5, K5).
   - `ky-kcs-hai-nguoi.md`: thêm mục "Lần sửa 08/12" nói rõ đường app và KCS nguyên liệu cũng hai người (K1, K2) — luật đã duyệt, chỉ làm rõ.
   - `dong-phieu-nhap.md` (CD-17 quản trị đóng phiếu NL có lý do; CD-21 phiếu nhập bao bì kế toán chốt khi đủ giá, MISA ghi lúc chốt, làm trong đợt mở MISA).
   - `tra-du-kiem-lai.md` (CD-11, ngưỡng giờ mặc định 8 giờ, sửa được).
   - `don-ngoai-ke-hoach.md` (CD-12).
   - `nha-cung-cap-tao-nhanh.md` (CD-22).
   - `nhiet-do-cap-dong.md` (CD-26) và ô thiết bị là danh sách (K7).
   - `gia-von-ai-xem.md` (CD-20, K12).
   - `qr-thung-tui-combo.md` (CD-3, CD-4: nguồn gói combo, phiếu xuất combo, HSD túi, tồn túi; CD-9 QR nội bộ chỉ màn quản trị) và sửa `truy-xuat-cong-khai.md` mục 5 cho CD-8 (công tắc tự bật QR mặc định bật, điều kiện, tự tắt khi khoá/thu hồi, vẫn bật/tắt tay).
   - `phieu-thiet-bi.md`: thêm "Lần sửa 08/12" cho CD-23, 24, 27.
   - `so-van-hanh-phien-ban.md` (CD-25), `dot-mrp-dong.md` (CD-14), `du-bao-theo-ky.md` (CD-16).
   - `san-xuat-theo-me.md`: thêm "Lần sửa 08/12" cho CD-6 (±2% theo SKU × máy × phiên bản Pilot) và CD-13 (số viên/gói trên phiếu KQCT).
   - `cao-chiet-xuat.md` (CD-15, đề xuất "bán trước", ghi rõ còn chờ chú xác nhận P2 và R&D đưa quy trình).
   - Cập nhật `docs/quy-tac/README.md` (bảng mục lục) và spec `docs/software-specs/modules/10_PACKAGING_PRINTING.md:239, 244` (thùng và túi combo mang QR khách; QR nội bộ chỉ màn quản trị).
3. Phạm vi ghi: chỉ `docs/quy-tac/*` và `docs/software-specs/modules/10_PACKAGING_PRINTING.md`. Không sửa code.
4. Đọc: các tệp hiện có trong `docs/quy-tac/` (giữ giọng văn), mẫu `MAU_QUY_TAC.md`, bản đối chiếu mục 2, 3, 3b. Nguồn lời chú bổ sung: `C:\Projects\quan-ly-he-thong\modules\m12\HO-SO.md`, `nhat-ky-chung\HO-SO-CHUNG.md`, `nhat-ky-chung\cau-hoi\2026-11-14.md`, `2026-11-16.md`.
5. Kiểm: mỗi tệp 1–2 trang, không ký tự điều khiển, không số điện thoại/bí mật; liên kết nội bộ đúng tệp (grep tên tệp cũ còn sót = 0).
6. Viết như cho người không đọc code: câu ngắn, con số cụ thể, không tên lớp/hàm trong phần Luật (được để ở "Ảnh hưởng").
7. Luật: `chung/LUAT_SUBAGENT.md`.
8. Đầu ra ≤ 25 dòng: danh sách tệp tạo/sửa/đổi tên, điểm còn phải hỏi chú (gom thành câu ngắn để phiên chính soạn tin).

## Diễn biến
- 08/12 21:5x · Giao agent tài liệu sóng 1.
- 08/12 22:3x · Agent xong: đổi tên giu-hang-48-gio.md, 12 tệp luật mới, Lần sửa 08/12 cho 3 tệp, spec 10. Commit `c4a6cbdb4` + `f81ad70a8` (tệp mới phải `git add` trước commit theo đường dẫn). Tệp gửi chú: [2026-12-08_luat-cho-duyet_chu-Dung.md](../ra-soat/2026-12-08_luat-cho-duyet_chu-Dung.md). Sheet DONE.
