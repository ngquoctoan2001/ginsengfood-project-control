# V55 — Chuẩn bị buổi bảo trì chứng thư ARI ngày 08/12

Trạng thái: CHUẨN BỊ XONG · Mức: Thường (chuẩn bị), Nguy hiểm khi thực hiện · Mốc: 08/12/2026 · Sheet: M8-075 (phạm vi chuẩn bị)
Chỗ làm: Project Control, phiếu V55 · Nguồn runtime gần nhất: checklist C02 ngày 04/12, M8 `9138ebf6` và .64 `8060f491` theo sổ

## Brief

1. Chuẩn bị phiếu bảo trì cho hai chứng thư lá server .64 và client .99. Thu thập đường dẫn tài liệu, bằng chứng hạn và phần Toàn/Anh Tuấn cần xác nhận.
2. Viết thứ tự kiểm trước, điểm tiếp tục/dừng, kiểm sau và điều kiện quay lui. Nêu cách đánh giá phần CA và mTLS theo chứng thư hiện có.
3. Ghi đúng phiếu này. Đọc runbook và script hiện hữu để đối chiếu, giữ nội dung công khai không có khóa, giá trị xác thực hoặc số thử.
4. Nguồn chính: checklist C02 ngày 04/12 và thư mục bảo trì .64 trong Project Control; runbook IVR liên quan nếu cần.
5. Kiểm tĩnh nội dung phiếu và đường dẫn. Phạm vi hôm nay là chuẩn bị; các thao tác trên .64/.99, phát hành hoặc thay chứng thư, đăng nhập và liên hệ ngoài do lượt bảo trì xử lý.
6. Chốt điều kiện khả thi ngày 08/12 và thông tin còn thiếu theo hồ sơ.
7. Tuân thủ `C:/Projects/Project Control/chung/LUAT_SUBAGENT.md`.
8. Phiên chính giữ tracker, nhật ký và trạng thái WP.

## Căn cứ và điều kiện cho ngày 08/12

- Theo C02 ngày 04/12, lá server .64 và lá client .99 cùng hết **13/01/2027**, còn **hai CA hết 15/10/2027**. Mốc bảo trì khoảng **14/12/2026** là mốc xoay trước hạn, lấy theo runbook thay trước ít nhất 30 ngày. Kết quả 04/12 ghi mTLS từ .99 trả 200 ở `/healthz`, 401 ở ARI khi thiếu xác thực ứng dụng. Đọc lại cả hai lá và hai CA trước thao tác. [C02/A02 ngày 04/12](../ra-soat/2026-12-04-m8-ra-soat-truoc-nghiem-thu-va-mo-nha-mang.md).
- Toàn xác nhận khung giờ ít gọi, gõ sudo và xác minh người giữ/nơi ký của **cả hai CA đang dùng** (m8.126). Báo cáo có hạn CA, chưa có xác nhận rằng hai khóa ký truy cập được. Nếu chưa xác minh được quyền ký, chỉ hoàn tất kiểm trước trong phạm vi được duyệt và giữ lịch theo dõi trước 14/12. Phần bảo trì do M8 và Toàn tự xử lý theo D-m8-122/D-lead-058. [Sổ quyết định M8](../QUYET_DINH.md) · [H-02, bước 2 và 7](../ra-soat/kich-ban-64-bao-tri/README.md).

## Checklist dùng trong cửa sổ được duyệt

| Bước | Người và thao tác | Tiêu chí đi tiếp |
|---|---|---|
| 1. Đọc hiện trạng | Toàn/M8 đọc phiên bản trên hai máy, giờ/NTP, trạng thái hàng đợi và số cuộc/attempt, địa chỉ nguồn .99 vào ACL .64. Lấy hạn/chủ thể của từng lá và hai CA bằng script kiểm .99, so với cấu hình đang dùng. Chụp mốc HTTP và tình trạng kết nối ARI worker trước thay. | Đúng hai đầu, 0 cuộc/attempt đang chạy khi bắt đầu chuyển, biết cách giữ hàng đợi và đã kiểm đường ARI trước thay. `CHU_Y` ở script có thể chỉ do ngưỡng cảnh báo 60 ngày. Phải đọc riêng từng hạn và HTTP, kể cả dòng bỏ qua tệp không đọc được. |
| 2. Kiểm vật tư và bản lùi | Xác nhận bản lùi cặp đầu .64/.99, sao lưu riêng có quyền phù hợp. Trên .64 giữ nguyên bundle/cấu hình đang phục vụ và ghi cách phục hồi đúng bộ. Trên .99 giữ nguyên thư mục TLS hiện dùng, đường mount trong Compose và chuỗi lớp phủ đang hoạt động. Rà cách tạo lại riêng dịch vụ `ari` trên .99 để lấy đúng tệp mới. | Cả hai bản lùi đủ bộ chứng thư, cấu hình, quyền và còn hạn. Xác nhận đường dẫn thực tế và dịch vụ trước khi chốt lệnh, vì hướng dẫn H-02 chưa có lệnh chuyển lá client .99 đã kiểm trên máy. |
| 3. Chuẩn bị hai lá | Nếu đã xác nhận quyền ký và duyệt lượt thực hiện, sinh khóa/CSR riêng trên từng máy, chỉ chuyển CSR đến nơi ký. Cấp đúng vai trò server/client theo runbook. Dùng bộ mới ở đường dẫn riêng và giữ nguyên CA trong đợt thay lá. | Khớp khóa–chứng thư, chuỗi CA, SAN server và EKU từng vai trò, thời hạn mới và quyền đọc đúng. Bundle .64 qua `verify-bundle`, giữ ACL đúng nguồn .99. Cấu hình/thư mục TLS mới .99 đã đối chiếu mount. Nếu cần đổi CA, dừng và lập kế hoạch riêng cho hai kho tin cậy. |
| 4. Chuyển có kiểm giữa hai đầu | Dừng nhận lượt mới theo phạm vi đã duyệt, chờ 0 cuộc. Toàn chuyển bundle .64, giữ nguyên lá client .99 đến khi mTLS với lá server mới đạt. Sau đó chuyển lá client và tạo lại riêng dịch vụ `ari` theo cấu hình .99 đã đối chiếu, giữ lớp phủ đang dùng. | Đọc chứng thư thật đang trình ở .64 và chứng thư đang dùng phía .99. Sau mỗi bước mTLS hợp lệ, `/healthz` 200, ARI thiếu xác thực ứng dụng 401. Kiểm kết nối mTLS thiếu/sai chứng thư client bị từ chối. |
| 5. Kiểm trọn đường | Kiểm ARI có xác thực qua đúng đường của worker trả 200 và WebSocket phục hồi, một controller giữ quyền. Kiểm sức khỏe và trạng thái hàng đợi, đối chiếu ca MOCK nếu đã được duyệt. Ghi giờ, hai hạn mới, kết quả từng phép kiểm và quyết định tiếp tục/lùi. | Chỉ trả lịch thử sau khi trọn đường đạt. `/healthz` và 401 chỉ chứng minh một phần của đường điều khiển. |

[Runbook H-02](../ra-soat/kich-ban-64-bao-tri/README.md) · [Script kiểm hạn](../ra-soat/kich-ban-64-bao-tri/kiem-han-chung-thu-tu-99.sh) · Nguồn kỹ thuật IVR tại phần Chứng thư và Secret trong `deploy/telephony-link/README.md` và dịch vụ `ari` trong `deploy/m8/compose.yml`.

## Quay lui

1. Khi hạn/chuỗi/định danh lệch, mTLS/ARI/WebSocket không khôi phục hoặc còn 502 sau cửa sổ kiểm, giữ tạm dừng nhận lượt mới. Nếu mới đổi .64 thì đưa bundle cũ .64 chạy lại. Nếu cả hai đầu đã đổi, phục hồi thư mục/cấu hình TLS cũ .99 và tạo lại đúng dịch vụ `ari`, sau đó phục hồi bundle .64 cũ. Chỉ một bundle .64 được bind cổng ở mỗi thời điểm, giữ nguyên xác minh TLS và lớp phủ .99.
2. Kiểm lại đủ mTLS, HTTP, WebSocket, controller và hàng đợi trên **cặp cũ** trước khi mở lại lịch thử. Nếu cặp cũ cũng lỗi, giữ nhịp dừng, ghi mốc lỗi và bàn giao Toàn. Giữ cả hai bộ trong vùng riêng để đối chiếu, chỉ ghi số liệu và kết quả kiểm vào hồ sơ.

## Diễn biến

- 07/12 · Toàn chốt chuẩn bị cho 08/12, chưa thay chứng thư.
- 07/12 · Hoàn thiện phiếu theo checklist 04/12, H-02, script kiểm hạn và runbook IVR. Lượt chuẩn bị chỉ rà tĩnh.

## Bước kế tiếp

Toàn xác nhận giờ, quyền ký hai CA và phương án chuyển/lùi dịch vụ `ari` .99 đã đối chiếu thực tế. Đọc lại hiện trạng trong cửa sổ được duyệt rồi quyết bước thay.
