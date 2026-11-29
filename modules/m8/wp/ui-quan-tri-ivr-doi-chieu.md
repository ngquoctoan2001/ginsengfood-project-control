# Giao diện quản trị IVR: có gì, đối chiếu API M8, hướng dẫn cấu hình

Lập 28/11/2026 (phiên m8). Nguồn:
- Mã M3 đúng bản đang chạy trên .99: FE + BE `4e5d26ae`, lên 27/11 19:15.
- Hợp đồng API M8 draft.52 (93 thao tác). .99 đang chạy M8 `75aa3a9c` = draft.51; chỉ khác draft.52 ở trường `dial_evidence`, không ảnh hưởng giao diện.
- Đọc .99 sáng 28/11: `app.ivr-admin.enabled=true`; nối M3 → M8 tắt; luật gọi M3 `LEGACY_V4`.

Mọi trang có trích tệp:dòng từ scout chỉ đọc. Không thấy chỗ nào lệch thì ghi "đủ"; chưa kiểm trên trình duyệt thật thì ghi "CHƯA THỬ TRÊN TRÌNH DUYỆT".

## 1. Vì sao bạn vào không thấy

**Các trang đã có trong bản đang chạy, nhưng tài khoản của bạn chưa được cấp quyền IVR nào.**

- Cả nhóm menu "Quản trị IVR" chỉ hiện khi tài khoản có quyền **`IVR.VIEW`**. Thiếu quyền này thì menu và ô tìm màn hình đều ẩn; gõ thẳng URL thì ra "Không có quyền truy cập" (`adminNavigationAccess.ts:182-185`, `IvrAdminShared.tsx:189`).
- Không migration nào gán quyền IVR cho vai trò nào, kể cả ADMIN và SUPER_ADMIN (V263, V407, V411, V414 đều ghi "chỉ danh mục, không gán"). SUPER_ADMIN cố ý không có quyền vận hành (V37, V41).
- Máy chủ **chặn tự cấp quyền cho chính mình** (`RbacAdminServiceImpl.java:392-433`, `AdminIamRoleServiceImpl.java:578-593`). Vì vậy **Phúc phải gán quyền cho bạn**, và bạn gán quyền duyệt luật cho Phúc.
- Có quyền rồi thì bấm F5 hoặc đăng nhập lại để giao diện nạp quyền mới.

Các lý do phụ:
- Có `IVR.VIEW` nhưng thiếu quyền ghi: trang mở được nhưng nút xám, kèm dòng "Bạn chưa được cấp quyền …".
- Tìm sai chỗ: "Trần gọi mỗi ngày" và "Cước gọi" không có mục menu riêng, mà nằm trong **Báo cáo xác nhận → tab "Cước gọi"**. Hàng chờ nhân viên nằm ở **Quản trị đơn hàng** (`/admin/orders`).
- Các nút nguy hiểm khoá với mọi người: tạm dừng hàng đợi, cắt cuộc, gửi lại kết quả, tắt kênh, mở lại hàng đợi, xem nhật ký, xuất CSV. Lý do là `app.ivr-admin.privileged-user-id` cố ý chưa đặt trên .99 (D-m8-108).

## 2. Việc làm ngay (5–10 phút)

1. **Bạn gán cho Phúc** (bạn là admin, có quyền quản lý RBAC):
   - Vào Quản trị IAM & RBAC → Tài khoản nội bộ → tài khoản Phúc (`/admin/iam/users/<id>`).
   - Thẻ "Quyền trực tiếp" → "Thêm quyền trực tiếp" → chọn `IVR.VIEW`, `IVR.RULE.APPROVE`.
   - Hiệu lực = Cho phép → ghi lý do → "Lưu quyền trực tiếp".
2. **Phúc gán cho bạn**, cùng thao tác trên tài khoản của bạn. Danh sách đề xuất:

| Quyền | Để làm gì |
|---|---|
| `IVR.VIEW` | thấy menu, mở mọi trang IVR |
| `IVR.REVIEW` | ghi nhận rà soát ngoại lệ |
| `IVR.COST.EDIT` | sửa "Trần gọi mỗi ngày" |
| `IVR.RULE.EDIT`, `IVR.RULE.ACTIVATE` | soạn, kiểm, mô phỏng, gửi duyệt, áp dụng, ngừng luật gọi (người duyệt phải là người khác: Phúc) |
| `IVR.VOICE.EDIT`, `IVR.VOICE.ACTIVATE` | soạn giọng, nghe thử, làm nóng, kích hoạt, đặt cả bộ, đổi vùng của tỉnh |
| `IVR.PHRASE.REVIEW` | duyệt, từ chối, đọc lại cụm tên địa bàn |
| `IVR.DISPATCH_RULE.EDIT`, `.APPROVE`, `.ACTIVATE` | trang Điều kiện gửi đơn (luật phía M3) |

   Có thể gán theo vai trò thay vì từng quyền: `/admin/iam/roles/<id>` → "Gán quyền" → lọc nhóm "Tổng đài tự động (IVR)" → "Lưu quyền được gán". Người nhận vai trò vẫn phải do người khác gán.
3. Bạn bấm F5 và kiểm menu bên trái có nhóm **"Quản trị IVR"** với 12 mục ở mục 3 dưới đây.

## 3. Danh mục trang và hướng dẫn thao tác

Menu: nhóm **"Quản trị IVR"** (biểu tượng điện thoại), 12 mục (`adminNavigation.ts:118-131`). Mọi trang cần `IVR.VIEW`.

### 3.1 Tổng quan IVR · `/admin/ivr`
Chỉ xem: 4 con số tổng hợp và 3 nút dẫn sang Danh sách, Giám sát, Ngoại lệ.

### 3.2 Danh sách xác nhận · `/admin/ivr/call-jobs`
- Tab **"Yêu cầu từ M3"**: các đơn M3 đã gửi (đọc DB M3).
- Tab **"Cuộc gọi đã tiếp nhận"**: các cuộc M8 nhận.
- Bấm một dòng → trang chi tiết `/admin/ivr/call-jobs/<jobId>`: lượt gọi, kết quả, callback.
  - "Ghi nhận rà soát" cần `IVR.REVIEW`.
  - "Cắt cuộc", "Gửi lại kết quả", "Thử lại lỗi kỹ thuật", "Xem nhật ký" đều khoá (cần chủ hệ thống).

### 3.3 Giám sát hệ thống · `/admin/ivr/operations`
- 18 mục giám sát kèm sự kiện; khi mất kết nối M8 thì báo "Mất dữ liệu giám sát IVR" và tự hồi trong 60 giây.
- Khối "Điều khiển an toàn" (Tạm dừng hàng đợi, Cắt tất cả, Ngừng cuộc gọi mới) khoá vì chưa đặt chủ hệ thống.

### 3.4 Kênh gọi · `/admin/ivr/channels`
Bảng kênh SIM. "Tắt kênh" khoá (cần chủ). Trang **không có nút "Bật kênh"** (xem mục 4).

### 3.5 Ngoại lệ cần rà soát · `/admin/ivr/reviews`
Bảng ngoại lệ có lọc trạng thái. "Ghi nhận rà soát" cần `IVR.REVIEW`.

### 3.6 Báo cáo xác nhận · `/admin/ivr/reports` (có Cước gọi và Trần gọi mỗi ngày)
- Tab Tổng hợp, Theo thời gian, Phân nhóm, Chất lượng nghe: chỉ xem. "Tải báo cáo CSV" khoá (cần chủ).
- **Tab "Cước gọi"**: bảng cước theo kênh và ngày/tháng. "Tải CSV tháng" khoá (cần chủ).
- **Thẻ "Trần gọi mỗi ngày"** (trong tab Cước gọi), cách nhập trần:
  1. Bấm **"Sửa trần"** (cần `IVR.COST.EDIT`).
  2. Nhập **số cuộc quay mỗi ngày** và **số giây có người nghe mỗi ngày**. Đề xuất thử: 1.000 cuộc, 60.000 giây; bạn chốt theo lượng đơn thật.
  3. Ghi lý do, lưu. Hạ trần xuống dưới mức đã dùng hôm nay thì phải tích xác nhận.
  4. Thẻ hiện mức đã dùng hôm nay và trạng thái. Hết trần thì M8 ngừng quay; nút "Mở lại hàng đợi" khoá (cần chủ).
  - **Hiện trên .99 chưa có trần nào.** Ngân sách ngày đã bật 28/11 11:13, nên khi bật lịch mà chưa nhập trần thì M8 không quay cuộc nào.

### 3.7 Cấu hình đang áp dụng · `/admin/ivr/configuration`
Chỉ đọc: chế độ chạy, cờ ngừng gọi, trạng thái kết nối, phiên bản lời thoại và phím xác nhận. Không sửa ở đây.

### 3.8 Luật gọi · `/admin/ivr/call-rules` (cấu hình số cuộc, khoảng cách, khung giờ)
- Đầu trang có 2 thẻ **"Đang dùng"** (Giờ Vàng, 24/7) và thẻ "Giới hạn của hệ thống" (trần cố định không luật nào vượt được).
- Hiện M8 chưa có bảng luật nào, nên 2 thẻ đang trống.

Cách tạo và đưa một bảng luật vào dùng (làm cho 24/7, rồi lặp lại cho Giờ Vàng):
1. **"Tạo bản nháp"** cho chương trình (cần `IVR.RULE.EDIT`).
2. Thẻ **"Khung giờ gọi"**: thêm một hay nhiều khung trong ngày (giờ Việt Nam), mỗi khung chọn các ngày trong tuần. Đề xuất 24/7: 08:00–21:00, cả tuần.
3. Thẻ **"Quy tắc gọi"**:
   - Giai đoạn đầu: số cuộc gọi liền và khoảng cách (phút).
   - Giai đoạn tiếp khi khách chưa bấm 0 hoặc 1: gọi thêm bao nhiêu cuộc, cách bao lâu, trong ngày hay hôm sau.
   - Lý do nào thì gọi lại, lý do nào kết thúc ngay. Đề xuất: không nghe, bận, sai phím = gọi lại; số sai, không tới được = kết thúc ngay.
4. Thẻ **"Giới hạn"**: tối đa cuộc mỗi đơn, cuộc mỗi ngày mỗi đơn, **cuộc mỗi ngày mỗi số điện thoại**, tầm xa, số lần thử lại kỹ thuật, **mốc dừng sau phiên Giờ Vàng** (Giờ Vàng đề xuất 5 phút; 24/7 để trống).
5. **"Lưu"** → **"Kiểm"** (M8 báo lỗi từng ô nếu có) → **"Mô phỏng"** (nhập giờ nhận đơn và chuỗi kết quả giả định, xem lịch gọi dự kiến).
6. **"Gửi duyệt"**.
7. **Phúc** mở bản đó → **"Duyệt"** hoặc **"Trả về"**. Người duyệt phải khác người soạn và người gửi; cần `IVR.RULE.APPROVE`.
8. Bạn bấm **"Áp dụng"** (cần `IVR.RULE.ACTIVATE`). Bảng chỉ áp cho đơn mới; "Ngừng" để rút về.

Hiệu lực thật: chỉ khi M3 chuyển chế độ luật sang `M8_RULES`, do Phúc làm chiều 28/11 (D-m34-135). Trước đó luật soạn được nhưng chưa chi phối đơn.

### 3.9 Điều kiện gửi đơn · `/admin/ivr/dispatch-rules` (luật phía M3, không sang M8)
Bảng luật ưu tiên, phạm vi đếm, trần số đơn, mô phỏng. Các nút: Tạo bản nháp → Lưu → Gửi duyệt → Duyệt bản luật → Áp dụng cho đơn mới. Cần các quyền `IVR.DISPATCH_RULE.*`. Trang báo **"Chưa bật áp dụng cho đơn mới"** vì cờ `app.ivr-dispatch-policy.enabled` đang tắt. Bộ đếm của trang này sẽ dùng `dial_evidence` của M8 (W-0596, chưa lên .99).

### 3.10 Giọng đọc · `/admin/ivr/voices` (chọn giọng và tốc độ từng vùng, nghe thử)
1. 3 thẻ miền **Bắc / Trung / Nam**. Bấm **"Soạn bản nháp mới"** ở miền muốn đổi (cần `IVR.VOICE.EDIT`).
2. Trong bản nháp chọn **giọng** (trong tập giọng đã duyệt) và **tốc độ** (0.80–1.20, bước 0.05; khuyến nghị 0.90–1.10 tới khi bạn nghe hai mép) → "Lưu bản nháp".
3. **"Nghe thử giọng"**: chọn câu mẫu, nghe một giọng hoặc so A/B hai giọng.
4. **"Làm nóng"**: M8 dựng các cụm tên địa bàn còn thiếu cho giọng đó. Xem tiến độ ở trang Cụm tên địa bàn.
5. **"Kích hoạt"** (cần `IVR.VOICE.ACTIVATE`): chỉ được khi đã sẵn sàng 100% (đủ cụm, đủ bản theo tốc độ). "Quay lại bản trước" để lùi.
6. Đổi giọng giữa hai vùng (ba vùng luôn ba giọng khác nhau, D-m8-162): dùng **"Đặt cả bộ"** để kích hoạt cùng lúc 2–3 hồ sơ.
- **Hiệu lực thật CHƯA có trên .99.** M8 vẫn đọc giọng từ cấu hình (`ProfileSource=OPTIONS`), và bộ clip 6 cặp mới chưa dựng. Kích hoạt trên trang chỉ ghi vào kho, cuộc gọi chưa đổi giọng cho tới gói GIONG99: dựng bank, làm nóng, bật `Variants` và `STORE` sau khi bạn nghe (D-m8-165).

### 3.11 Cụm tên địa bàn · `/admin/ivr/phrases` (thay việc Chú duyệt 455 tên)
- Bảng cụm theo vùng, giọng, trạng thái. Bấm nghe từng cụm (chỉ cần `IVR.VIEW`).
- **"Duyệt"** / **"Từ chối"** sau khi nghe; **"Đọc lại"**: nhập cách đọc khác, M8 dựng lại; **"Dựng lại cụm lỗi"** từng cụm hoặc hàng loạt. Các nút này cần `IVR.PHRASE.REVIEW`.
- "Xuất CSV chưa duyệt" (chỉ cần `IVR.VIEW`). Mục "Tiến độ làm nóng".

### 3.12 Tỉnh–Vùng · `/admin/ivr/regions` (34 tỉnh thuộc vùng nào)
1. Tab Tất cả / Bắc / Trung / Nam. Chọn tỉnh → **"Chuyển sang vùng…"** hoặc **"Đưa về vùng mặc định"**.
2. Hộp thoại kiểm cụm còn thiếu ở vùng mới → làm nóng (cần `IVR.VOICE.EDIT`) → ghi lý do ≥ 10 ký tự → lưu (cần `IVR.VOICE.ACTIVATE`). Lưu theo lô: tất cả cùng đổi hoặc không tỉnh nào đổi.
3. Có lịch sử đổi vùng.
- Phiên m34 báo đang sửa thêm cho trang này và thẻ trần, đẩy `dev` trưa 28/11, Phúc lên .99 chiều.
- **Hiệu lực thật CHƯA có:** M8 vẫn chia vùng theo bảng tĩnh (`RegionSource=OPTIONS`) tới khi bật `STORE` trong gói GIONG99.

### 3.13 Ngoài nhóm Quản trị IVR
- **Quản trị đơn hàng `/admin/orders`, hàng chờ nhân viên** (D-m8-144):
  - Thẻ "Đơn đang giữ chờ gọi lại (khách không nghe máy)". Các dòng "Chờ nhân viên" chỉ xuất hiện khi M3 ở chế độ `M8_RULES`.
  - Nút **"Xác nhận"** / **"Không xác nhận"**: nhân viên tự gọi khách rồi chốt 0/1.
  - **"Gọi lại bằng IVR"**: gửi M8 gọi lại từ đầu theo luật.
  - Cần `ORDER.IVR_HOLD.STAFF_OVERRIDE`, đã gán sẵn cho vai ADMIN. Còn có thẻ "Báo động IVR hết hạn".
- **Cài đặt Giờ Vàng `/admin/golden-hour/settings`**: giữ đơn, lịch gọi lại phía M3, công tắc nhân viên xử lý (quyền `ORDER.HOLD_SETTINGS.*`, đã gán cho ADMIN).

## 4. Đối chiếu API M8 (93 thao tác, draft.52) với M3

| Nhóm API M8 | Số | M3 có chuyển tiếp | Có nút trên giao diện | Ghi chú |
|---|---:|---|---|---|
| Nội bộ M3 ↔ M8 (nhận task, thu hồi, 2 GET kết quả, ghi lượt/kết quả/callback) | 10 | đường riêng của luồng đơn | không cần | không phải chức năng quản trị |
| Xem: hàng đợi, bảng điều khiển, danh sách/chi tiết cuộc, kênh, lời thoại, giám sát, kết nối, ngoại lệ, báo cáo, cước, cờ, kill-switch | 18 | có | có | đủ |
| Xuất CSV báo cáo / cước, nhật ký kiểm toán | 3 | có | có nhưng khoá | cần chủ hệ thống (`privileged-user-id`) |
| Thao tác nguy hiểm: tạm dừng/mở lại hàng đợi, cắt một/tất cả, gửi lại callback, thử lại kỹ thuật, tắt kênh | 7 | có | có nhưng khoá | cần chủ hệ thống |
| Ghi rà soát | 1 | có | có | `IVR.REVIEW` |
| **Bật lại kênh SIM** `:enable` | 1 | **không** | **không** | **THIẾU**: tắt kênh rồi chỉ bật lại được bằng API M8 trực tiếp |
| **Lời thoại: tạo bản, gửi duyệt, duyệt, ngừng** | 4 | **không** | **không** (trang Cấu hình chỉ tra cứu) | **THIẾU**: đổi lời thoại chưa có giao diện; lời thoại đang dùng bản đã duyệt |
| Đổi cờ chạy tổng quát `POST /feature-flags` | 1 | chỉ một việc "ngừng cuộc gọi mới" | một nút (khoá) | cố ý thu hẹp; không cần thêm |
| Dữ liệu thử `/dev/*` (seed, kịch bản, hồ sơ) | 3 | không | không | cố ý: chỉ ngoài production |
| Luật gọi (danh sách, giới hạn, đang dùng, một bản, tạo, sửa, kiểm, mô phỏng, gửi duyệt, duyệt, trả về, áp dụng, ngừng) | 13 | có | có | đủ (D-m8-143…146) |
| Giọng đọc, hồ sơ giọng, nghe thử, bank clip | 16 | có | có | đủ; hiệu lực thật chờ GIONG99 |
| Cụm tên địa bàn (danh sách, đếm, CSV, một cụm, nghe, duyệt, đọc lại, dựng lại) | 8 | có | có | đủ |
| Trần cuộc mỗi ngày (danh sách, một trần, sửa) | 3 | có | có (thẻ trong tab Cước gọi) | đủ |
| Tỉnh–Vùng (danh sách, một tỉnh, sẵn sàng, làm nóng, chuyển lô) | 5 | có | có | đủ; bản sửa chiều 28/11; hiệu lực chờ `RegionSource=STORE` |
| `dial_evidence` trên 2 GET kết quả | (trường mới) | M3 đã đọc (`IvrDialEvidenceQueryAdapter`) | dùng cho bộ đếm Điều kiện gửi đơn | M8 W-0596 chưa lên .99 |

Phía M3 có mà M8 không cần: Điều kiện gửi đơn, hàng chờ nhân viên, cài đặt Giờ Vàng, nút đối soát lịch sử (`dispatch-rules/history-import`, có ở BE, **chưa có nút FE**).

**Thiếu sau đối chiếu:**
1. Nút **"Bật kênh"** (M8 có `sim-channels/{id}:enable`, M3 chưa chuyển tiếp).
2. **Sửa lời thoại** trên giao diện (M8 có 4 tuyến soạn/duyệt/ngừng, M3 chưa chuyển tiếp).
3. Nút **đối soát lịch sử gọi** cho Điều kiện gửi đơn (BE M3 có, FE chưa).
4. Không có **nút nguy hiểm nào dùng được** khi chưa đặt chủ hệ thống. Đây là chủ ý (D-m8-108), không phải lỗi; muốn dùng thì Phúc đặt `privileged-user-id` = tài khoản của bạn trên .99 (D-lead-060).

## 5. Đối chiếu với yêu cầu gần đây của bạn

| Yêu cầu | Trên giao diện | Hiệu lực thật trên .99 | Còn thiếu |
|---|---|---|---|
| D-m8-141 tab "Cước gọi" | **Có** (Báo cáo xác nhận → Cước gọi) | xem được; CSV tháng khoá | đặt chủ hệ thống nếu muốn tải CSV |
| D-m8-143 luật gọi cấu hình được hết (gọi liền, giai đoạn sau, nhiều khung giờ, theo chương trình) | **Có** (Luật gọi) | chưa: M8 chưa có bảng luật nào; M3 còn `LEGACY_V4` | bạn soạn 2 bảng, Phúc duyệt; Phúc bật `M8_RULES` chiều 28/11 |
| D-m8-144 hết luật → hàng chờ nhân viên, Xác nhận/Không xác nhận, Gọi lại bằng IVR | **Có** (`/admin/orders`) | chưa: chỉ hiện khi `M8_RULES` | như trên; M8 đã đổi đơn lạ giả lập sang "không nghe" (D-m8-168) |
| D-m8-145 trần cuộc mỗi số điện thoại mỗi ngày | **Có** (Luật gọi → Giới hạn) | theo bảng luật khi áp dụng | — |
| D-m8-146 mốc dừng sau phiên Giờ Vàng | **Có** (Luật gọi → Giới hạn) | theo bảng luật | — |
| D-m8-160 (1) nghe thử, tuỳ chỉnh giọng từng vùng, không cần Chú duyệt | **Có** (Giọng đọc, Cụm tên địa bàn) | chưa: giọng vẫn theo cấu hình | gói GIONG99: dựng bank 6 cặp, làm nóng, bạn nghe, bật `Variants`/`STORE` |
| D-m8-160 (2) UI trần cuộc mỗi ngày | **Có** (thẻ trong tab Cước gọi) | ngân sách ngày đã bật, trần chưa nhập | bạn nhập trần (mục 3.6) |
| D-m8-161 đổi giọng, tốc độ có hiệu lực thật | có (tốc độ trong bản nháp giọng) | mã đã trên .99 (`75aa3a9c`), chưa bật | GIONG99 |
| D-m8-162 ba vùng ba giọng, đổi giọng từng vùng, "Đặt cả bộ"; UI tỉnh thuộc vùng | **Có** (Giọng đọc, Tỉnh–Vùng) | chưa: vùng theo bảng tĩnh | bản M3 sửa Tỉnh–Vùng chiều 28/11; bật `RegionSource=STORE` trong GIONG99 |
| D-m34-135 bật nối M3 → M8 + luật mới trước 30/11, đơn lạ rơi về hàng chờ | Luật gọi + hàng chờ đã có | M8 đã sẵn sàng phía mình (D-m8-168); nối còn tắt | Phúc bật nối + `M8_RULES` chiều 28/11, rồi m8 bật lịch |
| `dial_evidence` cho bộ đếm Điều kiện gửi đơn | M3 đã đọc | M8 W-0596 chưa lên .99 | verifier vòng 2, push + lên .99 khi bạn nói |

**Kết luận:** về giao diện, mọi yêu cầu cấu hình gần đây **đã có trang và nút**. Bạn chưa thấy vì **chưa có quyền IVR**. Các phần chưa có hiệu lực thật:
- luật gọi: cần bảng ACTIVE và `M8_RULES`;
- giọng, tốc độ, tỉnh–vùng: cần GIONG99;
- trần: cần bạn nhập số.

Ba chức năng còn thiếu hẳn trên giao diện (bật lại kênh, sửa lời thoại, đối soát lịch sử) không nằm trong yêu cầu gần đây; mục 4 có đề xuất.

## 6. Thứ tự đề xuất hôm nay

1. Gán quyền (mục 2) → F5 → kiểm 12 mục menu.
2. Nhập trần (mục 3.6).
3. Soạn 2 bảng luật (mục 3.8) → Phúc duyệt → bạn áp dụng.
4. Chiều: Phúc lên bản M3 mới, bật nối và `M8_RULES` → m8 bật lịch → chạy bộ ca chế độ luật, bạn đặt đơn theo lời m8.
5. GIONG99 (giọng, tỉnh–vùng có hiệu lực thật) khi bạn có thời gian nghe, đề xuất tối 28/11 hoặc 29/11.

CHƯA THỬ TRÊN TRÌNH DUYỆT: tệp này dựng từ mã đúng bản đang chạy; chưa đăng nhập tài khoản của bạn để chụp màn hình.
