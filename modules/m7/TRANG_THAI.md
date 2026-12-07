# Trạng thái — m7

Mốc: 07/12/2026 11:53 (sau m7.323 và m7.325) · **origin/main M7 = Windows = `818ad0f8`** (05/12 16:50) · .63 đã đồng bộ `818ad0f8`, API, worker và web dev đã qua kiểm sức khỏe theo D-m7-218. Bản sửa biên nhận và chạy lại từ bước dựng đang chạy trên dev .63, mã còn ở checkout chính chưa commit · Windows dở 1 tệp `docs/weekly-tracking/nguyen-quoc-toan.md` (+55 dòng, nhật ký tuần của phiên Codex, không phải của phiên này) · Dọn máy 09:57: không dừng gì · CI tắt, bộ đủ đêm tắt từ 21/11 (D-m7-150).
**Việc còn lại theo ưu tiên: [VIEC_CON_LAI.md](VIEC_CON_LAI.md)**: cập nhật lần cuối 03/12 09:3x, đã cũ (C41–C48 xong vẫn ở nhóm A, chưa có việc Flow/SV-20261204-002), cần sửa.
Ai làm gì: mã M7 sửa trên .63 (phiên `claude -p`, Codex) và bằng Codex trên Windows (05/12 `c16c0b3`, `81aa701`, `818ad0f`); phiên m7 máy Lead mở lượt, giữ sổ.
Sẵn sàng 59,7% theo [kế hoạch 07/12](SAN_SANG.md). Mức chạy thử video ngắn dựa trên bằng chứng dev đã ghi. Hạn 30/11 đã qua, chưa chạy thật: chưa có máy riêng (WP48 chờ Anh Tuấn, chưa ngày), đang dùng bản nội bộ .63 (D-m7-181).

## Thay đổi từ 05/12 12:41

- `81aa701` 05/12 15:29: fixture availability dùng mã SKU chuẩn (T113, T134, T164 `OpsCoreShowingPullTests`), chỉ test.
- `818ad0f` 05/12 16:50: test cảnh báo thu hồi khi đang phát không ngắt phát (T152) + nhật ký tuần. Sheet M7-261 (TO-11, `c16c0b3` + `818ad0f`) Hoàn thành, Lead duyệt: Chưa duyệt.
- D-m7-218–220 (07/12): đồng bộ dev .63 đã xong. Biên nhận clip nạp tay và đường chạy lại từ bước dựng đã qua 61 ca kiểm lọc. Lượt thử Flow chờ Toàn kiểm tra tài khoản.

## Tuần 30/11–05/12 (dữ kiện báo cáo tuần: [ra-soat/2026-12-05-du-kien-bao-cao-tuan.md](ra-soat/2026-12-05-du-kien-bao-cao-tuan.md))

- 127 commit trên origin/main; push 01/12 `b7f463a`, 03/12 `1fe2b71`, 04/12 `95d7577`, 05/12 `c16c0b3` rồi `818ad0f`.
- Sóng 1 (01/12) xong: WP42, WP43 (chờ verifier cổng), WP45, WP46, phần M7 của WP49, WP51, mã WP52, phần trước khi có máy của WP50, phần diễn tập trên máy tạm của WP44.
- Muse bị khoá (D-m7-203) → Google Flow (D-m7-204, D-m7-206). Video Flow chạy trọn qua M7: SV-20261203-002, SV-20261203-004 (03/12).
- Góp ý của Toàn 03–04/12 (D-m7-207…217) → C41–C48 xong mã, đã lên .63; D-m7-217 → `95d7577`.

## Video thật

- Chờ Toàn duyệt (IN_QA, theo sổ 04/12): SV-20261128-003, SV-20261130-001, SV-20261201-002, SV-20261201-004 (Muse); SV-20261203-002, SV-20261203-004 (Flow).
- **SV-20261204-002 (M7-260, D-m7-219) đã dựng lại trong M7.** Lượt `01a24ed3-df75-73b0-98b6-e2c5aac9b0c6` nhận đủ 8 biên nhận có người nạp và SHA-256. Giữ 17 clip, kéo dài cảnh ảnh tĩnh 18 từ 6,5 lên 9,17 giây để khớp timeline. RENDER thành công, MP4 98,07 giây, 1080 × 1920, 2.942 khung. SHA-256 `7fa91ac7312f6f6e7239dd57d81ee584e702222deaf9d196481d474bfa8c966e` khớp bản sao trên máy Lead. ASR_VERIFY đạt 0,916. AUTO_CHECK đạt 15/17, vướng đứng hình cuối cảnh 11–12 và lệch lời ở điểm cắt vào cảnh 16. Toàn yêu cầu bỏ bản này và thay bằng video ảnh tĩnh. Đã lưu trữ video cũ trong M7, trạng thái ARCHIVED.
- Bản thay thế dùng 17 ảnh kiểm lại theo SHA-256, lời đọc cũ và một ảnh chung cho đoạn 15–16 để bỏ điểm cắt lệch. Bộ dựng M7 xuất MP4 xem nội bộ 98,07 giây, 1080 × 1920, 2.942 khung, âm thanh AAC. Bản tải từng được đối chiếu SHA-256. Theo Toàn xác nhận, đã dọn 34 tệp video trong kho M7 dev, 34 MP4 trên .63 và bản 17 ảnh trên Windows. Mục cũ trong Thùng rác chưa xác nhận xóa do lượt điều khiển đã dừng. Lượt thử Flow vẫn chờ Toàn.
- Flow: tài khoản Pro công ty (D-m7-206); dev 360p, 720p chỉ bản sắp duyệt; một hình mờ chấp nhận ở dev/test; `flow.ui_map` dev v22. Tài khoản Flow sau cảnh báo 04/12: CHƯA KIỂM.

## Kiểm, cổng, Sheet

- Bộ đủ xanh lần cuối 17/11, CHƯA CHẠY lại (C06). Từng phiếu chỉ chạy test lọc (D-lead-064, mức Thường).
- Verifier cổng (D-m7-163) CHƯA CHẠY. `DANH_SACH_CONG.md`: ĐẠT 34, CẦN SỬA 6, CHỜ 57; thiếu dòng cho các gói 01–05/12.
- Sheet M7 07/12 09:5x: 261 hàng · Hoàn thành 108 · Chưa bắt đầu 137 · Chờ review 8 · Đang làm 5 · Bị chặn 2 (M7-009, M7-260) · Hủy 1. Lệch git (≥ 69 task có mã vẫn chưa bắt đầu) chưa dọn (WP47).
- Riêng M7-260 đã cập nhật Sheet lúc 11:52 sang **Chờ review** sau khi có MP4 dựng trực tiếp trong M7.
- Phiếu `wp/T190-chay-lai.md` vẫn ghi ĐANG LÀM từ 16/11 (T190 xong 17/11): cần đóng phiếu.

## Chờ Toàn (VIEC_CON_LAI nhóm B)

- Duyệt 6 video đang IN_QA, ký Mốc 1, UAT đợt 2 (WP41).
- m7.307 sản phẩm do người cầm bị vẽ sai (đề xuất A: ghép ảnh thật) · m7.308 duyệt DL-397/398/400/401 (đề xuất duyệt cả 4, quá hạn 05/12) · m7.309 sao lưu thật, 4 ý (quá hạn 05/12) · m7.310 S3 (đề xuất mỗi dịch vụ một danh tính) · m7.311 nguồn xu hướng tự động (khi cần).
- m7.324 chờ Toàn kiểm tra tài khoản Flow và báo lại trước khi thử một cảnh 360p (D-m7-220).
- Lệnh sudo một lần đưa Codex vào worker chính (C10); đổi mật khẩu ssv/VNC trên .63 (C16).
- m7.326 đề xuất trong [kế hoạch](SAN_SANG.md) là chọn ứng viên video ngắn còn xem được cho WP41 hoặc chuẩn bị ca ảnh tĩnh qua Studio nếu cần. Câu mới tiếp theo từ m7.327.

## Chờ người khác

- Máy chạy thật M7 (Anh Tuấn, chưa có ngày) · tên event M7→M6 (Tài) · tài khoản máy của M7 ở ops-core + danh mục claim M1 (m12) · xoay token Sheet cho 6 repo (lead).

Ranh giới: cuối ngày push main là lệnh đứng (D-lead-069, quét bí mật trước), push khác chỉ khi Toàn bảo; dữ liệu MẪU, không phát; không chạy migration lên DB dùng chung; không chạy thử Muse; không chạy gì trên .63 khi Toàn chưa cho. Quyết định hiệu lực: `QUYET_DINH.md` tới D-m7-220.
