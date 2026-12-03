# Tin nháp Toàn gửi Phúc · 03/12/2026 (ĐÃ GỬI 03/12, Toàn báo) — bật webhook M12 → M3 trên .99

Căn cứ: Toàn chốt "bật hết cờ để test" (D-m34-171, phiên m34); m34 báo bên nhận NM3-51a đã có trên `.99`, chỉ thiếu khoá (trả 503);
đọc 03/12 từ container API M12: URL webhook hiện là chỗ hứng `https://ops.ginsengfood.vn/hooks/m3-sink`, từ container gọi được
`https://ginsengfood.vn/internal/ops-core/events` (GET ra 403 như mong đợi). Khoá hai bên cùng định dạng base64 ≥ 32 byte
(`ginsengfood-contracts/docs/webhook-security.md`, M12 `OutboxDispatcherRegistration.TryDecodeSigningKey`). Lên `.99` phần M3 chỉ Phúc (D-lead-060).

---

## Tin (dán Zalo)

Phúc ơi, anh bật đường báo sự kiện kho từ M12 qua M3 trên .99 luôn nha, để M3 biết liền khi kho đổi tồn chứ hổng phải chờ hỏi lại.

Bên kho anh để sẵn khoá trên .99 cho em rồi. Em chép vô chỗ khoá webhook bên M3, khởi động lại backend rồi báo anh một tiếng nha. Em báo xong anh đổi bên kho rồi bắn thử luôn. Chi tiết anh để trong file nha.

---

## Tệp kèm cho Phúc — `chi-tiet-webhook-m12-m3.md`

1. **Khoá (đã để sẵn 03/12, 44 byte):** m12 đã chép khoá ký webhook hiện có của M12 (sinh ở P2) ra `/data/ginsengfood-ops-core/ban-giao/ops_core_webhook_secret`
   (chủ `ssv`, quyền 0600, không ai in nội dung). Tệp bên M3 hiện rỗng ở `/data/ginsengfood-business-platform/secrets/ops_core_webhook_secret` (644). Phúc:
   `install -m 644 /data/ginsengfood-ops-core/ban-giao/ops_core_webhook_secret /data/ginsengfood-business-platform/secrets/ops_core_webhook_secret` (giữ quyền như tệp cũ để be đọc được)
   rồi `rm /data/ginsengfood-ops-core/ban-giao/ops_core_webhook_secret`, `docker compose up -d be` (M3 README mục 12.2). Kiểm: POST thử không chữ ký ra 401 chứ không còn 503.
2. **m12 (làm SAU khi Phúc báo xong bước 1, vì M12 gửi hỏng vài lần là sự kiện vào hàng chết):** đổi `M12_OUTBOX_WEBHOOK_URL` sang `https://ginsengfood.vn/internal/ops-core/events`, ghim `ginsengfood.vn` về Caddy `.98` trong
   compose M12 (để Caddy thấy nguồn `192.168.1.99`, khớp `allow` nginx m34), tạo lại API M12 (gián đoạn khoảng 20 giây).
3. **Thử:** một sự kiện kho thật (nhập/giữ hàng) hoặc sự kiện thử. Đo trên `.99` (M3 README mục 12.4):
   `docker compose logs --no-log-prefix --since 15m nginx | grep 'POST /internal/ops-core/events' | awk '{print $1, $9}' | sort | uniq -c`.
   `200` = xong · `403` = IP nguồn khác `192.168.1.99` (m34 + Phúc đổi `allow` theo số đo) · `401` = khoá hoặc giờ lệch · `503` = chưa có khoá.
4. **Lùi:** m12 trả URL về chỗ hứng `https://ops.ginsengfood.vn/hooks/m3-sink` + tạo lại API; M3 làm rỗng tệp khoá (be trả 503).
