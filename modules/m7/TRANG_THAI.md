# Trạng thái — m7

Mốc: 05/12/2026 12:41 (phiên m7 máy Lead, `/phien m7` + dữ kiện báo cáo tuần) · **origin/main M7 = Windows = `c16c0b3c`** (05/12 10:46, M7-261) · .63 `95d7577f`, sạch, thiếu 1 commit `c16c0b3`, không có commit chưa push · Windows dở 1 tệp `docs/weekly-tracking/nguyen-quoc-toan.md` (nhật ký tuần của phiên Codex, không phải của phiên này) · CI tắt, bộ đủ đêm tắt từ 21/11 (D-m7-150).
**Việc còn lại theo ưu tiên: [VIEC_CON_LAI.md](VIEC_CON_LAI.md)**: cập nhật lần cuối 03/12 09:3x, đã cũ (C41–C48 xong nhưng vẫn nằm ở nhóm A, chưa có C49 cho Flow/dựng), cần sửa.
Ai làm gì: mã M7 sửa trên .63 (phiên `claude -p`; phiên Codex 04/12 mở từ `~/dev/project-control`) và bằng Codex trên Windows (05/12 `c16c0b3`); phiên m7 máy Lead mở lượt, giữ sổ. Hạn mức tuần Claude .63: hôm nay chưa kiểm.
Sẵn sàng 54% (chấm 30/11, trước sóng 1; chưa chấm lại; chưa tính việc mất Muse). Hạn 30/11 đã qua, chưa chạy thật: chưa có máy riêng (WP48 chờ Anh Tuấn), đang dùng bản nội bộ .63 (D-m7-181).

## Tuần 30/11–05/12 (dữ kiện báo cáo tuần: [ra-soat/2026-12-05-du-kien-bao-cao-tuan.md](ra-soat/2026-12-05-du-kien-bao-cao-tuan.md))

- 125 commit trên origin/main; push 01/12 `b7f463a`, 03/12 `1fe2b71`, 04/12 `95d7577`, 05/12 `c16c0b3`.
- Sóng 1 (01/12) xong: WP42, WP43 (chờ verifier cổng), WP45, WP46, phần M7 của WP49, WP51, mã WP52, phần trước khi có máy của WP50, phần diễn tập trên máy tạm của WP44.
- Muse bị khoá (D-m7-203) → chuyển sang Google Flow (D-m7-204, D-m7-206). Video Flow chạy trọn qua M7: SV-20261203-002 (03/12 14:01), SV-20261203-004 (03/12 23:25).
- Góp ý của Toàn 03–04/12 (D-m7-207…217) → C41–C48 xong mã, đã lên .63; D-m7-217 → `95d7577`.
- 05/12 `c16c0b3`: video đang phát vẫn giữ khi một SKU ngừng bán (QĐ-11 của chú Dũng, M7-261 Chờ review). Trước phiên này chưa ghi vào nhật ký m7.

## Video thật

- Chờ Toàn duyệt (IN_QA, theo sổ 04/12): SV-20261128-003, SV-20261130-001, SV-20261201-002, SV-20261201-004 (làm bằng Muse); SV-20261203-002, SV-20261203-004 (làm bằng Flow).
- SV-20261204-002 (18 cảnh, theo D-m7-217): PRODUCTION_FAILED. Flow từ chối nội dung ở cảnh 4 và báo "hoạt động bất thường" ở cảnh 11 → dừng hàng Flow. Có đủ 18/18 clip (8 cảnh dựng từ ảnh Codex), nhưng bước RENDER chặn `CLIP_PRODUCT_REFERENCE_RECEIPT_MISSING` với clip nạp tay. Đã dựng ngoài luồng một bản xem nội bộ 98 giây (Sheet M7-260: Bị chặn).
- Flow: tài khoản Pro công ty (D-m7-206); dev dùng 360p, 720p chỉ cho bản sắp duyệt; mỗi clip còn một hình mờ (chấp nhận ở dev/test); `flow.ui_map` dev v22.

## Kiểm, cổng

- Bộ đủ xanh lần cuối 17/11, CHƯA CHẠY lại (C06). Từng phiếu chỉ chạy test lọc (D-lead-064, mức Thường).
- Verifier cổng (D-m7-163) CHƯA CHẠY. `DANH_SACH_CONG.md`: ĐẠT 34, CẦN SỬA 6, CHỜ 57; còn thiếu dòng cho các gói 01–05/12.

## Chờ Toàn (VIEC_CON_LAI nhóm B)

- Duyệt 6 video đang IN_QA, ký Mốc 1, UAT đợt 2 (WP41).
- m7.307 sản phẩm do người cầm bị vẽ sai (đề xuất A: ghép ảnh thật) · m7.308 duyệt DL-397/398/400/401 (đề xuất duyệt cả 4, hạn 05/12) · m7.309 sao lưu thật, 4 ý (hạn 05/12) · m7.310 S3 (đề xuất mỗi dịch vụ một danh tính) · m7.311 lấy nguồn xu hướng tự động (khi cần).
- Lệnh sudo một lần để đưa Codex vào worker chính (C10); đổi mật khẩu ssv/VNC trên .63 (C16).
- Câu hỏi mới đánh số từ m7.323.

## Chờ người khác

- Máy chạy thật M7 (Anh Tuấn, chưa có ngày) · tên event M7→M6 (Tài) · tài khoản máy của M7 ở ops-core + danh mục claim M1 (m12) · xoay token Sheet cho 6 repo (lead).

Ranh giới: cuối ngày push main là lệnh đứng (D-lead-069, quét bí mật trước), push khác chỉ khi Toàn bảo; dữ liệu MẪU, không phát; không chạy migration lên DB dùng chung; không chạy thử Muse. Quyết định hiệu lực: `QUYET_DINH.md` tới D-m7-217.
