# Gọi qua nhiều nhà mạng (MobiFone, Viettel, VNPT) — rà soát 15/12/2026

Yêu cầu của Toàn ngày 15/12/2026 (D-m8-199): làm sẵn cho cả ba nhà mạng. Nhà mạng nào đã ký thì bật, huỷ thì tắt, bật song song bao nhiêu cũng được.
Khách mạng nào thì gọi bằng tuyến của mạng đó. Nếu chưa có tuyến của mạng khách, chọn tuyến đang bật có cước ngoại mạng rẻ nhất.
Giá cước cấu hình được. Mỗi cuộc lưu đủ dữ liệu để cuối tháng đối chiếu bill của từng nhà mạng.
Chọn ký nhà mạng nào: Toàn so báo giá và số đơn thật theo từng mạng rồi trình chú. Mạng ít khách thì cước tiết kiệm được có thể thấp hơn phí duy trì, nên báo cáo cước theo nhà mạng là số liệu cho việc chọn này.

Rà trên `ginsengfood-ivr` `main` `ff0b2a4f` (14/12), M3 `dev` `2ad6fa7ab`, máy .99 và .64 (chỉ đọc).
Từ 14/12, phần sửa mã do AI máy chú làm (D-lead-116). Phần cần Toàn: hợp đồng, thông số kết nối, gõ sudo trên .64, nhập bảng giá.

## Kết luận

**Chưa bật song song được.** Mã M8 đã có khung chia tuyến nhiều nhà mạng. Còn thiếu năm phần, liệt kê ở mục "Việc còn thiếu".
Hiện .99 chỉ chạy một tuyến MobiFone: 1 kênh, 1 cuộc/giây, chia tuyến tắt, cờ gọi khách thật đóng.
Tổng đài .64 chỉ khai được một nhà mạng.

## Đã có, dùng lại

| Phần | Ở đâu | Ghi chú |
|---|---|---|
| Danh sách tuyến, bật/tắt từng tuyến, số kênh, số cuộc/giây, số hiển thị, định dạng số | `src/Ivr.Infrastructure/Telephony/CarrierRouting.cs` (`CarrierRoutingOptions.Routes`) | Đọc từ biến môi trường, chưa có màn quản trị |
| Quay qua ngữ cảnh riêng từng mạng `wp06-<mạng>` | `AsteriskAriSimGateway.cs` (dòng ~256–262), `CarrierRouting.DialContext` | M8 sẵn sàng; tổng đài .64 chưa có các ngữ cảnh này |
| Chặn theo kênh và số cuộc/giây từng tuyến, trần chung 1.000 lượt/ngày | `CarrierRouting`, `DailyDialBudget.cs`, D-m8-187 | Đạt trong lab `fbc646bf` |
| Thử ba tuyến trong lab cô lập, CDR hai đầu khớp | `deploy/telephony-vm/wp06/` (`routing.py`, `run_lab.py`) | Chỉ là lab, chưa vào bộ cài .64 |
| Số liệu cuộc gọi theo tháng | `src/Ivr.Api/Admin/CallUsageContracts.cs` (W-0551) | Đếm cuộc và giây theo kênh, block 6+1 dùng chung; chưa có nhà mạng, nội/ngoại mạng, đơn giá, thành tiền |
| CDR tối giản trên .64, công cụ tổng hợp | D-m8-136, `deploy/telephony-vm/cdr_tong_hop.py` | Chưa tách theo tuyến |
| Màn "Kênh gọi" trên M3 | `front-end/src/features/ivr/admin/components/IvrChannelsScreen.tsx` | Chỉ xem và tắt kênh; không cấu hình nhà mạng |
| Trần chi phí | `src/Ivr.Api/Admin/Cost/` | Giữ nguyên |

## Việc còn thiếu (AI máy chú làm)

1. **Biết số khách thuộc mạng nào.** Hiện M8 bắt buộc một nguồn tra mạng có quyền và chưa có bản cài thật, nên bật chia tuyến là chặn hết cuộc (`CARRIER_LOOKUP_UNAVAILABLE`).
   Làm: thêm nguồn tra theo **bảng đầu số** (cài `IServingCarrierLookup`), bảng sửa được trên màn quản trị.
   Số đã chuyển mạng giữ số sẽ bị đoán theo mạng cũ. Cuộc vẫn gọi được qua tuyến khác thành cuộc ngoại mạng, chỉ lệch cước, và được ghi lại để đối soát.
   Khi nhà mạng cấp API tra mạng thì cắm thêm vào cùng chỗ, ưu tiên API.
2. **Chọn tuyến dự phòng theo giá.** Hiện mạng khách không có tuyến bật thì M8 từ chối (`CARRIER_ROUTE_DISABLED`). Thứ tự chọn:
   - Mạng của khách có tuyến đang bật thì gọi bằng tuyến đó (nội mạng).
   - Chưa có thì chọn tuyến đang bật có giá ngoại mạng tới mạng của khách rẻ nhất. Bằng giá thì theo thứ tự ưu tiên trên màn quản trị.
   - Tuyến được chọn đang hết kênh thì chờ lượt sau, không đổi sang tuyến đắt hơn. Tuyến bị tắt thì chọn lại theo bảng.
   - Không có tuyến nào bật thì không gọi, đơn về hàng chờ nhân viên như hiện nay.
3. **Cấu hình trên màn quản trị** (D-m12-177). Thêm vào M3 → Quản trị IVR một màn "Nhà mạng", có API M8 lưu vào cơ sở dữ liệu, có phân quyền, nhật ký đổi và duyệt hai người như màn Luật gọi.
   - Tuyến: bật/tắt, số hiển thị, số kênh, số cuộc/giây, định dạng số, thứ tự ưu tiên.
   - Bảng đầu số → mạng.
   - Bảng giá từng tuyến: cước nội mạng, cước ngoại mạng theo từng mạng đích, block tính cước, phí tháng, ngày hiệu lực. Giá cũ giữ lại để tính đúng cuộc đã gọi.
   - IP, cổng, tài khoản đăng ký của nhà mạng **không** đưa lên màn (hạ tầng, bí mật): chúng nằm trong cài đặt .64.
4. **Tổng đài .64 nhận tới 3 nhà mạng.** `deploy/telephony-vm/vm_deploy.py` hiện chỉ có một khối `carrier` (MobiFone, nhận diện bằng IP, tên endpoint cố định).
   - Đổi thành danh sách tối đa 3 nhà mạng, mỗi nhà mạng có: bật/tắt, IP SBC, cổng, IP RTP, số hiển thị, kiểu xác thực.
   - Kiểu xác thực: nhận diện bằng IP như MobiFone, hoặc đăng ký tài khoản. Mật khẩu nằm trong tệp bí mật trên .64, không vào repo.
   - Tường lửa riêng từng nhà mạng. Mỗi nhà mạng một ngữ cảnh `wp06-mobifone`, `wp06-viettel`, `wp06-vinaphone` khớp tên M8 quay. `verify` đọc lại từng ngữ cảnh.
   - Khối `carrier` cũ đổi sang dạng mới, không giữ hai dạng.
5. **Lưu cước để đối chiếu bill.** Mỗi cuộc lưu: tuyến đã dùng, mạng của khách theo bảng, nội hay ngoại mạng, giây tính theo block của tuyến, đơn giá lúc gọi, thành tiền ước tính.
   - Báo cáo tháng theo tuyến × nội/ngoại mạng, xuất CSV để so với bill.
   - Ghép với CDR .64 theo mã cuộc, thêm cột tuyến vào `cdr_tong_hop.py`.
   - Không lưu số điện thoại vào báo cáo, giữ như hiện nay.

Kiểm: mở rộng lab ba peer `wp06` thêm các ca dự phòng ngoại mạng, đổi bảng giá giữa tháng, tắt một tuyến khi đang có cuộc.
Mức kiểm **Nguy hiểm** (gọi khách thật, tiền): verifier độc lập ở cổng trước khi bật tuyến thật.

## Phần của Toàn

- Ký hợp đồng Viettel, VNPT. Người đại diện công ty ký; chú xem bản nháp.
- Nhận thông số kết nối từng nhà mạng, nhập vào cài đặt .64 và gõ sudo áp.
- Gửi báo giá; phiên m8 so và nhập bảng giá.
- Chạy cuộc gọi thử từng tuyến trước khi bật.

## Câu hỏi kỹ thuật gửi mỗi nhà mạng

Xác thực bằng IP hay tài khoản; IP và cổng SIP, IP âm thanh; UDP/TCP/TLS; codec; cách gửi phím; định dạng số; số kênh và số cuộc/giây;
có gọi ngoại mạng không, giá bao nhiêu; block tính cước; cách nhận bảng kê cuối tháng. Bảng đầy đủ ở [M8-WP06.md](M8-WP06.md), mục "Phiếu cần Viettel và VNPT trả lời".
