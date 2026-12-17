# V76 · Lab ARI thật: người nhận cúp giữa câu báo quà (17/12/2026)

Phiên m8, D-m8-207. Chạy trên máy Toàn, không số thật, không nhà mạng, không gọi .64.

## Cách dựng

- Ảnh `m8-v76-lab-asterisk:22.10.1` build từ `deploy/lab/asterisk` (ivr `428ddb0e`, Asterisk 22.10.1 LTS ghim SHA-256).
- Hai container trên mạng Docker riêng: «switch» có ARI (chỉ mở `127.0.0.1:18088`, mật khẩu ngẫu nhiên trong tiến trình, đã xoá); «peer» chỉ nhận cuộc từ switch, `Answer()`, `Wait(N)`, `Hangup(16)`.
- Bộ thử `ari-probe.mjs`: gọi peer, khi `StasisStart` gửi một lệnh play gồm ba đoạn lab giọng Bắc (khoảng 11,2 giây) như M8 (một `media` nối dấu phẩy, `playbackId` riêng), ghi mọi sự kiện ARI tới `ChannelDestroyed`.
- Log thô, cấu hình và bộ thử: thư mục `2026-12-17-v76-lab/` (không vào git). Container và mạng đã xoá sau khi chạy.

## Kết quả

| Ca | Chuỗi sự kiện ARI (mili giây từ lúc gọi) | M8 ghi |
| --- | --- | --- |
| Cúp ở giây 3 (đang đoạn 1) | 94 PlaybackStarted · 3098 ChannelHangupRequest cause=16 · 3099 PlaybackFinished `failed` · 3099 StasisEnd · 3099 ChannelDestroyed cause=16 | chưa đọc hết |
| Cúp ở giây 9 (đang đoạn 2) | 79 PlaybackStarted · 6477 PlaybackContinuing + PlaybackStarted · 9082 ChannelHangupRequest cause=16 · 9082 PlaybackFinished `failed` · 9082 StasisEnd · 9082 ChannelDestroyed cause=16 | chưa đọc hết |
| Nghe hết | 64, 6462, 10380 PlaybackStarted · 11178 PlaybackFinished `done` · 11183 ChannelHangupRequest cause=32 (bên gọi cúp) · ChannelDestroyed cause=16 | đã đọc hết |

- Khi người nhận cúp, Asterisk 22.10.1 báo `PlaybackFinished` trạng thái `failed`, không phải `done`, và `ChannelHangupRequest` luôn tới trước trong cùng mili giây.
- `AsteriskAriSimGateway.cs`: `ChannelHangupRequest` bật `ProviderHangupRequested`; `failed` khi đã có yêu cầu cúp thì chờ sự kiện kết thúc; chỉ `done` mới đặt `FirstPlaybackFinished`; `PlayedToEnd = !DialWindowExpired && FirstPlaybackFinished`. Ba ca trên vì vậy ra đúng «chưa đọc hết / chưa đọc hết / đã đọc hết».
- `PlaybackStarted` lặp lại mỗi đoạn của danh sách; M8 không dựa vào sự kiện này (mốc bắt đầu phát lấy lúc gửi lệnh play), nên không ảnh hưởng.
- Mock trên `428ddb0e`: test tích hợp báo quà 62/62, test đơn vị 160/160.

## Còn mở của V76

- Chạy trọn luồng M8 (api, worker, Asterisk lab, VieNeu) cho task báo quà: máy Toàn chưa có bộ model VieNeu đã kiểm; bằng chứng trên đã trả lời câu «CHƯA XÁC MINH» của W-0626.
- Tạo và duyệt kịch bản `SCRIPT-GIFT-NOTICE` trên .99 cần hai người thật (tác giả và người duyệt khác nhau) và luật báo quà còn «CHỜ DUYỆT» chú: chưa làm.
