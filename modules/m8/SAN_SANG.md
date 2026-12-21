# Sẵn sàng — M8 IVR

**Đồng bộ `main` M8 ngày 19/12** · GitLab `.66` vẫn ở `785fefb8`. Bản tại máy `043b1b77` đi trước 6 commit, đã qua kiểm trước khi đẩy. QT-CHUNG-083 khóa đẩy thẳng. Chờ Nguyễn Quốc Toàn cho phép tạo nhánh trên `.66` và mở yêu cầu gộp cho AI máy chú. [Nhật ký](nhat-ky/2026-12-19.md#đồng-bộ-main-m8).

**19/12/2026** · Đã sửa [V89 và V73](ra-soat/2026-12-19-v89-v73.md) trên M3 tại máy. Cặp cần kiểm là M3 `e40199ace` và M8 `043b1b77`. Lúc 10:13 trên .99 vẫn là M3 `426add084` và M8 `785fefb8`. Chưa chạy liên thông, chưa đẩy mã hoặc triển khai. [V31, V59 và M8-080 trước đó](ra-soat/2026-12-19-v31-v59-m8-080.md) · [Nhật ký](nhat-ky/2026-12-19.md).

- **V89 và V73** · Đã sửa tại máy. Kiểm 286/286 ca máy chủ và 127/127 ca giao diện. [Bằng chứng và điều kiện nâng cấp](ra-soat/2026-12-19-v89-v73.md). Chờ thử chéo trên đúng cặp .99, giữ tắt báo quà.

[CI đầy đủ 270](http://192.168.1.66/ssavigroup/ginsengfood-ivr/-/pipelines/270) thành công trên 785fefb8, đủ tám bước bắt buộc. Ảnh phụ lỗi ở bước cho phép lỗi. W-0663 đã sửa tại máy, chưa kiểm GitLab trên bản mới. Bước triển khai vẫn thủ công. Giữ nấc 0 và số chấm lịch sử, chưa đủ gói nghiệm thu cùng phiên bản. WP12 có 9/9 mục tại máy trên bốn mã. Còn xác nhận liên thông với bản đang chạy.

- **M8-080** · Bộ đọc tại máy nhận cả hai kiểu JSON, loại báo quà khỏi đường quyết định đơn. Bốn mốc .50, .52, .53, .54 và callback đều qua WARN. Chờ đúng cặp trên .99 để kiểm liên thông, giữ cờ báo quà tắt.
- **V62, V73** · Giờ Vàng bản 2 đang áp dụng. Đã so bản 2 với nháp số 3 tại máy, qua 5.184 đầu vào và 18 ca biên. Chờ kiểm trên màn quản trị và thử chéo. M3 trên .99 vẫn thiếu sửa số tự khai của !80. Sáu cặp mới chỉ có 24/7 theo luật cũ 48 giờ, còn thiếu ba ca chính sách tháng 12.

**07/12/2026 · 70,25% theo trọng số (làm tròn 70%) · Gọi khách thật ĐỎ.** Giữ trọng số ngày 02/12. Điều chỉnh Giờ Vàng 5.000 đơn từ 75 xuống 50 vì bài đạt ở quy mô này dùng mô phỏng. Số cũ 72,75% (làm tròn 73%) dùng bậc 75 cho kết quả lab. G1–G8 đều còn mở. Bậc từng hạng mục theo [cổng production](../../chung/CONG_PRODUCTION.md#1-thang-sẵn-sàng).

**Mốc 14/12 theo sổ.** .99 còn M8 `103d1e75` và M3 `7a4125c1e`. Nguồn trên .66 đã tới M8 `ff0b2a4f` và M3 `2ad6fa7ab`. .64 ghi gần nhất `8060f491`. Cấu hình thử nội bộ giữ gọi khách thật tắt. Luật ACTIVE ghi lần cuối là 24/7 bản 2 và Giờ Vàng bản 1. V52/V39 giữ bằng chứng `713c6cc7`. [Nhật ký lead 14/12](../lead/nhat-ky/2026-12-14.md) · [Trạng thái M8](TRANG_THAI.md) · [Việc còn lại](VIEC_CON_LAI.md).

**Điểm chặn 14/12.** Hai nhánh V13 đạt kiểm trên cặp local M3 `251df81f9` / M8 `a37485dc`. Còn E01–E10 trên .99 và đối chiếu KB-22 theo cặp sẽ nghiệm thu. V62 đã có tham số trên màn Luật gọi ở cặp mã mới, còn kiểm đọc mẫu và lưu nháp trên .99. D-m8-197 đã chốt phần Toàn đồng ý trình luật, đang chờ chú duyệt. V54 cần bộ ứng viên cùng SHA để diễn tập lùi giữ lớp phủ. [Phiếu V13](wp/V13-hai-loi-ket-qua.md) · [Biên bản rà](ra-soat/2026-12-08-ra-lai-v13-release.md).

**Rà quy tắc 14/12.** M8-QT-001 có từ 11/12. Hai phiên chuẩn của M3 tính theo hạn +12 giờ đều hết hạn khi đến khung gọi lại V62. Cần kiểm kết quả chờ nhân viên, tự hủy, nhả giữ và miễn gọi trước khi bật luật. M8 60/60 và M3 66/66 ca lọc tại máy Toàn. G1 và G8 còn mở. [Đối chiếu từ 12/12](ra-soat/2026-12-14-quy-tac-tu-12-12.md) · [Mốc lịch sử 09/12](ra-soat/2026-12-09-quy-tac-chu/doi-chieu.md).

## Hạng mục lõi (tổng trọng số 100)

| Hạng mục | Trọng số | Bậc | Bằng chứng | Để lên bậc kế |
|---|---:|---:|---|---|
| Nhận đơn, lập lịch, gọi, nhận phím, gọi lại và báo kết quả | 25 | 75 | 01/12 trên `769b28a0`, các ca gọi số thử nhận phím 0/1 và đưa kết quả về M3 (V17). `9138ebf6` bổ sung chặn bắt đầu gọi 22:30–08:00, kiểm giờ ở xếp lịch và ngay trước quay. Bộ lọc 53/53 PostgreSQL, 217/217 ARI giả lập và 10/10 ca từ ảnh .99 (M8-073). | V52 bộ đủ, V60/V62 chốt luật và test biên, V13 chạy ca và ký phiếu trên cặp bản mới |
| Nối M3 và trả kết quả đơn hàng | 20 | 75 | 01/12 đơn 606 không nghe → M3 `ACCEPTED`, 610 bấm 0 → hủy, 611 bấm 1 → M3 `REVIEW_REQUIRED` do thiếu ảnh tồn SKU/kho. Hai bên đã có bằng chứng ghim draft.52; hợp đồng còn DRAFT. | Phúc G-003/G-006, V57 bấm 1 tự xác nhận đúng một lần, V13 chạy lại E01–E10 và ký, V59 kiểm giữ/nhả liên module, m34 V20 ký hợp đồng |
| Tổng đài MobiFone | 15 | 75 | Hai cuộc nội mạng 01/12 nhận DTMF 0 và 1, .64 khi đó `67ca3fb2`. V42 đã cài chặn số ở .64 `8060f491`; đường Local mới đã có test lab. | V57 cuộc số thử qua đường Local, V53 đối soát CDR, Toàn ký phiếu (MobiFone đã xác nhận 400 cuộc/10 giây/IP, D-m8-106; X-01 đóng 10/12, D-m8-190) |
| Giọng đọc ba miền và tên địa bàn | 10 | 75 | Kho 522 câu và 3.322 cụm địa bàn dùng cho đợt thử; hai người nhận cuộc thử 01/12 nghe rõ theo sổ. | V43 Toàn nghe trên màn quản trị, chốt tốc độ và kích hoạt hồ sơ; X-03 ký quyền VieNeu và chốt kho artifact |
| Giờ Vàng 5.000 đơn | 10 | 50 | W-0609 chạy mô phỏng `cd907fac`, 36 kênh, 2 CPS: 5.000/5.000, 0 giữ/lỗi, callback khớp, 77:46,5 với một worker. Bài dùng trần lab 20.000 lượt, thực tế 5.350 lượt và 102.029 giây nghe. W-0608 đã qua verifier V51. | V37/M8-WP08: đo đúng phạm vi được nhà mạng cấp và khung giờ áp dụng. Với trần hiện hành 1.000 lượt/ngày, nghiệm thu 5.000 đơn có gọi trong một ngày chưa khả thi; Toàn chốt quy mô pilot hoặc điều kiện đo mục tiêu |
| Cài lên .99 và .64 | 10 | 75 | V50 đưa `LOP_PHU` vào lệnh deploy, V63 lên `79210b26` đạt 5/5, `9138ebf6` qua kiểm nhanh .99. V12 từng lùi trong 84 giây. | V54 lùi trên cặp mới giữ lớp giờ bấm; V56 phiên lead chốt ngoại lệ nhiều container |
| Sao lưu và khôi phục | 5 | 75 | Sao lưu đêm trên .99. W-0606 `4e5f1ab1` sửa báo sai khác schema; khôi phục DB cô lập 03/12 đạt 11,8 giây. | V26 Toàn duyệt RPO/RTO, xác nhận bản sao lưu và diễn tập mất máy gồm DB, CA và media; V36 sao lưu ngoài máy gác tới trước chạy thật (D-lead-099) |
| Hồ sơ phát hành | 5 | 30 | Bảng release ở nấc 0. V39 trên `713c6cc7` có 46/54 việc kế hoạch đã xong, 2 ĐẠT, 240 XEM, 2 KHÔNG ĐẠT (W-0617/W-0619) và 0 CHƯA KIỂM. W-0621 đã bổ sung hai hồ sơ luật. | Chấm với bundle cùng SHA có hồ sơ mới; V41 Toàn đọc/chấp nhận; m8.170 quyết thay bộ sinh khi đủ điều kiện nấc 1 |
| **Tổng** | **100** | **70,25** | (85×75 + 10×50 + 5×30)/100 | |

Nguồn ca chạy và kiểm: [sổ V](VIEC_CON_LAI.md), [đối chiếu release 04/12](ra-soat/2026-12-04-m8-doi-chieu-quyet-dinh-release.md), [WP-HS](wp/WP-HS.md), [M8-WP08](wp/M8-WP08.md). Kết quả CI, kiểm lọc và triển khai lấy theo mục M8-073 tại `C:/Projects/ginsengfood-ivr/docs/weekly-tracking/nguyen-quoc-toan.md:2271–2299`. Chi tiết bài 5.000 đơn tại `docs/reports/2026-12-ket-qua-5000-don-ban-hien-hanh.md:17–23` của repo IVR.

**Mở rộng (ngoài trọng số).** Chọn tuyến theo mạng và giới hạn từng trunk đạt bậc 50 trong lab (`fbc646bf`, `ba8a0218`, 515/515 .NET, 7/7 WP06 và 223/223 hồi quy VM). Cờ chọn tuyến trên .99 theo sổ đang tắt. MobiFone đang chạy; đã liên hệ Viettel và VNPT, chờ báo giá. Chọn nhà mạng sau khi so báo giá và có số đơn thật theo từng mạng (D-m8-199); việc còn thiếu ở V82. CDR đã khớp giữa ba peer lab, còn V53 với CDR thật. `dial_evidence` M8 bậc 75 (W-0596 trên .99), phía M3 bậc 50, cần xác nhận cờ và chạy lại sau lượt G-003. [M8-WP06](wp/M8-WP06.md) · [DE](wp/DE-dial-evidence.md).

## Cổng G1–G8

| Cổng | Kết luận | Bằng chứng và việc đóng cổng |
|---|---|---|
| G1 Chức năng lõi | CHƯA | Luật chờ chú Dũng và cấu hình chờ V61/V62; IVR-17 cho đơn đã thanh toán còn chặn phần online. Cần V52 và phiếu V13 trên cặp bản đã chốt. |
| G2 Liên module | CHƯA | DRAFT, bấm 1 chờ tồn kho đúng SKU/kho; cần V57/V13, kiểm callback đến trễ hoặc lặp theo giờ bấm và V59 đối soát giữ/nhả. |
| G3 Bảo mật | CHƯA | V55 xong 08/12: cầu ARI chạy cặp CA mới (lá tới 08/03/2027), ma trận quyền 32 tuyến mới đạt trên .99, trivy ảnh phụ 0 HIGH/CRITICAL. V35 phiên lead/Toàn xử lý thông tin xác thực đã lộ và chốt nơi giữ khóa CA. |
| G4 Dữ liệu | CHƯA | Khôi phục cô lập đã đạt. V26 còn duyệt RPO/RTO và thử mất máy; sao lưu ngoài máy (V36) gác tới trước chạy thật (D-lead-099). |
| G5 Triển khai | CHƯA | Bản thử đã chạy; V54 diễn tập mở theo danh sách và lùi về pilot giữ giờ bấm, V56 chốt ngoại lệ với repo deploy. |
| G6 Vận hành | CHƯA | Có runbook; còn V26 tắt khẩn trên bản mới, V53 CDR, V27 cảnh báo đến Phúc có nhận và xử lý; Toàn trực. |
| G7 Kiểm thử | CHƯA | V52 trên `713c6cc7`: 5.289/5.289 test, cổng thường 52/52, mở rộng 8/8. V39 đã chấm đúng SHA. Phiếu nghiệm thu cặp M3–M8 và thử tải qua nhà mạng còn mở. |
| G8 Ngoài code | CHƯA | V60/V62 hồ sơ luật, X-02 định danh, X-03 quyền VieNeu, PIA và DF-03, phiếu mở khách thật của Toàn và Phúc. |

## Gói việc

Các mốc dưới đây dùng cho lập kế hoạch. Trạng thái lịch sử của WP đã chạy tiếp tục tra theo phiếu và sổ V.

| WP / mã việc | Tiêu chí đạt | Phạm vi dự kiến ghi và tệp dùng chung | Mức, phụ thuộc và mốc | Ước lượng, trạng thái |
|---|---|---|---|---|
| WP-HS · V52, V41 | Bộ Linux và `--extended` trên đúng SHA, lưu số đạt/hỏng/bỏ qua, chấm hồ sơ và chuyển Toàn đọc V39 | Artifact lưu cục bộ, `wp/V39-danh-sach-nghiem-thu.md`; checkout chỉ đọc, một lượt dùng Docker | Thường; m8.173, chạy lúc runner/máy rảnh | V52 đạt; V39 chấm 2 ĐẠT, 240 XEM, 2 KHÔNG ĐẠT, 0 CHƯA KIỂM. V41 chờ Toàn đọc. [WP-HS](wp/WP-HS.md) |
| V60/V62 · luật nghiệp vụ | Đã tách và mô phỏng hai loại lượt. Chốt khung gọi lại, kiểm hạn từng phiên và kết quả M3 trước khi duyệt cấu hình | `docs/quy-tac/goi-xac-nhan-don.md`, mô phỏng 14/12 và bản nháp V81 trên .99 | 24/7 bản 3 có thể xét riêng trong V61. Giờ Vàng chờ xác nhận cách xử lý khi thiếu lượt | Bản thảo nội bộ M8-074. [Phiếu V62](wp/V62-luat-goi-gio-vang.md) |
| WP-BM · V55 | Đọc hạn mới của hai chứng thư lá và kiểm ARI mTLS, có đường lùi; khép 32 tuyến quyền và quét ảnh phụ | cấu hình ARI .64/.99 và biên bản kết quả không có bí mật | Nguy hiểm khi thực hiện; Toàn chốt giờ và quyền ký hai CA, m8.126/m8.172; chuẩn bị 08/12, giữ mốc khoảng 14/12 | XONG 08/12 21:32 (D-m8-189). [Phiếu V55](wp/V55-chuan-bi-chung-thu-ari.md) |
| WP-SL · V26/V36 | Khôi phục từ nguồn sao lưu mới, kiểm schema và RTO, ghi RPO/RTO; thử tắt khẩn và xác nhận phạm vi khôi phục mất máy | `deploy/backup/dien-tap/`, hồ sơ diễn tập; dùng .99 theo buổi của Toàn | Thường cho DB cô lập, diễn tập máy theo phạm vi duyệt; gộp buổi V55 nếu đủ thời gian | 2–3 giờ, khôi phục cô lập đạt; phần mất máy gác cùng V36 (D-lead-099) |
| WP-VH · V53/V27/V56 | Hai CDR khớp cuộc thử 01/12, báo động tới Phúc có ACK/RESOLVED, ngoại lệ triển khai được ghi ở repo deploy | bằng chứng CDR đã bỏ số, cảnh báo .99, repo deploy do phiên lead | Dùng máy tuần tự với WP-BM/WP-SL; V53 gộp buổi nếu được; V27/V56 trước mở lô | 2–4 giờ, triển khai `LOP_PHU` đã áp dụng; các ca vận hành còn mở |
| WP-M3 · V57/V13/V59 | Bấm 1 có tồn → `CONFIRMED` đúng một lần; COD bấm 0, không nghe, sai phím, callback lặp/trễ, hàng chờ; đối chiếu giữ/nhả với M12. Toàn và M3 ký; E04/E09 ghi không áp dụng cho bản tối thiểu theo D-m34-164; phần online chỉ nghiệm thu khi đủ IVR-17 | phiếu `wp/K99-E99-tren-99.md` và bằng chứng tương quan đã lọc; M3 do Phúc vận hành .99 | G-003/G-006, V61, m34 V20; 09/12 lên bản và 10/12 kiểm giữ hàng là đề xuất của Phúc | 4–6 giờ và buổi ký; chặn đầu vào M3 |
| WP-GIONG · V43 | Toàn nghe duyệt từng vùng, hồ sơ ACTIVE và ghi các cụm đã duyệt | màn quản trị và phiếu V43; khung dùng máy của Toàn | Thường, trước nghiệm thu giọng; V44 hoãn theo đề xuất nếu chưa cần đổi ngân hàng clip | 1–2 giờ + Toàn; chờ Toàn |
| WP-GV · V37/M8-WP08 | Ghim quy mô, trần, kênh/CPS và khung giờ; đo qua nhà mạng trong phạm vi đã cấp, đối soát đủ đơn và callback | `tools/capacity-sim/`, hồ sơ tải; tệp dùng chung telephony và scheduling để riêng buổi | Nguy hiểm phần trần/tải nhà mạng; quy mô Toàn chốt và cấu hình đã nghiệm thu | Khoảng 6 giờ chuẩn bị/kiểm, chưa tính thời gian đo; mô phỏng và verifier V51 đạt |
| WP-PROD · V54/V38 | Phiếu Toàn + Phúc, chỉ số trong danh sách lô hợp lệ, xác nhận cổng chặn OPEN, trần thiếu và số ngoài lô; lùi về pilot giữ giờ bấm. V38 cần quyết định phát hành riêng | `deploy/m8/compose*.yml`, runbook, hồ sơ lô và bằng chứng; dùng .99/.64 | Nguy hiểm; sau V52, V55, V57/V13 và các cổng liên quan; mở khách thật sau X-03, PIA, DF-03 | Một buổi diễn tập, chưa có lịch; mã cổng và hồ sơ đã có |
| WP-QT · V68, V70, V71 (V69 chờ chú) | Hằng V62 (cuộc đầu ≤ N phút từ lúc chốt, số lần gọi lại, khung sáng, trần đóng phiên) đọc từ hàng luật `golden_hour_next_morning` trên màn Luật gọi, giữ trần cứng (giờ cấm 22:30–08:00, tối đa 4 cuộc); mô phỏng bốn bộ số (A của AI, QT-CHUNG-015, V61, số chú nói sau); bảng mã kết quả/lý do M8 → câu báo khách làm dự thảo cho chú duyệt mẫu; sửa dòng 11 `docs/chudung/2026-11-16-khung-goi-lai-moi.md` cho khớp mã | `src/Ivr.Domain/CallRules/` (`CallRuleEngine.cs`, `GoldenHourNextMorningPolicy.cs`, `CallRuleValidator.cs`), `docs/quy-tac/` (bản thảo V62 đang dirty của phiên m8), `docs/chudung/`; tệp nóng engine/scheduler, không chồng WP-HS và WP-M3; màn sửa luật ở repo bán hàng do m34 | Thường. V70 và V71 bắt đầu ngay; V68 bắt đầu khi Toàn trả lời m8.177; V69 bắt đầu khi chú trả lời "nghe không bấm / bấm sai"; luật vẫn qua chú trước khi ACTIVE | ĐỀ XUẤT 09/12 |

## Hai sóng và đường găng

- **Sóng 1, Toàn duyệt thực hiện 07/12.** V62 đã soạn nội bộ. V52 đã sửa, chạy đủ và chấm V39 trên `713c6cc7`. V55 đã đổi cầu ARI sang cặp CA mới 08/12 21:32.
- **Sóng 2, sau khi Phúc báo G-003/G-006 và đọc lại .99.** Phúc duyệt V61, Toàn áp dụng theo thứ tự phiên bản đã chốt; luật Giờ Vàng cập nhật theo V62 chỉ áp dụng sau duyệt và mô phỏng. Ghim cặp M3–M8 và tồn của SKU thử → V57 → V13/V59 và ký phiếu. Mốc 08/12 của M3 có rủi ro trễ vì Phúc đề xuất lên bản 09/12 và kiểm giữ hàng 10/12; chờ Phúc xác nhận.
- **Từ thử nội bộ đến mở cho khách.** Chốt V52/V13 và V55 trước bước nghiệm thu bản ứng viên. V54 xác minh mở lô và quay lui, cùng V27 về cảnh báo/vận hành và V56 về hợp đồng deploy. Song song, Toàn và các bên gỡ X-03, PIA/DF-03 và hồ sơ luật; X-02/WP06-05–07 thêm cho phạm vi ngoài mạng. Toàn và Phúc ký theo D-m8-186 trước quyết định V38.
- **Mốc A–D cũ.** Các hạn 07–15/11 và 30/11 đã qua. Bản tối thiểu khi đó chỉ có các phần thử .99 (tích hợp quản trị và các ca hạn chế), chưa bàn giao vận hành. Bản tối thiểu hiện đã gọi được số thử nội mạng theo danh sách và trả kết quả về M3 ở lượt 01/12; trên cặp 07/12 mới có kiểm nhanh. Chưa có ngày mở khách thật hoặc đo tải qua nhà mạng. [Nhật ký 15/11](nhat-ky/2026-11-15.md) · [Checklist go-live](wp/checklist-go-live.md).

## Việc ngoài code

| Việc | Ai gỡ | Mốc và tình trạng |
|---|---|---|
| G-003/G-006, V61, m34 V20 | Phúc lên M3 .99, nạp tồn, duyệt luật bằng tài khoản riêng; Toàn áp dụng, phối hợp ký với M3 | G-003 hạn 05/12 đã qua, V61 hạn 05/12 đã qua. Kiểm lại tối thiểu A3/CS/LUON và ghim draft.52 trên cặp dự kiến 09–10/12. |
| Hồ sơ luật V60/V62 và quyền VieNeu X-03 | Chú Dũng duyệt luật, ký quyền và chốt kho artifact | Trước áp dụng luật vào vận hành và trước mở khách thật. Chưa có ngày duyệt. |
| V55/V35 | Toàn xác nhận chỗ khóa CA, phiên lead phối hợp xoay thông tin xác thực | V55 xong 08/12 21:32 (cặp CA ARI mới). V35 còn mở. V36 sao lưu ngoài máy gác tới trước chạy thật (D-lead-099, D-m8-190). |
| X-02 định danh, Viettel/VNPT | Toàn làm với đơn vị dịch vụ cấp định danh và nhà mạng | MobiFone (X-01) đã đóng 10/12: 400 cuộc/10 giây/IP (D-m8-106, D-m8-190). Hai cuộc nội mạng 01/12 đã có; tên định danh SSAVIGROUP đã xong thủ tục, chờ giấy chính thức (X-02, V33); Viettel/VNPT chờ báo giá, chọn nhà mạng theo D-m8-199 trước khi mở thêm tuyến. |
| PIA, DF-03, lưu giữ dữ liệu | Toàn chỉ định Legal/Privacy và người ký DF-03 | Trước mở lô cho khách. PIA còn DRAFT_UNSIGNED, chưa có ngày. |
| V27 cảnh báo, V56 ngoại lệ triển khai, V28 CI đêm | Toàn và Phúc chốt nhận cảnh báo; phiên lead chốt ngoại lệ; Toàn cấp quyền tác vụ CI đêm hiện có | Cảnh báo và ngoại lệ trước mở lô; CI đêm chờ X-08. |

[Việc ngoài của lead](../lead/VIEC_NGOAI.md) · [Việc Phúc được giao](../lead/viec-giao.md).

## Rủi ro và câu cần quyết

1. **V62, khung riêng cho lượt gọi lại.** Khung 09:00–09:15 nằm ngoài ba khung V61. Thêm nó vào bảng dùng chung cũng mở cuộc đầu trong khung này. Bản thảo đề xuất tách khung, kiểm mốc cuộc đầu +60 phút tính từ khi chốt và đối soát nếu hết hạn. Phiên đóng lúc 21:00 chạm hạn của phiên lúc 09:00 hôm sau. Nguồn IVR: `src/Ivr.Domain/CallRules/CallRuleEngine.cs:272,478–502`, `BuiltInRuleSets.cs:73–89`, `docs/operations/call-rules-intake.md:167–188`.
2. **V55 xong 08/12 21:32** (D-m8-189): cặp CA ARI mới, kiểm sau đổi đạt; gói GPG khoá CA xong 22:07.
3. **V37, đề xuất Toàn chốt quy mô thử tải Giờ Vàng với MobiFone.** Bài 5.000 đơn cần 5.350 lượt, trần ngày .99 hiện là 1.000 lượt và 60.000 giây nghe. Xác định quy mô pilot trong trần hiện hành hoặc cấu hình đo riêng được duyệt trước khi xếp V37.
4. **m8.170, xong 12/12 (D-m8-195, V79, `ab03ef78`): bộ sinh tự tính nấc; với sổ hiện tại vẫn nấc 0 (46/54 prompt).** Sửa bộ sinh hồ sơ để phản ánh được nấc 1 khi có đủ bằng chứng và trạng thái nghiệm thu. [Phiếu WP-HS](wp/WP-HS.md).
5. **Ba lịch Giờ Vàng và giữ đơn lệch nhau (rà 09/12).** QT-CHUNG-015 (+10 phút, ba khung, giữ 24 giờ), V61 của Toàn (ba khung, tầm xa 720 phút, giữ tới khi có kết quả theo D-m8-182/184) và mẫu QĐ-12 / V62 (60 phút, 09:00–09:15, 12 giờ, tự huỷ). Chú chưa ghi QĐ-12 thay dòng nào; CC-04 phương án A chỉ là đề xuất của AI. Bật sai thì đơn chờ nhiều ngày hoặc bị huỷ sớm; chờ chú (m8.176), tới đó giữ V61 và để V62 chưa ACTIVE.
6. **Luật M8 chưa có chữ chú.** 4 tệp `docs/quy-tac/` CHỜ DUYỆT, bảng M8 của chú trống, GY-M8-001 "Đã giao" và GY-M8-002 "Chờ chú duyệt" chưa Xong, lời thoại và 455 tên phường/xã chờ từ 10/11. Ca U10 và V13 đang chạy trên luật chưa chốt nên có thể phải chạy lại.
