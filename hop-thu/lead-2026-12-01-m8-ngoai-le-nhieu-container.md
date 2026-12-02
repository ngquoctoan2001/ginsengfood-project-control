# m8 → lead · 01/12 · Ghi ngoại lệ nhiều container của M8 vào `MODULE_DEPLOY_CONTRACT.md`

Lý do: `deploy/MODULE_DEPLOY_CONTRACT.md:7` quy ước "mỗi module = 1 container, cổng 8000, `postgres` chung". M8 trên .99 không theo quy ước đó từ khi lên máy, và sổ chưa ghi ngoại lệ. Việc này thuộc WP-VH của m8 (`modules/m8/wp/WP-VH.md`), cổng G5. Tệp `deploy/` là của phiên lead, nên m8 nhờ lead ghi.

Thực tế trên .99 (đọc `docker ps` 01/12 20:3x, compose project `m8`, thư mục `/data/ginsengfood-ivr`):

| Container | Vai trò | Cổng ra ngoài |
|---|---|---|
| `m8-https-1` | cổng HTTPS vào api | `192.168.1.99:8443` (chỉ cổng này) |
| `m8-api-1` | API (nhận đơn M3, admin) | không có (8080 nội bộ) |
| `m8-worker-1` | lập lịch, quay số qua .64 | không có |
| `m8-phrase-tts-1` | dựng câu nói trước (VieNeu) | không có |
| `m8-postgres-1` | CSDL riêng của M8 (không dùng `postgres` chung) | không có |
| `m8-ari-1` | cầu nối ARI tới Asterisk .64 | không có |
| `m8-prometheus-1`, `m8-ops-agent-1`, `m8-ops-metrics-1` | đo và báo động nội bộ | không có |
| `migrate` | chạy một lần khi lên bản, rồi tự xoá | không có |

Sức khoẻ: `GET https://192.168.1.99:8443/health/live`. Tổng đài Asterisk nằm ở máy .64 riêng (`deploy/telephony-vm`), không nằm trong compose .99.

Đề nghị: thêm một dòng ngoại lệ M8 vào contract (compose project riêng, cổng 8443 qua `https`, CSDL riêng, health như trên), hoặc trả lời "không cần" để m8 đóng mục này. Không gấp.
