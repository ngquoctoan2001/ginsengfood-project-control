# Cấu hình .99 cho ngày 30/11 — trả lời Tài, lưu ý Phúc

28/11/2026 · Toàn gửi kèm tin trả lời Tài trong nhóm. Đọc trên `dev` `1847ae755` (28/11 15:30).

## 1. Chốt: hướng A

- Toàn đã chốt theo hướng A: D-m34-129 (gỡ dữ liệu mẫu, SKU mẫu, khoá tài khoản mẫu), D-m34-136 (30/11 mở hết: chat AI hiện với khách, VNPAY sandbox, Giờ Vàng, GHN/VTP/SPX),
  D-m34-137 (M4 trả lời trên Page). Phúc làm trong lượt .99 tối 29/11 theo phiếu lượt của m34.
- **Không** chuyển sang profile `production` trước 30/11. `application-production.yml` ghim tắt chat khách (`ai.customer-facing-chat.enabled=false`,
  `rollout-percent: 0`), Claude/Gemini/LLM cục bộ (Claude bật thì app từ chối khởi động), giá/giỏ trong chat (`web-commerce-enabled: false`),
  dữ liệu khách cho chat (Customer360, lịch sử mua). Chuyển profile này lúc này sẽ tắt đúng các phần vừa quyết mở.
- Hướng B (chạy profile `production`, mở có chủ đích từng cổng, có quyết định ghi lại, qua cổng Nguy hiểm D-lead-064): làm sau 30/11, m34 lập task.

## 2. .99 đang chạy gì

`SPRING_PROFILES_ACTIVE=demo`, các lớp compose của `be` là `compose.yml`, `compose.override.yml` (bản chép của `compose.override.demo.yml`), `compose.m8-that.yml`,
`compose.m8-that.quan-tri.yml`, `compose.m5-cua.yml`, `compose.cong-khai.yml`, `compose.vnpay-sandbox.yml`. Số này m34 đọc từ nhãn container khi lập phiếu lượt.
Phúc xác nhận lại trên máy; chỉ cần gửi tên profile và tên tệp compose.

## 3. Hiểu đúng: gỡ lớp demo không bật `production`

`compose.yml`, `back-end/Dockerfile` và `application.yml` đều không đặt `SPRING_PROFILES_ACTIVE`. Gỡ lớp `compose.override.yml` thì app chạy **không profile nào**
(mặc định), nên các khoá trong `application-production.yml` không áp dụng. Phần khác đi là những giá trị riêng của `application-demo.yml`
(ví dụ mã email khi vào quản trị). m34 so mặc định với `demo` (OTP, mail) trước lượt 29/11.

## 4. Rủi ro chặn: gỡ lớp demo có thể làm `be` không lên

- `deploy/m34/compose.yml` dòng 207 ghi cứng `SEED_GUARD_STRICT: "true"` (`.env` không đổi được); lớp demo hạ nó xuống `"false"`.
- Gỡ lớp demo thì chế độ nghiêm bật, cờ demo tắt. Khi đó `StrayDataGuardRunner` (`JdbcStrayDataQuery`) dò các bảng `products` (chưa xoá mềm),
  `sku_master_codes`, `product_groups`, `product_categories`, `brands` theo mẫu `^(e2e|demo|dev)([_/ -]|[0-9]|$)` và `payment_providers` mã `online_mock`.
  Thấy một dòng là `be` **dừng ngay lúc khởi động**.
- `go-sku-demo.sh` chỉ đặt sản phẩm mẫu về Ngưng, dòng vẫn còn; `sku_master_codes` dò không lọc gì, nên mã `DEMO/...` vẫn bị đếm. Vậy mà
  `deploy/m34/ops-core/GO_SKU_DEMO.md` lại bảo gỡ lớp phủ **trước**. Làm theo thứ tự đó thì `be` trên .99 rất có thể không lên, M3/M4/M9 ngừng.
- Gỡ lớp demo xong, `ADMIN_SAMPLE_ACCOUNT_DOMAINS` về rỗng, tài khoản mẫu (`@ginsengfood.local`) mất quyền vào quản trị. Phải có sẵn ít nhất một tài khoản quản trị thật.

## 5. Đề xuất cho lượt 29/11 (m34 chốt cách, Phúc làm)

1. Sao lưu CSDL trước. Đếm dòng bằng đúng các câu `SELECT COUNT(*)` của `JdbcStrayDataQuery` (chỉ đọc). Kiểm có tài khoản quản trị thật.
2. Không gỡ trơn lớp demo. Thay bằng một lớp nhỏ gồm: mọi `SEED_*` demo/sample/dev-customer = `false`, `SEED_ENABLED=false`, `SEED_ADMIN_FULL_PERMISSIONS=false`,
   `ADMIN_SAMPLE_ACCOUNT_DOMAINS` rỗng, và **giữ `SEED_GUARD_STRICT="false"`** (chỉ cảnh báo) cho tới khi dọn sạch dòng demo. Profile: giữ `demo` hoặc bỏ, tuỳ kết quả so ở mục 3.
3. Chạy `go-sku-demo.sh --kiem` → `--ap-dung` → `--kiem` như phiếu. Khoá hoặc đổi mật khẩu tài khoản mẫu.
4. `be` không lên thì lui: đặt lại lớp cũ, `docker compose up -d --no-build --wait`.
5. Bật `SEED_GUARD_STRICT=true` sau 30/11, khi bộ dò ra 0 dòng (gộp vào task hướng B).
