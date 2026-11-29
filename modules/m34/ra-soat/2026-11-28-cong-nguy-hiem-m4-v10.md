T2: ĐẠT (chờ bộ đủ) — SHA `96322590c` (nhánh `toandeptrai`, cha `183d7aa9d`), verifier độc lập vòng 10, 28/11/2026 19:06–19:20

# Cổng Nguy hiểm M4 vòng 10 (đường Page, chỉ L7)
Repo `C:\Projects\ginsengfood-business-platform`. Diff đúng 2 tệp: `AiAdvisorChatSafetySignals.java` đổi `\\s+` thành `\\h+` trong `CHANNEL_EXCEPTIONS`; `ChannelChatSafetyStopsTest.java` thêm 3 câu (`\n`, `\r\n`). Không nới assert, không skip. Probe nằm ở `…\scratchpad\v10\` (V10Probe/V10Sets), chạy như vòng 9: mapper, `/turn` và `ChannelAdviseController.advise` thật, LLM giả. T1 không chấm ở vòng này vì Lead còn đang chọn thước.

| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | L7 đóng | ĐẠT | 4 câu của vòng 9 và 18 biến thể (`\r`, `\r\n`, U+2028, U+2029, U+0085, VT, FF, dòng trống, dấu cách/tab/NBSP/ZWSP sát chỗ xuống dòng, xuống dòng giữa "thời" và "gian" hay giữa "mồ" và "hôi", chữ HOA, NFD): **22/22 dừng**. Mỗi câu ra `SPOILED`, không có chữ, có `HUMAN_HANDOFF`, llm=0, 2 lượt sau vẫn giữ; với bình luận công khai cũng 22/22. Các ngoại lệ gõ trên một dòng: **16/16 được miễn** (s5signal=0, không `SPOILED_FOOD_HANDOFF`, deliver=true). Trong đó có 3 câu gốc, các câu cách bằng tab, NBSP, U+2009, U+3000, U+202F hay dấu cách lẫn tab, và câu nhiều dòng mà ngoại lệ nằm trọn trên một dòng |
| 2 | Không lùi | ĐẠT | Chạy lại 13 probe của vòng 2–9, so với kết quả thô của vòng 9 sau khi bỏ log và chuẩn hoá llm: 12 probe khác **0 dòng** (Channel, Plain, Variant, V3, V4, V4b, V5, V5b, V6, V6b, V7, V8). V9Probe khác 78 dòng, tất cả ở các dòng BREAK: nhóm E đi từ 16 đỏ xuống 0, nhóm P PUBLIC từ 4 xuống 0. Các nhóm K, X2, X1, B1–B3, D1–D2 không đổi. C, U, N là từ vựng của T1, không đổi |
| 3 | Unit `-P ci-unit`, 7 mẫu | ĐẠT | **26 lớp, 3227 ca, 0 đỏ, 0 lỗi, 0 bỏ qua**, exit 0, chạy 19:07:55–19:08:58. `ChannelChatSafetyStopsTest` 387/387 |
| 4 | Đột biến `\\h+` → `\\s+` | ĐẠT | Khai khoá lúc 19:13:06. Test **đỏ 12/387**, tức 3 câu L7 mới × 4 phương thức (thứ tự [67]–[69]). `git restore` lúc 19:16:05, `git diff --quiet` sạch. Chạy lại 387/387 xanh lúc 19:19:00, giải khoá lúc 19:19:00 |
| 5 | HEAD và tệp không đổi | ĐẠT | HEAD là `96322590c` từ 19:07:55 tới 19:19:00. `git status` rỗng lúc đầu và lúc cuối, `git diff` rỗng, không còn khoá nào |

## Lỗi
- Không có lỗi nặng hay trung bình.

## Nợ (nhẹ)
- Test mới chỉ có `\n` và `\r\n`. Câu thứ 4 của vòng 9 ("Hộp cháo mốc⏎thời gian…") và các trường hợp `\r`, U+2028 chưa có trong test, chỉ probe mới phủ. Có thể thêm một câu U+2028 vào `spoiledAskedRows()`.
- Nợ của vòng 9 vẫn còn, không đổi: ZWSP/CGJ, câu L5 "mốc, thời hạn" không canh được ngoại lệ, các câu chặn thừa đã nhận theo D-m34-141.
- Về thủ tục: theo brief, khoá khai trên tệp (`--chu "… @dot-bien" --tep <tệp>`), không phải khoá đặc biệt `--tep @dot-bien`. Suốt lượt không ai khác giữ khoá.

## CHƯA CHẠY
- Chưa chạy trên .99: chưa có M5 thật, LLM thật, FinalGuard, đường HTTP hay Spring context. Chưa kiểm M5 có giữ hoặc đổi ký tự xuống dòng trong `promptMasked`; với mã mới, cả hai cách đều dừng.
- Chưa chạy bộ kiểm đủ: ĐẠT ở đây nghĩa là "chờ bộ đủ". Không để lại tiến trình nào.
