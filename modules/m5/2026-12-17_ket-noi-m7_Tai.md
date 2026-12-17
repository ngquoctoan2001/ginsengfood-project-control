# M7 gửi bài video vào M5 trên .98 · 17/12/2026

Task của Tài · từ Toàn. Đây là phần M5 của bước 5 phiếu YC-M7-004: M7 trên .63 gửi bài video vào M5 trên .98, M5 đăng lên trang thử rồi báo lại M7.

## Anh đã làm gì

Nhánh `m5/YC-M7-004-chia-m7` tách từ `main` `07241552`, có hai commit:

1. `3d9fce5c` — chìa máy của M7 và job deploy .98
   - `src/foundation/rbac/rbac.guard.ts`: thêm biến `M5_M7_INBOUND_TOKEN`. Khi M7 gửi `Authorization: Bearer <chìa>` tới `api/v1/m5/m7/*`, chìa đúng chỉ mở quyền `M7_CONTENT_REQUEST`, vai `M7_SERVICE`, chủ thể cố định `svc:m7-inbound-key`. Hai chìa được so qua sha256 bằng phép so thời gian hằng. Chìa trống hoặc ngắn hơn 32 ký tự coi như tắt. Có ghi audit, không ghi chìa. Đường JWT cũ giữ nguyên.
   - Probe `test/foundation/rbac-m7-inbound-key.probe.ts` (10 ca). Biến đã khai trong `docs/05-reference/env-example.reference.md` và `env-reference.md`. `TRACEABILITY.md` sinh lại bằng script.
   - `.gitlab-ci.yml`, job `deploy-m56-staging-98`: khi cổng .98 chặn thì in luôn dòng `BLOCKED <lý do> <bước>`. Trước đây job thoát im lặng nên log trống (job 1217 ngày 16/12).
2. `782150db` — lấy video đã duyệt từ M7 theo hợp đồng M7 v0.9 (EP-352)
   - `src/content-hub/adapters/m7-media.ts`: M5 tự dựng địa chỉ video từ `M7_BASE_URL` + `job_id` + `request_id`, không tải theo địa chỉ ghi trong thân yêu cầu. Lệnh GET mang Bearer `M5_M7_RESULT_TOKEN` (cùng chìa báo kết quả), không theo chuyển hướng, có một hạn giờ, tệp tối đa 256 MB. M5 chỉ nhận mã 200, tệp phải là MP4 và sha256 phải bằng `video_sha256` đã duyệt.
   - `m7-inbound.controller.ts`: nhận thêm khoá `video_url` ở cả bài đăng lẫn quảng cáo. Địa chỉ phải đúng EP-352 của chính yêu cầu đó, khác thì trả 400 `VIDEO_URL_NOT_M7`.
   - `graph-page-publisher.ts`: với Page thật (`M5_PAGE_PUBLISH_MODE=real`), video M7 được tải về rồi gửi multipart `source` lên `graph-video.facebook.com/{page}/videos`. Tải hỏng thì trả `MEDIA_UNAVAILABLE` và không đăng. **Chưa kiểm với Page thật.** Chế độ mock không đổi: chỉ đăng chữ.
   - Probe `test/content-hub/m7-media.probe.ts` (23 ca).

Bài kiểm đã chạy: hai probe mới; `single-send-door`, `brand-footer-media`, `content-hub-channels`, `page-publishing`, `env-example-coverage`, `authn-rbac`, `rbac-posture`, `http-inbound` (không ca nào FAIL); `typecheck`, `typecheck:test`; `trace --check`; `check-links`.

CI_LOCAL trên `3d9fce5c` ra 3/6: build, probes (247 PASS / 0 FAIL), docs đều PASS; db và docker NOT_RUN vì máy anh không có `redis-server`; web FAIL vì `web/node_modules` máy anh lệch lock (nhánh không đụng `web/`). Máy anh không ra được `GATE=ĐẠT`.

Một verifier độc lập đang chấm hai commit này, vì phần chìa thuộc mức kiểm Nguy hiểm.

## Trên .98 anh đã đặt

- Hai chìa trong `/data/ginsengfood-marketing/secrets/m5/app.env` (quyền 600): `M5_M7_INBOUND_TOKEN` (M7 → M5) và `M5_M7_RESULT_TOKEN` (M5 → M7). Hai chìa khớp với bên M7 trên .63. Anh chuyển thẳng giữa hai máy, không in ra.
- Chứng chỉ gốc dev của M7 (Caddy Local Authority - 2026 ECC Root) đã nối vào `/data/ginsengfood-marketing/m5/ca/ca-m5-cua.pem`. Khối CA M3/M4 giữ nguyên, bản cũ lưu ở `ca-m5-cua.pem.truoc-20261217-m7`.
- Chưa đặt `M5_M7_CALLBACK_MODE=real` và `M7_BASE_URL=https://192.168.1.63:6700`: chờ verifier đạt. `M7_ALLOW_INSECURE` không cần, vì M7 chạy https.
- Cờ đăng thật `M5_PAGE_PUBLISH_MODE`, cờ quảng cáo, `M5_M7_DISPATCH_MODE`: không đổi.

## Task của Tài

1. Rà nhánh `m5/YC-M7-004-chia-m7`, chạy CI_LOCAL trên máy em (có Postgres 16 và Redis) cho ra `GATE=ĐẠT`, rồi gộp MR vào `main`. Job `ci-local-m5-196` trên GitLab đang ghim cứng nhánh `m5/M5-196-gitlab-deploy-98`. Nếu muốn GitLab chạy cổng cho nhánh này thì em mở job ra cho nhánh này.
2. Gộp bản thử YC-M5-002 (`280fea05`, nhánh `m5/YC-M5-002-ban-thu-ghep-21-22`, đang chạy trên .98) vào `main`. Bản này chưa nằm trong `main` nên cổng .98 không cho deploy `main` đè lên (job 1217 đỏ vì vậy). Chưa gộp thì bản có chìa M7 không lên .98 được.
3. Thêm dòng `M5_M7_INBOUND_TOKEN=` vào `.env.example`, ngay dưới `M5_M7_RESULT_TOKEN=` (phía anh không sửa tệp `.env*`).
4. Sau khi deploy `main` lên .98: gọi một lần `GET http://192.168.1.98:3000/api/v1/m5/m7/channels` với Bearer `M5_M7_INBOUND_TOKEN` để lấy `page_ref` của trang thử, rồi đưa cho người biên tập bên M7. Bên M7 không tự gọi đường này.

## Em cần biết

- M7 gọi M5 ở `http://192.168.1.98:3000` (cổng chỉ nghe trong LAN), không có chìa thì nhận 401.
- Bài từ M7 vào M5 ở trạng thái chờ duyệt. Admin M5 duyệt xong mới đăng (đang là mock) rồi M5 báo `PUBLISHED` về M7.
- YouTube, Instagram và quảng cáo chưa lấy tệp từ M7: các kênh này vẫn cần địa chỉ công khai như trước.
- Nhánh không đụng `m6/`.
