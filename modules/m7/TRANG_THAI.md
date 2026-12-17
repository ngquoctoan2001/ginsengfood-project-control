# Trạng thái — m7

**17/12/2026 · 15h4x · YC-M7-004 việc 2 (video thử M7 → M5) · D-m7-256, D-m7-258.** GitLab .66 `main` `3d2465f0` (đã gồm MR !8). .63 chạy `d331459c`. Checkout Windows ở `main` `d331459c`, 15 tệp dở của phiên khác (GY-M7-013, M7-269), không phải của phiên này.

## Đã khác hôm nay (phiên M7 mới, tài khoản mới)

- **Gốc lỗi 720p (14:39):** Flow chặn mọi thao tác sửa video dài quá 15 giây («Không thể chỉnh sửa video dài quá 15 giây…»), kể cả tải 720p tăng độ phân giải. Cảnh 1 dài 21 giây (10 + hai lần «Kéo dài») nên mục 720p không bấm được. Các lượt 720p đạt ngày 04/12 đều là cảnh một đoạn.
- **Sửa 720p: [MR !9](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/9)** nhánh `toan/m7-17122026-flow-720p-canh-dai`, commit `d842fae2` trên `3d2465f0`, A5 loại 3, chờ AI máy chú gộp. Cảnh quá 15 giây tạo thẳng 720p, tải bản gốc; cảnh tới 15 giây giữ 360p + 720p (DL-421). Ước tín dụng theo từng cảnh. Cảnh dài tốn khoảng 2,7 lần tín dụng (DL-488, D-m7-258). Kiểm tại máy: Domain 128/128, đột biến đỏ 7 ca, Architecture 1678 đạt, format sạch, check_docs 0 lỗi. CHƯA CHẠY: Integration, CI .66 (đẩy `-o ci.skip`, .63 và .66 BẬN), Flow 720p thật.
- **Tạm 360p trên .63:** `flow.download_quality=ORIGINAL` (bản 2, ghi chú D-m7-256). Sau khi !9 gộp và lên .63 thì trả `UPSCALE_720P`.
- **Video thử:** lượt `01a28314-…` tải được bản gốc 360p của cảnh 21 giây (đường ORIGINAL qua với cảnh dài), 2/10 clip Flow xong, hỏng 15:27 vì khung hình cảnh 4 bị bộ kiểm từ chối 4 lần (bao bì, bối cảnh của sản phẩm mẫu `MOCK-SELLABLE`). Lượt làm lại `01a2831d-…` dùng lại 2 clip và 9 khung đã qua.
- **Chặn: Google khoá tài khoản Flow lần 3 trong ngày lúc 15:26** («hoạt động bất thường»: 09:37, rồi sau khi mở lại còn 15:26), worker dừng Flow tới **18/12 15:26**. Lượt `01a2831d-…` đứng ở 7 bước clip xếp hàng; tới giờ mở, worker tự chạy tiếp nếu không ai huỷ.
- Chưa có video nào gửi sang M5. Yêu cầu thử `01a282d5-3862-…` gắn trang thử «Sâm & Sức Khoẻ» (`page_ref:BAy_E6…`, TEST_PAGE duy nhất trên .98). Cờ M5 trên .63 bật từ 10:51.

## Cần Toàn quyết (đã hỏi qua phiên lead)

- **m7.353** Video thử hôm nay: (A) ghép 8 clip còn lại bằng clip giả DL-486 (máy tạm `dev-mock-visual-63`, chỉ để thử nối M5), huỷ lượt Flow đang chờ; hay (B) để lượt tự chạy tiếp lúc Flow mở 18/12 15:26 (tài khoản đã bị khoá 3 lần, chạy tiếp có thể bị khoá nặng hơn). Đề xuất A, và chỉ chạy Flow lại sau khi Toàn vào Flow xem cảnh báo tài khoản.

## Việc kế

1. Theo m7.353: có video đạt QA thì báo Toàn bấm QA, Duyệt trong Studio M7, Tài duyệt ở M5 `/admin/lich-dang`. Đăng thật lên Page chờ Toàn cho phép riêng (token trang thử còn thiếu `pages_manage_posts`).
2. Sau khi M5 nhận video: điền phiếu Word YC-M7-004 (chữ đỏ, Track Changes), lưu bản bằng `tools/phieu_ban_luu.py`.
3. !9 gộp và lên .63: trả `flow.download_quality=UPSCALE_720P`, chạy một cảnh dài thật để xem 720p tạo thẳng.
4. Khung hình sản phẩm mẫu `MOCK-SELLABLE` hay bị bộ kiểm từ chối (cảnh 4, 5, 7, 8): dùng mã sản phẩm thật có hồ sơ duyệt khi M7-269 vào main.

## Chờ người khác (giữ từ sổ 14/12)

- AI máy chú gộp MR !9. Phiên lead: CI .66 của `main`. Tài: duyệt bài thử ở M5. Anh Tuấn: máy chạy thật M7. Chú Dũng: ĐX-M7-01, luật duyệt video theo giây v1.3 (CHỜ DUYỆT).
- Còn mở từ trước: m7.307, m7.309, m7.310, m7.311, m7.324 (tài khoản Flow), m7.326, m7.328, m7.342. Chi tiết sổ cũ: git log của tệp này (bản 14/12) và [VIEC_CON_LAI.md](VIEC_CON_LAI.md).

Ranh giới (quy tắc 3.0 từ 14:00 17/12): máy Toàn không commit hay đẩy `main`; sửa mã trên nhánh `toan/m7-…` dựng bằng chỉ mục tạm, đẩy .66 kèm yêu cầu gộp, chỉ AI máy chú gộp. Không gọi đăng thật lên Page, không đổi cờ production, không dùng `sudo` trên .63 (Toàn tự gõ). Quyết định hiệu lực: `QUYET_DINH.md` tới D-m7-258.
