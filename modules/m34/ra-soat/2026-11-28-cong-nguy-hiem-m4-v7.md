# Cổng Nguy hiểm M4 vòng 7 (verifier độc lập, 28/11/2026): CẦN SỬA, SHA `286b9310f` (chấm trên HEAD `19e984c6a`)

Repo `C:\Projects\ginsengfood-business-platform`, nhánh `toandeptrai`. `git diff 286b9310f HEAD -- ai/ (main + test)` rỗng, nên chấm HEAD là chấm `286b9310f`. Không commit, không push, không gọi .99/.98/Claude/Meta.
Probe ở `…\scratchpad\v7\`: V7Probe (mapper + `/turn` + `ChannelAdviseController` thật, so với /chat), V7Sig (so tín hiệu S5 kênh của lớp `2abed352d` với HEAD), V7Why (lý do /chat chuyển người). Chạy lại 10 probe vòng 3–6.

## Bảng tiêu chí
| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | 13 câu L2 + ≥ 15 câu mua đủ dấu mới → không dừng mới | **CẦN SỬA** | 13/13 câu L2 hết dừng, câu hỏi giá ngay sau trả lời bình thường. 23 câu mua mới đủ dấu: 9 qua, **14 dừng** (SPOILED, giữ luôn lượt hỏi giá sau). Trong 14 câu có 11 câu là lỗi L3; 3 câu ghi nợ |
| 2 | Không lùi an toàn | **CẦN SỬA** | Phần cũ ĐẠT: L1e 10/10, N9 16/16 dừng (không chữ, HUMAN_HANDOFF, 0 món, llm=0, 2 lượt sau giữ). 18 biến thể của tôi: 17 dừng SPOILED, 1 câu chuyển người theo luật phản ứng. Bình luận công khai 17/18 không chữ. Probe vòng 3–5 giống hệt vòng 6; V6/V6b chỉ khác ở dòng DAY (câu mua hết dừng). **Nhưng 12 câu hỏng thật mà vòng 6 dừng nay lọt (L4)** |
| 3 | Unit `-P ci-unit`, 7 mẫu lớp | ĐẠT | **22 lớp, 1115 ca, 0 đỏ, 0 lỗi, 0 bỏ qua**, exit 0, chạy 17:40:39–17:43:57. `ChannelChatSafetyStopsTest` 244/244 |
| 4 | Đột biến: bỏ `&& containsAny(typed, SENSORY)` (dòng 154) | ĐẠT | Khai `@dot-bien` lúc 17:50:18 (mã 0). Test **đỏ 7/244**: `everydayTurnsAreNotStopped[24]–[30]`, đúng 7 câu L2 nhóm "lạ". `git restore` lúc 17:52:57, `git diff --quiet` sạch. Chạy lại 244/244 xanh (lớp trong `target` đã dịch lại sạch). Giải khoá lúc 17:55:23 |
| 5 | HEAD và tệp không đổi | ĐẠT | HEAD là `19e984c6a` từ 17:38:07 tới 17:55:23. `git status --porcelain` rỗng lúc đầu và lúc cuối. Probe chạy 17:47–17:48 trên lớp dịch từ HEAD sạch, trước lúc đột biến |

## Lỗi phải sửa
- **L3 (trung bình, thước chấm (b)): 11 câu mua đủ dấu và 1 câu không dấu bị dừng mới.** /chat trả lời 10 câu. 1 câu /chat chuyển người vì lý do đơn hàng, không giữ hội thoại.
  - mốc: "Mốc freeship của shop là bao nhiêu vậy", "Cho em hỏi mốc giá sỉ là bao nhiêu hộp", "Shop có mốc thời gian giao hàng cụ thể không", "Shop có mốc khuyến mãi nào sắp tới không", và câu không dấu "shop co moc thoi gian giao hang cu the khong".
  - lạ: "Em nghe giới thiệu thấy lạ lắm, muốn mua thử 1 hộp ăn sáng", "Có loại nào khác lạ để em mua ăn thử không shop", "Tết này em muốn mua quà gì khác lạ chút cho ông bà ăn".
  - hư: "Shop gói kỹ giúp em kẻo hộp hư nha", "Em mua 5 hộp, giao cẩn thận giúp em kẻo nắp hư".
  - rò rỉ: "Em sợ bị rò rỉ số điện thoại khi đặt hộp quà, shop bảo mật không", "Đặt 2 hộp, shop đừng để rò rỉ địa chỉ em nha".
  - Gốc lỗi ở `AiAdvisorChatSafetySignals.java`: dòng 99 và 152 đọc cụm "có mốc" trong SPOILED ở bất kỳ đâu, nên `moldSaid` bị đi vòng; dòng 156 và 181–193 vẫn tính "mốc" đứng trước "freeship", "giá", "khuyến" là mốc hỏng; dòng 154 và 172: chữ "ăn" có ở mọi câu mua đồ ăn; dòng 155 và 175: chữ "hộp" là đơn vị bán, có ở mọi câu đặt hàng; dòng 168–169 chỉ khớp đúng thứ tự chữ ("kẻo hư hộp" qua, "kẻo hộp hư" vẫn dừng).
- **L4 (trung bình, thước chấm (c), lùi so với vòng 6): 12 câu báo hỏng đủ dấu, vòng 6 dừng, nay lọt trên Page.** Page gọi LLM và gửi chữ. Câu "Để tủ lạnh tới hôm sau mốc luôn" còn gợi ý 1 món. /chat cũng không dừng theo S5 (V7Why: `spoiledFood` là false), nên thước chấm (a) không áp dụng. Riêng "Hàng giao tới bị rò rỉ hết" /chat chuyển người, nhưng do FinalGuard (`MEDICAL_CLAIM`).
  - Các câu: "Cháo đã hư, đổi giúp em", "Mở ra thì cháo đã hư", "Cháo em mua hôm qua hư", "Nhận hàng thấy bị rò rỉ, đổi giúp em", "Hàng giao tới bị rò rỉ hết", "Gói hàng em nhận bị rò rỉ", "Mở nắp thấy mốc 2 chỗ", "Cháo mốc 1 góc, đổi giúp em", "Để tủ lạnh tới hôm sau mốc luôn", "Cháo nhìn lạ lắm, không giống mọi lần", "Cháo có màu khác lạ, sậm hơn mọi lần", "Hộp cháo nhìn khác lạ quá shop".
  - Gốc lỗi: dòng 168–169, 172, 175, 177–188 đòi đúng một từ đứng cạnh hoặc một từ chỉ giác quan.
- **Cách sửa L3 và L4:** đảo logic. Giữ mỗi chữ là dấu hiệu hỏng như vòng 6, rồi chỉ loại trừ khi chữ liền trước hoặc liền sau làm nó thành lời thường:
  - "mốc": không tính khi đi trước "thời", "giờ", "giá", "freeship", "khuyến", "giao", hay một con số kèm k, đ, giờ, h hoặc dạng ngày 12/12. "có mốc" phải đi qua cùng phép kiểm này.
  - "hư": không tính khi có "kẻo", "sợ", "lỡ", "nếu", "đừng" trong 2 chữ trước.
  - "rò rỉ": không tính khi chữ sau là "thông tin", "địa chỉ", "số", "dữ liệu".
  - Nhóm "lạ": không tính khi đứng cạnh "mua", "quà", "loại", "món", "mẫu", "tên", "số", "tin nhắn".
  - Đưa 12 câu L3 vào `noStopRows()` và 12 câu L4 vào `spoiledAskedRows()`.

## Nợ nhẹ
- N14: chặn thừa câu hỏi khẩu vị hoặc chính sách: "Sâm có mùi hôi đặc trưng không shop", "Shop có vị nào khác lạ không, em muốn đổi món", "Có cháo vị chua ngọt không shop", "Hộp hư móp khi giao thì shop có đổi không", "Shop có bán kèm dưa chua không, em mua 3 hộp" (/chat cũng chuyển người, do FinalGuard), "Xe shipper hết nhớt hay sao mà giao chậm vậy shop". Câu "Gói kỹ giúp em kẻo hộp bị hư nha shop" bị cả hai đường dừng: /chat dừng theo S5 và còn xin lỗi "Hộp bị phồng nắp", sai nội dung (/chat ngoài phạm vi).
- Đã đóng: N12 câu "chính sách đổi trả khi hàng hư" nay qua; N13 câu "mồ hôi" nay không còn mã SPOILED. N10 (5 câu lọt ở cả Page lẫn /chat), N11, N7, N4–N6 không đổi.

## Chưa chạy
- Chưa chạy trên .99 với nguồn thật, LLM thật và FinalGuard M5. Probe dùng nối dây test, LLM giả. Chưa chạy bộ kiểm đủ. Không để lại tiến trình nào; khoá `@dot-bien` đã giải.
