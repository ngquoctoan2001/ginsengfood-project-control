# V55 — Chuẩn bị buổi bảo trì chứng thư ARI ngày 08/12

Trạng thái: ĐÃ ĐỔI 08/12 21:32 (cặp CA mới, D-m8-189) · Mức: Thường (chuẩn bị), Nguy hiểm khi thực hiện · Mốc: 08/12/2026 · Sheet: M8-075 (phạm vi chuẩn bị)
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
- 08/12 · Toàn "ok m8 V55". Đo lối vào .99 ngày 08/12 (không token, không `--loat-429`, 216 yêu cầu, bản `103d1e75`): 211 ĐẠT, 0 KHÔNG ĐẠT, 243 BỎ QUA (cần token), 3 VẮNG (lối nhà phát triển). 32 tuyến mới draft.50/51 (nhóm quản trị): 401 không token 32/32 và 401 token sai 32/32 ĐẠT; 403 sai scope 32, tầng thấp 13, thiếu lý do 5 và 429 32 chờ token quản trị (m8.174). Trivy #62 `53d02e53`: ivr-api, ivr-worker, ivr-migrate, ivr-ops, ivr-ops-agent, ivr-tts, ivr-asterisk-s5 đều 0 HIGH/CRITICAL; ivr-prometheus (nền busybox, không có kho gói) không in bảng, job xanh với `--exit-code 1`. Báo cáo JSON: `ra-soat/2026-12-08-v55/` (ngoài git). Thay hai lá vẫn chờ m8.172.
- 08/12 · Lượt có token quản trị 08/12 12:57 (m8.174, trên .99, `loi-vao` chép từ `main`, băm khớp): 350 yêu cầu, 345 ĐẠT, 0 KHÔNG ĐẠT, 109 BỎ QUA (84 ca 429 cần `--loat-429`, 24 ca JWT order-core, 1 ca 429 theo địa chỉ), 3 VẮNG. 32 tuyến mới: 401 64/64, 403 sai scope 32/32, tầng thấp 13/13, thiếu lý do 5/5 ĐẠT; chỉ 429 (32) chưa đo trên .99, đã có ở IT-LOIVAO-03.

- 08/12 · Tìm khoá CA ARI (m8.126, Toàn "Không rõ" 08/12): hai CA đang chạy (`IVR-ARI-Server-CA` sha256 `AF:E2:28…`, `IVR-ARI-Client-CA` `85:71:4E…`, hết 15/10/2027) cùng hai lá sinh trong một lượt tự động 15/10 03:01:26 UTC; 30 giây sau bộ đã ở `certs-inbox` trên .61 (03:01:56) và chép sang .64 lúc 03:05, nên nơi sinh là máy Lead (thư mục tạm của phiên, đã dọn). Tìm theo tên tệp và đối chiếu vân tay CA công khai: mọi ổ máy Lead (C:, D:, G:, Y:), .61, .99, .64 (quyền ssv) không còn khoá CA khớp; khoá tìm thấy đều của CA lab (`l31-lab-*`, `release-lab-*`). Chỉ còn thư mục root `/opt/ivr/*` trên .64 chưa tìm (cần sudo). Mở m8.175 (cặp CA mới).
- 08/12 · Toàn "làm cả 2 đi" (D-m8-189). Chuẩn bị đổi cặp CA ARI (D-m8-189): cặp CA mới sinh trên máy Lead ở `khoa-m8/ari-ca-20261208` (hồ sơ người dùng, ngoài git, NTFS chỉ Administrator + SYSTEM), hạn 08/12/2027, băm khoá công khai Server-CA `406408eb…`, Client-CA `0d50709d…`. Khoá lá sinh ngay trên từng máy (.64 `/opt/ivr/input/ari-tls-20261208`, .99 `du-lieu/ari/tls-20261208`), chỉ CSR về máy Lead để ký (đối chiếu tên, serial ngẫu nhiên), lá 90 ngày tới 08/03/2027. .64: `link-settings-20261208.json` với `app_source_ip`=.99 (m8.130/m8.138), bundle `/opt/ivr/ari-link-20261208` `BUNDLE_VALID`, nginx chỉ `allow 192.168.1.99`. .99: `CHUAN_BI_99=DAT`. Bộ script `ra-soat/2026-12-08-v55/bo-doi-ca/` (ngoài git, `MA_BAM.txt`): `doi-cau-64.sh doi` (Toàn sudo: so v1, 0 cuộc, down v1 → check-host → up mới, hỏng thì tự trả v1), `doi-cau-99.sh cho-va-doi` (ssv, thấy .64 trình lá CA mới thì đổi thư mục TLS + tạo lại riêng `ari` theo `LOP_PHU`), `lui` hai đầu. Lab container: đổi, lùi, còn cuộc → từ chối, bundle mới hỏng → tự trả v1, .99 hết giờ → không đổi đều ĐẠT; lab bắt được `check-host` bị từ chối ~60 giây vì TIME_WAIT trên 18089 sau khi down v1 (thêm thử lại 100 giây) nên cầu dự kiến gián đoạn ~65 giây. Đồng hồ máy Lead nhanh ~29 giây so với .64/.99 (NTP), lần `prepare` đầu bị từ chối vì lá chưa tới giờ, chạy lại đạt.
- 08/12 21:32 · Đổi cầu ARI sang cặp CA mới 08/12 (giờ VN): Toàn gõ sudo .64, `doi-cau-64.sh doi` so v1 đạt (settings chỉ khác `app_source_ip` .61 → .99, nginx chỉ còn `allow 192.168.1.99`), 0 cuộc đang chạy, 21:31:21 dừng cầu v1, `check-host` bị từ chối khoảng 10 lần vì TIME_WAIT trên 18089 rồi đạt, 21:32:27 .64 trình lá CA mới (`DOI_64=XONG`, gắn `/opt/ivr/ari-link-20261208/tls`); .99 `cho-va-doi` thấy lá mới cùng giây, đổi `du-lieu/ari/tls` (bộ cũ thành `tls-20261015`) và tạo lại riêng `ari` theo `LOP_PHU`, `DOI_99=XONG` 21:32:32. Cầu gián đoạn khoảng 66 giây. Kiểm sau đổi: log `ari` .99 948 dòng `200 200` trong khoảng 45 giây đầu, không mã khác; `kiem-han-chung-thu-tu-99.sh --cau-day-du` `KET_QUA=DAT`: lá server .64 và lá khách .99 hết 08/03/2027 (89 ngày), hai CA hết 08/12/2027, `/healthz` 200, ARI không xác thực 401; bắt tay bằng CA cũ trả mã 30 (không còn lá cũ). B (tìm khoá CA cũ trên .64, sudo, so băm khoá công khai): xét 34 tệp khoá, khớp 0. Khoá CA 15/10 không có trên .64/.99/máy Lead, coi như không còn; bộ cũ chỉ dùng để lùi tới 13/01/2027: .64 `/opt/ivr/ari-link-v1` (root), .99 `du-lieu/ari/tls-20261015`; lùi bằng `doi-cau-64.sh lui` (sudo) rồi `doi-cau-99.sh lui`.

## Bước kế tiếp

Gói GPG khoá CA mới (Toàn đặt mật khẩu, cất riêng). Lần thay lá kế tiếp trước 08/03/2027: sinh khoá lá trên từng máy, ký bằng cặp CA 08/12 ở máy Lead (`ca-ari-lead.sh ky`), đổi hai đầu như lượt này. Cặp CA hết 08/12/2027.
