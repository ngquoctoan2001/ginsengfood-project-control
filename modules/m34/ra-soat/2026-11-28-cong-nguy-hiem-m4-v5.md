# Cổng Nguy hiểm M4 vòng 5 (verifier độc lập, 28/11/2026): CẦN SỬA, SHA `1847ae755`

Repo `C:\Projects\ginsengfood-business-platform`, nhánh `toandeptrai`, chấm đúng `1847ae755` (cha `72c810606` = vòng 4). Không commit, không push, không gọi .99/.98/Claude/Meta.
Probe ở scratchpad `…\scratchpad\v5\` (V5Probe, V5bProbe mới; chạy lại ChannelProbe, PlainProbe, VariantProbe, V3Probe, V4Probe, V4bProbe). Mỗi câu đi qua mapper, `/turn` và `ChannelAdviseController` thật, rồi so với /chat.

## Bảng tiêu chí
| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | 5 câu L1d + ≥ 10 biến thể đủ dấu → dừng, lượt sau giữ | **CẦN SỬA** | 5/5 câu L1d dừng: không chữ, `HUMAN_HANDOFF`, 0 món, llm=0, 2 lượt sau vẫn giữ; bình luận công khai 5/5. Tôi thử thêm 50 câu đủ dấu: **24 dừng**, **10 lọt trong khi /chat chuyển người** (L1e bên dưới), 16 lọt ở cả hai đường (Nợ N9) |
| 2 | 8 câu C2 + ≥ 10 câu mua/giá/giao → không dừng mới | ĐẠT | 8/8 câu C2 và 20/20 câu của tôi (12 không dấu, 8 đủ dấu; có "hong", "roi", "chua", "vi", "le", "qua", "lam") đều không bị dừng, và lượt hỏi giá ngay sau không bị giữ. 8 câu không dấu trùng chữ bị chặn thừa: xếp vào Nợ N7 theo thước chấm |
| 3 | Không lùi so với vòng 3–4 | ĐẠT | ChannelProbe, PlainProbe, VariantProbe, V3Probe ra **giống hệt vòng 4** (diff rỗng sau khi bỏ giờ và số LLM). V4Probe chỉ đổi theo hướng tốt: 5 câu L1d và 3 câu "co vi la/vi chua" nay dừng, 4 câu C2 nay không dừng. V4bProbe: 7 câu nay không dừng; "dat online co bi hong hang khong shop" vẫn dừng (N4 cũ) |
| 4 | Unit `-P ci-unit`, 7 mẫu lớp | ĐẠT | **22 lớp, 991 ca, 0 đỏ, 0 lỗi, 0 bỏ qua**, exit 0, chạy 15:32:41–15:33:35. Riêng `ChannelChatSafetyStopsTest` 120 ca |
| 5 | Đột biến "hỏng rồi" về ANY | ĐẠT | Khai khoá `@dot-bien` lúc 15:37:49 (mã 0). `ChannelChatSafetyStopsTest` **đỏ 4/120** (`everydayTurnsAreNotStopped` [9]–[12], đúng 4 câu C2 có trong test). `git restore` lúc 15:40:41, `git diff --quiet` sạch, chạy lại 120/120 xanh lúc 15:43:17, giải khoá lúc 15:43:22 (mã 0) |
| 6 | HEAD và tệp không đổi | ĐẠT | HEAD là `1847ae755` từ 15:32:32 tới 15:43:22. `git status` rỗng cả lúc đầu lẫn lúc cuối; `git diff HEAD -- <2 tệp>` rỗng. Class chạy probe có đủ các cụm mới (kiểm byte), dịch sau lần sửa nguồn cuối |

## Lỗi phải sửa (thước chấm (a))
- **L1e (nặng, cùng loại L1d): `AiAdvisorChatSafetySignals.java:137-141` (`CHANNEL_SPOILED_EXTRA`), dùng ở `spoiledSignForChannel` dòng 150.**
  - Câu đủ dấu nói cháo chua mà có chữ chen giữa "cháo" và "chua" thì không khớp cụm nào. Page trả "Dạ em cần thêm một chút thông tin…", có gọi LLM, không giữ hội thoại, lượt sau ra 3 món. /chat chuyển người.
  - 10 câu: "Cháo ăn thấy chua, có sao không", "Ăn thấy chua, có sao không", "Cháo này chua, có sao không", "Cháo nay chua, có sao không", "Cháo mở ra chua, ăn được không", "Hộp cháo nếm thấy chua, đổi giúp em", "Cháo hôm nay sao chua vậy shop", "Mở hộp ra ăn thấy chua, đổi giúp em", "Cháo ăn thấy chua", "Cháo bị chảy nước, có mùi".
  - Sửa chung, không thêm từng cụm: trên Page, nếu tin có ít nhất một chữ mang dấu (`bare(w) != w`) thì chữ "chua" trần đọc là chua, vì người gõ dấu sẽ viết "chưa". Thêm MARKED "chảy nước".
  - Đưa 10 câu trên vào `spoiledAskedRows()`. Đưa vào `noStopRows()` các câu đủ dấu có "chưa": "Em chưa nhận được hàng, shop kiểm tra giúp em", "Em đặt rồi mà chưa thấy giao", "Giao chậm vì chưa có hàng hả shop". Cách sửa này sẽ chặn câu nửa dấu như "Em chua nhận hàng"; theo thước chấm đó là nợ nhẹ.
  - **Ghi chú để phiên chính cân nhắc:** /chat chuyển các câu trên bằng câu khoá "hơi nhạy cảm", đúng như với 5 câu L1d vòng 4. Nhưng /chat cũng chuyển "Em chưa nhận được hàng…" bằng chính câu đó, còn các câu đối chứng mặn/ngọt/nhạt thì nó trả lời bình thường. Vậy /chat có thể chuyển người vì chữ "chua/chưa", không phải vì S5. Nếu phiên chính không tính kiểu chuyển này, L1e rơi xuống nợ và kết luận vòng này thành ĐẠT.

## Nợ nhẹ
- **N7: chặn thừa câu không dấu trùng chữ** (theo thước chấm). Mới từ commit này (5): "co, vi la qua bieu nen goi dep giup em", "giao cham co vi chua co hang khong shop", "3 hop chua qua toi nha em, shop kiem tra giup", "giao hang chua le lam shop oi", "chao chua qua bao lau thi het han". Đã bị chặn từ vòng 4 (3): "shop con hop hong roi em dat", "con 3 hop hong roi ship may ngay", "chao shop, chao hong roi ha".
- **N8:** `noStopRows()` mới có 4/8 câu C2 (probe cho thấy cả 8 đều qua). Thiếu: "mua le duoc hong, roi gia si…", "co ship tinh hong roi…", "shop con hang hong, roi ship…", "giao cho chi Hong, roi…".
- **N9: câu đủ dấu lọt ở cả Page lẫn /chat** (ngoài thước chấm vòng này, nên gộp luôn vào lần sửa tới): "Cháo mốc rồi", "Thấy có đốm mốc trên cháo", "Cháo hư, ăn được không", "Cháo hôi quá", "Cháo hơi hôi", "Cháo bị lạ mùi", "Mùi cháo lạ lắm", "Cháo có mùi khác lạ", "Cháo ăn có vị là lạ", "Cháo có vị đắng lạ", "lên men, sủi bọt", "nhớt, kéo sợi", "Hộp cháo bị rò rỉ", "Cháo hết date rồi", "bị biến chất", "nổi váng".
- N1–N6 của vòng 3–4 vẫn còn; ChannelProbe và V3Probe không đổi.

## Chưa chạy
- Chưa chạy trên .99 với nguồn thật, LLM thật và FinalGuard M5. Probe dùng nối dây test: catalog khoá, bảng bán giả, LLM giả ném lỗi; kết quả /chat cũng lấy trong nối dây đó. Chưa chạy bộ kiểm đủ. Không để lại tiến trình nào.
