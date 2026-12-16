# Rà và gộp các nhánh M7 vào main · 16/12/2026

Toàn: "review tất cả nhánh của m7 rồi merge main đi", rồi "thì cứ review, xử lý conflict, cập nhật quy tắc mới và merge đi. bạn làm luôn nhé" (D-m7-253).
Gộp trước khi chú bấm «Duyệt gộp», tức ngoại lệ mục A3 bước 7 quy tắc v2.1. Mọi thay đổi để chú thử sau («Đã gộp – mời thử sau»).

## Nhánh và thứ tự gộp

| Thứ tự | Nhánh | Đầu nhánh | Gồm | Phiếu của chú | Rà độc lập 16/12 |
|---|---|---|---|---|---|
| 1 | `chudung/m7-15122026-ban-nhap-su-kien-qua-guard-vao-hang-cho` | `ce7a179f` | nhánh sửa 3 lỗi `6d1c9379` | PR-M7-002 việc 1, 2 | Gộp được, không lỗi chặn |
| 2 | `chudung/m7-15122026-video-su-kien-xuat-theo-nen-tang-nhac-ne` | `76442a3a` | nhánh bộ ảnh theo dịp `8b958dfd` (!5) | PR-M7-002 việc 3, 4 (!6) | Gộp được, không lỗi chặn |
| 3 | `toan/m7-15122026-duyet-video-theo-giay` | `0db60fd8` + đổi số | việc A–E duyệt theo giây | GY-M7-003 | đã qua verifier hai lần (15/12) |

Xung đột đã gỡ:
- Sổ quyết định: giữ mục 3.54–3.57 và DL-461…464 của chú. Nhánh duyệt theo giây đổi thành mục 3.58 và DL-465…468.
- Endpoint: chú dùng EP-345 cho duyệt bản nháp sự kiện, nên nhánh duyệt theo giây đổi thành EP-346…EP-351.
- Phiên bản tài liệu: phần của chú đứng trước, phần duyệt theo giây đánh số tiếp. Cụ thể: DECISION_LOG 2.118, api-catalog 2.58, api-schemas 2.110, data-catalog 2.56 (bảng 95, §8.38), TEST_STRATEGY 2.33.
- Migration: hai migration cùng mốc `20261215100000`. `_L11_EventDraftReview` đứng trước `_L11_ReviewNotes` theo thứ tự chuỗi. Giữ nguyên mã `_L11_ReviewNotes` vì DB .63 đã ghi nó; bài kiểm đổi thành migration thứ 83, 97 bảng. Hai migration không cùng đụng ràng buộc kiểm nào.
- Bài kiểm ghim số endpoint: 336.

## Phát hiện của bản rà (không chặn gộp, chưa sửa)

Chuỗi bản nháp sự kiện (sửa 3 lỗi + duyệt bản nháp):

1. `EventPreparationService.cs:27`: tệp cho bộ dựng chỉ cần bản nháp không bị chặn, chưa đòi đã qua bộ kiểm. Bản `NEEDS_REVIEW` chưa duyệt vẫn tải được.
2. `EventPreparationService.cs:97`: khi bộ luật chưa sẵn thì bỏ qua cả chương trình, kể cả lời đọc theo phiên, vốn không cần bộ kiểm.
3. `EventPreparation.cs:36-47`, `EventDraftReview.cs:28-50`: lời đọc theo phiên không qua bộ kiểm thật. Chữ tự do của M3 như «Tết mua 2 tặng 50k» đi thẳng vào lời MC.
4. `PostgresEventDraftReviewStore.cs:78-84`: lịch sử duyệt gắn theo mã việc. M3 phát hành lại thì sinh việc mới, nên lịch sử và góp ý cũ biến mất. «Yêu cầu sửa» không báo đi đâu, lệch QT-CHUNG-053 (c).
5. `SentenceVideoAdvancer.cs:178`: `ad_start_at` tính lại mỗi lần gửi, nên lần gửi lại có thể bị M5 trả 409.
6. Còn mấy chỗ nhỏ:
   - `NEEDS_REVIEW` chỉ lưu phát hiện mức chặn.
   - Giờ duyệt lấy trước khi khoá dòng.
   - Câu báo trạm M3 chung chung, bản nháp sự kiện chưa báo trạm.
   - Ô góp ý của banner lẫn đoạn video.
   - Thiếu bài kiểm: lúc bộ kiểm chặn, lúc bộ luật chưa sẵn, HTTP của EP-345.

Chuỗi bộ ảnh + video theo nền tảng:

7. `render.py:36-37`: câu bắt buộc bản dọc nằm ở 69,5–73,6% chiều cao. Mốc này theo lề 25%, chưa theo vùng chừa 35% của Reels (số người rà nhớ, chưa kiểm lại trang Meta).
8. `render.py:46`, `:551-556`: vẫn nhận nhạc `LICENSED_MUSIC`, trong khi QT-CHUNG-055 mục 5 chỉ cho nhạc miễn phí. Có nhạc mà thiếu câu ghi công thì `credit` để trống.
9. `render.py:38` so với `:40`: Instagram bản dọc chặn trên 180 giây, còn bản 4:5 thì không chặn.
10. Còn mấy chỗ nhỏ:
    - thời lượng chỉ lấy theo hình;
    - `music.license` ghi trong manifest;
    - kênh cho ảnh có chữ chưa đủ;
    - DL-463 còn ghi manifest v2;
    - đoạn dựng tạm giữ tới cuối.

## Đã chạy

Ghi kết quả ở nhật ký m7 16/12 sau khi chạy xong: build, bài kiểm theo bộ, web, kiểm tài liệu, quét bí mật, pipeline main trên .66.
