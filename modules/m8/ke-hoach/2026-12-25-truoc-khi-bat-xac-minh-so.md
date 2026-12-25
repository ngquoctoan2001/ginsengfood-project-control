# M8 · Sáu việc trước khi bật cuộc gọi xác minh chủ số · 25/12/2026

Toàn 25/12: «tiến hành lên kế hoạch để» làm sáu việc còn lại. **Tình trạng 25/12 11:0x: bước A xong tại máy, trừ phần Toàn nghe duyệt 12 đoạn tiếng và máy chú rà chéo. Bước B, C chưa làm.**
Căn cứ: M3-QT-088, M8-QT-002, M8-QT-003, D-m8-237, [biên bản rà !2](../ra-soat/2026-12-24-ra-mr2-xac-minh-so/ra-an-toan.md) (ngoài git).

**Xong khi:** .99 đủ cả sáu việc, công tắc vẫn TẮT, thử giả lập đạt, chỉ còn chờ Toàn nói «bật».
Bật và gọi vào điện thoại thật **không** nằm trong kế hoạch này (D-m8-217, D-m8-221).

## Hiện trạng, kiểm lúc 09:58–10:03 25/12 (chỉ đọc)

| # | Việc | Thấy gì |
|---|---|---|
| 1 | Cầu `m34-m8that-cb-1` | 0 dòng `phone-check`. So tệp trên .99 với bản `b964fc1e2` đang chạy: `compose.m8-that.yml` chỉ khác đúng phần này (2 dòng luật, chú thích), `nginx/m34.conf` chỉ khác 1 dòng giới hạn tần suất và chú thích |
| 2 | Bốn câu tiếng | Bộ đang chạy 531 đoạn, chưa có. Công cụ đã hỗ trợ sẵn (`ClipPlan --phone-check include`). Thêm 4 câu × 3 giọng = 12 đoạn, bộ mới 543 đoạn |
| 3 | Kịch bản | Chữ trong mã trùng từng chữ với bốn câu chú duyệt 24/12 (so bằng máy). `SCRIPT-PHONE-CHECK` chưa có trên .99, nên còn thiếu **dấu ký trong hệ thống**, không phải duyệt lại chữ |
| 4 | Biến phía M3 | `compose.yml` .99 thiếu 3 dòng `APP_IVR_PHONE_CHECK_*`. Tệp này sáng nay đã sửa tay cho OTP Zalo nên **chỉ thêm dòng, không chép đè** |
| 5 | N1–N4 | Máy chú tạo sẵn nhánh sửa cho cả M3 và M8 trên .66 nhưng **chưa có dòng mã nào**, chưa đẩy. Phiếu ngày 25/12 của họ dời việc này (GV-2512-AI-02) |
| 6 | Thời hạn giữ số | M8 365 ngày. M3 xoá sau 30 ngày, đã xem mã (`PhoneOwnershipCallProperties.unusedRetention`, `PhoneOwnershipCallKeeper.sweep`). Tổng đài .64 không ghi số vào CDR. Chưa có việc xác minh nào nên chưa có số nào phải dọn |

## Các bước

Bước A làm song song, không đụng bản đang chạy. Bước B gom một lượt lên .99.

### A1 · Sửa bốn điểm nhẹ (việc 5) · kho ivr, `main`

| Điểm | Sửa gì | Xong khi |
|---|---|---|
| N1 · phần 20% chưa tính cuộc đang gọi | `PhoneCheckDailyShare.cs`: mỗi cuộc đang chờ hoặc đang gọi giữ chỗ 105 giây (cuộc dài nhất: ba câu của giọng Nam 25 giây, chờ tối đa 10 giây trước mỗi phím, hai lượt bốn phím) | Trần 100 cuộc/300 giây, 5 kênh, 30 yêu cầu cùng lúc: phần xác minh vượt nhiều nhất một cuộc, đơn thường vẫn gọi |
| N2 · hết hạn chờ khoá lượt không để lại dấu | `DispatchTurn.TakeAsync` trả rỗng thì ghi một dòng cảnh báo và một bộ đếm, không kèm số điện thoại | Giữ khoá quá hạn thì thấy đúng một dòng và bộ đếm tăng |
| N3 · khoá kẹt làm các tiến trình nối đuôi | Giảm hạn chờ khoá lượt từ 2 giây xuống khoảng 0,25 giây | Sáu tiến trình cùng lúc, khoá bị giữ: tất cả nhận đơn trong khoảng 2 giây (nay 12 giây) |
| N4 · câu đếm quét cả bảng | Migration thêm một chỉ mục chỉ gồm việc xác minh số | Kế hoạch truy vấn dùng chỉ mục; bản cũ vẫn chạy trên lược đồ mới |

### A2 · Rút thời hạn giữ số (việc 6) · kho ivr, cùng lượt A1

- Thêm nhóm dữ liệu riêng cho cuộc xác minh, xoá số sau **30 ngày** từ lúc việc đóng. Số ngày nằm ở cấu hình, chú chọn khác thì đổi một con số.
- Giữ nhóm 365 ngày làm lưới sau: cấu hình thiếu thì vẫn xoá, không giữ mãi.
- Đơn hàng và báo quà không đổi.
- Sửa kèm: `retention.md`, `DF-07`, `05-retention-and-privacy.md`, danh mục dữ liệu cá nhân, giá trị Helm.
- Xong khi: việc xác minh đóng 31 ngày mất số điện thoại, số che và khoá đếm; việc đóng 29 ngày, đơn đóng 31 ngày và việc đang mở giữ nguyên.
- Chú Dũng đã chốt 30 ngày (D-m8-239).

### A3 · Dựng bốn câu tiếng (việc 2)

1. Sinh bản kê 543 đoạn, dựng bằng container tạm trên .99, cùng ảnh giọng đang chạy, chỉ nghe ở `127.0.0.1`, 2 CPU/4 GiB. Lần V78 dựng 531 đoạn hết 12,5 phút.
2. So 531 đoạn cũ phải trùng từng byte. Lệch thì dừng, báo Toàn.
3. **Toàn nghe 12 đoạn mới** ở máy, gồm đoạn máy gắn cờ nếu có, rồi trả lời «Duyệt 12 đoạn» hoặc nêu đoạn cần dựng lại.
4. Ghi dấu duyệt, chạy cổng kiểm bộ tiếng, xoá container tạm.

### A4 · Soạn sẵn lệnh cho bước B

Theo bộ lệnh đã dùng cho báo quà (`ra-soat/2026-12-17-v78-bank/`): đổi bộ tiếng .64 và .99, tạo và ký kịch bản, thêm dòng cấu hình M3. Mỗi lệnh có chế độ chỉ kiểm, sao lưu và đường lùi.

### A5 · Rà chéo

Mã A1, A2 do bên mình viết nên người khác phải rà: nhờ AI máy chú rà đúng mã cuối. Trước đó chạy bài liên quan tại máy, thử bỏ phần sửa thì bài mới phải đỏ, quét bí mật.

### B · Một lượt lên .99, khi Toàn kêu

Điều kiện: A xong, máy .63, .66 trống, không có lượt đưa bản nào đang chạy, không có cuộc gọi đang mở. Báo phiên m34 và phiên lead trước.

| Thứ tự | Làm | Kiểm | Lùi |
|---|---|---|---|
| B1 | Đẩy `main`, đưa M8 lên bằng đường nhanh (tự sao lưu) | Khoẻ, 0 lỗi, migration đã chạy, vẫn 2 số thử, vẫn cấm gọi khách thật | Đưa lại `a2ae15a1`, không cần lùi dữ liệu |
| B2 | Đổi bộ tiếng: **Toàn gõ một lệnh sudo trên .64**, xong đổi ngay .99 (gồm cả `phrase-tts`) | 0 lỗi lệch bộ tiếng, đủ số đoạn, tổng đài khoẻ | Lệnh `lui` của .64 và .99 |
| B3 | Tạo `SCRIPT-PHONE-CHECK` `v1-phone-check`, gửi duyệt, ký nội dung và pháp lý (m8.189) | Trạng thái APPROVED, chữ trùng mã | Ngừng dùng phiên bản này |
| B4 | Bán hàng: thêm 3 dòng vào `compose.yml` (hai công tắc để `false`), 2 dòng luật cầu, 1 dòng giới hạn tần suất; tạo lại `be`, `m8that-cb`, khởi động lại nginx | Trong `be` thấy hai công tắc `false`; cầu có `phone-check`; đường của đơn trả lời như trước; đường lạ vẫn 404; OTP Zalo giữ nguyên | Chép lại ba tệp sao lưu |

Bán hàng .99 ngắt khoảng một phút ở B4, như lượt bật OTP 07:46–07:47 sáng nay.

### C · Thử giả lập trên đúng cặp bản sẽ chạy

Dùng bộ mô phỏng tách riêng, đi qua đúng cấu hình cầu mới: bấm đúng; sai rồi đúng; sai hai lần; gác máy; không nghe máy; bấm đúng khi đã quá hạn; gọi ban đêm; đơn thường và báo quà vẫn như cũ. Kết quả vào `ra-soat/`, xoá bộ thử sau khi xong.

## Việc ngoài sáu mục nhưng phải xong trước khi bật

- **`dev` chưa có phần M3 của tính năng này.** Nó chỉ nằm ở bản .99 đang chạy (`b964fc1e2`). Đưa `dev` lên .99 trước khi gộp bản đó thì tính năng mất và CSDL có V535 mà mã không có. Đã nằm trong ghi chú Toàn gửi máy chú 08:12.
- Bốn lỗi nhỏ ở màn đăng ký của M3 (hai nút dính nhau, con trỏ nhảy, nút Google giữ mã đồng ý cũ, câu báo khi rớt mạng): máy chú làm.
- Khách thật: giấy tên định danh và hợp đồng nhà mạng (kịch bản chỉ cần một người ký, D-m8-240).

## Toàn đã chốt 25/12

m8.187 A (D-m8-238) · m8.188 30 ngày, chú chốt (D-m8-239) · m8.189 một người ký, áp cho mọi việc duyệt của M8 (D-m8-240). Bảng dưới là câu hỏi lúc trình.

| Mã | Câu hỏi | Đề xuất | Nếu chọn khác |
|---|---|---|---|
| m8.187 | Bốn điểm nhẹ và thời hạn giữ số: ai sửa? | **A.** Bên mình sửa ngay trên `main`, báo máy chú bỏ phần M8, chỉ rà chéo. Họ chưa viết dòng nào và đang dời việc | B. Chờ máy chú: mình chỉ kiểm an toàn, chưa biết khi nào họ làm |
| m8.188 | Số ngày giữ | **30 ngày**, bằng phía bán hàng. Chú là người chốt; câu hỏi QĐ-226 bị trùng số với câu ảnh NeuroSAM nên chú chưa trả lời câu này | 7 ngày: giữ ít hơn nhưng khó tra khi khiếu nại muộn |
| m8.189 | Ký kịch bản trên máy thử | Ký tên Toàn cả hai vai như kịch bản báo quà (D-m8-230), chỉ cho thử nội bộ | Toàn ký nội dung, Phúc ký pháp lý ngay từ bây giờ |

Chưa cần chốt bây giờ: giờ lên .99 (bước B) và lúc bật.

## Ai làm gì

| Người | Việc |
|---|---|
| Phiên m8 | A1–A4, B1–B4, C |
| Toàn | Chốt ba câu trên, nghe 12 đoạn, gõ một lệnh sudo ở .64, kêu lên .99 |
| Chú Dũng | Chốt số ngày giữ số |
| Máy chú | Rà chéo A1, A2; bốn lỗi nhỏ của M3; gộp `b964fc1e2` vào `dev` |

## Nhật ký thực hiện

- 25/12 10:0x · Lập kế hoạch. Chưa sửa mã, chưa đụng .99, .64.
- 25/12 10:07–11:0x · **A1, A2 xong:** ivr `6b52a576`, `196c3d03` tại máy, chưa đẩy. Migration `20261225031556_OneApproverAndPhoneCheckIndex` chỉ nới. Đơn vị 3.895, hợp đồng 78, tích hợp nhóm liên quan đạt; tháo từng phần sửa thì đúng bài đó đỏ (sáu tiến trình khi khoá kẹt: 12,7 giây trước, dưới 8 giây sau).
- **Một người ký (D-m8-240)** làm cùng lượt: kịch bản, nhà mạng thêm vào cài đặt có sẵn. Bán hàng `42225f40f` trên `toandeptrai`, tại máy: màn Nhà mạng cho người gửi tự duyệt.
- **A3 xong phần máy:** dựng 543 đoạn trên .99 trong 14 phút (10:18–10:32), 531 đoạn cũ trùng từng byte, 12 đoạn mới không bị máy gắn cờ; đã xoá container tạm, đóng đường nối. Bộ `0690c28a…`, chờ Toàn nghe. Trang nghe: `ra-soat/2026-12-25-truoc-khi-bat/nghe-12-doan/` (ngoài git).
- **A4 xong:** bốn lệnh và thứ tự ở `ra-soat/2026-12-25-truoc-khi-bat/buoc-B.md`; lệnh thêm cấu hình bán hàng đã chạy thử trên bản sao ba tệp của .99.
- **A5:** ghi chú trên Y 10:15 báo máy chú bỏ phần M8; gửi mã bản nhờ rà chéo khi Toàn cho đẩy.
- 25/12 11:27–12:0x · **Toàn nghe và cho đổi câu (D-m8-242):** «Quý khách» thay «Anh/Chị», giọng miền Bắc cho mọi cuộc gọi không phải xác nhận đơn, gồm cả báo quà đang chạy. Dựng lại bộ 543 đoạn (`edf6d0e4…`): 522 đoạn của cuộc xác nhận đơn trùng từng byte, 21 đoạn mới. Trang nghe: `ra-soat/2026-12-25-truoc-khi-bat/nghe-quy-khach/` (5 đoạn). Bộ `0690c28a…` bỏ. Chờ: Toàn nghe duyệt, **chú Dũng xác nhận chữ**.
- Bước B thêm một điều kiện: báo quà đổi câu cùng lượt, trong lúc đổi tổng đài từ chối yêu cầu báo quà mới, nên phải chọn lúc không có đơn biếu chờ gửi.
- 25/12 12:42 · **Toàn duyệt bản «Quý khách» (D-m8-243).** Bộ `edf6d0e4…` đã ghi duyệt, cổng kiểm bộ tiếng đạt 543 đoạn. Lệnh đổi bộ tiếng ở .99 và .64 đã điền mã băm, chưa chạy, chưa chép tệp lên máy nào. Còn chờ: chú Dũng xác nhận chữ, rồi Toàn kêu bước B.
- 25/12 12:44 · **Chú Dũng đồng ý chữ «Quý khách» (D-m8-244).** Bước B chỉ còn chờ Toàn kêu. Xem trước lúc 12:43 (chỉ đọc): .99 không có lượt đưa bản nào, 0 thông báo báo quà đang chờ gửi, 0 việc gọi đang chạy; máy .63 đang bận (đủ 4 việc, 9 việc xếp hàng) nên chưa dựng được bản mới.
- 25/12 16:15 · **Bước B chạy được phần lớn:** M8 `b678d4fb` trên .99, bộ tiếng .99 đã đổi, cấu hình bán hàng và cầu xong. Còn: Toàn đổi bộ tiếng ở .64; đẩy và đưa lên `9af59566` (một người ký kịch bản trên CSDL thật) rồi ký hai kịch bản; gọi thử giả lập.
- 25/12 17:06 · **Bước B và C xong, trừ .64.** .99 chạy M8 `9af59566`, hai kịch bản đã ký, cầu và cấu hình bán hàng xong, giả lập 20/20. Chờ Toàn gõ lệnh đổi bộ tiếng trên .64; sau đó đủ sáu việc, công tắc vẫn TẮT, chờ Toàn nói «bật».
- 25/12 17:10 · **Đủ sáu việc.** .64 đã đổi bộ tiếng. Công tắc vẫn TẮT, chờ Toàn nói «bật».
- 25/12 17:15 · **Đã BẬT trên .99 (D-m8-246)**, cả M8 và bán hàng, kèm gọi đêm. Trần ngày trên màn quản trị là 5.000 cuộc, 300.000 giây, phần của loại này 1.000 cuộc. Chờ Toàn gọi thử.
