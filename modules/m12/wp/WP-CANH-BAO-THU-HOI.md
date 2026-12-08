# WP-CANH-BAO-THU-HOI — Cảnh báo đúng lô trên QR công khai

Trạng thái BỊ CHẶN PHẦN COMBO · Mức Nguy hiểm ở cổng công khai · Sheet M12-160 · Mã `4a64cfe4b`, `2b1010481` · D-m12-200.

## Brief

1. `C:/Projects/ginsengfood-ops-core` · checkout chính `main`.
2. Lô có quyết định thu hồi hiệu lực, kể cả lô nằm trong combo, hiện cảnh báo đúng lô, tên sản phẩm, lời dặn, liên hệ, thông báo đã duyệt. Giữ khoá dữ liệu nội bộ và phân biệt với tạm giữ/khoá bán thông thường.
3. Giữ vùng truy xuất công khai, màn quản trị thu hồi và kiểm thử liên quan. Khoá tệp sau khi có danh sách. Giữ nguyên icon PWA đang dở. Phiên chính giữ OpenAPI sinh tự động.
4. Đọc `docs/quy-tac/truy-xuat-cong-khai.md`, QT-024/026 và luật quyền hiện hành.
5. Kiểm lọc riêng phần thay đổi, dữ liệu giả và URL mẫu. Cổng Nguy hiểm chấm trước khi bật công khai.
6. Nộp bằng chứng lô bị thu hồi, lô cùng mã không bị ảnh hưởng, và đọc QR combo có dòng lô thu hồi.
7. Theo `chung/LUAT_SUBAGENT.md` và luật repo.
8. Trả trạng thái, tệp đổi, kiểm chứng, việc còn lại.

## Thực hiện

- Hồ sơ thu hồi có thao tác xác nhận thông báo chính thức theo các lô được chọn, số quyết định và URL HTTPS. QR đã công khai hiện lời dặn ngừng sử dụng, giữ bao bì, sản phẩm, mã lô, liên hệ đã cấu hình và thông báo. API trả `no-store`, không trả hồ sơ nội bộ. [Luật truy xuất](C:/Projects/ginsengfood-ops-core/docs/quy-tac/truy-xuat-cong-khai.md#trang-công-khai-khi-lô-đang-thu-hồi)
- Ca PostgreSQL về lô cùng SKU, QR chưa công khai, lệnh chưa duyệt và hết hiệu lực đã qua trên `2b1010481`. Rà độc lập đạt phần cảnh báo trên QR đã công khai. Typecheck và 70/70 ca kiểm tra kiến trúc, hợp đồng và giới hạn kích thước đều đạt. Vitest trang QR 423/426, ba ca thuộc icon PWA đang dở trong checkout.
- TO-08 còn thiếu QR túi combo đã phát hành gắn với các lô thực cấp đã xác nhận. Phiếu nháp có nguồn dự kiến phục vụ đối chiếu. Cần hồ sơ cấp gói, tem và mẫu QR trước khi nghiệm thu cảnh báo túi combo. Kênh tiếp nhận và đường dẫn thật cần đối chiếu lúc nghiệm thu.
