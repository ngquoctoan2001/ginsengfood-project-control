# M7 — Chọn cách làm clip mới thay Muse (phân tích 02/12/2026)

Bối cảnh: tài khoản Muse bị khoá (đăng ký bằng IP giả vì Muse chưa mở cho Việt Nam). Từ 17:58 01/12 Muse chỉ trả lời chữ, không làm video
(log worker 02/12 09:33: *"The still-image offer still stands if you want that instead…"*). Luồng Muse gác lại tới khi Muse mở cho Việt Nam (D-m7-203).
Chỉ bước **clip (VISUAL)** phải thay. Kịch bản (Claude), khung hình chính (Codex), lời đọc (VieNeu), kiểm lời đọc, dựng (ffmpeg) giữ nguyên.

## Cái M7 cần ở bước clip

- Clip dọc 9:16 (và các tỉ lệ WP51), đủ đẹp để phát; cảnh 18–25 giây (một cảnh = một clip dài, D-m7-188), storyboard đã chia shot ~8 giây.
- Giữ đúng nhân vật AI (bộ 12 ảnh hồ sơ) và đúng bao bì sản phẩm; cảnh 2–3 người phải thấy mặt từng người (C02).
- Đầu vào sẵn có: khung hình chính đã qua kiểm (KEYFRAME_CHECK) của từng cảnh, bảng nhân vật, bảng sản phẩm.
- Không khớp môi (lời đọc VieNeu đặt trên hình), nên không cần mô hình nói tiếng Việt.
- Dùng hợp lệ từ Việt Nam, không phải giả IP.

## M7 đã có sẵn gì

- Cổng nhà cung cấp video trung lập `IVideoProviderPort`; adapter kiểu API chạy trong `m7-worker` (máy chủ giữ khoá, máy dựng không giữ): khai sẵn `seedance-api`, `heygen-api`, `muse-api` (DL-035).
- Cổng ngân sách: adapter tính tiền theo lượt **tắt mặc định**, chỉ chạy khi `M7_VIDEO__PAIDBUDGETAPPROVED=true` + cài đặt `video.budget_ref` (ghi số quyết định của Sếp) + trần `video.paid_jobs_cap_per_month` (DL-O12, DL-014).
- Còn thiếu: lớp gọi API thật của một hãng cụ thể (gửi việc, hỏi trạng thái, tải tệp) và cách chia một cảnh dài thành nhiều lần gọi rồi nối.
- Máy .63 không có GPU (10 vCPU Xeon, 38 GB RAM) → không tự chạy mô hình mở trên .63 được.

## Các hướng (số liệu giá lấy từ trang tổng hợp 08–09/2026, phải xem lại trang giá chính thức trước khi chốt)

| Hướng | Dùng từ VN | Độ dài 1 lần | Giữ nhân vật | Giá ước (USD/giây video) | Ghi chú |
|---|---|---|---|---|---|
| **Kling 3.0 / Omni** (API Kling, hay qua fal.ai) | có (API toàn cầu) | 3–15 s | tới 7 ảnh/chủ thể tham chiếu, giữ nhiều nhân vật cùng cảnh | ~0,084–0,126 | Hợp nhất với cảnh 2–3 người; 15 s → cảnh 25 s chỉ 2 lần gọi |
| **Google Veo 3.1** (Gemini API) | có (VN trong danh sách vùng Gemini API) | 8 s, nối thêm được | khung đầu + 2–3 ảnh tham chiếu | Lite 0,05 (720p) / 0,08 (1080p); Fast ~0,10–0,12; Standard 0,40 | Rẻ nhất (Lite), hãng lớn, hoá đơn Google Cloud; có báo cáo ảnh tham chiếu "not supported" ở vài vùng |
| **Seedance 2.0 / 2.5** (BytePlus ModelArk) | có | 4–15 s (2.5: tới 30 s) | tới 9 ảnh tham chiếu | ~0,10–0,23 | M7 đã khai sẵn `seedance-api`; có nơi ghi chặn ảnh mặt người thật như ảnh chụp → nhân vật AI tả thực có thể bị chặn, phải thử |
| Runway Gen-4 Turbo / 4.5 | có | 5–10 s | ảnh tham chiếu | 0,05 / 0,12 | Lựa chọn dự phòng |
| Cổng gộp **fal.ai** (một khoá gọi Kling, Veo, Seedance, Wan, Hailuo…) | có (thẻ quốc tế) | theo mô hình | theo mô hình | giá hãng + phần chênh nhỏ | Một lớp gọi API dùng cho nhiều mô hình: thử so sánh rồi đổi mô hình chỉ bằng cấu hình |
| Gói thuê bao Google AI Pro/Ultra (Flow, Veo) + tự động trình duyệt như Muse | có (AI Ultra ~230 USD/tháng; AI Plus có Veo 3 Fast giới hạn) | 8 s | như Veo | trọn gói | Không phải cờ ngân sách theo lượt, nhưng vẫn rủi ro điều khoản tự động hoá như Muse (DL-035), dễ vỡ khi giao diện đổi, có trần lượt |
| Tự chạy mô hình mở (Wan 2.x, HunyuanVideo, LTX) | có | 5–10 s | yếu hơn hàng thương mại | tiền thuê GPU ~1–3 USD/giờ | .63 không có GPU; phải thuê hay mua máy GPU 24–80 GB; vận hành nặng; chất lượng dưới Kling/Veo |
| OpenAI Sora 2 API | — | — | — | — | Loại: các nguồn ghi OpenAI dừng Sora API ngày 24/09/2026 |

## Chi phí một video 2 phút (ước)

Giây video phải tạo ≈ 120–150 s trừ shot chỉ có sản phẩm (dựng từ ảnh thật, không tốn) ≈ 110 s; nhân 1,3 cho lần làm lại ≈ **145 s/video**.

| Mô hình | Ước / video 2 phút | 30 video/tháng |
|---|---|---|
| Veo 3.1 Lite 720p / 1080p | ~7 / ~12 USD | ~210 / ~350 USD |
| Kling 3.0 (720p–1080p, không âm thanh) | ~12–18 USD | ~370–550 USD |
| Veo 3.1 Fast | ~15–17 USD | ~450–520 USD |
| Seedance 2.0 | ~15–33 USD | ~450–1.000 USD |

## Đề xuất

1. **Thử so sánh trước, 1 ngày, ~20–30 USD:** qua fal.ai, tạo cùng 2 cảnh của SV-20261201-007 (cảnh 1 một người, cảnh 6 hai người) từ đúng khung hình chính đã duyệt + bảng nhân vật, bằng Kling 3.0, Veo 3.1 (Lite và Fast), Seedance 2.0. Toàn xem rồi chọn.
2. **Nối mô hình được chọn vào M7 (1–2 ngày, một phiên .63):** lớp gọi fal.ai (hay API hãng) trong `m7-worker` theo cổng sẵn có; bước clip tạo theo shot (≤ 15 s) từ khung hình chính + ảnh tham chiếu rồi nối thành clip cảnh; giữ dựng ảnh thật cho shot chỉ có sản phẩm; tắt mặc định, bật bằng cờ ngân sách.
3. **Ngân sách tháng do Chú duyệt** (cổng ngân sách đòi số quyết định của Sếp): đề nghị theo kết quả bước 1, ví dụ trần 30–50 video/tháng.
4. Muse giữ nguyên trong mã (`muse-browser`), tắt bằng cấu hình; khi Muse mở cho Việt Nam thì bật lại.

Mình nghiêng về **Kling 3.0** làm chính (giữ nhiều nhân vật tốt nhất, clip tới 15 s khớp cảnh dài) và **Veo 3.1 Lite** làm dự phòng rẻ, nhưng chốt sau khi Toàn xem bước 1.

## Phương án Google Flow (Toàn hỏi 02/12 10:0x: "công ty có account Pro")

Số liệu từ trang trợ giúp Google (Flow credits, Google One) và các bài tổng hợp 2025–2026; phải xem lại số tín dụng hiện hiển thị trong Flow trước khi chốt.

**Gói và tín dụng**
- Google AI Pro ở VN: ~489.000đ/tháng (một nguồn gọi là giá "trước đây", cần xem lại trang Google One). Kèm **1.000 tín dụng Flow/tháng**, cộng 50 tín dụng/ngày Google cho mọi tài khoản (giờ cao điểm có thể không tạo được video).
- Mua thêm (chỉ Pro/Ultra): 25 USD = 2.500 · 50 USD = 5.000 · 200 USD = 20.000 tín dụng → **~0,01 USD/tín dụng**, hạn 12 tháng.
- AI Ultra: ~230 USD/tháng (6 triệu đồng), 25.000 tín dụng/tháng (trang Workspace), được tắt watermark nhìn thấy ở VN.

**Giá mỗi clip trong Flow** (Veo 3.1 Fast 20 tín dụng và Quality 100 tín dụng **bị Google gỡ ngày 05/12/2026**):
- Veo 3.1 Lite: **10 tín dụng/lần (4–8 giây)** ≈ 0,0125 USD/giây — rẻ hơn API Veo Lite (0,05 USD/giây) khoảng 4 lần.
- Omni Flash 1.2: 3 tín dụng/giây ở 720p, 1 tín dụng/giây ở 360p (một nguồn khác ghi 14/giây ở 720p — chưa khớp).

**Một video 2 phút (~145 giây clip, ~18 lần tạo 8 giây)**

| Mô hình trong Flow | Tín dụng / video | Quy ra tiền (0,01 USD/tín dụng) | 1.000 tín dụng Pro đủ |
|---|---|---|---|
| Veo 3.1 Lite | ~180 | ~1,8 USD (~45.000đ) | ~5 video/tháng (+ phần 50/ngày nếu dùng được) |
| Omni Flash 1.2 720p | ~435 | ~4,4 USD | ~2 video/tháng |
| So sánh: API Veo 3.1 Lite / Kling 3.0 | — | ~7–12 / ~12–18 USD | — |

**Ưu điểm**
- Rẻ nhất: tín dụng thuê bao được trợ giá mạnh; tài khoản Pro công ty đã có, tạo được ngay, hợp lệ tại VN (không giả IP).
- Có "Frames to video": tạo clip từ khung hình chính M7 đã duyệt (KEYFRAME_CHECK) → giữ đúng nhân vật như cách làm hiện nay; 1080p; 5 lượt tạo cùng lúc.
- Là gói trả trước như Muse (`PrepaidAccount`), không vướng cổng ngân sách theo lượt; adapter tự động trình duyệt dựng lại được nhiều phần của `muse-browser` (phiên đăng nhập, hàng đợi, log trạng thái trang, bằng chứng).

**Rủi ro và giới hạn**
1. **Không có API** → phải tự động trình duyệt như Muse. Có nhiều báo cáo Flow khoá "unusual activity" / "come back tomorrow" khi dùng nhanh hay dùng tác tử tự động; Google có thể khoá **cả tài khoản Google**, không chỉ Flow. **Không dùng tài khoản Pro chính của công ty** (Gmail, Drive 2 TB…) cho tự động hoá: mua một tài khoản Google riêng + gói Pro riêng cho M7.
2. **Watermark nhìn thấy:** ở VN chỉ gói Ultra tắt được watermark nhìn thấy; video Pro mang dấu Veo ở góc (SynthID ẩn thì gói nào cũng có). Giai đoạn dev/test (D-lead-066) chấp nhận được; phát quảng cáo thật thì cần Ultra hay đổi sang API.
3. "Ingredients to video" (ghép ảnh tham chiếu) có nguồn ghi chỉ Ultra; Pro chắc có "Frames to video" (khung hình đầu) — với M7 thế là đủ vì đã có khung hình chính.
4. Mô hình thay đổi nhanh (gỡ Veo 3.1 Fast/Quality 05/12): adapter phải chọn mô hình bằng cấu hình; chất lượng Veo 3.1 Lite cần xem tận mắt.
5. Giao diện Flow đổi là adapter vỡ (như Muse `UI_CHANGED`); có trần lượt/ngày và giờ cao điểm.
6. Điều khoản: Google không có câu riêng cấm tự động hoá Flow mà mình tìm được, nhưng điều khoản chung cho phép khoá khi "hoạt động bất thường"; rủi ro này giống DL-035 với Muse, cần Toàn chấp nhận lại cho Flow.

**Đề xuất cho Flow**
- **Thử tay trước, không viết mã (~1 giờ, ~60–100 tín dụng của tài khoản Pro):** Toàn đăng nhập Flow trong trình duyệt của app Claude; phiên m7 tạo bằng "Frames to video" 9:16 từ khung hình chính đã duyệt của cảnh 1 và cảnh 6 (SV-20261201-007), thử Veo 3.1 Lite và Omni Flash 1.2; xem chất lượng, giữ mặt, watermark, thời gian chờ.
- Nếu đạt: dùng Flow cho giai đoạn dev/test bằng **tài khoản Google riêng + Pro riêng** và adapter `flow-browser` (2–3 ngày một phiên .63, dựng trên khung `muse-browser`); khi phát thật cần không watermark thì lên Ultra hoặc chuyển API (Kling/Veo) theo C26.
- Nếu không đạt (chất lượng Lite kém, khoá tài khoản): quay về hướng API (m7.312 A).

## Toàn cần làm (không ai làm thay được)

- Tạo tài khoản fal.ai (hay hãng được chọn), gắn thẻ, nạp ít tiền thử; tạo khoá API và tự đặt vào tệp cấu hình trên .63 (không dán khoá vào chat hay sổ).
- Sau khi chọn: xin Chú duyệt ngân sách tháng để bật cờ ngân sách.

Nguồn Flow: support.google.com/flow/answer/16526234 (tín dụng Flow) · support.google.com/googleone/answer/17103110 (mua thêm tín dụng) · support.google.com/googleone/answer/14534406 (quyền lợi AI Pro) · techrepublic.com (watermark tuỳ chọn, VN chỉ Ultra) · creativeainews.com (Omni Flash 1.2) · gemini.google/vn/subscriptions · discuss.ai.google.dev (báo cáo khoá Flow).
Nguồn giá và tính năng (bên thứ ba, 2026): invideo.io/blog/ai-video-model-pricing · cometapi.com/ai-video-api-pricing · blog.google (Veo 3.1 Lite) · developers.googleblog.com (Veo 3.1 Gemini API) · ai.google.dev/available_regions · kling.ai/blog (Kling 3.0) · costbench.com (Kling API) · docs.byteplus.com (ModelArk pricing) · lumalabs.ai (Seedance 2.0) · fal.ai/pricing · magichour.ai/blog/sora-2-pricing.
