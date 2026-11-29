# Lượt gọi thật vào 2 số thử — 5 việc, ai làm gì (28/11, sau D-m8-174)

Hiện trạng 28/11 19:00:
- **.99 M8:** chạy `b03160b7`. Chế độ thử TẮT, lịch gọi bật ở MOCK.
- **.99 M3:** vẫn bản cũ. Bản có số thử là `19e984c6a` trên `dev`, chờ Phúc lên.
- **.64:** chưa có trunk.

Không ghi số điện thoại, hotline, email hay IP nhà mạng vào tệp này (repo công khai).
Thứ tự: việc 1 và 2 làm song song được. Việc 3 cần việc 2 xong. Việc 4 cần việc 3 xong. Việc 5 cần cả bốn.

## 1. Phúc lên bản M3 có số thử (khoảng 20 phút)

| Bước | Ai | Làm gì |
|---|---|---|
| 1.1 | Toàn | Báo phiên m34 **email nhận OTP**. Mã gửi về hộp thư này khi đặt hàng bằng số thử. |
| 1.2 | m34 | Ghép dòng `OTP_TEST_PHONES=<băm số Mobi>:<email>,<băm số Viettel>:<email>`, lấy băm ở thư mục gitignored của m34. Soạn tin và tệp kèm cho Phúc. |
| 1.3 | Toàn | Gửi tin cho Phúc. Dòng `.env` gửi riêng, không dán vào nhóm. |
| 1.4 | Phúc | Trên .99, thư mục `/data/ginsengfood-business-platform`: <br>- sao lưu `.env`;<br>- lên bản `dev` `19e984c6a`, gồm SO-THU, EMAIL-STAFF và 2 nhãn `pilot-noi-bo-2811`;<br>- thêm dòng `OTP_TEST_PHONES`;<br>- **giữ nguyên** lớp nối `APP_IVR_INTEGRATION_ENABLED=true` + `IVR_RULES_MODE_*=M8_RULES`;<br>- `up` be, chờ healthy. |
| 1.5 | m34, m8 | Kiểm be healthy, 3 cờ nối còn, nhãn chính sách có trong cấu hình producer. m8 bật lại lịch nếu cần (lượt của Phúc không đụng M8). |
| 1.6 | Toàn | Đặt **một đơn COD** bằng số Mobi thử, nhập email ở 1.1. Mã OTP về email. Đặt được, không báo lỗi. M8 đang MOCK nên không gọi; khoảng 15 phút sau đơn vào hàng chờ nhân viên. |

Xong việc 1 là đơn đặt bằng số thử đi được từ M3 sang M8.

## 2. Anh Tuấn kiểm NAT router (khoảng 15 phút, router đổi ngày 17/11)

Ba điều cần Anh Tuấn xác nhận (chi tiết cổng ở `ginsengfood-ivr/deploy/telephony-vm/README.md` mục "Cổng và TLS"):
- (a) **Chiều vào SIP:** IP public công ty, cổng **7070/UDP**, chuyển về **.64:5060/UDP**.
- (b) **Chiều vào RTP:** dải **10000–10999/UDP** chuyển về .64, giữ nguyên số cổng.
- (c) **Router giữ nguyên IP nguồn** của nhà mạng khi chuyển vào .64, không đổi thành IP router. Tường lửa .64 chỉ mở cho IP SBC MobiFone. Router đổi IP nguồn thì cuộc gọi bị chặn, hoặc tường lửa mở nhầm cho mọi nguồn trong LAN.
- **Thêm:** chiều ra từ .64 tới nhà mạng phải đi qua đúng IP public công ty, vì MobiFone chỉ nhận IP đó.

Tin nháp Toàn gửi Anh Tuấn (chỉ tin, không kèm tệp):

```text
Anh Tuấn ơi, tối nay hoặc mai anh rảnh kiểm giúp em cái router chút nha. Tụi em sắp gọi thử tổng đài ra MobiFone lại.
Anh coi giúp em 3 chỗ: cổng 7070 UDP từ ngoài vô có còn chuyển về máy .64 cổng 5060 không, dải 10000 tới 10999 UDP có chuyển về .64 không, với lúc chuyển vô router có giữ nguyên IP gốc của nhà mạng không anh (đừng đổi thành IP router).
Từ hôm anh đổi router 17/11 tụi em chưa kiểm lại chỗ này. Anh coi xong nhắn em được hông, em cảm ơn anh nhiều nha.
```

## 3. Toàn gõ sudo bật trunk trên .64 (khoảng 20 phút, D-m8-122)

| Bước | Ai | Làm gì |
|---|---|---|
| 3.1 | m8 | Chép thư mục `deploy/telephony-vm` bản `b03160b7` (có TRUNK64 `d50a19f2`) lên .64 và so `sha256sum` với commit. Soạn sẵn kịch bản cho Toàn dán: sao lưu `/opt/ivr/input/settings.json`, rồi thêm khối `carrier` gồm `enabled=true`, IP và cổng SBC, IP RTP, `from_user` = hotline. |
| 3.2 | Toàn | Ssh vào .64, dán kịch bản. Các lệnh chạy theo thứ tự: `vm_deploy.py plan` → `preflight` → kiểm 0 kênh đang gọi → `apply` → `verify`. Các lệnh đụng tường lửa cần sudo. |
| 3.3 | Toàn → m8 | Dán kết quả `verify`. Phải thấy `carrier_configured=true`, đúng 1 endpoint, RTP chỉ mở cho IP nhà mạng, `REAL_CUSTOMER_CALL_ALLOWED=NO`. |
| Lùi | Toàn | Đặt `"enabled": false` trong khối `carrier`, chạy `apply` rồi `verify`. Máy về 0 endpoint, gỡ luật tường lửa của công cụ. |

Lưu ý: bật trunk xong thì tổng đài không tự giới hạn số được gọi. Nên làm việc 3 sát giờ việc 4–5, xong lượt thì lùi trunk hoặc để M8 tắt chế độ thử.

## 4. Bật chế độ thử nội bộ trên .99 (m8 làm, khoảng 30 phút; Toàn duyệt trong chat)

Theo `ginsengfood-ivr/deploy/m8/noi-m3/thu-noi-bo.md`:

| Bước | Ai | Làm gì |
|---|---|---|
| 4.1 | m8 | Đọc DB M8 xem kịch bản M3 gửi là bản nào. Nếu bản đó chưa được duyệt cho `PRODUCTION_REAL`, dừng và báo Toàn trước khi làm tiếp. |
| 4.2 | m8 | Dựng danh sách dấu 2 số thử bằng `tools/ops/production-pilot-list.mjs`, khoá dấu sinh trên .99 (bí mật, không in). Báo Toàn băm danh sách. |
| 4.3 | Toàn | Trả lời "duyệt" trong chat. m8 ghi Toàn là người duyệt cho 3 hàng: `RUNTIME_GATE_ADMIN`, `PRODUCTION_CALL`, `PRODUCTION_PILOT_LIST`. **Không** thêm `PRODUCTION_CALL_OPEN`. |
| 4.4 | Toàn | Chép tài khoản ARI (`/opt/ivr/input/ari-secret.json` trên .64) vào tệp `du-lieu/worker/thu-noi-bo.env` trên .99 (chmod 600). m8 soạn lệnh chép thẳng máy sang máy, không qua chat. |
| 4.5 | m8 | Điền phần còn lại của `thu-noi-bo.env`:<br>- trunk: `TrunkEndpoint=l35-mobifone-test`, host/port SBC, hotline, định dạng số, 1 kênh;<br>- khoá dấu, 2 dấu số;<br>- mã duyệt câu nói = `D-m8-172`;<br>- `IVR_PRODUCTION_TARGET_V1_FIELDS_APPROVED=YES`. |
| 4.6 | m8 + Toàn | Đổi cờ môi trường `pilot` qua API quản trị: `PRODUCTION_REAL` / `TARGET_V1` / `VENDOR` / `gh-247-prod-v4`. Ngắt quay số vẫn bật. Toàn duyệt trong chat. |
| 4.7 | m8 | `up` api + worker với `compose.thu-noi-bo.yml`, lịch vẫn tắt. Kiểm worker lên được, có hàng kênh `SIM-INTERNAL-PILOT-001`, health 200. |

## 5. Toàn cho phép và gọi thử (khoảng 20–30 phút, mỗi lượt Toàn nói rõ)

| Bước | Ai | Làm gì |
|---|---|---|
| 5.1 | Toàn | Nói rõ trong chat: "cho gọi thật lượt này". |
| 5.2 | m8 | Tắt ngắt quay số (Toàn duyệt), thêm `compose.luot-thu.yml` để bật lịch. Cửa sổ dưới 30 phút. |
| 5.3 | Toàn | **Đơn 1:** COD bằng số Mobi thử. Máy reo, nghe IVR, **bấm 1**. M3 nhận "đã xác nhận", `dial_evidence=DIALED`, `PRODUCTION_REAL`. |
| 5.4 | Toàn | **Đơn 2:** cùng số Mobi, **bấm 0**. Đơn huỷ hoặc không xác nhận. Có thể thử thêm **không bấm**: hết lượt gọi thì đơn vào hàng chờ nhân viên. |
| 5.5 | Toàn | **Đơn 3:** số Viettel. Dự kiến không đổ chuông vì MobiFone chỉ cho gọi nội mạng. M8 ghi mã lỗi; hết khung thì đơn vào hàng chờ nhân viên. |
| 5.6 | m8 | Đóng lượt:<br>- bật lại ngắt quay số;<br>- `lan-thu.sh tat-lich` (worker về MOCK);<br>- lùi lớp phủ thử nội bộ (`thu-noi-bo.md` mục 9);<br>- thu hồi hàng duyệt nếu không thử tiếp.<br>Ghi bằng chứng gồm mã kết quả và thời lượng, không ghi số. |
| 5.7 | Toàn | Lùi trunk .64 (việc 3, bước "Lùi") nếu chưa thử tiếp. |

Dừng khẩn bất kỳ lúc nào: m8 bật ngắt quay số (có hiệu lực ngay cuộc kế), hoặc `lan-thu.sh tat-lich`.
