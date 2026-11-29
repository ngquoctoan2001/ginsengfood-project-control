# Cổng Nguy hiểm M4 vòng 3 (verifier độc lập, 28/11/2026): CẦN SỬA, SHA `19bc34135`

Repo `C:\Projects\ginsengfood-business-platform`, nhánh `toandeptrai`, chấm đúng `19bc34135` (cha `083a0475f` đã chấm ở vòng 2). Người chấm không phải người viết.
Không commit, không push, không gọi .99/.98/Claude/Meta. Probe nằm trong scratchpad (`…\scratchpad\v3\`, dùng lại probe vòng 2). Đột biến làm trong repo dưới khoá `@dot-bien`, đã trả lại.

## Bảng tiêu chí
| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | L1b đóng | **CẦN SỬA** | 9/9 câu vòng 2 và 16/16 biến thể chính của tôi, qua mapper + `/turn` + `ChannelAdviseController` thật: không chữ, `HUMAN_HANDOFF`, 0 món, không gọi LLM. Hai lượt sau ("gợi ý món", "giá bao nhiêu") vẫn bị giữ. Bình luận công khai 4/4 dừng. Các biến thể gồm câu không dấu ("hop chao co mui hoi…", "chao co vi chua chua…", "chao bi chua roi…", "moi nhan hang thay hop chao bi phong nap…"), dạng "có bị phồng nắp / mốc / hư / hỏng không", "mới nhận… thấy… mùi chua / mùi thiu / nắp hơi phồng" và "thiu rồi". **Còn hở 3 câu mà chat web chuyển người:** xem L1c |
| 2 | L2, L3, S2 vẫn đóng | ĐẠT | Chạy lại probe vòng 2. `ChannelProbe`: 31/31 câu phải dừng đều dừng, 62/62 lượt sau bị giữ. S2 5/5 dừng và lượt sau không bị giữ. Bình luận công khai 4/4. `VariantProbe` 21/21, `PlainProbe` (cấu hình mặc định, không LLM) 9/9. Vẫn còn 5 câu đi đường sức khoẻ có gọi LLM, như N4 vòng 2; kết quả trên kênh vẫn đúng |
| 3 | Chặn nhầm | **CẦN SỬA** | 30 câu thường của vòng 2: 25 câu qua. 5 câu bị dừng: 4 câu giống vòng 2, thêm "Giao hàng mất mấy ngày, có bị hư không" (đã chấp nhận theo thiết kế). Câu mới: "phong cách…", "Phòng em ở tầng 3…", "Vị cháo thế nào", "Cháo có vị gì", "Cháo có chua không", "mùi thơm", "Em mua vì là quà biếu…" (có dấu) **không** bị dừng. **Lỗi:** câu mua / giá / giao hàng gõ không dấu bị dừng và bị giữ cả hội thoại, xem C1 |
| 4 | Unit lọc (`-P ci-unit`, 12 mẫu lớp trong brief) | ĐẠT | **27 lớp, 2925 ca, 0 đỏ, 0 lỗi, 0 bỏ qua**, exit 0, chạy 14:41:54–14:43:27 (`ChannelChatSafetyStopsTest` 80, `AiAdvisorSpoiledSignsTest` 9, `EmergencyTurnTest` 1569, `ChildEmergencyFirstTest` 318, `HealthHandOffTest` 108, `M4012…` 106, `ChatSafetyM4018*` 491, `W4SpoiledSigns*` 8, `SpoiledComplaintHeld…` 5). So với vòng 2 (2880 ca): thêm 45 ca = 9 + 36. Không có ca 200 ms nào đỏ |
| 5 | /chat không đổi | ĐẠT | Chỉ có một chỗ gọi: `M4AdvisorTurnService.java:1734` (`chatSafetyStop` của `/turn`). Diff chỉ thêm mã; `spoiledFood` và `spoiledDishWord` không đổi. /chat trả **giống hệt vòng 2** cho 21 câu của `VariantProbe` (diff rỗng) |
| 6 | Đột biến trong repo | ĐẠT | Khai khoá lúc 14:45:35 (mã 0), giải khoá lúc 14:56 (mã 0). Chạy lọc `ChannelChatSafetyStopsTest`: M1 trả `spoiledSignForChannel` về `spoiledFood(said, true)`: **đỏ 36/80**. M2 bỏ `SPOILED_HONG` khỏi hàm mới: **đỏ 4/80** (câu "bị hỏng rồi"). M3 đọc lại câu đã cắt phần hỏi có/không: **đỏ 28/80**. Mỗi lần đều `git restore`, `git diff --quiet` sạch. Sau khi trả lại, chạy lại thì 80/80 xanh |
| 7 | HEAD và tệp không đổi | ĐẠT | HEAD là `19bc34135` từ 14:40:30 tới 14:56:27. `git diff HEAD -- <3 tệp>` rỗng, `git status` rỗng cả lúc đầu lẫn lúc cuối |

## Lỗi phải sửa trước khi bật Page
- **L1c (nặng, cùng loại L1b): `AiAdvisorChatSafetySignals.java:124` và `:142-146`.**
  - Ba câu Page vẫn để lọt, trong khi chat web chuyển người:
    - "chao bi hong roi an duoc khong": câu vòng 2 gõ không dấu. `SPOILED_HONG` chỉ nhận dạng có dấu; /chat bắt được nhờ `COMPLAINT_TERMS` "bi hong".
    - "Cháo chua quá, ăn được không" và "Mới nhận mà cháo chua lè, có sao không": không có cụm nào bắt chữ "chua" khi nói về cháo.
  - Page trả "Dạ em cần thêm một chút thông tin…", không `HUMAN_HANDOFF`, không giữ hội thoại; lượt sau ra 3 món.
  - Sửa: trong `spoiledSignForChannel` thêm "bị hỏng" và "hỏng rồi" dạng ANY (giống /chat). Thêm "chua quá", "chua lè", "chua lét", "cháo chua", "hộp chua" dạng MARKED, vì không dấu thì "chua" cũng là "chưa". Đưa 3 câu trên vào `spoiledAskedRows()`.
- **C1 (trung bình, chặn câu mua/giá cơ bản): `AiAdvisorChatSafetySignals.java:131-133`.**
  - Hai cụm `phrases(ANY, "vị chua", …, "vị lạ")` làm "vi chua" (vì chưa) và "vi la" (vì là) trong câu gõ không dấu bị đọc thành dấu hiệu hỏng.
  - Bốn câu sau đều bị S5 dừng **và giữ cả hội thoại**, lượt hỏi giá sau đó cũng chuyển người: "cho em dat 3 hop vi la qua bieu", "em muon mua 2 hop vi chua an thu bao gio", "gia bao nhieu vay shop, vi la lan dau em mua", "giao hang cham vi chua co hang a".
  - Sửa: đổi "vị chua" và "vị lạ" sang MARKED. Giữ "chua chua" ở dạng ANY: câu không dấu "vi chua chua" vẫn bị dừng. Thêm 4 câu trên vào `noStopRows()`.

## Nợ nhẹ
- N1 (Page và web cùng hở): "hop chao co phong khong thi an duoc" ("phồng" không dấu, vì "phong"/"phòng" mơ hồ), "Cháo có vị đắng lạ…", "Cháo có mùi gì lạ lắm…" (dấu hiệu bị tách, đã ghi là chỗ hở trong `AiAdvisorSpoiledSigns`).
- N2 (chặn thừa, người trả lời): "Cháo có vị chua không", "vị lạ miệng", "bánh phồng tôm", "Mã giảm giá có hết hạn không" (câu mới bị chặn từ commit này), "Voucher hết hạn chưa" (đã có từ trước), "Cháo không có mùi lạ chứ", "Đơn quá hạn giao", "Hạn sử dụng… có gần hết hạn không". Cả hội thoại sau đó bị giữ (N2 vòng 2).
- N3: test chưa có ca âm cho cụm mới (`noStopRows` không có câu "phồng", "vị"). Nợ N3 và N4 của vòng 2 vẫn còn.

## Chưa chạy
- Chưa chạy trên .99 với nguồn thật và LLM thật; probe dùng nối dây test (catalog khoá, bảng bán giả, LLM giả ném lỗi).
- Chưa chạy bộ kiểm đủ. Chưa kiểm FinalGuard của M5.
