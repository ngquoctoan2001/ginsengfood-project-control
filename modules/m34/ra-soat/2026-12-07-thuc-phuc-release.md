# Phúc · việc chốt release M3 trên .99 · 07/12/2026

## Tin Zalo

> Phúc ơi, anh kiểm .99 thấy bản mới lên rồi, tồn kho đã khớp và đơn thử 1 hộp đã giữ rồi nhả được. Em chốt mấy việc còn lại cho anh trong hôm nay nghen.
>
> Em gửi anh kết quả kiểm của bản đang chạy, duyệt giúp anh hai bộ luật gọi và kiểm quyền hàng chờ để anh chạy ca khách bấm 1 với ca nhân viên xác nhận. Em xác nhận luôn mail cảnh báo có tới và bản sao lưu đã kéo về máy em nha.
>
> Đơn thử còn đang giữ thì em đối soát giùm anh. Mục nào chưa xong, em nhắn anh đang vướng ở đâu và mấy giờ xong để anh chốt lịch nghiệm thu. Chi tiết anh để trong file này nghen.

## Đã kiểm trực tiếp lúc 11:06–11:11 (+07)

- Web và backend .99 cùng ảnh `de1f7ae1d`, healthy, readiness HTTP 200. Bản này có M3-025 `a999909bf`. Flyway V460–V463 và V465 đều báo thành công. GitLab `dev` là `ad3c7a68e`, có thêm 16 commit. Chốt SHA dùng nghiệm thu trước khi gom kết quả.
- M3 đã bật chặn theo kết quả kho và giữ hàng cho 24/7, Giờ Vàng, đã tắt làm mới tồn mẫu. Tồn phục vụ web lấy từ `WMS_API` và khớp số lượng M3 đọc từ M12 ở cả **23/23 SKU**. API web chặn mua C9 và báo A1 cùng bốn TPCN mua được.
- Hai sổ M3–M12 khớp theo mã phân bổ của hai dòng A1, mỗi dòng một hộp. Đơn lúc 11:01 đã huỷ, M12 ghi nhả lúc khoảng 11:03. Dòng của đơn 09:53 còn `RESERVED` ở hai sổ, đơn M3 đã xác nhận thủ công. Chưa ghi được ca khách bấm 1 tự xác nhận trên bản này.
- .99 có một lịch cron cảnh báo và 14 tệp dump trên máy chủ, bản gần nhất ngày 06/12. Cần bằng chứng mail tới người trực và bản sao trên máy Phúc.
- M8 còn hai bộ luật ở trạng thái chờ duyệt, **24/7 bản 3** và **Giờ Vàng bản 2**. Các bản đang áp dụng là 24/7 bản 2 và Giờ Vàng bản 1.
- Sheet M3-025 vẫn đang chờ sửa theo lượt rà 05/12. Kết quả .99 hôm nay là bằng chứng mới để Phúc bổ sung khi bàn giao.

## Còn lại để chốt release

| Việc | Ai làm | Bằng chứng bàn giao |
|---|---|---|
| Chốt ứng viên và kiểm | Phúc gửi, Toàn đối chiếu | SHA/ảnh và kết quả BE/FE, migration, các lỗi chặn còn mở trên **đúng bản**. Nếu chọn bản `dev` mới hơn, ghi kết quả theo SHA mới. |
| Đóng các ca COD/OTP/giao nội bộ | Phúc xác nhận cấu hình và quyền, Toàn chạy NT-99 | Đặt COD qua OTP email, phí giao nội bộ, vận đơn tay, huỷ có lý do. Xác nhận quyền hàng chờ, tài khoản mẫu và phí giao vùng thử theo phiếu. |
| Chốt ca gọi và hàng chờ | Phúc duyệt luật; Toàn áp dụng và chạy với phiên m8 | Có ca khách bấm 1 tự xác nhận và ca nhân viên xử lý hàng chờ bằng đúng quyền. Ghi kết quả theo phiếu NT-99. |
| Chốt vận hành | Phúc | Email cảnh báo thử tới người trực, bản dump ngoài .99 có kiểm băm, phương án quay lui và diễn tập công tắc tắt khẩn theo phiếu. |
| Chốt bán theo tồn M12 | Phúc + Toàn/phiên m12 | Đối soát dòng còn giữ và xử lý theo trạng thái đơn. Chạy tiếp các ca chốt/xuất và ngoại lệ, kiểm checkout chặn C9. Xác minh vì sao `INVENTORY_EXTERNAL_MANAGEMENT_ENABLED=false` và thời lượng giữ/cửa sổ hạn mức còn `PT55M/PT60M` so với cấu hình thử dự kiến. |
| Huỷ/hoàn sau xác nhận và mở bán thật | Phúc phối hợp Tài, Toàn | Báo tiến độ G-017/G-018/G-065 và ca huỷ/hoàn, đăng nhập/quyền. Chốt các thiếu sót trước khi ký cổng chạy thật. |

Mốc 08/12 vẫn là mốc nghiệm thu trong sổ. Vì bản mới đã lên, có thể chạy NT-99 ngay khi đủ quyền, đúng dữ liệu thử và có kết quả của ứng viên. Ngày ký phụ thuộc các ô chặn. [Phiếu NT-99](../nghiem-thu/NT-99.md) · [Việc giao](../../lead/viec-giao.md) · [Việc còn lại](../VIEC_CON_LAI.md)
