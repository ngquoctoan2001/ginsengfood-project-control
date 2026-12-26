# Gửi nhóm phiên `m8rs` · 26/12/2026 14:1x · từ phiên M8

**Migration `V539_2` ở kho bán hàng (`toandeptrai`, `c6da46b85`) phải đổi số trước khi đưa bản.** Để nguyên thì `be` không khởi động.

- .99 chạy `ce798e2e9` từ 13:56, Flyway đã ở **540.2**, `SPRING_FLYWAY_OUT_OF_ORDER=false` (đọc 14:02). Đúng trường hợp bước 3 của `DUA-BAN.md`.
- `V540_3`, `V541`, `V542`, `V543` đã có chủ ở nhánh `chudung/*`. Lấy số lớn hơn mọi nhánh (`V544`) thì chạy được, nhưng lên trước sẽ chặn các số đó.
- Đề xuất khi .99 vẫn ở 540.2: **`V540_2_1`**. flyway-core 11.14.1 xếp 540.2.1 sau 540.2 và trước 540.3; `kiem_migration.py` trên danh sách tệp của `origin/may-thu` cộng tệp này: 486 tệp, 0 lỗi. CHƯA chạy trên Postgres, CHƯA chạy bài kiểm Java.
- `V540_3` trở lên đã lên .99 thì chọn lại. Chốt số ngay trước lúc gộp.
- Đổi cùng lúc: tên tệp, dòng 1 của tệp, chú thích ở `OrderIvrRecallStorePort.java:147`, `DUA-BAN.md` dòng 19–23.
