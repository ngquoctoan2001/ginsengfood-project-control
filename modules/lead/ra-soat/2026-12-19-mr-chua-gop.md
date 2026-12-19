# Các yêu cầu gộp của Nguyễn Quốc Toàn trên GitLab .66 ngày 19/12/2026

**Lúc 08h48 giờ Việt Nam, 6 yêu cầu sản phẩm và 1 yêu cầu thử CI còn mở.** Không có yêu cầu nào của Nguyễn Quốc Toàn đã đóng mà chưa gộp. [Bảng cá nhân](http://192.168.1.66/dashboard/merge_requests) khi đăng nhập bằng tài khoản của Toàn khớp cả 7 đường dẫn với [danh sách nhóm](http://192.168.1.66/groups/ssavigroup/-/merge_requests). Nhóm có 138 yêu cầu, 18 mở, 117 đã gộp và 3 đã đóng.

## Sáu yêu cầu sản phẩm do Nguyễn Quốc Toàn tạo

| MR | Tạo tháng 12 | Nhánh trên .66 → đích | Mã đầu nhánh | Nội dung và việc còn lại |
|---|---|---|---|---|
| [M3 !62](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/62) | 17/12 16h18 | `toan/m34-giu-kho-ca-don` → `dev` | `b05fa77d6` | Giữ và nhả kho cả đơn, gộp dòng cùng mã, tối đa 25 mã. [GY-M3-052](http://192.168.1.66/ssavigroup/quan-ly-he-thong/-/blob/127a6f49/nhat-ky-chung/kiem-thu-66/2026-12-18-m3-kiem-giu-kho-ca-don-62.md#L3) còn rủi ro chỉ giữ 2 trong 3 hộp mà báo đủ. Cần kiểm cả trường hợp giữ đủ và thiếu. |
| [M3 !80](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/80) | 18/12 13h36 | `toan/m34-kiem-giao-hang` → `dev` | `0946e67b9` | Kiểm từng dòng và lô hàng trước khi tạo vận đơn, lô nhập ngoài và cờ xác nhận tháng 12. Gộp sau !62. Lịch sử Git xác nhận !80 chứa toàn bộ !62. |
| [M3 !64](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/64) | 17/12 16h29 | `toan/m34-ghim-m8-r6` → `dev` | `a3f45b40f` | Ghim hợp đồng M8 draft.54 R7. Tên nhánh vẫn ghi R6. Cần rà riêng với bản dev mới. |
| [M3 !71](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/71) | 17/12 22h14 | `toan/m34-gitmodules-66` → `dev` | `8909f58ce` | Chuyển đường dẫn kho hợp đồng sang GitLab .66, chỉ sửa `.gitmodules`. Cần rà riêng với bản dev mới. |
| [M5 !36](http://192.168.1.66/ssavigroup/ginsengfood-marketing/-/merge_requests/36) | 18/12 13h24 | `toan/m5-208-ma-goc-sku` → `main` | `2c5d4b864` | M5 và M7 dùng cùng mã gốc sản phẩm khi có dấu / và chữ Đ. [CI #265](http://192.168.1.66/ssavigroup/ginsengfood-marketing/-/pipelines/265) lỗi. [Job ci-local-m5](http://192.168.1.66/ssavigroup/ginsengfood-marketing/-/jobs/1746) ghi npm mất kết nối `ECONNRESET`, chưa kết luận lỗi mã. Có tệp sửa chung với [!32](http://192.168.1.66/ssavigroup/ginsengfood-marketing/-/merge_requests/32). Cần kiểm lại nếu nền thay đổi. |
| [M7 !14](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/14) | 18/12 17h02 | `toan/m7-hotline-tai-lai` → `main` | `6b12eff71` | Sửa lưu số liên hệ công ty, giữ góp ý khi tải lại nháp sự kiện. GitLab chặn gộp vì còn Draft. [CI #275](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/pipelines/275) đang chạy kiểm thử tích hợp. Sửa chung tài liệu cấu hình với [!13](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/13). |

GitLab ghi Nguyễn Quốc Toàn phụ trách cả bốn yêu cầu M3 và M5 !36. Phù Tường Nguyên Dũng phụ trách M7 !14. Ô phụ trách không xác định ai phải thử, ai đã thử hoặc ai đã duyệt. Với phần Toàn viết, Nguyễn Phát Tài kiểm chéo theo phân công. Không quy cả sáu việc thành chờ Toàn thử hoặc chờ chú bấm gộp.

GitLab hiện “Ready to merge” ở bốn yêu cầu M3 và !36. Bốn yêu cầu M3 không hiện pipeline trên danh sách. [Lượt rà 35 phiếu và bảng KHẨN](2026-12-19-pr-khan.md) chưa tìm thấy phiếu riêng cho bốn yêu cầu này. Chưa xác nhận đủ ba vòng kiểm trên đúng phiên bản và các điều kiện duyệt tương ứng.

## Yêu cầu thử và phần đã đẩy chưa có yêu cầu mở

- [Thử CI !1](http://192.168.1.66/ssavigroup/thu-ci/-/merge_requests/1) do Nguyễn Quốc Toàn tạo 07/12 lúc 16h40 để thử tạo MR khi đẩy. Nhánh `chudung/thu-07122026-thu-tao-mr-khi-day` → `main`, bản `769ad87c`, [CI #28](http://192.168.1.66/ssavigroup/thu-ci/-/pipelines/28) đạt. Tách khỏi sáu việc sản phẩm.
- [M3 · toandeptrai](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/tree/toandeptrai) ở `205e3c4bd`. Sau khi loại phần đã có trong dev và 11 yêu cầu đang mở của kho bán hàng, còn ba thay đổi mới về quyền khách tự hủy đơn `496f9ac74`, xử lý đồng thời IVR và dừng kho `8552bf61b`, hợp đồng kết quả M8 và tách thông báo quà `205e3c4bd`. Bản giữ kho `a7ed79dc5` trùng nội dung với thay đổi trong !62 theo `git cherry`. Không tính trùng.
- [Hợp đồng · lead/order-channel-state-v1](http://192.168.1.66/ssavigroup/ginsengfood-contracts/-/tree/lead/order-channel-state-v1) ở `2d6807dc5` ngày 13/11. Dự thảo cho M5 đọc trạng thái đơn từ M3. Không có MR trên .66. [Nhật ký 13/11](../nhat-ky/2026-11-13.md) ghi PR cũ trước khi chuyển kho. Cần xác nhận còn dùng trước khi tính thành việc mới.

## Mười một yêu cầu sản phẩm khác đang mở trong nhóm

| Người tạo | Kho và MR |
|---|---|
| Phù Tường Nguyên Dũng | M3 [!65](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/65), [!66](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/66), [!83](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/83), [!84](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/84) · M5 [!32](http://192.168.1.66/ssavigroup/ginsengfood-marketing/-/merge_requests/32) · M7 [!13](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/13) |
| Phúc | Kho bán hàng [!58](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/58), [!59](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/59), [!60](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/60) |
| Nguyễn Phát Tài | M5 [!1](http://192.168.1.66/ssavigroup/ginsengfood-marketing/-/merge_requests/1), [!34](http://192.168.1.66/ssavigroup/ginsengfood-marketing/-/merge_requests/34) |

Ba yêu cầu đã đóng mà chưa gộp đều do Nguyễn Phát Tài tạo trong kho bán hàng, gồm [!3](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/3), [!4](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/4), [!5](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/5). Lúc 08h48, !59 của Phúc đã ghép lại với dev ở `fec729010`, thay cho bản `54448b47b` trong lượt rà KHẨN trước đó. M7 !13 có phần Toàn thử nhưng do chú tạo. M1–M2 và M8 không có yêu cầu đang mở.

## Cách đối chiếu

Đã đọc danh sách mở, đóng, bảng cá nhân, từng trang MR và kết quả CI trên GitLab. So các đầu nhánh từ `git ls-remote` với lịch sử Git của kho bán hàng, hợp đồng, M1–M2, M5–M6, M7, M8 và hồ sơ. Sáu đầu nhánh sản phẩm khớp mã GitLab của từng MR và chưa nằm trong lịch sử nhánh đích.

Bản đích lúc kiểm là M3 `dev 400f5ca65`, M5 `main fabe11f4f`, M7 `main 5f7d49361`. So với dev, !62 thiếu 19 commit, !80 thiếu 3, !64 thiếu 26 và !71 thiếu 19. Hai nhánh M5 và M7 đã chứa bản main tương ứng. Số commit chênh lệch không cho biết số lỗi. Chỉ đọc trên .66, không đổi MR, không chạy lại CI, không đẩy hoặc gộp.
