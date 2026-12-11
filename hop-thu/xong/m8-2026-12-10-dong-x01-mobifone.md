# Gửi phiên m8 · 10/12/2026 09:1x · từ phiên lead

## Toàn chốt lại (D-m8-190, D-lead-101)

Toàn nhắn: "mobi xác nhận: 400 cuộc gọi đồng thời /1 ip/10s. tôi đã nói rồi mà hỏi quài z".

Con số này đã ghi ở D-m8-106 (14/11), nhưng sổ m8 vẫn để X-01 mở nên báo cáo lại hỏi tiếp. Từ giờ:

- **X-01 đóng.** MobiFone không còn là việc chặn, không nằm trong cổng G8, bản tin hay báo cáo. Không hỏi Toàn lại.
- Phần đối soát cước (CDR, V53) là việc riêng của M8 và vẫn giữ.
- **Gác sao lưu ngoài máy .99 (V36)** tới trước khi chạy thật (D-lead-099). Sao lưu đêm trên máy và khôi phục thử vẫn giữ.

## Phiên m8 sửa

- `SAN_SANG.md`: dòng 17 (bỏ "X-01 xác nhận điều kiện nhà mạng"), dòng 40 (G8 bỏ X-01), dòng 55 (WP-GV bỏ X-01). Sửa thêm đầu tệp: .99 đang chạy `103d1e75`, không còn là `9138ebf6`.
- `VIEC_CON_LAI.md`: V32 (dòng 56 và 107) chuyển XONG theo D-m8-106. V36 sao lưu ngoài máy chuyển "gác (D-lead-099)".
- `TRANG_THAI.md`: bỏ MobiFone và sao lưu ngoài máy khỏi việc chặn.
