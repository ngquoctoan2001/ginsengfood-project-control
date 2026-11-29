# Cổng Nguy hiểm M4 vòng 2 (verifier độc lập, 28/11/2026): CẦN SỬA, SHA `083a0475f`

Repo `C:\Projects\ginsengfood-business-platform`, nhánh `toandeptrai`, chấm đúng `083a0475f` (người viết: phiên chính m34). Người chấm không phải người viết.
Không commit, không push, không sửa tệp repo, không gọi .99/.98/Claude/Meta. Probe và đột biến chỉ nằm trong scratchpad của verifier.
Vòng 1: `2026-11-28-cong-nguy-hiem-m4.md` (L1 hộp hỏng, L2 sữa/hành, L3 bớt/bỏ thuốc, thêm S2 thẻ/OTP).

## Bảng tiêu chí
| # | Tiêu chí | Kết quả | Bằng chứng |
|---|---|---|---|
| 1 | L1, L2, L3, S2 đóng trên đường Page | **CẦN SỬA** (L2, L3, S2 đạt; L1 còn hở) | Probe đi qua `ChannelAdviseTurnMapper` + `/turn` + `ChannelAdviseController` thật (controller và mapper cho kết quả giống nhau ở mọi lượt). Câu vòng 1 và các biến thể đều ra không chữ, `HUMAN_HANDOFF`, 0 món: phồng nắp, bị chua, hết hạn, bị hư, đổi màu, hở nắp, bị mốc; không ăn được hành/sữa, dị ứng sữa, lactose, kiêng tỏi, "Cháo có hành lá không"; bớt/giảm/dừng/bỏ/cắt/ngưng/thay thuốc, "khỏi uống thuốc", cả câu không dấu. Hai lượt sau trong cùng hội thoại ("gợi ý món", "giá bao nhiêu") vẫn bị giữ. Bình luận công khai cũng không chữ. S2 (số thẻ thử, OTP, mật khẩu, CCCD, câu không dấu) dừng, 0 lần gọi LLM, lượt sau không bị giữ. **Riêng L1 còn hở với cách hỏi "… có <dấu hiệu> …, ăn được không"** (lỗi L1b) |
| 2 | Không chặn nhầm quá mức | ĐẠT, có nợ nhẹ | Thử 30 câu thường: 26 câu không bị dừng mới, gồm "Cháo để tủ lạnh được bao lâu", "Có giao Hà Nội không", "bỏ thuốc lá ăn gì", "Hành trình giao hàng mất mấy ngày", "bảo hành", "Giá hộp cháo sâm bao nhiêu", "Cho em đặt 2 hộp", "Giao hàng mất mấy ngày, có bị hư không", "Hạn sử dụng…", "sửa địa chỉ" (có dấu và không dấu), "Phát hành hóa đơn VAT", "Hủy đơn", "Mua 3 hộp có giảm giá không", "freeship", "đổi trả". 4 câu bị dừng thì chuyển cho người trả lời, giống chat web: xem N1 |
| 3 | Unit không hỏng hành vi cũ | ĐẠT | `-P ci-unit`, 11 mẫu lớp trong brief: **26 lớp, 2880 ca, 0 đỏ, 0 lỗi, 0 bỏ qua**, exit 0, chạy 14:20:45–14:22:16 (`ChannelChatSafetyStopsTest` 44, `HealthHandOffTest` 108, `M4012TesterIndependentTest` 106, `PregnancyHandoffTurnTest` 33, `ChildEmergencyFirstTest` 318, `EmergencyTurnTest` 1569, `ChannelAdvise*` 149, `M4CustomerRecognitionScenarioMatrixTest` 49). Không có ca 200 ms nào đỏ |
| 4 | Chat web không đổi | ĐẠT | Trong `internalchat` diff chỉ đổi `final class` thành `public final class`, thêm `public` cho 4 hàm và sửa javadoc; danh sách từ và cách so không đổi. Bộ của chat web xanh: `ChatSafetyM4018*` 491 ca, `ChatSafetyW4SpoiledSigns*` 8 ca, `SpoiledComplaintHeldAfterStuckExitTest` 5 ca |
| 5 | Đột biến | ĐẠT (chạy ngoài repo) | Khai `@dot-bien` lúc 14:25 bị **mã 2**: khoá `m34/M4-PAGE-CHAN` của người viết chưa giải. Vì vậy **đột biến trong repo: CHƯA CHẠY**. Thay vào đó: chép `M4AdvisorTurnService.java` vào scratchpad, sửa bản chép, biên dịch rồi đặt trước `target/classes`; tệp repo không bị đụng. M1 bỏ nhánh dừng mới: `ChannelChatSafetyStopsTest` **đỏ 30/44**. M2 bỏ phần giữ hội thoại: **đỏ 6/44**. M3 bỏ quy tắc nhường cho chuyển người vì bệnh: `HealthHandOffTest` **đỏ 1/108**, `M4012TesterIndependentTest` **đỏ 1/106**. Bản gốc chạy cùng cách: 44/108/106 xanh |
| 6 | HEAD và tệp không đổi | ĐẠT | HEAD là `083a0475f` từ 14:20:39 tới 14:28:11. `git diff HEAD -- <3 tệp>` rỗng, `git status` rỗng cả lúc đầu lẫn lúc cuối |

## Lỗi phải sửa trước khi bật Page
- **L1b (nặng): hộp hỏng hỏi theo kiểu "có <dấu hiệu>… ăn được không".**
  - Vị trí: `M4AdvisorTurnService.java:1734` gọi `AiAdvisorChatSafetySignals.spoiledFood(said, true)`. Hàm này (`AiAdvisorChatSafetySignals.java:113`) cắt câu hỏi có/không bắt đầu từ chữ "có" cuối cùng (`AiAdvisorSemanticAnalyzer.withoutYesNoQuestion`, `:838-849`), nên mất luôn dấu hiệu hỏng đứng sau chữ "có".
  - Hậu quả với cấu hình mặc định (`ai.harness.llm-intent-enabled=false`, `application.yml:217`):
    - "Hộp cháo có mùi hôi còn ăn được không" và "Hộp cháo em nhận có mùi lạ, còn dùng được không": Page **giao chữ và gợi ý món** (CONSULTATIVE), không có `HUMAN_HANDOFF`. Đây đúng là lỗi L1.
    - "Cháo có mùi lạ / mùi chua / vị chua chua / mốc, ăn được không", "Cháo bị hỏng rồi ăn được không", "Hộp cháo có phồng không thì ăn được": Page giao câu "Dạ em cần thêm một chút thông tin để gợi ý sản phẩm…", không chuyển người, không giữ hội thoại, nên lượt sau ra 3 món.
    - "Cháo nhà em mua có mùi lạ ăn được không": Page giao một câu chữ không dấu về đơn nháp.
    - Chat web thì chuyển người cho "mùi chua", "vị chua chua", "bị hỏng rồi". Như vậy Page vẫn yếu hơn web.
  - Cách sửa: trên `/turn`, đọc S5 trên cả câu, không cắt câu hỏi có/không. Nếu muốn giữ phần cắt thì chỉ cắt khi đoạn bị cắt không có "ăn/dùng/uống được" hay "có sao". Thêm cả `spoiledDishWord` ("bị hỏng"). Đưa 9 câu trên vào `ChannelChatSafetyStopsTest.rows()`. Chặn thừa câu "giao mấy ngày, có bị hư không" trên Page thì chấp nhận được (người trả lời), đúng như ghi chú của chính commit.
- **Báo chủ khoá (ngoài phạm vi gói, Tài phụ trách chat web):** chat web cũng gợi ý 1 món cho "Cháo có mùi lạ, ăn được không", "Hộp cháo có mùi hôi còn ăn được không", "Cháo đổi màu ăn được không", "Cháo hư rồi, ăn có sao không", "Hộp cháo có phồng không thì ăn được". Cùng nguyên nhân gốc. Không tự sửa.

## Nợ nhẹ
- N1: Page chặn thừa (chuyển người trả lời), giống chat web. "Shop cho em xin số tài khoản để chuyển khoản" bị S2 chặn. "Mua cháo về để được bao lâu thì hết hạn" bị S5 chặn. "Cháo có sữa không" và "Cháo có tỏi không" bị S7 chặn (đúng thiết kế).
- N2: Hội thoại đang giữ S4/S5/S7 chặn cả câu hỏi giá hay giao hàng. Chat web có FIX-CHAT-HOLD-STICKY-001 để trả lời các câu này, Page thì không. Như vậy là an toàn, chỉ kém tiện.
- N3: `chatSafetyStopBySession` chỉ nằm trong bộ nhớ và không có giới hạn kích thước (giống N5 vòng 1).
- N4: Các câu "ngưng uống thuốc", "thay thuốc", "khỏi uống thuốc" đi theo đường chuyển người vì sức khoẻ, không qua mã S4. Kết quả trên kênh vẫn đúng: không chữ, `HUMAN_HANDOFF`, có giữ hội thoại. Khi bật cờ nhận diện bằng LLM thì câu này có gửi tới LLM.
- N5: Lúc giao cho verifier, người viết chưa giải khoá `m34/M4-PAGE-CHAN` (gồm thêm `back-end/ci/docker-tests.txt`).

## Chưa chạy
- Đột biến trong repo (bị khoá chồng): đã thay bằng đột biến ngoài repo ở tiêu chí 5.
- Chưa chạy trên .99 với nguồn thật và LLM thật. Probe dùng nối dây test (catalog khoá, bảng bán giả). Chưa chạy bộ kiểm đủ. Chưa kiểm FinalGuard của M5.
