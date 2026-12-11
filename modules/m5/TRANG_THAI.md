# Trạng thái — M5

Mốc dữ liệu: 10/12/2026 13:2x (+07, fetch 13:15) · lần so Git trước: 07/12 10:00 (`c5f798aa5`) · phiên m5 mở lại (`/phien m5`, bản fork từ phiên lead).
`module5` `main` = `origin/main` = **`2e36e817`** (10/12 00:55, Tài gộp M6-172), checkout sạch, không khoá tệp, không cần pull. Từ mốc cũ: 76 commit (71 Tài, 5 chú Dũng), phần lớn là M6.
.98 chạy M5 `573ee322` theo Sheet M5-190 (08/12 15:29; chưa kiểm máy). `C:\Projects\M4-PLAN` không còn trên máy này: không đối chiếu được sổ Tài.
Sẵn sàng: chưa chấm lại theo thang chung (SAN_SANG giữ bằng chứng 27/11). Hạn chót lô việc Tài 07/12 đã qua, chưa có mốc mới do bạn đặt, chưa có Go cho khách thật. Mọi thứ vẫn dev/test (D-lead-066).

## Thay đổi từ 07/12

- **M5-189 → M5-190 báo giá thử trên Page thử:** `d97180fa`…`140d0c1a`, MR !5 gộp `573ee322` (08/12 08:28); M5 xin `QUOTE_REQUEST` cho Page trong `M5_QUOTE_ORDER_PAGE_IDS`, cờ trống = tắt. DL-269 Tài ký hiệu lực 08/12 12:46 (khớp D-lead-087). Báo giá thật còn chờ M4-061 lên `dev` + bật cờ.
- **G-067 C1 Page Hub:** token Page theo từng Page (`M5_PAGE_TOKEN_PAGE_IDS`, mặc định không đổi), xoá dữ liệu hỏi mọi Page; DL-270 Tài ký 07/12 20:35; gộp `e1595a36` (08/12 08:27). Phía M3 là G-068 (Phúc).
- **Nhánh chú Dũng vào `main`:** phân vai Facebook + điều kiện cấu hình M5 (`0cc141c6`, `71f3c9cd`; Tài sửa nhãn DL-269 rồi gộp 08/12); **M5-192** bình luận dưới video thường không còn bị coi là live (`a576f7a3`, MR gộp `0ba918eb` 09/12 13:44, Sheet Hoàn thành, chưa lên .98). Nhánh m6 bảng đo (`aeca892b`) thuộc luồng m6.
- **Từ 08/12 12:47 tới nay Tài không có commit M5 nào trên `main`**: toàn bộ là M6 (M6-091, 107, 154, 166, 171, 172). Sheet M5-191 (phiếu 05/12 4B: diễn tập cờ dừng, KPI pilot, cổng tài liệu) Chờ review 10/12 08:50, ghi "đỏ rộng hơn nhóm probe đo thời gian, chờ PM quyết gộp"; commit `a8fcbdc9` không có trên .66.
- Sheet M5 (đọc 13:15): **19 cần rà** (M5-170…172, 174…178, 181…188 từ 07/12 + M5-190, 191, 192 mới), **28 Cần sửa chưa cập nhật** từ lượt 27/11 (+M5-081, 101, 153, 165, 166, 169 vẫn Hoàn thành/Cần sửa).

## Việc giao M5 (sổ `modules/lead/viec-giao.md`) đối chiếu git 10/12

| Việc | Hạn | Thấy trong git | Còn thiếu |
|---|---|---|---|
| G-034 luật vào `docs/quy-tac` | 05/12 | nhánh `m5/docs-quy-tac-0512` (3 commit, `d6fdb28f`, 2 tệp luật) **vẫn chưa gộp**; `main` chưa có `docs/quy-tac/` | m5.66 |
| G-035 hotline + 165/168 | 07/12 | 165/168 gộp (#226, #227) | câu hotline + số Toàn duyệt nguyên văn chưa thấy trong code; verifier Nguy hiểm trước khi bật |
| G-036 sink CSKH, cảnh báo, diễn tập cờ dừng | 07/12 | #213, #228 gộp | M5-191 đỏ chờ PM; chưa thấy số đo ≤ 5 giây, ngày pilot, mail thử |
| G-037 ký DL, KPI pilot, M5-121 | 07/12 | PILOT_READINESS vẫn `0.7` DRAFT (05/12), còn ô [CHỜ CHỐT] | chưa đếm lại DL "CẦN XÁC NHẬN" |
| G-023 App Review `pages_messaging` | 06/12 | không có gì mới trong git | biên nhận Meta: CHƯA THẤY |
| G-024 SMK 16 ca .98 + Go/No-go | 06/12 | không có commit SMK mới | bảng 16 dòng + SHA ứng viên: CHƯA THẤY |
| G-015 / G-048 token cổng đơn | 06/12 | mẫu env #221 | SMK-014 PASS chưa thấy; chờ G-064 (cổng 8446 .99 cho .98, token) của Toàn, trễ 4 ngày |
| G-067 / G-074 | — | G-067 C1 gộp; G-074 TA-06 gộp (M6-172) | G-067 nối thật với M3 (G-068), M4-061 |

## Cần bạn quyết

- **m5.66** (mở từ 07/12) Luật M5 `docs/quy-tac`: A Tài gộp `m5/docs-quy-tac-0512` lên `main` để máy chú tự kéo đọc (đúng CLAUDE.md §9, D-lead-083) và sửa dòng "người duyệt là Toàn" thành chú duyệt qua bạn · B giữ ngoài `main` tới khi bạn duyệt rồi bạn chuyển chú. Đề xuất A. Trễ thì luật đang chạy trên .98 vẫn chưa ai duyệt, chú chưa đọc được.
- **m5.67** Chạy `/ra-soat tai` lượt mới (19 task chưa rà, ghim `2e36e817`): A có, ghi W/X Sheet bằng `sheet_lead.mjs`, soạn tin nháp cho Tài (SMK, App Review, M5-191), không gửi · B chờ Tài cập nhật SMK/App Review rồi mới rà. Đề xuất A (M5 không có commit mới từ 08/12, rà để Tài thấy rõ còn thiếu gì). Trễ thì 28 task Cần sửa và 19 task chưa rà tiếp tục dồn.
- Đã chốt, không hỏi lại: m5.57–65 (D-m5-071…077); nhãn "nhân viên tư vấn" (D-m5-075); hotline thay người trực (D-m5-076); mốc mới là việc của bạn, chờ họp thứ 6 11/12 với chú.

## Việc chặn và bước tiếp

- **D-m5-078 (D-lead-099, 10/12):** sao lưu ngoài máy gác tới trước chạy thật; bỏ phần "bản ngoài máy" khỏi M5-092 và khỏi việc chặn, Go/No-go. Sao lưu trên máy + khôi phục thử giữ.
- App Review: chưa thấy biên nhận; Go/No-go: chờ SMK 16 ca .98 + SHA ứng viên; SMK-014 + N13 chờ cổng 8446 + token (Toàn qua phiên lead, Phúc G-048). Khách thật vẫn chờ pháp chế đợt 2 + bạn duyệt (D-m5-072/074).
- M5-114 (`m5/M5-114-ra-go-no-go-1811`, 2 commit) và M5-162 (`m5/M5-162-token-tam`, 1 commit) còn là nhánh ngoài `main`; M5-162 còn Cần sửa trên Sheet (receipt duyệt diff R3).
- Phiếu `wp/`: M5-137, 138 XONG; M5-162 CHUYỂN TÀI. Không phiếu nào đang dở; không khoá tệp. `hop-thu/m5-*`: không có.
- Bước tiếp: theo trả lời m5.66/m5.67; sau lượt rà chấm lại `SAN_SANG.md` (`/ke-hoach m5`).

Bằng chứng lượt trước: [rà 27/11](ra-soat/2026-11-27-tai.md). [SAN_SANG](SAN_SANG.md) giữ bằng chứng 27/11, cần chấm lại sau lượt rà mới.
