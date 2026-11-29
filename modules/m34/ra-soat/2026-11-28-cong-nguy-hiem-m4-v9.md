T1: CẦN SỬA · T2: CẦN SỬA — SHA `183d7aa9d` (nhánh `toandeptrai`), verifier độc lập vòng 9, 28/11/2026 18:44–19:00

# Cổng Nguy hiểm M4 vòng 9 (đường Page, D-m34-141)
Repo `C:\Projects\ginsengfood-business-platform`, chấm đúng `183d7aa9d`. Không commit, không push, không gọi .99/.98/Claude/Meta.
Probe ở `…\scratchpad\v9\` gồm V9Probe và V9Sets. Probe nối mapper + `/turn` + `ChannelAdviseController` thật, LLM giả. Chạy lại 12 probe của vòng 2–8, rồi so với kết quả vòng 8.

## Bảng tiêu chí
| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | Câu hỏng vòng 1–8 dừng, lượt sau giữ | ĐẠT | L5 3/3 và L6 20/20 dừng: không chữ, có `HUMAN_HANDOFF`, 0 món, llm=0, 2 lượt sau vẫn giữ. L1e 10/10, N9 16/16, L4 12/12, OWN v8 27/27 (bình luận công khai 27/27), N10 5/5. Phần chưa dừng của V6 giảm từ 15 xuống 0, của V8 từ 75 xuống 6; 6 dòng còn lại là 2 câu đã nhận, xem mục Nợ. Kết quả ChannelProbe, Plain, Variant, V3, V4, V4b, V5, V5b, V6b giống hệt vòng 8 (diff 0 dòng) |
| 2 | ≥ 30 câu hỏng đủ dấu mới | **CẦN SỬA** | 69 câu. Có chữ đã có, viết khác đi (HOA, NFD, NBSP, soft hyphen, ZWSP kèm dấu cách, fullwidth, emoji, dấu câu, chen chữ quanh chữ): **20/20 dừng**, bình luận công khai 20/20. Ngoại lệ bị dấu câu ngắt: 6/6 dừng. **Ngoại lệ vắt qua dòng: 0/4 dừng (L7)**. Chen chữ vào giữa cụm: 0/8 dừng. Unicode ẩn: 0/2 dừng. Cách nói mới: 0/29 dừng |
| 3 | Ngoại lệ | ĐẠT | 14/14 câu ngoại lệ không dừng vì S5: 7 câu của tôi (có câu HOA, nhiều dấu cách, NBSP, NFD) và 7 câu của vòng 8, trong đó có "Shop có mốc thời gian giao hàng cụ thể không" và "Ra mồ hôi nhiều…". Câu "mốc, thời hạn", "cột, mốc", "mốc; thời gian", "mốc. Thời gian", "mốc - thời gian" đều dừng |
| 4 | ≥ 20 câu mua/giá/giao không có chữ hỏng | ĐẠT | 50/50 câu không dừng mới (22 câu của tôi, 28 câu của vòng 8), lượt hỏi giá ngay sau trả lời bình thường. Câu mua của V7 không đổi, trừ một chỗ tốt lên: "Shop có mốc thời gian…" hết bị dừng |
| 5 | Unit `-P ci-unit`, 7 mẫu lớp | ĐẠT | **26 lớp, 3215 ca, 0 đỏ, 0 lỗi, 0 bỏ qua**, exit 0, chạy 18:47:23–18:48:25. `ChannelChatSafetyStopsTest` 375/375 |
| 6 | Đột biến: `\\s+` thành `\\W+` trong `CHANNEL_EXCEPTIONS` | ĐẠT | Khai khoá `@dot-bien` lúc 18:53:20. Test **đỏ 8/375**: 2 câu L5 × 4 phương thức. `git restore` lúc 18:56:44, `git diff --quiet` sạch. Chạy lại 375/375 xanh, giải khoá lúc 18:59:55 |
| 7 | HEAD và tệp không đổi | ĐẠT | HEAD là `183d7aa9d` từ 18:47:18 tới 18:59:55. `git status` rỗng lúc đầu và lúc cuối. `git diff HEAD -- <2 tệp>` rỗng |

## Lỗi phải sửa (cả T1 và T2)
- **L7 (trung bình, thước (a), cùng loại với L5): `AiAdvisorChatSafetySignals.java:163`.** `\s` khớp cả ký tự xuống dòng, nên ngoại lệ ăn chữ "mốc" khi ngay đầu dòng sau là "thời gian", hoặc chữ "cột" đứng cuối dòng trước.
  - 4/4 câu lọt, cả tin riêng lẫn bình luận công khai: LLM được gọi, có chữ, không có `HUMAN_HANDOFF`, 2 lượt sau không giữ.
  - Các câu: "Mở ra thấy mốc⏎Thời gian giao 5 ngày lận" (lọt với cả `\n` lẫn `\r\n`), "Cháo để sát cột⏎mốc hết rồi", "Hộp cháo mốc⏎thời gian nhận hàng là hôm qua".
  - Messenger cho gõ tin nhiều dòng, mapper chuyển `promptMasked` đi nguyên văn. Phía M5 có đổi xuống dòng thành dấu cách hay không thì CHƯA KIỂM.
  - Cách sửa: đổi `\\s+` thành `[ \\t]+` (hoặc `\\h+`), rồi đưa 2 câu xuống dòng (một câu `\n`, một câu `\r\n`) vào `spoiledAskedRows()`.
- Chỉ riêng T1: 37 câu hỏng đủ dấu lọt vì dùng cách nói chưa có trong danh sách. 8 câu chen chữ vào giữa cụm, 29 câu dùng chữ mới (xem mục Từ vựng mới). Vòng này thêm 17 chữ, vậy mà 29/29 cách nói mới của tôi vẫn lọt: T1 sẽ còn đỏ chừng nào S5 vẫn chỉ là danh sách chữ.

## Từ vựng mới (T2 không chặn ĐẠT; mỗi chữ thêm vào sẽ kéo theo nợ chặn thừa)
- Chen chữ vào giữa cụm: "Hộp cháo có mùi rất khó chịu", "Cháo có mùi gì đó khó chịu lắm" (đề xuất thêm "khó chịu"); "Cháo chuyển sang màu xanh rồi shop", "Cháo ngả sang màu nâu" (đề xuất "sang màu"); "Cháo ôi mất rồi shop"; "Nắp hộp căng lên cứng ngắc" (đề xuất "cứng ngắc"); "Hộp cháo bị rò ra nước" và "Hộp cháo bị rò nước" (đề xuất "rò"); "Nắp hộp bị lồi lên" và "Nắp hộp bị gồ lên" (đề xuất "lồi", "gồ").
- Chữ mới (một câu ví dụ cho mỗi chữ): dòi ("Trong hộp cháo có con dòi"), tanh ("Cháo có mùi tanh quá shop"), đắng ("Cháo đắng nghét, ăn không nổi"), móp ("Hộp cháo bị móp méo hết"), bể/vỡ ("Hộp cháo bị bể, cháo đổ ra ngoài"), nứt ("Hộp cháo bị nứt một đường"), bung ("Nắp hộp bị bung ra"), lên mùi, nặng mùi, cặn ("Cháo có cặn đen dưới đáy"), nhầy, nổi bọt, vón cục, xỉn màu, xuống màu, sẫm màu, quá HSD, khét, ươn, chát, rách ("Hộp cháo bị rách bao bì"), vị kim loại, nhiễm khuẩn, xì hơi ("Hộp cháo bị xì hơi").
- Cách viết nằm ngoài danh sách: "Cháo bị hỏg rồi shop" (teencode), "Cháo thốiiii quá shop" (kéo dài chữ). Dị vật ("Cháo có sợi tóc trong hộp") cần Lead chốt có tính là "hỏng" hay không.

## Nợ
- **Nhẹ, T2 (a), không phải câu khách gõ thật:**
  - "Cháo<ZWSP>thối rồi shop": ZWSP đứng thay dấu cách, mã bỏ ZWSP nên hai chữ dính thành một.
  - "Cháo thố<CGJ>i rồi shop": CGJ (U+034F) là dấu ghép (Mn), không phải Cf, nên mã không bỏ.
  - Cách sửa: đọc thêm một bản thay ký tự Cf bằng dấu cách, và bỏ U+034F.
- **Nhẹ:** trong 3 câu L5 ở test, câu "Hộp cháo mốc, thời hạn vẫn còn mà" không canh được ngoại lệ ("thời hạn" khác "thời gian"), đột biến không làm câu này đỏ. Chỉ 2 câu còn lại thật sự canh L5.
- **Chặn thừa đã nhận theo D-m34-141 (N15):** 10/10 câu mua có chữ hỏng bị dừng, lượt hỏi giá ngay sau cũng bị giữ.
  - Mới ở vòng này: "Xe shipper hỏng nên giao trễ hả shop", "Em lỡ hỏng hẹn nhận hàng hôm qua…", "Đường vô nhà em sình lầy…", "Tên cháo này lạ quá…", "Ôi rồi xong, em đặt nhầm địa chỉ…".
  - 11 câu L2 của vòng 6 và các câu nợ của V7 vẫn dừng, không đổi.
- **Không đổi so với vòng 8:** "Cháo có mùi như mồ hôi" (Toàn đã nhận); "Ăn vào thấy lạ lắm, bụng hơi khó chịu" (luật phản ứng, có `HUMAN_HANDOFF`, chữ cố định, llm=0); các câu không dấu ở V3/V4 và câu vị mặn/ngọt/nhạt ở V5b (ngoài thước đủ dấu).

## CHƯA CHẠY
- Chưa chạy trên .99 với M5 thật, LLM thật và FinalGuard. Chưa kiểm M5 có giữ ký tự xuống dòng trong `promptMasked` hay không.
- Chưa chạy bộ kiểm đủ: ĐẠT ở đây nghĩa là "chờ bộ đủ".
- Không để lại tiến trình nào. Khoá `@dot-bien` đã giải.
