# Tin nháp Toàn gửi Phúc · 02/12/2026 (ĐÃ GỬI 03/12, Toàn báo) + tệp kỹ thuật kèm

Căn cứ: D-m12-172 (sóng 2: giám sát `.99`, người trực đề xuất Toàn + Phúc), WP-HYP2 `344199821` (lịch giám sát Windows chạy từ
02/12 12:59, cảnh báo hiện thành thông báo trên máy Toàn), đọc allowlist `/v1` trên `.99` 02/12 (`ExternalApi__SourceAllowlist` có cả dải
`172.24.2.0/24` của mạng `m34_app`). Lên `.99` phần M3 chỉ Phúc (D-lead-060).

---

## Tin (dán Zalo)

Phúc ơi, anh đã bật giám sát máy .99 rồi, cứ 15 phút tự kiểm một lần: M3 gọi kho, API sống chết, ổ đĩa, sao lưu đêm, chứng chỉ. Giờ cảnh báo mới hiện trên máy anh thôi.

Anh chốt hai việc nha:

1. Em nhận trực cùng anh tới hết 07/12, sau đó mình tính tiếp. Em gửi anh cái mail em hay đọc nhất, anh cho cảnh báo gửi về đó luôn.
2. Bên M3 em gán IP cố định cho container backend trên .99 giúp anh, rồi báo anh số IP. Anh siết lại bên kho chỉ cho đúng backend M3 gọi vô thôi, giờ đang mở cho cả dải mạng M3.

Việc 2 làm lúc em lên bản M3 đợt tới cũng được, nhớ báo anh trước khi lên để anh đổi bên kho cùng lúc, không là M3 bị chặn. Chi tiết anh để trong file nha.

---

## Tệp kèm cho Phúc — `chi-tiet-truc-va-ip-tinh.md`

### 1. Trực và cảnh báo
- Lịch giám sát chạy trên máy Toàn mỗi 15 phút, chỉ đọc. Kiểm: (1) M3 xin token / 401-403-429 / outbox / giữ hàng sắp hết hạn / tỷ lệ giữ trên tồn;
  (2) `/health/live` + `/health/ready` và 3 trang ops, pwa, trace; (3) đĩa `/data` (vàng ≥ 80%, đỏ ≥ 90%); (4) sao lưu đêm không cũ quá
  26 giờ, mã kiểm khớp; (5) chứng chỉ còn ≥ 30 ngày.
- Cần: một địa chỉ mail Phúc nhận cảnh báo. Cảnh báo gửi từ hộp thư hệ thống đang gửi mã đăng nhập ops (D-m12-173), mỗi lỗi
  một mail, cùng lỗi không gửi lại trong 60 phút. Có mail Phúc là m12 thêm vào danh sách nhận.
- Thời gian trực: tới hết 07/12 (hết hypercare), sau đó Toàn chốt tiếp.

### 2. IP cố định cho backend M3 trên `.99`
- Hiện M12 cho phép gọi `/v1` từ cả dải `172.24.2.0/24` (mạng docker `m34_app`: be, fe, nginx, redis, pg, clamav, m8that-cb, m5cua-nginx).
  Chỉ backend M3 (`m34-be-1`, hiện đang là `172.24.2.7`) cần gọi `/v1`.
- Việc bên M3: phiên m34 đã chuẩn bị sẵn trong `deploy/m34/compose.yml` (commit `8dc39db70` trên `toandeptrai`, lên `dev` ở lượt đồng bộ kế):
  service `be` có `ipv4_address: 172.24.2.7`; mạng `m34_app` giữ `subnet 172.24.2.0/24`, gateway `.1`, thêm `ip_range 172.24.2.128/25` để địa chỉ
  động không chiếm `.7`. Chỉ `be` gọi `/v1` của M12 (chỉ `be` khai `OPS_CORE_BASE_URL`), nên không cần `/32` nào khác.
- Lúc lên `.99`: vì đổi ipam nên phải `up -d` đủ bộ M3 (compose tự dừng và tạo lại mạng `m34_app`; các container khác đổi IP động sang
  `.128` trở lên, gateway `.1` giữ nguyên). Lên xong kiểm `docker inspect m34-be-1` ra `172.24.2.7`, báo Toàn để m12 đổi allowlist.
- Thứ tự: Phúc lên compose có IP cố định → báo Toàn số IP → m12 đổi `M12_SOURCE_ALLOWLIST_0` từ `172.24.2.0/24` thành `<IP>/32` và tạo lại
  container API M12 (gián đoạn khoảng 20 giây) → kiểm M3 gọi `availability` vẫn 200. Nếu M3 bị 403 thì m12 trả lại `/24` ngay.
