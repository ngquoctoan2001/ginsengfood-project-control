# Gọi qua nhiều nhà mạng (MobiFone, Viettel, VNPT) — phân tích và kế hoạch

Cập nhật 15/12/2026. Phiên m8 rà trên `ginsengfood-ivr` `main` `ff0b2a4f`, M3 `dev` `2ad6fa7ab`, máy .99 và .64 (chỉ đọc).
Quyết định: D-m8-199, D-m8-201. Việc trong sổ: V82. Sửa mã do AI máy chú làm (D-lead-116); phiên m8 rà, nhập đầu số và so báo giá.

## 1. Toàn yêu cầu gì

1. Làm sẵn cho **cả ba** nhà mạng MobiFone, Viettel, VNPT. Ký nhà mạng nào thì bật, huỷ thì tắt, bật/tắt bất cứ lúc nào.
   Ký 1, 2 hay 3 nhà mạng đều chạy được, các tuyến đã bật chạy song song.
2. Khách dùng mạng nào thì gọi bằng tuyến của mạng đó.
3. Mạng của khách chưa có tuyến: **vẫn gọi**, dùng tuyến đang bật có cước liên mạng rẻ nhất. Không từ chối vì thiếu tuyến.
4. Số có đầu số chưa xác định được mạng: gọi qua tuyến đã chọn cho số chưa rõ mạng, mặc định là tuyến có cước liên mạng rẻ nhất. Chọn trên màn quản trị.
5. Bảng đầu số sửa trên màn quản trị. Bản đầu tiên lấy từ nguồn công khai (mục 4); sau đó Toàn nhờ nhà mạng gửi danh sách chính thức để bổ sung.
6. **Mọi cấu hình nằm trên màn quản trị**: tuyến, kết nối, đầu số, giá, cách chọn tuyến.
7. Viettel hoặc VNPT gửi thông số là đấu vào được ngay.
8. Lưu cước từng cuộc để cuối tháng đối chiếu bill từng nhà mạng.
9. Chọn ký nhà mạng nào: Toàn so báo giá và số đơn thật theo từng mạng rồi trình chú. Mạng ít khách thì cước tiết kiệm được có thể thấp hơn phí duy trì.
   Báo cáo cước phải cho số liệu để chọn.

## 2. Hiện trạng

**Chưa bật song song được.** .99 chạy một tuyến MobiFone: 1 kênh, 1 cuộc/giây, chia tuyến tắt, cờ gọi khách thật đóng.
Tổng đài .64 chỉ khai được một nhà mạng.

| Phần | Đã có | Còn thiếu |
|---|---|---|
| Danh sách tuyến | `CarrierRouting.cs`: tuyến theo tên mạng, bật/tắt, số kênh, số cuộc/giây, số hiển thị, định dạng số | Nằm trong biến môi trường. Tên tuyến trùng tên mạng của khách, nên chưa tách được "mạng của khách" với "tuyến dùng để gọi" |
| Biết mạng của khách | Khung `IServingCarrierLookup` | Chưa có nguồn nào. Bật chia tuyến là chặn hết cuộc (`CARRIER_LOOKUP_UNAVAILABLE`) |
| Chọn tuyến | Chọn đúng tuyến của mạng khách | Thiếu tuyến thì từ chối (`CARRIER_ROUTE_DISABLED`). Chưa có dự phòng theo giá, chưa có số chưa rõ mạng, chưa chuyển tuyến khi đầy hoặc lỗi |
| Cổng quay số | Quay `Local/<số>@wp06-<mạng>/n`, chặn kênh và số cuộc/giây từng tuyến | Vẫn bắt một trunk cũ (`SipTrunkOptions`, `CarrierSipAuthority` một địa chỉ) phải bật và khớp địa chỉ thì mới cho quay |
| Tổng đài .64 | `vm_deploy.py` một khối `carrier` (MobiFone, nhận diện bằng IP), ngữ cảnh `ra-nha-mang`, tường lửa theo IP nhà mạng | Chỉ một nhà mạng, không có kiểu đăng ký tài khoản, không có ngữ cảnh `wp06-*` |
| Lab | `deploy/telephony-vm/wp06/` ba peer giả, CDR hai đầu khớp (`fbc646bf`) | Chưa có ca dự phòng, số chưa rõ mạng, đổi giá |
| Cước | Báo cáo tháng W-0551 đếm cuộc và giây theo kênh, block 6+1 dùng chung; CDR tối giản .64 | Chưa có tuyến, mạng khách, nội/liên mạng, đơn giá, thành tiền |
| Màn quản trị M3 | "Kênh gọi" chỉ xem và tắt kênh | Chưa có màn nhà mạng |

## 3. Cách chọn tuyến cho mỗi cuộc

1. **Xác định mạng của khách** theo bảng đầu số (3 số đầu sau số 0). Không khớp thì là "chưa rõ mạng".
   Sau này nhà mạng cấp cách tra mạng thật thì dùng cách đó trước, bảng đầu số làm dự phòng.
2. **Có tuyến của chính mạng đó đang bật** thì dùng tuyến đó (nội mạng).
3. **Không có** thì dùng tuyến đang bật có cước rẻ nhất tới mạng đó, kể cả Vietnamobile, Gmobile, iTel, Wintel. Bằng giá thì theo thứ tự ưu tiên trên màn quản trị.
4. **Số chưa rõ mạng** gọi qua tuyến đã chọn cho số chưa rõ mạng. Mặc định là tự chọn tuyến có cước liên mạng rẻ nhất; có thể chọn tay một tuyến.
5. **Tuyến được chọn đang đầy** (hết kênh hoặc chạm số cuộc/giây) thì dùng tuyến kế tiếp rẻ nhất, để không lỡ khung giờ gọi. Có công tắc trên màn quản trị để chọn chờ thay vì chuyển.
6. **Tuyến báo lỗi kỹ thuật** (nhà mạng báo bận hệ thống, không phản hồi, mất đăng ký) thì lần thử lại kỹ thuật đi tuyến kế tiếp. Số lần thử lại giữ như luật gọi hiện nay.
7. **Không còn tuyến nào bật** thì không gọi, đơn về hàng chờ nhân viên như hiện nay. Đây là trường hợp duy nhất không gọi vì tuyến.

**Rẻ nhất tính thế nào.** So tiền của một cuộc chuẩn tính theo block của từng tuyến, vì block 6+1 giây và block 1 phút chênh nhau nhiều với cuộc ngắn.
Thời lượng cuộc chuẩn sửa trên màn quản trị, mặc định 60 giây. Sau một tháng có số thật thì lấy thời lượng trung bình thật.

## 4. Bảng đầu số ban đầu

Lấy từ trang công khai ngày 15/12/2026, không phải danh sách chính thức của nhà mạng. Toàn nhờ nhà mạng gửi danh sách chính thức rồi sửa trên màn quản trị.

| Mạng | Đầu số |
|---|---|
| Viettel | 032, 033, 034, 035, 036, 037, 038, 039, 086, 096, 097, 098 |
| MobiFone | 070, 076, 077, 078, 079, 089, 090, 093 |
| VinaPhone (VNPT) | 081, 082, 083, 084, 085, 088, 091, 094 |
| Vietnamobile | 052, 056, 058, 092 |
| Gmobile | 059, 099 |
| iTel (chạy trên hạ tầng VinaPhone) | 087 |
| Wintel, tên cũ Reddi (chạy trên hạ tầng VinaPhone) | 055 |

- Một nguồn ghi Gmobile có thêm 095. Chưa đưa vào; chờ nhà mạng xác nhận.
- iTel và Wintel đi trên hạ tầng VinaPhone. Hỏi VNPT gọi tới hai mạng này tính giá nội mạng hay liên mạng; bảng giá cho đặt giá riêng từng mạng đích.
- **Số đã chuyển mạng giữ số** sẽ bị đoán theo mạng cũ. Cuộc vẫn gọi được, chỉ có thể thành liên mạng nên lệch cước; mỗi cuộc ghi rõ mạng đoán theo đầu số để đối soát.

Nguồn: [Hoatieu](https://hoatieu.vn/phap-luat/danh-sach-dau-so-cac-nha-mang-203759), [Điện máy XANH](https://www.dienmayxanh.com/kinh-nghiem-hay/tong-hop-tat-ca-dau-so-dien-thoai-cua-cac-nha-mang-1135767), [MoMo](https://www.momo.vn/blog/tong-hop-cac-dau-so-viettel-moi-nhat-c193dt1418), [Quantrimang](https://quantrimang.com/danh-sach-cac-nha-mang-ao-o-viet-nam-199079), [Viettel Store 059](https://viettelstore.vn/tin-tuc/dau-so-059-la-mang-gi-giai-dap-chi-tiet-cach-nhan-biet-chinh-xac).

## 5. Màn "Nhà mạng" trên M3

Đặt trong M3 → Quản trị IVR, gọi API quản trị M8 như các màn IVR khác. Mọi thay đổi có nhật ký: ai, lúc nào, cũ → mới.

| Thẻ | Nội dung | Ai sửa, duyệt |
|---|---|---|
| Tuyến | Mỗi nhà mạng một dòng. Trạng thái: chưa ký (chỉ có báo giá), đang thử, đang chạy, tắt. Số hiển thị, số kênh, số cuộc/giây, định dạng số, thứ tự ưu tiên | **Bật tuyến cần người thứ hai duyệt**. Tắt tuyến có hiệu lực ngay, không chờ duyệt |
| Kết nối | IP và cổng tổng đài nhà mạng, IP âm thanh, UDP/TCP/TLS, codec, cách gửi phím, kiểu xác thực (theo IP hoặc tài khoản), tên đăng nhập, mật khẩu | Đổi cần người thứ hai duyệt. Mật khẩu chỉ nhập, không bao giờ hiện lại; màn chỉ ghi "đã đặt" |
| Đầu số | Bảng đầu số → mạng, thêm, sửa, xoá; ô thử một đầu số ra mạng nào | Một người sửa, có nhật ký |
| Bảng giá | Mỗi tuyến: giá nội mạng, giá liên mạng chung, giá riêng tới từng mạng nếu khác, block đầu và block sau, phí duy trì tháng, phí khởi tạo, cam kết tối thiểu, ngày hiệu lực | Một người sửa, có nhật ký. Mỗi lần sửa thành một bản giá mới; cuộc đã gọi giữ bản giá lúc gọi |
| Chọn tuyến | Tuyến cho số chưa rõ mạng (tự chọn rẻ nhất hoặc chọn tay), khi đầy thì chuyển hay chờ, thời lượng cuộc chuẩn; ô thử một số xem sẽ đi tuyến nào và vì sao | Một người sửa, có nhật ký |
| Cước tháng | Mục 7 | Xem, xuất tệp |

Quyền mới: `IVR.CARRIER.EDIT` (sửa) và `IVR.CARRIER.APPROVE` (duyệt bật tuyến và kết nối), cùng `IVR.VIEW`. Người duyệt phải khác người sửa, như Luật gọi.

## 6. Đấu nối Viettel/VNPT vào tổng đài .64

Mục tiêu: nhà mạng gửi thông số là nhập lên màn Kết nối, rồi một lệnh trên .64 là đấu xong.

1. Toàn nhập thông số trên màn Kết nối; người thứ hai duyệt.
2. Trên .64, Toàn chạy một lệnh sudo. Lệnh kéo cấu hình nhà mạng từ M8, kiểm từng ô, in phần sẽ đổi, rồi áp: khai endpoint, tường lửa SIP và âm thanh chỉ cho IP nhà mạng đó, ngữ cảnh `wp06-<mạng>`. Sau đó tự đọc lại để kiểm.
3. Gọi thử số nội bộ qua tuyến mới. Bật tuyến trên màn Tuyến.

Từ đó bật, tắt, đổi giá, đổi đầu số đều chỉ trên màn quản trị, không đụng .64. Chỉ đổi kết nối mới chạy lại lệnh ở bước 2.

Việc trong bộ cài .64 (`deploy/telephony-vm/vm_deploy.py`):
- Đổi khối `carrier` một nhà mạng thành danh sách tối đa 3 nhà mạng. Chuyển MobiFone sang dạng mới, không gián đoạn, không giữ hai dạng.
- Hỗ trợ hai kiểu xác thực: theo IP như MobiFone, hoặc đăng ký tài khoản. Mật khẩu kéo từ M8 qua kênh mã hoá, lưu trong tệp chỉ root đọc, không vào repo, không in ra.
- Mỗi nhà mạng có tường lửa riêng, endpoint riêng và ngữ cảnh riêng `wp06-mobifone`, `wp06-viettel`, `wp06-vinaphone`, khớp tên M8 đang quay. `verify` đọc lại từng phần.
- Nhà mạng dùng cổng hay giao thức khác cổng 7070 hiện tại thì cần Anh Tuấn mở thêm cổng trên router. Hỏi nhà mạng sớm để biết.

## 7. Lưu cước và đối chiếu bill

Mỗi cuộc lưu thêm:
- tuyến đã gọi;
- mạng của khách và cách biết (bảng đầu số hay tra mạng);
- nội mạng hay liên mạng;
- giây tính cước theo block của tuyến, mã bản giá, đơn giá, thành tiền ước tính.

Không lưu số điện thoại vào báo cáo, giữ như hiện nay.

Màn "Cước tháng":
- **Theo tuyến:** số cuộc, giây tính cước, tiền nội mạng, tiền liên mạng theo từng mạng đích, phí duy trì. Tổng ước tính tháng.
- **Đối chiếu bill:** nhập tổng tiền trên bill của nhà mạng, màn hiện chênh lệch. Xuất CSV từng cuộc (mã cuộc, giờ, tuyến, mạng đích, giây, tiền) để so dòng. Ghép thêm CDR .64 theo mã cuộc (`cdr_tong_hop.py` thêm cột tuyến).
- **Số đơn theo mạng của khách:** bao nhiêu cuộc tới Viettel, VinaPhone, MobiFone và mạng khác. Đây là số liệu Toàn cần để quyết ký nhà mạng nào.
- **So phương án:** dùng cuộc gọi thật của tháng và bảng giá (kể cả nhà mạng mới có báo giá, chưa ký), tính tổng tiền ước tính cho từng tổ hợp: chỉ MobiFone, MobiFone + Viettel, MobiFone + VNPT, cả ba. Tính cả phí duy trì và cam kết tối thiểu.

## 8. Ký 1, 2 hay 3 nhà mạng đều chạy

Bộ kiểm bắt buộc (lab ba peer `wp06` thêm các ca dưới). V = Viettel, VN = VinaPhone, M = MobiFone.

| Tuyến đang bật | Khách Viettel | Khách VinaPhone | Khách MobiFone | Khách mạng khác | Số chưa rõ mạng |
|---|---|---|---|---|---|
| M, V, VN | V | VN | M | tuyến rẻ nhất tới mạng đó | theo cài đặt số chưa rõ mạng |
| M, V | V | M hoặc V, bên nào rẻ hơn tới VinaPhone | M | rẻ nhất | theo cài đặt |
| M, VN | M hoặc VN, rẻ hơn | VN | M | rẻ nhất | theo cài đặt |
| V, VN | V | VN | V hoặc VN, rẻ hơn | rẻ nhất | theo cài đặt |
| chỉ một tuyến | tuyến đó | tuyến đó | tuyến đó | tuyến đó | tuyến đó |
| không tuyến nào | không gọi, về hàng chờ nhân viên | | | | |

Thêm các ca:
- tuyến đầy thì sang tuyến kế (và ca công tắc "chờ");
- tuyến lỗi kỹ thuật thì lần thử lại sang tuyến kế;
- tắt một tuyến khi đang có cuộc: cuộc đang gọi xong bình thường, cuộc mới đi tuyến khác;
- đổi giá giữa tháng: cuộc cũ giữ giá cũ;
- cài đặt số chưa rõ mạng chọn tay một tuyến đang tắt thì quay về tự chọn rẻ nhất;
- đầu số sửa trên màn có hiệu lực từ cuộc kế tiếp;
- trần chung 1.000 lượt/ngày vẫn tính trên mọi tuyến.

Mức kiểm **Nguy hiểm** (gọi khách thật, tiền, bí mật nhà mạng): verifier độc lập ở cổng trước khi bật tuyến thật.

## 9. Kế hoạch

Không ghi số ngày (cách làm chung với chú). Ghi ai làm, bắt đầu khi nào, xong khi có gì.

| Bước | Việc | Ai | Bắt đầu khi | Xong khi |
|---|---|---|---|---|
| B0 | Luật chọn nhà mạng (mục 1, 3, 4, 7) vào `docs/quy-tac/chon-nha-mang.md` của ivr, trình chú | AI máy chú viết từ tệp này; Toàn trình | ngay | chú duyệt, tệp ghi "Chú duyệt dd/mm" |
| B1 | Lõi M8: lưu tuyến, kết nối, đầu số, bảng giá, cài đặt chọn tuyến trong cơ sở dữ liệu. Nạp sẵn MobiFone đang chạy, Viettel và VNPT ở trạng thái chưa ký, bảng đầu số mục 4. Nguồn mạng theo bảng đầu số. Cách chọn tuyến mục 3. Tách "mạng khách" khỏi "tuyến gọi". Bỏ ràng buộc một trunk cũ | AI máy chú; phiên m8 rà | ngay, song song B3 | lab ba peer qua bảng mục 8 |
| B2 | API quản trị M8 + màn "Nhà mạng" M3 (mục 5), quyền, duyệt, nhật ký | AI máy chú; Phúc rà phần M3 | API của B1 đã chốt | trên .99 thấy MobiFone; sửa đầu số và giá được; bật tuyến phải có người thứ hai duyệt |
| B3 | Bộ cài .64 tới 3 nhà mạng, hai kiểu xác thực, lệnh kéo cấu hình từ M8 (mục 6) | AI máy chú; Toàn gõ sudo | ngay, song song B1 | áp lại MobiFone bằng dạng mới, gọi thử đi qua; lab thêm peer giả Viettel, VNPT có đăng ký tài khoản |
| B4 | Lưu cước từng cuộc, màn "Cước tháng", đối chiếu bill, số đơn theo mạng, so phương án (mục 7) | AI máy chú; phiên m8 rà số | cột cước của B1 đã có | báo cáo tháng 12 của MobiFone ra số, khớp CDR .64 |
| B5 | Kiểm độc lập mức Nguy hiểm cho B1–B4 | verifier độc lập | B1–B4 xong | ĐẠT, không còn lỗi nặng |
| B6 | Đấu từng nhà mạng: nhập thông số lên màn, Toàn chạy lệnh .64, gọi thử số nội bộ, bật tuyến | Toàn; phiên m8 kiểm | nhà mạng gửi thông số và hợp đồng đã ký | gọi thử qua tuyến mới có kết quả và CDR khớp |

Việc của Toàn chạy song song với B1–B4:
- Hỏi nhà mạng danh sách đầu số chính thức, giá tới iTel/Wintel, cổng và giao thức (mục 6).
- Gửi báo giá; phiên m8 nhập vào bảng giá ở trạng thái chưa ký để so phương án.
- Ký hợp đồng sau khi so (chú xem bản nháp).

Thông số kỹ thuật cần hỏi mỗi nhà mạng: [M8-WP06.md](M8-WP06.md), mục "Phiếu cần Viettel và VNPT trả lời".
