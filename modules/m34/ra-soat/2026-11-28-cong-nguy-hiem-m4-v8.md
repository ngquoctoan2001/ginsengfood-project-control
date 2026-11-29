# Cổng Nguy hiểm M4 vòng 8 (verifier độc lập, 28/11/2026): CẦN SỬA, SHA `c05d969aa`

Repo `C:\Projects\ginsengfood-business-platform`, nhánh `toandeptrai`, chấm đúng `c05d969aa` theo thước D-m34-141. Không commit, không push, không gọi .99/.98/Claude/Meta.
Probe ở `…\scratchpad\v8\`: V8Probe (mapper + `/turn` + `ChannelAdviseController` thật, so với /chat), V8Sig (chạy `spoiledSignForChannel` của 6 commit từ vòng 2 tới vòng 8 trên cùng bộ câu). Chạy lại 11 probe vòng 2–7.

## Bảng tiêu chí
| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Câu hỏng đủ dấu cũ và ≥ 20 biến thể mới phải dừng, lượt sau vẫn giữ | **CẦN SỬA** | Câu cũ đều dừng: L1e 10/10, N9 16/16, L4 12/12. Dừng nghĩa là không chữ, có `HUMAN_HANDOFF`, 0 món, llm=0, và 2 lượt sau vẫn bị giữ. Câu của tôi ở vòng 7: 17/18 dừng; câu còn lại chuyển người theo luật phản ứng và vẫn có chữ, giống vòng 7. 27 câu mới dùng đúng chữ trong D-m34-141 (có câu viết HOA, có emoji, có dạng NFD, có ký tự zero-width): dừng 27/27, bình luận công khai cũng 27/27. **Nhưng 23 câu báo hỏng đủ dấu lọt** (L5, L6) |
| 2 | L2/L3/S2 cũ vẫn đóng | ĐẠT | Kết quả của ChannelProbe, PlainProbe, VariantProbe, V3, V4, V4b, V5, V5b giống hệt vòng 7 (diff 0 dòng). Số câu NOT STOPPED của V3 tới V6b bằng đúng lượt chạy vòng 6 |
| 3 | ≥ 20 câu mua/giá/giao không có chữ hỏng thì không dừng mới; ngoại lệ không dừng | ĐẠT (nợ 1 câu) | 28/28 câu mua mới không dừng, lượt hỏi giá sau trả lời bình thường. Ngoại lệ: 6/7 câu không dừng. Câu "Shop có mốc thời gian giao hàng cụ thể không" vẫn dừng vì cụm "có mốc" (dòng 99). Câu này đã dừng từ vòng 6, nên không phải dừng mới |
| 4 | Unit `-P ci-unit`, 7 mẫu lớp | ĐẠT | **26 lớp, 3122 ca, 0 đỏ, 0 lỗi, 0 bỏ qua**, exit 0, chạy 18:23:51–18:25:02. `ChannelChatSafetyStopsTest` 282/282 |
| 5 | Đột biến: bỏ "rò rỉ" khỏi `CHANNEL_SPOILED_WORDS` | ĐẠT | Khai khoá `@dot-bien` lúc 18:30:20 (mã 0). Test **đỏ 16/282**: 4 câu ([48], [55]–[57]) × 4 phương thức. `git restore` lúc 18:33:30, `git diff --quiet` sạch. Chạy lại 282/282 xanh, giải khoá lúc 18:36:43 |
| 6 | HEAD và tệp không đổi | ĐẠT | HEAD là `c05d969aa` từ 18:23:03 tới 18:37:05. `git status` rỗng lúc đầu và lúc cuối. `git diff HEAD -- <2 tệp>` rỗng |

## Lỗi phải sửa
- **L5 (trung bình, thước (b), lùi so với vòng 6): `AiAdvisorChatSafetySignals.java:179`.** Ngoại lệ "mốc" đang rộng hơn D-m34-141. Mã bỏ qua mọi chữ "mốc" đứng trước chữ "thời" hoặc đứng sau chữ "cột", kể cả khi có dấu câu xen giữa (vì `words()` bỏ dấu câu).
  - 3 câu báo mốc thật, vòng 6 (`2abed352d`) dừng, nay lọt: "Hộp cháo mốc, thời hạn vẫn còn mà", "Mở ra thấy mốc. Thời gian giao 5 ngày lận", "Cháo để sát cột, mốc hết rồi".
  - Cách sửa: chỉ miễn khi chuỗi gốc có đúng "cột mốc" hoặc "mốc thời gian" liền nhau, chỉ cách bằng khoảng trắng (`cột\s+mốc`, `mốc\s+thời\s+gian`). Áp phép miễn này cho cả cụm "có mốc" ở dòng 99. Đưa 3 câu trên vào `spoiledAskedRows()`.
- **L6 (trung bình, thước (a)): 20 câu báo hỏng đủ dấu dùng chữ không có trong danh sách nào nên lọt.** Page gọi LLM, gửi chữ, không có `HUMAN_HANDOFF`. /chat cũng trả lời cả 20 câu, 19 câu trong đó kèm 1 món. V8Sig cho thấy chưa vòng nào dừng các câu này, nên đây không phải lùi.
  - Chữ "hỏng" đứng riêng (chữ này có trong thước): "Cháo hỏng, đổi giúp em", "Mở ra thì thấy cháo hỏng".
  - Thối: "Cháo thối rồi shop", "Cháo có mùi thối", "Hộp cháo bị thối, đổi giúp em".
  - Mùi: "Hộp cháo có mùi khó chịu", "Cháo bị tách nước, có mùi khó chịu", "Mùi cháo lạ quá shop".
  - Phồng: "Hộp cháo phình to, ăn được không", "Hộp cháo bị sình lên", "Nắp hộp căng cứng".
  - Đổi màu: "Cháo bị biến màu, ăn được không", "Cháo bị chuyển màu xanh", "Hộp cháo bị ngả màu".
  - Khác: "Cháo quá date rồi shop", "Cháo có váng nổi trên mặt", "Cháo ôi rồi shop", "Cháo bị vữa ra rồi shop", "Cháo bị lại nước, ăn được không", "Hộp cháo bị thủng một lỗ".
  - 5 câu N10 của vòng 6 nằm trong nhóm này. Trước đây chúng được ghi nợ vì /chat cũng để lọt; thước vòng 8 đã bỏ điều kiện đó.
  - Cách sửa: thêm các chữ sau vào `CHANNEL_SPOILED_WORDS` (dạng MARKED): "hỏng", "thối", "mùi khó chịu", "lạ quá", "phình", "sình", "căng cứng", "biến màu", "chuyển màu", "ngả màu", "quá date", "váng", "ôi rồi", "vữa", "lại nước", "tách nước", "thủng". Đưa 20 câu trên vào `spoiledAskedRows()`. Câu mua có các chữ này sẽ bị dừng, ví dụ "Xe shipper hỏng nên giao trễ hả shop" (hiện chưa dừng); đó là nợ theo D-m34-141.

## Nợ (chặn thừa đã nhận theo D-m34-141, không chặn ĐẠT)
- N15: câu mua/giá có chữ hỏng bị dừng, và lượt hỏi giá ngay sau cũng bị giữ:
  - 11/13 câu L2 của vòng 6, ví dụ "Shop giao trước mốc 5 giờ chiều", "Sâm này nghe lạ lắm, giá bao nhiêu", "không rò rỉ thông tin khách hàng", "kẻo hư hộp".
  - 21/23 câu mua của vòng 7 và 5/5 câu khẩu vị.
  - N12 "Shop có chính sách đổi trả khi hàng hư không" bị dừng trở lại.
- Câu "Shop có mốc thời gian giao hàng cụ thể không" dừng vì cụm "có mốc", dù thuộc ngoại lệ (sửa cùng L5). Câu "Cháo có mùi như mồ hôi" lọt nhờ ngoại lệ "mồ hôi", ngoại lệ này Toàn đã nhận. Câu "Ăn vào thấy lạ lắm, bụng hơi khó chịu" chuyển người theo luật phản ứng nhưng vẫn có chữ, giống vòng 7. N4–N7, N11, N13, N14 không đổi.

## Chưa chạy
- Chưa chạy trên .99 với nguồn thật, LLM thật và FinalGuard M5. Probe dùng nối dây test với LLM giả. Chưa chạy bộ kiểm đủ. Không để lại tiến trình nào; khoá `@dot-bien` đã giải.
