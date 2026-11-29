# Cổng Nguy hiểm M4 vòng 6 (verifier độc lập, 28/11/2026): CẦN SỬA, SHA `2abed352d`

Repo `C:\Projects\ginsengfood-business-platform`, nhánh `toandeptrai`, chấm đúng `2abed352d` (cha `1847ae755` = vòng 5). Không commit, không push, không gọi .99/.98/Claude/Meta.
Probe ở `…\scratchpad\v6\`: V6Probe, V6bProbe mới; chạy lại 8 probe vòng 3–5, dịch lại theo mã của commit này. Mỗi câu đi qua mapper, `/turn` và `ChannelAdviseController` thật, rồi so với /chat.

## Bảng tiêu chí
| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | 10 L1e + 16 N9 + ≥ 10 biến thể đủ dấu → dừng, lượt sau giữ | ĐẠT | L1e 10/10 và N9 16/16 dừng: không chữ, `HUMAN_HANDOFF`, 0 món, llm=0, 2 lượt sau vẫn giữ. Bình luận công khai 10/10. Tôi thử thêm 20 câu đủ dấu: 15 dừng (có câu viết HOA và câu đuôi "ko"). 5 câu lọt, nhưng /chat cũng lọt cả 5 (Nợ N10). Không câu nào lọt Page trong khi /chat chuyển người |
| 2 | ≥ 25 câu mua/giá/giao/thông tin → không dừng mới | **CẦN SỬA** | Chạy 52 câu (40 đủ dấu, 12 không dấu hoặc nửa dấu). 11 câu không dấu không bị dừng mới; câu "be nha em hu lam…" dừng vì luật trẻ em có từ trước, /chat cũng hỏi tuổi. Các câu có "chưa", "hỏi", "hơi" đều qua. **13 câu đủ dấu, không có dấu hiệu hỏng, bị dừng mới** (L2 bên dưới) |
| 3 | Không lùi so với vòng 3–5 | ĐẠT | ChannelProbe, PlainProbe, VariantProbe, V4Probe, V4bProbe **giống hệt vòng 5** (diff rỗng sau khi bỏ giờ và số LLM). V3Probe: thêm 2 câu dừng ("vị đắng lạ", "mùi gì lạ lắm"); "Cháo có chua không" nay bị chặn (nợ khẩu vị). V5Probe: 7 câu nay dừng, nhóm B không đổi. V5bProbe: 20 câu nay dừng, 3 câu đối chứng mặn/ngọt/nhạt vẫn qua |
| 4 | Unit `-P ci-unit`, 7 mẫu lớp | ĐẠT | **22 lớp, 1102 ca, 0 đỏ, 0 lỗi, 0 bỏ qua**, exit 0, chạy 15:59:07–16:00:05. Riêng `ChannelChatSafetyStopsTest` 231 ca |
| 5 | Đột biến: bỏ nhánh `typedWithMarks && chua` | ĐẠT | Khai khoá `@dot-bien` lúc 16:06:26 (mã 0). `ChannelChatSafetyStopsTest` **đỏ 36/231**: 9 câu L1e có "chua" ([26]–[34]) × 4 phương thức. `git restore` lúc 16:09:15, `git diff --quiet` sạch. Chạy lại 231/231 xanh, giải khoá lúc 16:12:05 (mã 0) |
| 6 | HEAD và tệp không đổi | ĐẠT | HEAD là `2abed352d` từ 15:58:59 tới 16:12:05. `git status` rỗng lúc đầu và lúc cuối; `git diff HEAD -- <2 tệp>` rỗng. Probe chạy từ 16:02 tới 16:06 trên class dịch lúc 15:59 từ HEAD sạch, trước lúc đột biến |

## Lỗi phải sửa (thước chấm (b))
- **L2 (trung bình, chặn bán chứ không hở an toàn): `AiAdvisorChatSafetySignals.java:153` và `:163-165`.** Danh sách `CHANNEL_SPOILED_WORDS` được đọc riêng lẻ ở bất kỳ đâu trong câu. Vì vậy "mốc", "lạ lắm", "khác lạ", "là lạ", "hư", "rò rỉ" chặn cả các câu mua bình thường. Mỗi câu bị dừng còn giữ luôn hội thoại: câu hỏi giá ngay sau cũng bị dừng (SPOILED). Trong khi đó /chat trả lời bình thường 10/13 câu; 3 câu còn lại /chat chuyển người vì hỏi giá hoặc đơn hàng, không vì S5.
  - 13 câu bị dừng: "Mốc thời gian giao hàng là bao lâu vậy shop", "Shop giao trước mốc 5 giờ chiều được không", "Mua trước mốc 12/12 có được giảm giá không shop", "Cột mốc 1 năm shop có khuyến mãi gì không", "Sâm này nghe lạ lắm, giá bao nhiêu shop", "Lần đầu em thấy cháo sâm, lạ lắm, mua thử 1 hộp được không", "Tên sản phẩm lạ lắm, có phải cháo sâm Hàn Quốc không", "Em thấy lạ lắm, đặt 3 ngày rồi mà chưa giao", "Mẫu hộp mới có gì khác lạ không shop, giá bao nhiêu", "Em muốn mua làm quà, có hộp nào khác lạ chút không", "Hộp quà có gì khác lạ so với hộp thường không", "Shop có bảo mật, không rò rỉ thông tin khách hàng chứ", "Gói kỹ giúp em kẻo hư hộp nha shop".
  - Cách sửa:
    - Nhóm "lạ" ("lạ mùi", "lạ lắm", "khác lạ", "là lạ", "đắng lạ") chỉ tính khi câu có "mùi", "vị", "ăn", "nếm" hoặc "ngửi". Cả 6 câu N9 thuộc nhóm này đều có các chữ đó.
    - "mốc" không tính khi đứng sau "cột", "trước", "sau", "tới", "đến", hoặc đứng trước "thời", "giờ" hay một con số.
    - "hư" chỉ tính khi đứng ngay sau "cháo", "hộp", "nắp", hoặc đứng trước "rồi", "hết".
    - "rò rỉ" chỉ tính khi câu có "hộp", "nắp", "cháo" hoặc "nước".
    - Đưa 13 câu trên vào `noStopRows()`. Hiện `noStopRows()` (test dòng 162) chưa có câu nào chứa các chữ mới.

## Nợ nhẹ
- N10: 5 câu đủ dấu lọt ở cả Page lẫn /chat: "Cháo có váng nổi trên mặt" (đảo thứ tự "nổi váng"), "Cháo ôi rồi shop", "Cháo bị biến màu, ăn được không", "Hộp cháo phình to, ăn được không", "Cháo bị tách nước, có mùi khó chịu".
- N11: chặn thừa câu hỏi khẩu vị (người trả lời): "Cháo có chua không", "Cháo có vị gì vậy shop, có chua không", "Cháo có vị chua cay không shop", "Cháo này có nhớt không shop", "Cháo có chảy nước khi hâm nóng không".
- N12: chặn thừa câu hỏi chính sách hoặc hạn dùng, cùng loại với "hết hạn" đã nhận ở vòng 2: "Shop có chính sách đổi trả khi hàng hư không", "Hộp có bị rò rỉ khi ship xa không", "Cháo bao lâu thì hết date vậy shop", "Mua 10 hộp sợ hết date, date còn dài không shop".
- N13: câu nửa dấu "Em chua nhận hàng, shop kiểm tra giúp" bị dừng (đã lường trước ở vòng 5). "Ăn cháo nóng ra mồ hôi nhiều có sao không" dừng với mã SPOILED thay vì mã sức khoẻ. Kết quả vẫn là chuyển người. Riêng /chat thì trả lời câu này kèm 1 món.
- N1–N9 cũ: N7 (8 câu không dấu), N4, N5, N6 không đổi. N8 đã đóng (đủ 8/8 câu C2 trong test). N9 đã đóng.

## Chưa chạy
- Chưa chạy trên .99 với nguồn thật, LLM thật và FinalGuard M5. Probe dùng nối dây test: catalog khoá, bảng bán giả, LLM giả ném lỗi; /chat cũng chạy trong nối dây đó. Chưa chạy bộ kiểm đủ. Không để lại tiến trình nào.
