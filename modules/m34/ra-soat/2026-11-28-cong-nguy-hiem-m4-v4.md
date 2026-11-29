# Cổng Nguy hiểm M4 vòng 4 (verifier độc lập, 28/11/2026): CẦN SỬA, SHA `72c810606`

Repo `C:\Projects\ginsengfood-business-platform`, nhánh `toandeptrai`, chấm đúng `72c810606` (cha `19bc34135` = vòng 3). Không commit, không push, không gọi .99/.98/Claude/Meta.
Probe ở scratchpad `…\scratchpad\v4\` (V4Probe, V4bProbe mới; chạy lại ChannelProbe, PlainProbe, VariantProbe, V3Probe). Đi qua mapper + `/turn` + `ChannelAdviseController` thật, so với /chat.

## Bảng tiêu chí
| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | L1c đóng | **CẦN SỬA** | 3 câu vòng 3 đã dừng: không chữ, `HUMAN_HANDOFF`, 0 món, không gọi LLM, 2 lượt sau bị giữ; bình luận công khai 3/3. 12 biến thể của tôi có dấu hoặc nửa dấu cũng dừng và giữ ("bi hong roi shop oi", "hỏng rồi shop ơi…", "hop chao hong roi…", "Cháo chua lét luôn…", "Hộp chua quá…", "Cháo bị chua lè…"). **Còn lọt 5 câu, trong khi /chat chuyển người:** "Cháo hơi chua, ăn được không", "Mới mở hộp cháo thấy chua lắm, có sao không", và "chao chua le an duoc khong", "hop chao chua qua, an duoc ko shop", "mo hop ra thay chua le, an dc ko" (hai câu đầu là ví dụ trong brief). Xem L1d |
| 2 | C1 đóng | **CẦN SỬA** | 4 câu vòng 3 và 13 câu mua/giá/giao không dấu của tôi (có "vi la", "vi chua", "hong", "phong", "qua", "le", "roi") đều không bị dừng, lượt hỏi giá sau đó không bị giữ. **Chặn nhầm mới vì "hỏng rồi" ở dạng ANY:** 8/8 câu có "hong roi" (hông rồi / tên Hồng + rồi) bị dừng **và giữ cả hội thoại**. Xem C2 |
| 3 | Không lùi so với vòng 3 | ĐẠT | Đầu ra ChannelProbe, PlainProbe, VariantProbe **giống hệt vòng 3** (diff rỗng sau khi bỏ giờ và số LLM). V3Probe chỉ đổi ở 3 câu L1c (nay dừng) và 4 câu C1 (nay không dừng); số bất thường giảm từ 24 xuống 12 (còn 3 câu N1 cũ). 9 câu chặn thừa N2 không đổi |
| 4 | Unit `-P ci-unit`, 7 mẫu lớp trong brief | ĐẠT | **22 lớp, 967 ca, 0 đỏ, 0 lỗi, 0 bỏ qua**, exit 0, chạy 15:08:36–15:09:29 (`ChannelChatSafetyStopsTest` 96, `HealthHandOffTest` 108, `M4012…` 106, `ChatSafetyM4018*` 491, `W4SpoiledSigns*` 8, `AiAdvisorSpoiledSignsTest` 9, `ChannelAdvise*` 149) |
| 5 | Đột biến "vị lạ" về ANY | ĐẠT | Khai khoá `@dot-bien` lúc 15:13:55 (mã 0), giải lúc 15:16:34 (mã 0). `ChannelChatSafetyStopsTest` **đỏ 2/96** (`everydayTurnsAreNotStopped` [5] "cho em dat 3 hop vi la qua bieu", [7] "gia bao nhieu vay shop, vi la lan dau em mua"). `git restore`, `git diff --quiet` sạch, chạy lại 96/96 xanh |
| 6 | HEAD và tệp không đổi | ĐẠT | HEAD `72c810606` từ 15:08:30 tới 15:19:10. `git diff HEAD -- <2 tệp>` rỗng, `git status` rỗng cả lúc đầu lẫn lúc cuối |

## Lỗi phải sửa trước khi bật Page
- **L1d (nặng, cùng loại L1c): `AiAdvisorChatSafetySignals.java:135-137`.**
  - Danh sách chỉ thêm đúng các cụm của 3 câu vòng 3, nên các cách nói chua khác vẫn lọt. Page trả "Dạ em cần thêm một chút thông tin…", có gọi LLM, không giữ hội thoại; lượt sau ra 3 món. 5 câu ở mục 1.
  - Sửa: thêm "hơi chua" và "chua lắm" dạng MARKED (không dấu thì là "hỏi chưa", "chưa làm"). Thêm "chua lè" và "chua lét" dạng ANY (không dấu không có nghĩa thường ngày nào khác). Thêm cụm 3 chữ dạng ANY: "cháo chua quá", "hộp chua quá", "có vị lạ", "có vị chua". Cụm 3 chữ cũng bắt lại câu không dấu "chao co vi la / vi chua, an duoc khong": commit này đã thả hai câu đó trên Page (trước đây bị dừng). Đưa các câu này vào `spoiledAskedRows()`.
- **C2 (trung bình, chặn câu mua/giá cơ bản): `AiAdvisorChatSafetySignals.java:136` ("hỏng rồi" dạng ANY).**
  - `words()` bỏ dấu phẩy, nên "hong roi" khớp cả "hông rồi" và "Hồng, rồi".
  - Các câu sau bị dừng và lượt hỏi giá tiếp theo cũng chuyển người:
    - "con hang hong roi shop"
    - "shop co ship cod hong roi em dat 2 hop"
    - "gia bao nhieu, giao duoc hong roi em chuyen khoan"
    - "mua le duoc hong, roi gia si bao nhieu"
    - "mua 3 hop co giam gia hong roi em dat luon"
    - "co ship tinh hong roi bao nhieu tien ship"
    - "shop con hang hong, roi ship mat may ngay"
    - "giao cho chi Hong, roi em chuyen khoan nha"
  - Sửa: trả "hỏng rồi" về MARKED. Giữ "bị hỏng" ở ANY, vì nó vẫn bắt "chao bi hong roi". Thêm "cháo hỏng rồi" và "hộp hỏng rồi" dạng ANY. Đưa 8 câu trên vào `noStopRows()`.

## Nợ nhẹ
- N4: "dat online co bi hong hang khong shop" bị dừng. Câu có dấu hiệu hỏng mơ hồ, đúng thiết kế người trả lời. N5: "chua chua gi het, em hoi gia thoi" bị dừng (ít gặp).
- N6: Page và web cùng hở với "chao hong het roi an duoc khong". N1, N2, N3 vòng 3 vẫn còn, kết quả V3Probe không đổi.

## Chưa chạy
- Chưa chạy trên .99 với nguồn thật và LLM thật. Probe dùng nối dây test: catalog khoá, bảng bán giả, LLM giả ném lỗi. Chưa chạy bộ kiểm đủ. Chưa kiểm FinalGuard của M5.
