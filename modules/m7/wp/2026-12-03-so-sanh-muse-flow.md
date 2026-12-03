# So sánh luồng tạo video M7: Muse (cũ) và Google Flow (mới)

Ngày 03/12/2026 · phiên m7. Số đo lấy thật trên .63 (DB M7 và ffprobe clip), từ hai lượt gần giống nhau, cùng dài khoảng 2 phút:

- **Muse:** SV-20261201-004, lượt `01a230c9`, chạy ngày 01/12, lượt sạch đã chờ duyệt.
- **Flow:** SV-20261203-002, lượt `01a23aa9`, chạy ngày 03/12. Đây là video Flow đầu tiên chạy trọn.

Kế hoạch Flow nằm ở [2026-12-02-flow-tao-video.md](2026-12-02-flow-tao-video.md).

## 1. Khác nhau ở đâu (đọc nhanh)

**Cả luồng chỉ khác đúng một bước: VISUAL, tức bước biến khung hình thành clip.** Mọi bước trước và sau giống hệt nhau. Kịch bản, ảnh khung hình bằng Codex, lời đọc VieNeu, phụ đề, ghép video, kiểm giọng và kiểm tự động không đổi.

Hai nhà cung cấp đều chạy cùng một cách: worker trên .63 điều khiển Chrome thật (không có API), dùng hồ sơ trình duyệt riêng của tài khoản, và xem được màn hình qua noVNC.

| | Muse | Google Flow |
|---|---|---|
| Kiểu dịch vụ | Trợ lý trò chuyện: chỉ có một ô soạn, gửi tin rồi Muse trả clip | Trình tạo video của Google: có bảng cài đặt (mô hình, chất lượng, độ dài, số bản) |
| Một video dùng | Một cuộc trò chuyện Muse cho cả video | Một dự án Flow cho cả lượt |
| Ảnh gửi đi mỗi cảnh | Khung hình chính và tới 3 ảnh tham chiếu (bảng nhân vật, sản phẩm, bối cảnh), tối đa 4 ảnh một tin | Kiểu **Khung hình** (đang dùng): chỉ khung hình chính, đặt vào ô "Bắt đầu", **không gửi bảng nhân vật**. Kiểu **Thành phần** (chưa chạy thật): gửi bộ ảnh tham chiếu |
| Cảnh dài 18–25 giây | Muse tự sinh khoảng 8 giây mỗi lần rồi tự nối (ví dụ 3 lần cho 24 giây), nên có lúc lặp đoạn (DL-406) | M7 tự chia: một đoạn đầu tối đa 10 giây, rồi 1–2 lần "Kéo dài" mỗi lần tối đa 10 giây. Đoạn sau bắt đầu đúng khung cuối của đoạn trước, và mỗi đoạn có lời nhắc riêng |
| Clip nhận về | 720x1280, 24 khung hình/giây, có tiếng | 360x640 ở 360p, 24 khung hình/giây; worker bỏ tiếng, nối và cắt đúng độ dài |
| Chi phí | Trả trước; M7 không đo chi phí từng clip | Khoảng 1 tín dụng/giây ở 360p, khoảng 3 tín dụng/giây ở 720p. Video này tốn 154 tín dụng. Gói Pro có 1.000 tín dụng mỗi tháng |
| Thời gian máy của bước VISUAL | Khoảng 2 phút mỗi cảnh, 19 phút cả bước (9 cảnh) | Khoảng 3 phút mỗi cảnh, 30 phút cả bước (10 cảnh), có nghỉ 20 giây giữa hai lần bấm tạo |
| Tình trạng | Đã ra 4 video thử (thư mục "VIDEO CHẠY THỬ"); **tài khoản bị khoá 02/12** (D-m7-203) | Chạy thật lần đầu 03/12, sau 5 lần sửa worker; mới có 1 video đủ |

## 2. Luồng từ đầu đến cuối

Ghi chú: "Chung" là bước giống hệt nhau giữa hai nhà cung cấp; ⚡ là chỗ khác.

| # | Bước | Ai làm / ở đâu | Muse | Flow |
|---|---|---|---|---|
| 0 | Tạo video ngắn, viết kịch bản (Claude), Toàn sửa rồi bấm "Chốt và sản xuất" | Giao diện M7 | Chung | Chung |
| 1 | `IDENTITY_KIT`: gom bộ ảnh nhận diện (bảng nhân vật, ảnh sản phẩm) | Máy chủ M7 | Chung | Chung |
| 2 | `IMAGE_PROMPT`: lời nhắc từng cảnh (kiểu cảnh, thời lượng, khổ 9:16, chữ loại trừ) | Máy chủ M7 | Chung | Chung |
| 3 | `KEYFRAME`: vẽ khung hình chính từng cảnh **bằng Codex** | Worker .63 | Chung | Chung (Flow chỉ tạo video, không tạo ảnh, theo D-m7-204) |
| 4 | `KEYFRAME_CHECK`: kiểm khung hình (mặt, sản phẩm, chữ) | Máy chủ M7 | Chung | Chung |
| 5 | `TTS` + `SUBTITLE`: lời đọc **VieNeu** và phụ đề, chạy song song với bước 3–4 | Worker + máy chủ | Chung | Chung |
| 6 | ⚡ `VISUAL`: biến khung hình thành clip cho từng cảnh | Worker .63, Chrome | Muse (xem mục 3) | Flow (xem mục 3) |
| 7 | `RENDER`: ghép các clip với lời đọc, nhạc và phụ đề thành video 1080x1920; tiếng của clip bị bỏ | Worker .63 | Chung | Chung (clip 360p được phóng lên 1080, nên mờ hơn) |
| 8 | `ASR_VERIFY`: nghe lại video, so với lời kịch bản | Worker .63 | Chung | Chung |
| 9 | `AUTO_CHECK`: các mục kiểm tự động | Máy chủ M7 | Chung | Chung |
| 10 | Video vào **IN_QA**, chờ Toàn xem và duyệt | Giao diện M7 `/duyet/video-ngan/…` | Chung | Chung |

Thứ tự phụ thuộc giữa các bước:

- `KEYFRAME` cần `IDENTITY_KIT`.
- `VISUAL` cần `IMAGE_PROMPT`, `KEYFRAME_CHECK` và `TTS`, vì độ dài clip lấy theo lời đọc.
- `RENDER` cần `VISUAL`, `TTS` và `SUBTITLE`.
- Sau đó là `ASR_VERIFY`, rồi `AUTO_CHECK`.

Cảnh **chỉ có sản phẩm** (`still_motion`) ở cả hai luồng đều không gọi nhà cung cấp: worker dựng chuyển động nhẹ từ ảnh thật, không tốn tín dụng. Cảnh có người mà trong cảnh có đoạn cầm hộp hay túi (`muse_photo` / `flow_photo`) thì ghép đoạn ảnh bao bì thật vào clip AI, theo DL-390. Hai luồng làm phần này giống nhau.

## 3. Bước VISUAL: từng thao tác một cảnh

| Thao tác | Muse | Flow |
|---|---|---|
| 1. Mở trình duyệt | Mở trang Muse, kiểm đã đăng nhập; hết phiên thì chuyển `WAITING_LOGIN` | Mở Flow, kiểm đã đăng nhập và có huy hiệu PRO; hết phiên, thiếu PRO hay gặp reCAPTCHA thì chuyển `WAITING_LOGIN` |
| 2. Chỗ làm | Mở lại đúng cuộc trò chuyện của video (cảnh sau nối tiếp trong cùng cuộc trò chuyện) | Mở hoặc tạo dự án Flow của lượt |
| 3. Cài đặt | Không có bảng cài đặt; số giây ghi thẳng trong chữ, bằng độ dài cảnh cộng 1 giây (Muse làm đúng số giây ghi) | Worker tự đặt: Video, Khung hình, 9:16, Omni 1.2 Flash, 360p, độ dài (thanh kéo 3–15 giây), x1. Sau đó **đọc dòng "N tín dụng"; khác số dự tính thì không bấm** |
| 4. Đưa ảnh | Đính khung hình chính và ảnh tham chiếu vào tin nhắn (tối đa 4 ảnh) | Tải khung hình chính lên, chọn ảnh, bấm "Thêm vào câu lệnh"; ảnh vào ô "Bắt đầu". Ảnh tải hỏng thì xoá rồi tải lại một lần |
| 5. Lời nhắc | Một lời nhắc cho cả cảnh, cuối có "Avoid: …" | Phần đầu của lời nhắc theo storyboard |
| 6. Tạo | Gửi tin, chờ thẻ clip mới hiện ra | Bấm "Bắt đầu tạo", chờ thẻ video có chữ "360p" (khoảng 40 giây cho 10 giây clip) |
| 7. Cảnh dài | Muse tự lo: sinh khoảng 8 giây mỗi lần rồi nối. M7 đo đoạn lặp, chỉ ghi số đo | Mở clip, bấm "Kéo dài", đặt độ dài, gõ phần lời nhắc kế tiếp, tạo; lặp 1–2 lần. Mỗi lần kéo dài mất 60–100 giây |
| 8. Tải về | Tải clip từ thẻ kết quả | Tải từ menu: cấu hình muốn bản 720p tăng độ phân giải, nhưng **menu hiện hết giờ** nên lấy bản 360p gốc từ nguồn video (C40) |
| 9. Hoàn thiện | Kiểm độ dài; ngắn quá 15% thì xin lại một lần trong cùng cuộc trò chuyện | Nối các đoạn, bỏ tiếng, cắt đúng độ dài lời đọc; ngắn quá 15% thì lỗi |
| 10. Khi hỏng | Lỗi thì bước tự thử lại | **Đã bấm tạo thì không tự thử lại**, để không mất tín dụng hai lần. Hết tín dụng: dừng hàng 6 giờ. Bị khoá: dừng 24 giờ. reCAPTCHA: dừng 1 giờ |

## 4. Số đo của hai lượt

| | Muse · SV-20261201-004 | Flow · SV-20261203-002 |
|---|---|---|
| Số cảnh | 9 | 10 |
| Cảnh clip AI | 5 cảnh Muse, 2 cảnh Muse ghép ảnh bao bì | 7 cảnh Flow, 2 cảnh Flow ghép ảnh bao bì |
| Cảnh ảnh tĩnh (`still_motion`, không tốn) | 2 | 1 |
| Số lần sinh / số đoạn mỗi cảnh | Muse tự chia: 3/3/2/–/3/1/–/1/2 | M7 chia: 3/3/2/0/3/2/2/1/1/2 (19 đoạn) |
| Tổng độ dài clip | 118,0 giây | 126,1 giây |
| Clip | 720x1280, trung bình 4,5 MB | 360x640, trung bình 3,3 MB |
| Thời gian máy bước VISUAL | 19 phút (khoảng 2 phút/cảnh) | 30 phút (khoảng 3 phút/cảnh) |
| Cả lượt, nếu chạy một mạch | 46 phút (15:47–16:33) | Khoảng 55–60 phút (ước tính; lượt thật chia làm 4 lần chạy vì sửa worker) |
| Chi phí clip | Không đo (trả trước) | 154 tín dụng: 26/22/16/0/21/18/16/7/10/18 |
| Video cuối | 115,2 giây · 1080x1920 · 79 MB · ASR 0,948 | 122,5 giây · 1080x1920 · 83 MB · ASR 0,910 |

Ngoài 154 tín dụng của video, ngày 03/12 còn tốn 40 tín dụng cho các lần thử lỗi lúc sửa worker, **tổng 194**.

## 5. Khi xem video Flow, nên để ý mấy điểm này

1. **Độ nét:** clip Flow là 360p phóng lên 1080, nên mờ hơn clip Muse 720p. Đây là do chọn 360p cho rẻ, không phải do mô hình. Bản 720p tốn gấp khoảng 3 lần.
2. **Giữ mặt nhân vật:** kiểu Khung hình chỉ gửi khung đầu, không gửi bảng nhân vật như Muse, nên mặt có thể trôi ở đoạn "Kéo dài" cuối cảnh. Kiểu Thành phần (gửi ảnh tham chiếu) sẽ thử để so.
3. **Nối trong một cảnh:** đoạn "Kéo dài" bắt đầu đúng khung cuối của đoạn trước, nên phải liền. Muse thì có lúc lặp đoạn.
4. **Nối giữa hai cảnh:** chưa dùng khung "Kết thúc" (cấu hình `flow.end_frame` = NONE), nên chỗ chuyển cảnh giống Muse.
5. **Dấu ✦ của Flow** ở góc phải dưới (tài khoản Pro ở VN). Dev/test chấp nhận được (D-m7-206).
6. **Hành động có khớp lời đọc không:** mỗi đoạn Flow có lời nhắc riêng theo storyboard, nên hành động có thể bám lời đọc sát hơn Muse.

## 6. Flow còn thiếu gì (C37, C40)

- Tải bản 720p tăng độ phân giải: menu hết giờ, đang lấy bản 360p gốc.
- Chạy thử kiểu Thành phần để so với kiểu Khung hình.
- Chạy một lượt 720p.
- Đưa các nút "Kéo dài" vào bản đồ mặc định trong mã (hiện chỉ nằm trong cài đặt .63).
- Chờ ảnh tải lên lâu hơn (hiện có lần kẹt 99%).
- Tăng trần 3 job mỗi cảnh.
- Chọn Muse hay Flow trên giao diện chưa có tác dụng; hiện biến môi trường worker quyết định.

Cấu hình đang chạy trên .63:

| Khoá | Giá trị |
|---|---|
| `video.adapter_kind` | flow-browser |
| `flow.model` | Omni 1.2 Flash |
| `flow.quality` | 360p |
| `flow.input_mode` | FRAMES |
| `flow.end_frame` | NONE |
| `flow.output_count` | 1 |
| `flow.segment_max_s` | 10 |
| `flow.extend_max_s` | 10 |
| `flow.download_quality` | UPSCALE_720P (đang tự lùi về bản gốc) |
| `flow.cost_guard` | bật |
| `flow.min_gap_s` | 20 |
| `flow.max_concurrent` | 1 |
