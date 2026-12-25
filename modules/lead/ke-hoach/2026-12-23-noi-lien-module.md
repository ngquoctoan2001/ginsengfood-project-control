# Kết nối liên module mình chịu (M1–M2, M7, M8) · bản khung 23/12/2026

Phiên lead lập bảng này từ `ginsengfood-contracts` (`36d42b6`), các mục liên module (E2E) trong KPI của máy chú (chấm 22/12) và các sổ phiên.
Cột «Trạng thái» hiện đang chép theo máy chú. Khi các phiên m12, m8, m7 nộp mục C trong `SAN_SANG.md`, cột này sẽ được ghi lại theo kết quả đối chiếu.

## M1–M2 (ops-core) phát hoặc nhận

| Kết nối | Hướng | Hợp đồng | Bên kia | Trạng thái (máy chú 22/12) |
|---|---|---|---|---|
| Tồn bán được, trạng thái mở bán/ngừng bán của SKU | M12 → M3, M4 (qua M3) | `availability-sellable.v1`, sự kiện `sellable.sku-became-(not-)sellable`, `inventory-available-changed` | M3 Phúc, M4 Tài | .99 bật chặn bán theo kho từ 16/12. M4 đọc tồn: cờ trả lời tồn còn tắt |
| Giữ kho cả đơn, nhả giữ khi huỷ | M3 → M12 | `inventory.v1` (allocation), `allocation-total-hold-cap-released` | M3 Phúc | Đang làm (QĐ-113 C), MR phía M3 chờ chú |
| Thu hồi, khoá bán, yêu cầu ngừng bán | M12 → M3 | `recall-sale-lock.v1`, `recall-case-opened`, `sale-lock-activated/released`, `stop-sale-required` | M3 Phúc | Chặn giao đơn giữ mẻ bị thu hồi nằm ở MR 98 của chú, chưa gộp. Thu hồi thử một lô trên .99: CHƯA CHẠY |
| Nhu cầu từ đơn bán, đơn nhà phân phối, dự báo chiến dịch | M3 → M12 | `demand-mrp.v1`, sự kiện `demand/*` | M3 Phúc | Đơn bán lẻ M3 chưa vào nhu cầu M12; dự báo chưa ra số (M1-T02) |
| Mở bán chỉ sau Pilot, sản phẩm kích hoạt hoặc tạm ngừng | M12 → M3 | `product-activation.v1`, `product-activated/suspended` | M3 Phúc | Chuỗi trọn trên .99: CHƯA CHẠY (E2E-01) |
| Danh mục SKU, công thức | M12 → M3, M7 | `sku.v1`, `product-master.v1` | M3, M7 | Đã chạy |
| Bằng chứng giao lô mua ngoài | M12 → M3 | `inventory.v1` (allocations external delivery, LEAD-WP10) | M3 | Hợp đồng `36d42b6`; màn hình trên .99 chưa thao tác |
| Chứng từ kho sang MISA | M12 → M9/MISA | `misa-handoff.v1`, `accounting-handoff-created`, `misa-sync-*` | M9 Phúc, Tài (MISA), chú (tài khoản) | Chạy DryRun; chờ tài khoản MISA AMIS |
| Tồn cho quảng cáo và đăng bài | M12 → M6, M5 | `inventory.v1`, `stock-alert-webhook`, `stockout-risk-detected` | M6, M5 Tài | Bộ đọc tồn M2 bên M6 còn tắt (E2E-06) |
| Hàng khách trả về kho | M3 → M12 | chưa có hợp đồng | M3 | Chờ chú chốt luật, chưa viết |
| Truy xuất công khai bằng QR | M12 → khách | `traceability.v1`, `public-trace` | Khách | Luật 5 chờ chú |

## M8 (ivr) phát hoặc nhận

| Kết nối | Hướng | Hợp đồng | Bên kia | Trạng thái (máy chú 22/12) |
|---|---|---|---|---|
| Yêu cầu gọi xác nhận đơn | M3 → M8 | `ivr-order-confirmation.v1`, `ivr-confirmation-requested` | M3 Phúc | Chạy trên .99 |
| Kết quả gọi (xác nhận, huỷ, không nghe máy, số sai, lỗi kỹ thuật, chặn vận hành, quá tải) | M8 → M3 | sự kiện `ivr-*` | M3 Phúc | Chạy trên .99; gọi khách thật đang hoãn |
| Không xuất kho hai lần khi kết quả gửi lặp | M8 → M3 → M12 | đối chiếu sổ giữ hàng M12 | M3, M12 | Chưa có bài kiểm đối chiếu (M8-T03) |
| Đơn mua biếu đã thanh toán gọi người nhận | M3 → M8 | nhánh quà | M3 Phúc | Hai cờ tắt, chờ chú duyệt luật báo quà (E2E-08) |
| Chuỗi khách mới → M4 → đơn → M8 → giao → M9 | liên module | nhiều | Phúc, Tài | VNPAY và gọi khách thật đang tắt (E2E-02) |
| Đường gọi | M8 → .64 Asterisk → nhà mạng | SIP | Anh Tuấn (máy) | MobiFone đã gọi được |

## M7 (golden-hour) phát hoặc nhận

| Kết nối | Hướng | Hợp đồng | Bên kia | Trạng thái (máy chú 22/12) |
|---|---|---|---|---|
| Giá, tồn, chương trình, quyền theo đối tượng; kiểm lại trước khi phát | M3 → M7 | `catalog-consumer.v1`, `availability-consumer.v1`, `quote.v1` | M3 Phúc | Máy chú ghi .63 còn nối giả lập; sổ M7 ghi đã nối M3 .99 (cần đối chiếu) |
| Trần 4 SKU mỗi phiên, 25 phút thành viên + 45 phút mở chung | M3 → M7 | `maxProductsPerSession` (M3 trả) | M3 Phúc | M3 chưa trả trần (M7-T01) |
| Đăng video lên Page, YouTube | M7 → M5 | `facebook-gateway.v1` | M5 Tài | Nối M5 .98; YouTube chờ Google duyệt |
| Số đo phiên phát | M7 → M6 | `live-measurement-event` | M6 Tài | Chưa đối chiếu |
| Chuyển khách sang tư vấn riêng, nhắc MC | M7 → M4 | `private-handoff-cue`, `host-cue`, `mc-ai-live.v1` | M4 Tài | Chuỗi E2E-05 mới đạt một phần |
