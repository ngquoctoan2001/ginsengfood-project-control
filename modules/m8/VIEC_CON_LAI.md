# M8 — Theo dõi việc còn lại

Cập nhật: **30/11/2026 10:46** (đồng hồ máy; V20 xong) · phiên m8 · nguồn: rà báo cáo tuần 14/11–29/11 + sổ m8 + đọc máy chủ .99 sáng 30/11.
Luật tệp: việc xong chuyển lên khối **XONG** ở đầu bảng (giữ mã), ghi ngày xong và bằng chứng; mỗi lượt phiên m8 trả lời đều nhắc tệp này và đề xuất việc kế tiếp.
Repo công khai: không ghi số điện thoại, email, mật khẩu, IP nhà mạng vào tệp này.

**Trạng thái:** XONG · ĐANG LÀM · CHỜ (đợi người khác) · CHƯA LÀM · CHẶN (đợi việc khác xong)

## Bước kế tiếp đề xuất

1. **V10** (Toàn nhắn Phúc lên bản M3 mới) và **V14** (Toàn nhắn Anh Tuấn kiểm router): hai việc này đang chặn mọi việc sau. Mốc 30/11 chỉ còn thiếu đơn đi trọn vòng (V11), và V11 chờ V10.
2. Trong lúc chờ, m8 tự làm được, không cần ai: **V24** quét còn treo (so khác biệt hợp đồng bản 50 → 52, quét toàn bộ cổng kiểm), rồi **V39** danh sách dòng chờ Toàn đọc (V20 đã xanh nên làm được).
3. Phúc lên xong → **V11** Toàn đặt 2 đơn thử, m8 kiểm trọn vòng → **V13** chạy lại bộ tình huống.

## Bảng trạng thái

| Mã | Việc | Nhóm | Ai | Hạn | Trạng thái | Phụ thuộc | Ghi chú / bằng chứng |
|---|---|---|---|---|---|---|---|
| V01 | Đặt cấu hình bắt buộc trên .99: ngân sách ngày, trần 120 giây/cuộc, chìa quản trị nguy hiểm khớp M3, trần ngày 1.000 cuộc / 60.000 giây | Mốc 30/11 | m8, Toàn | 28/11 | **XONG** 28/11 13:41 | — | D-m8-163, D-m8-170 |
| V02 | Hai bảng luật gọi áp dụng: 24/7 bản 2 (3 cuộc), Giờ Vàng bản 1 (2 cuộc) | Mốc 30/11 | Toàn | 28/11 | **XONG** 28/11 14:02 | — | Đọc lại trên .99 30/11 |
| V03 | Báo M3 đã quay số hay chưa, hợp đồng bản 52, lên .99 | Nối M3 | m8 | 29/11 | **XONG** 28/11 12:48 | — | `386cd917`, D-m8-169 |
| V04 | Chế độ gọi thử nội bộ + đường dây MobiFone thường trực: code, kiểm độc lập, đẩy lên, lên .99 (đang tắt) | Gọi thật | m8 | 28/11 | **XONG** 28/11 18:46 | — | `d50a19f2` `1f82cfb9` `b03160b7`, D-m8-173/174 |
| V05 | Bật lịch gọi giả lập sau khi Phúc bật nối M3 | Mốc 30/11 | m8 | 28/11 | **XONG** 28/11 19:00 | — | Kiểm 30/11: lịch vẫn bật |
| V06 | Truy vết vì sao mất đường dây MobiFone | Gọi thật | m8 | 28/11 | **XONG** 28/11 | — | Cửa sổ thử 23/10 tự gỡ sau cuộc gọi |
| V07 | M3 sửa: khách chỉ xác minh email đi tuyến nhân viên; 2 số thử nhận mã qua email (code + cổng Nguy hiểm) | Nối M3 | m34 | 28/11 | **XONG** phần code 28/11 | — | `b92d17034` `19e984c6a`, 319/319; lên máy ở V10 |
| V08 | Số nội bộ thật để gọi thử (1 MobiFone, 1 Viettel) | Gọi thật | Toàn | 28/11 | **XONG** 28/11 | — | Băm số giữ ở thư mục gitignored của m34 |
| V09 | M3 ghim hợp đồng bản 52 (phần code) | Nối M3 | m34 | 29/11 | **XONG** 30/11 09:21 | — | `bcf862b5b`, test ghim 8/8; lên máy ở V10 |
| V12 | Diễn tập quay lui M8 trên .99, rồi bật lại lịch gọi | Mốc 30/11 | m8 (Toàn cho phép) | 30/11 | **XONG** 30/11 09:33 | — | D-m8-177. Chuyển sang bản thử `386cd917`, kiểm hỏng có chủ ý, tự về `b03160b7` sau 84 giây (09:30:42–09:32:06); health/ready/JWKS 200, cấu hình V01 còn; sao lưu trước diễn tập 384 mục; lịch bật lại 09:33:03 |
| V23 | Sửa 2 test tài liệu triển khai đỏ | Cổng | m8 | 01/12 | **XONG** 30/11 09:53 | — | `f5be90f8`: khôi phục bảng lệnh `lan-thu.md` và dòng đếm kênh tổng đài ở `luot-thu.md` §9; `test_noi_m3_lan_thu.py` 45 OK (1 bỏ qua, trước 2 đỏ); đủ 18/18 tệp `deploy/m8/tests` đạt |
| V29 | Hồ sơ phát hành: sửa dòng W-0596, thư mục bằng chứng W-0597/W-0598, sinh lại bảng, sửa lời diễn tập quay lui | Sổ | m8 | 03/12 | **XONG** 30/11 09:53 | — | `463ca8f0`: W-0596 ghi đã lên .99; W-0597/W-0598 sang EVIDENCE_SUBMITTED kèm README (quét PII đạt); bảng sẵn sàng 219 → 221 bằng chứng đã nộp; README §3 nói rõ lần kiểm sau khi về cũng in "cần người xem". Danh sách dòng chờ Toàn đọc tách thành V39 |
| V30 | Dọn hộp thư cũ 10/11 | Sổ | m8 | 30/11 | **XONG** 30/11 09:3x | — | Hai tệp đã ở `09fb5a2b`, mục M3-112 trong tệp tuần đã commit; tin chuyển `hop-thu/xong/`, đã báo m34 SHA |
| V20 | Bộ test đủ trên bản đang chạy | Cổng | m8 | 02/12 | **XONG** 30/11 10:45 | — | HEAD `556462a5` (code sản phẩm = `b03160b7` trên .99): build 0 cảnh báo 0 lỗi; unit 3.285/3.285, hợp đồng 52/52, nhận âm thanh 14/14, chịu lỗi 8/8, tích hợp 1.828/1.828 (PostgreSQL thật, 39 phút); test triển khai 18/18 tệp. Chạy tuần tự 09:59–10:45, log `C:\Projects\_wt\_luu\m8-bo-du-3011\` |
| V10 | Phúc lên bản M3 mới (`dev` `34c192fb7`) kèm dòng số thử, giữ lớp nối M8 | Mốc 30/11 | Phúc (Toàn nhắn) | 30/11 | CHỜ | — | Chỉ Phúc lên .99 (D-lead-060). Kiểm 30/11 09:10: .99 vẫn `4e5d26ae` |
| V11 | Đặt 2 đơn COD thử, kiểm trọn vòng M3 → M8 → gọi giả lập → kết quả về M3 → hàng chờ nhân viên | Mốc 30/11 | Toàn đặt, m8 kiểm | 30/11 | CHẶN | V10 | 0 đơn vào M8 từ 14/11 |
| V13 | Chạy lại bộ tình huống nghiệm thu nối M3 → M8 (đang 8/10 trên bản cũ); bấm 1/0 sau khi bản gọi lại đã sửa lên máy | Mốc 30/11 | Toàn, Phúc, m8 | 01/12 | CHẶN | V10, V11 | Phiếu `wp/K99-E99-tren-99.md` |
| V14 | Anh Tuấn kiểm router: cổng SIP vào, dải âm thanh, giữ IP gốc nhà mạng | Gọi thật | Anh Tuấn (Toàn nhắn) | 30/11 | CHỜ | — | Tin nháp trong `wp/LUOT-GOI-THAT-SO-THU.md` mục 2 |
| V15 | Bật đường dây MobiFone trên máy tổng đài + bảo trì (ghi cước tổng đài, bật nhật ký) | Gọi thật | Toàn gõ sudo, m8 soạn | 01/12 | CHẶN | V14 | Lịch bảo trì tối 28/11 chưa chạy |
| V16 | Bật chế độ gọi thử nội bộ trên .99 | Gọi thật | m8, Toàn duyệt | 01/12 | CHẶN | V10, V15 | `deploy/m8/noi-m3/thu-noi-bo.md` |
| V17 | Lượt gọi thật vào 2 số thử (MobiFone bấm 1, bấm 0; Viettel dự kiến không gọi được) | Gọi thật | Toàn cho từng lượt | 01/12 | CHẶN | V16 | Mỗi lượt Toàn nói rõ |
| V18 | Kiểm độc lập lại phần luật gọi (bản sửa sau cổng 25/11 "cần sửa") | Cổng | m8 (verifier) | 03/12 | CHƯA LÀM | — | `cong-nguy-hiem.md` vùng 1 |
| V19 | Kiểm độc lập 3 gói chưa ai kiểm: chốt hợp đồng bản 51, kiểm tự động 93 thao tác, nghe thử từ bản ghi sẵn | Cổng | m8 (verifier) | 03/12 | CHƯA LÀM | — | W-0595, W-0591, W-0592 |
| V21 | Trả nợ đường dây MobiFone: test kiểm trước / lùi / khởi động lại; tường lửa coi LAN là an toàn; tổng đài không giới hạn số khi đường dây bật | Cổng | m8 | 03/12 | CHƯA LÀM | — | `wp/M8-TRUNK64.md` |
| V22 | Trả nợ gọi thử và nợ cũ: tắt lịch chỉ dừng phần gọi; mẫu mã giả trong test; vượt trần N−1 khi nhiều tiến trình; "120 giây" thực chất 1–300; báo động khi quên đặt trần | Cổng | m8 | 05/12 | CHƯA LÀM | — | `wp/M8-WP01D.md`, N5, N6, N-12 |
| V24 | Quét còn treo: so khác biệt hợp đồng bản 50 → 52, quét toàn bộ cổng kiểm | Cổng | m8 | 02/12 | CHƯA LÀM | — | Gói QUET |
| V25 | Giọng mới trên .99: dựng bộ giọng 6 cặp, làm nóng 3.318 cụm, Toàn nghe 0,80 / 1,20, bật | Giọng | m8, Toàn nghe | 02/12 | CHƯA LÀM | — | Gói GIONG99, D-m8-165 |
| V26 | Vận hành: khôi phục dữ liệu trên bản mới, tắt khẩn thử lại trên bản mới | Vận hành | m8, Toàn | 03/12 | CHƯA LÀM | — | Gói VH |
| V27 | Kênh nhận cảnh báo (người trực = Toàn) | Vận hành | Toàn chọn | 03/12 | CHƯA LÀM | — | X-04 |
| V28 | Lịch kiểm tự động hằng đêm | Vận hành | Toàn cấp khoá GitLab, m8 tạo lịch | 03/12 | CHỜ | — | X-08 |
| V31 | Phía M3: khách tự huỷ đơn, phiếu nghiệm thu trên .99, bảng "Điều kiện gửi đơn" (đang tắt) | Nối M3 | m34, Phúc | 05/12 | CHƯA LÀM | V10 | Việc của m34 |
| V32 | MobiFone hẹn gọi thử qua đường dây; xác nhận kênh, công thức cước, chặn gọi quốc tế | Việc ngoài | Toàn | quá hạn 24/11 | CHỜ | — | X-01 |
| V33 | Giấy định danh gọi ngoài mạng MobiFone | Việc ngoài | đơn vị dịch vụ | chưa có ngày | CHỜ | — | X-02; chưa có thì chỉ gọi khách MobiFone |
| V34 | Pháp lý giọng đọc VieNeu | Việc ngoài | chú Dũng ký | trước bật thật | CHỜ | — | X-03 |
| V35 | Bảo mật: xoay token Sheet (6 repo), đổi mật khẩu sudo đã lộ, khoá CA tổng đài (chứng thư hết 13/01/2027) | Việc ngoài | Toàn, phiên lead | 05/12 | CHƯA LÀM | — | X-05 |
| V36 | Sao lưu ra ngoài máy (hiện chỉ trên chính .99) | Việc ngoài | Anh Tuấn, Toàn | 05/12 | CHỜ | — | Phiên lead theo dõi |
| V37 | Đo tải qua nhà mạng | Sau mốc | m8 | sau 01D | CHẶN | V17, V32 | Gói 08 |
| V38 | Lên chạy thật, gọi khách thật | Sau mốc | Toàn quyết | sau cổng cuối | CHẶN | V17–V24, V32, V34 | Gói 02F |
| V39 | Danh sách dòng bằng chứng chờ Toàn đọc để chuyển nghiệm thu (khoảng 80 dòng sạch), sinh bằng `acceptance-batches.mjs` với gói bằng chứng test cùng commit | Sổ | m8, Toàn đọc | 03/12 | CHƯA LÀM | — | Script cần bộ bằng chứng test chụp cùng commit |

## Hướng dẫn từng việc

### V10 · Phúc lên bản M3 mới
1. Toàn báo phiên m34 email nhận mã thử; m34 ghép dòng `OTP_TEST_PHONES=<băm số>:<email>,…` từ thư mục gitignored, soạn tin cho Phúc.
2. Toàn gửi tin cho Phúc (dòng cấu hình gửi riêng, không dán nhóm).
3. Phúc trên .99, thư mục `/data/ginsengfood-business-platform`:
   - sao lưu `.env`;
   - lên bản `dev` `34c192fb7` (gồm sửa email, số thử, nhãn chính sách, gọi lại đã sửa, ghim hợp đồng bản 52);
   - thêm dòng `OTP_TEST_PHONES`;
   - **giữ nguyên** `APP_IVR_INTEGRATION_ENABLED=true`, `IVR_RULES_MODE_24_7=M8_RULES`, `IVR_RULES_MODE_GOLDEN_HOUR=M8_RULES`;
   - khởi động lại backend, chờ khoẻ.
4. **Kiểm đạt:** m8 đọc .99 (chỉ đọc): ảnh `m34-be-1` = `34c192fb7`, 3 cờ nối còn, backend khoẻ.
5. **Lùi:** Phúc về ảnh `4e5d26ae` và `.env` đã sao lưu.
Chi tiết: `wp/LUOT-GOI-THAT-SO-THU.md` mục 1, `../m34/wp/SO-THU-EMAIL-STAFF.md`.

### V11 · Đặt 2 đơn thử, kiểm trọn vòng
1. Toàn đặt 1 đơn COD bằng số MobiFone thử (mã về email) và 1 đơn COD khách mới chỉ có email.
2. **Kỳ vọng:**
   - đơn số thử: M3 gửi sang M8, M8 trả `TASK_ACCEPTED_CALL_JOB_CREATED`, gọi giả lập 3 cuộc (0 / 7,5 / 14,5 phút), mỗi cuộc "không nghe máy", sau khoảng 17 phút M8 gửi `IVR_NO_ANSWER_FINAL`, M3 trả `ACCEPTED`, đơn vào hàng chờ nhân viên;
   - đơn chỉ có email: không sang M8, đơn COD vào thẳng hàng chờ nhân viên.
3. m8 kiểm trên .99 (chỉ đọc): job, 3 lượt gọi, kết quả gửi đi và trả lời của M3, `dial_evidence` = `DIALED` chế độ MOCK.
4. Ghi kết quả vào `wp/K99-E99-tren-99.md`, không ghi số.

### V12 · Diễn tập quay lui M8 trên .99 — XONG 30/11 09:33
Kết quả: đúng kỳ vọng. Lưu ý: lần kiểm sau khi về cũng dùng trang giả nên `trien-khai.sh` in thêm "về … cũng không đạt kiểm sức khoẻ; cần người xem", thoát 1; phiên chính tự kiểm `/health/live` 200 ngay sau đó. Hướng dẫn `deploy/m8/README.md` mục 3 nói chỉ in "về lại", cần sửa lời cho khớp (gộp vào V29). Kịch bản: `ra-soat/kich-ban-99-1611/quay_lui_3011.sh`, nhật ký trên máy `nhat-ky/trien-khai-20261130T023042Z-386cd917….log`.
Cách làm lại khi cần:
1. Toàn nói "làm". m8 kiểm trước: 0 cuộc đang gọi, sao lưu đêm mới nhất có.
2. Chạy diễn tập theo `ginsengfood-ivr/deploy/m8/README.md` mục 3: `M8_KIEM_LAN=2 M8_KIEM_TRANG=/khong-co-trang ./trien-khai.sh <bản thử>`. Chọn bản thử không thêm migration để không lệch schema.
3. **Kiểm đạt:** lệnh in `[5/5] LỖI: về lại b03160b7`, thoát 1; `docker compose ps` khoẻ với `b03160b7`; health / ready / JWKS 200; cấu hình V01 còn nguyên.
4. Mọi lượt `trien-khai.sh` đều tắt lịch gọi, nên bật lại bằng kịch bản của phiên m8 `ra-soat/kich-ban-99-1611/bat_lich_2811.sh` (CHAY=0 kiểm, CHAY=1 bật) rồi kiểm `Ivr__Scheduler__Enabled=true`.
5. Ghi nhật ký diễn tập và giờ thật vào `nhat-ky/`.

### V13 · Chạy lại bộ tình huống nghiệm thu nối
1. Sau V11: chạy lại các ca E01, E02, E03, E05, E06-A/B, E10, E04, không nghe, sai phím, gọi lại thủ công, theo `wp/K99-E99-tren-99.md`.
2. Ca bấm 1, bấm 0: m8 thêm kịch bản giả lập bấm 1/0 **chỉ sau khi** bản M3 có phần gọi lại đã sửa lên máy (V10).
3. "Hết cửa sổ" chỉ có test tự động: ghi CHƯA CHẠY trên máy.
4. Toàn ký phiếu; số đạt cập nhật vào `SAN_SANG.md`.

### V14 · Anh Tuấn kiểm router
1. Toàn gửi tin nháp ở `wp/LUOT-GOI-THAT-SO-THU.md` mục 2 (chỉ tin, không kèm tệp).
2. Ba điều cần Anh Tuấn xác nhận: cổng SIP từ ngoài vào chuyển về máy tổng đài; dải âm thanh chuyển về máy tổng đài, giữ số cổng; router giữ nguyên IP gốc của nhà mạng. Thêm: chiều ra đi qua đúng IP công ty.
3. Anh Tuấn trả lời → m8 ghi vào nhật ký, mở V15.

### V15 · Bật đường dây MobiFone + bảo trì máy tổng đài
1. m8 chép `deploy/telephony-vm` bản `b03160b7` lên máy tổng đài, so sha256, soạn kịch bản: sao lưu cấu hình, thêm khối `carrier`.
2. Toàn ssh vào, dán kịch bản, chạy `plan` → `preflight` → kiểm 0 kênh đang gọi → `apply` → `verify` (sudo).
3. Cùng lượt: bật nhật ký, áp ghi cước tổng đài và kiểm (phiếu bảo trì H64).
4. **Kiểm đạt:** `verify` có `carrier_configured=true`, đúng 1 đường dây, âm thanh chỉ mở cho nhà mạng.
5. **Lùi:** `"enabled": false` trong khối `carrier`, chạy lại `apply`, `verify`.
6. Làm sát giờ V16–V17: khi đường dây bật, tổng đài không tự giới hạn số được gọi.

### V16 · Bật chế độ gọi thử nội bộ trên .99
1. m8 đọc DB M8 xem kịch bản M3 gửi đã được duyệt cho gọi thật chưa. Chưa duyệt thì dừng, báo Toàn.
2. m8 dựng danh sách dấu 2 số thử bằng `tools/ops/production-pilot-list.mjs`, khoá dấu sinh trên .99 (không in), báo Toàn băm danh sách.
3. Toàn trả lời "duyệt"; m8 ghi 3 hàng duyệt bốn mắt (không bao giờ thêm hàng mở cho mọi số).
4. Toàn chép tài khoản tổng đài sang tệp cấu hình riêng trên .99 bằng lệnh m8 soạn (chép thẳng máy sang máy).
5. m8 điền phần còn lại: thông số đường dây, mã duyệt câu nói D-m8-172, 1 kênh, cờ trường đích đã duyệt.
6. Đổi cờ môi trường thử qua API quản trị (ngắt quay số vẫn bật); Toàn duyệt.
7. Khởi động api + worker với lớp phủ thử nội bộ, kiểm có kênh thử, health 200, lịch vẫn tắt.
Chi tiết: `ginsengfood-ivr/deploy/m8/noi-m3/thu-noi-bo.md`, `wp/LUOT-GOI-THAT-SO-THU.md` mục 4.

### V17 · Lượt gọi thật vào 2 số thử
1. Toàn nói rõ "cho gọi thật lượt này".
2. m8 tắt ngắt quay số, bật lịch, đặt cửa sổ dưới 30 phút.
3. Toàn đặt 3 đơn: số MobiFone bấm 1 (kỳ vọng xác nhận, `DIALED`, chế độ gọi thật); số MobiFone bấm 0 (huỷ; có thể thử thêm không bấm); số Viettel (dự kiến không đổ chuông, đơn về hàng chờ nhân viên).
4. Đóng lượt: bật lại ngắt quay số, `lan-thu.sh tat-lich`, lùi lớp phủ thử nội bộ, thu hồi hàng duyệt nếu không thử tiếp, Toàn lùi đường dây (V15 bước 5).
5. Ghi bằng chứng: mã kết quả, thời lượng, không ghi số.
6. Dừng khẩn bất kỳ lúc nào: bật ngắt quay số.

### V18 · Kiểm độc lập lại phần luật gọi
1. Giao một verifier độc lập chấm đúng các commit sửa sau cổng 25/11 (W-0560, W-0573) bằng `git show <SHA>`.
2. Tiêu chí: 2 lỗi trung bình của cổng 25/11 đã đóng; thử đột biến tối đa 5 chỗ; không ai đang sửa tệp vùng đó.
3. Ghi kết quả vào `cong-nguy-hiem.md` vùng 1.

### V19 · Kiểm độc lập 3 gói chưa ai kiểm
1. Một verifier, một vòng cho mỗi gói: chốt hợp đồng bản 51, kiểm tự động 93 thao tác, nghe thử từ bản ghi sẵn.
2. Đọc diff, chạy lại test lọc của gói, thử đột biến trên code sản phẩm (khoá `@dot-bien`).
3. Ghi ĐẠT / CẦN SỬA vào `cong-nguy-hiem.md`.

### V20 · Bộ test đủ — XONG 30/11 10:45 (xanh hết, xem bảng)
1. Giữ khoá `@bo-kiem-du`, chạy unit, tích hợp (Postgres thật), hợp đồng, media, chaos, python trên HEAD `b03160b7`.
2. Không chạy song song nhiều bộ Npgsql (cạn cổng gây đỏ giả); đỏ thì chạy lại riêng ca đó.
3. Ghi số đạt / hỏng vào `TRANG_THAI.md`.

### V21 · Nợ đường dây MobiFone
1. Thêm test cho `host_preflight`, `rollback`, khởi động lại trong `deploy/telephony-vm/tests/`.
2. Tường lửa: chỉ coi nguồn là nhà mạng khi router giữ IP gốc (cần kết quả V14); thêm kiểm từ chối nguồn LAN.
3. Giới hạn số được gọi ở tổng đài khi đường dây bật (chỉ di động trong nước), để không phụ thuộc mỗi M8.
4. Sửa `components.lock.json` khi đổi `vm_deploy.py`; verifier một vòng (mức Nguy hiểm).

### V22 · Nợ gọi thử và nợ cũ
1. `tat-lich` dừng cả phần nhận đơn của chế độ thử, hoặc ghi rõ trong hướng dẫn phải chạy bước lùi mục 9.
2. Đổi mẫu mã giả ở `InternalPilotIntakeTests.cs:189` để quét dữ liệu cá nhân không báo.
3. N5: thêm test đua nhiều tiến trình qua trần, sửa để kiểm trần và nhận việc cùng giao dịch.
4. N6: ghi đúng tên "cấu hình 1–300 giây, .99 đặt 120"; N-12: báo động khi trần chưa đặt.

### V23 · Hai test tài liệu triển khai đỏ — XONG 30/11 (`f5be90f8`)
Đã làm: giữ nguyên test, khôi phục phần hướng dẫn bị bỏ ở bản viết gọn 27/11 cho khớp máy chủ .99. Cách làm khi gặp lại:
1. Đọc `deploy/m8/tests/test_noi_m3_lan_thu.py`: hai dòng hướng dẫn mà test còn đòi đã bị bỏ ở bản hướng dẫn 27/11 (`169a6859`).
2. Sửa test hoặc thêm lại dòng hướng dẫn cho khớp thực tế; chạy lại bộ `deploy/m8/tests`.

### V24 · Quét còn treo
1. oasdiff bản 50 → 52 (chỉ thêm, không phá).
2. Quét toàn bộ cổng kiểm (gate-sweep), gitleaks chế độ git đã chạy lúc đẩy 28/11.
3. Ghi kết quả vào `TRANG_THAI.md`.

### V25 · Giọng mới trên .99
1. Dựng bộ giọng 6 cặp còn thiếu trên .99 (cần dịch vụ tổng hợp giọng thật).
2. Làm nóng 3.318 cụm tên địa bàn (chạy đêm).
3. Bật `Variants`; Toàn nghe tốc độ 0,80 và 1,20 trên câu có số tiền.
4. Toàn đồng ý → bật `STORE`, kích hoạt cả bộ hồ sơ giọng, thử đổi vùng một tỉnh.
5. **Lùi:** đặt cờ về `OPTIONS`. Pháp lý giọng (V34) chỉ chặn lúc bật thật, không chặn máy thử.

### V26 · Vận hành
1. Khôi phục DB trên schema 53 migration từ bản sao lưu đêm, đo thời gian; Toàn tự làm theo `ginsengfood-ivr/deploy/backup/README.md` (thư mục `dien-tap/`).
2. Tắt khẩn thử lại trên bản mới (mục 12 hướng dẫn .99).
3. Ghi thời gian khôi phục và kết quả vào `SAN_SANG.md` (hạng mục sao lưu và khôi phục).

### V27 · Kênh nhận cảnh báo
1. Toàn chọn kênh (Zalo nhóm, email hay Telegram) và người trực (Toàn).
2. m8 nối 5 luật cảnh báo hiện có vào kênh, bắn thử một cảnh báo.

### V28 · Lịch kiểm tự động hằng đêm
1. Toàn cấp khoá GitLab quyền `api`.
2. m8 chạy `tao-lich-dem.sh` tạo lịch 03:30, kiểm lượt đầu.

### V29 · Hồ sơ phát hành — XONG 30/11 (`463ca8f0`)
Đã làm bước 1–2, sinh lại gate-status và bảng sẵn sàng, sửa lời README §3. Phần danh sách dòng chờ đọc chuyển sang V39.
1. Sửa dòng W-0596 trong `docs/release/work-register.md` thành đã lên .99 28/11 12:48.
2. Tạo `docs/evidence/W-0597/` và `docs/evidence/W-0598/` (README có dấu `REAL_CUSTOMER_CALL_ALLOWED=NO`), qua quét dữ liệu cá nhân.
3. Sinh lại `database-docs`, `gate-status`, traceability; đưa 80 dòng chờ cho Toàn đọc.
Chi tiết: `wp/ho-so-phat-hanh-07F.md`.

### V30 · Dọn hộp thư cũ — XONG 30/11
1. So tệp thứ ba trong tin 10/11 với git; đã có thì chuyển tin vào `hop-thu/xong/`, chưa có thì mở việc mới.

### V31 · Phía M3 (m34, Phúc)
Phiên m34 theo dõi; m8 chỉ kiểm phía M8 khi M3 bật: khách tự huỷ đơn thì M3 thu hồi việc gọi; bảng "Điều kiện gửi đơn" cần thêm `APP_IVR_QUOTA_EVIDENCE_ENABLED=true` và đếm lượt quay từ M8.

### V32 · MobiFone
1. Toàn gọi đầu mối MobiFone hẹn ngày gọi thử qua đường dây.
2. Hỏi xác nhận: kênh đồng thời, công thức cước (6 giây + 1), chặn gọi quốc tế, nguồn SIP / âm thanh sau router.
3. Ghi ngày hẹn vào `SAN_SANG.md` (X-01).

### V33 · Giấy định danh
Chờ đơn vị dịch vụ; trong lúc chờ chỉ gọi khách MobiFone.

### V34 · Pháp lý giọng đọc
chú Dũng ký hồ sơ VieNeu; ghi bằng chứng vào `MODELS.lock`. Chỉ chặn bật thật.

### V35 · Bảo mật
1. Phiên lead: xoay token Sheet ở 6 repo, cập nhật tệp `sheet.json` trên các máy.
2. Toàn: đổi mật khẩu sudo đã lộ trong chat (các máy liên quan), mật khẩu màn hình từ xa .63.
3. Xác định chỗ giữ khoá CA tổng đài (m8.126); cấp lại chứng thư trước 13/01/2027.

### V36 · Sao lưu ngoài máy
Phiên lead giục Anh Tuấn xác nhận chụp thư mục dữ liệu; chưa có thì dựng chép đêm sang máy khác.

### V37 · Đo tải qua nhà mạng
Sau V17 và V32: chạy lại mô phỏng 5.000 đơn trên bản hiện hành, rồi đo qua đường dây thật theo `wp/M8-WP08.md`.

### V38 · Lên chạy thật
Sau cổng cuối (V17–V24 đạt, V32, V34 xong): theo `wp/M8-WP02F.md`, mỗi bước Toàn duyệt; `REAL_CUSTOMER_CALL_ALLOWED` chỉ đổi khi Toàn quyết riêng.

### V39 · Danh sách dòng chờ Toàn đọc
1. Sau V20: chụp gói bằng chứng test cùng commit (`--evidence`), chạy `node deploy/ci/scripts/acceptance-batches.mjs` (đọc từ HEAD, chỉ đọc, không tự chuyển ACCEPTED).
2. Xuất danh sách theo lô vào `ra-soat/` (không đưa số liệu cá nhân), gửi Toàn đọc từng lô.
3. Toàn đọc xong lô nào thì m8 chuyển các dòng đó sang ACCEPTED trong sổ đăng ký, sinh lại gate-status.
