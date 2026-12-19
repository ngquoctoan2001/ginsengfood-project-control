# M8 · Việc còn lại ngày 18/12/2026

Đối chiếu lúc 15:07–15:13, giờ Việt Nam. [106 dòng Sheet](2026-12-18-doi-chieu-sheet.md) · [Sổ M8](../VIEC_CON_LAI.md) · [Bàn giao B7](../2026-12-17_ban-giao-B7-M8.md) · [Lịch kiểm G01–G04](../../lead/ke-hoach/2026-12-17-van-hanh-toan.md) · [Quyết định M8](../QUYET_DINH.md)

**M8 trên máy thử đã có mã mới. Chưa đủ bằng chứng mở gọi khách.** Lúc 15:09, công cụ đọc phiên bản ghi bốn container M8 cùng bản 785fefb8 và cả hai container M3 cùng bản 400f5ca65 trên .99. Hai bản khớp lần lượt với main và dev trên GitLab .66. Theo [lượt kiểm lúc 11:27](../nhat-ky/2026-12-17.md#L77), cờ gọi khách thật vẫn tắt, trần ngày là 5.000 lượt quay và 300.000 giây nghe. Không thêm số thử hay gọi thật trong lúc đợi giấy định danh và hợp đồng mới.

Các dòng sau gom việc theo kết quả cần có. Mã V, task và cổng có thể cùng chỉ một việc. Hạn G01–G04 là lịch kiểm dự kiến. Phần cần cuộc gọi thật đã hoãn theo D-m8-221.

## 1. Kiểm trước, không cần quay số thật

| Việc | Kết quả còn thiếu | Đầu mối |
|---|---|---|
| 1 · PR-M3-015, việc 5–6 | **20:05 ngày 18/12** kiểm lệnh đơn thử 623 đã quá hạn 20:00:01, có gửi kết quả hết hạn về M3, không quay số. Tài kiểm nút xác nhận tay bên M3. Đây là việc đã phân công, chưa có kết quả buổi tối. Phần gọi thật của việc 5 hoãn. | [Nguyễn Quốc Toàn và Nguyễn Phát Tài](../../lead/ra-soat/2026-12-18_task_Tai.md#L30) |
| 2 · V62, M8-102 | [Nháp Giờ Vàng 3 đã lưu đủ 7 dòng và kiểm hợp lệ](../nhat-ky/2026-12-17.md#L66). Cần vào lại màn quản trị, mô phỏng sau W-0659, so với bản đang áp dụng, ghi kết quả rồi gửi duyệt theo quy trình. Khung tối chỉ gọi lại một lần. Chưa có bằng chứng bản 3 đã được áp dụng. | Nguyễn Quốc Toàn |
| 3 · W-0659–0661 | Thử chéo thay đổi theo quy tắc 3.1. Kiểm một lần gọi lại buổi tối, trần cuộc và giây nghe trên màn hình, bằng chứng ảnh đã cập nhật. | [Nguyễn Phát Tài](../../lead/ra-soat/2026-12-18_task_Tai.md#L46) |
| 4 · G01, G02 · 17–18/12 | Lấy ba cặp yêu cầu mới trưa, tối, 24/7. Đối chiếu hạn từng bên và mốc trước, đúng, sau các khung 13–14, 20–21, 08–09. Phiên kết thúc 13 giờ hết hạn 01 giờ, phiên 21 giờ hết hạn 09 giờ hôm sau. E02 bấm 1, E03 hai đơn cùng số bấm 1/0 không được lẫn. Phần gọi thật theo mục 21. | [M3 và M8](../../../hop-thu/m8-2026-12-17-doi-chieu-han.md) |
| 5 · M8-106, WP12 | Chốt kiểm tại máy cho bốn mã BeautySAM, BojoSAM, NeuroSAM, PowerSAM. Kiểm lịch gọi lại, không nghe, hết hạn, chuyển nhân viên, không tự giao, giữ và nhả kho khi quà, hủy, thu hồi hoặc mất phản hồi. WP11 đã kiểm COD tại máy. Còn kiểm giao diện, đường truyền và quyền trên cặp dùng chung. | [Phiên lead đang làm](../../lead/wp/LEAD-WP12.md) |
| 6 · CI đầy đủ | Pipeline 238 trên d711d38d đạt .NET và kiểm hợp đồng, đỏ 3 ca governance. W-0658 sửa và kiểm cục bộ. Pipeline 260 trên 785fefb8 chỉ dựng ảnh nhanh và triển khai. Cần kết quả đầy đủ trên bản ứng viên khi máy rảnh. Lúc kiểm .63 bận, chưa có lượt IVR mới hơn. | M8 và hạ tầng |
| 7 · V53 | M8 và nhật ký tổng đài .64 đã khớp 2/2. Đối chiếu thêm 2 dòng bảng kê MobiFone ngày 01/12 với 23–24 và 27–28 giây, đơn giá, cách làm tròn và thành tiền. | Nguyễn Quốc Toàn |
| 8 · V43 | Nghe thử ba miền trên M3 ở các tốc độ, kiểm tên địa bàn, chốt hồ sơ và cách quay lại hồ sơ cũ. | Nguyễn Quốc Toàn |

## 2. Hợp đồng và nghiệp vụ liên module

| Việc | Kết quả còn thiếu | Đầu mối |
|---|---|---|
| 9 · M3-351, !64 | M8 draft.54 R7 có mã băm `0383d74c…` khớp bản đề nghị `a3f45b40f`. M3 dev và .99 vẫn ghim R5 `83fb6d5b…`. Chờ !64 vào dev và máy thử, kiểm lại mô tả, cách lưu mẫu và thông báo lỗi khi các dòng không lồng nhau. Chênh mô tả chưa chứng minh lỗi chạy. | [M3 và bên gộp](../../m34/nhat-ky/2026-12-18.md#L3) |
| 10 · M8-080 | Phân xử 4 cảnh báo IVR_NOTICE_DELIVERED trên hai mốc .50 và .52, giữ ngưỡng WARN. Từ `927abb11`, [mốc CI](../../../../ginsengfood-ivr/specs/api/openapi/changelog-baseline.json) là .53. Kết quả xanh theo mốc này chưa đóng việc đã giao ở D-m8-198. Kiểm đọc kết quả và báo quà trên cặp .99, lưu bằng chứng. | [M8 và M3](2026-12-14-m8-080-canh-bao-hop-dong.md) |
| 11 · V73, M3-023 | M3 đã sửa số tự khai bị nhận nhầm là đã xác minh và cờ tháng 12 trong 32714b6c7 thuộc !80, phụ thuộc !62. Cả hai yêu cầu đang mở. Sau khi lên máy thử, kiểm số tự khai, số đã xác minh, lịch sử giao hàng, địa chỉ cũ, tồn và trường hợp được miễn gọi. | [M3, M4, M12](../../m34/nhat-ky/2026-12-18.md#L114) |
| 12 · V13, IVR-17, G03 · 21/12 | Nghiệm thu E01–E10, phím sát hạn, sai phím, bận, gửi trễ, mất mạng, gửi lặp, gọi lại tay. Đơn trả trước bấm 0 lần đầu chờ xử lý, lần 0 hợp lệ ở cuộc khác mới hủy và tạo đúng một yêu cầu hoàn tiền. Kiểm đến trạng thái đơn và ký phiếu. | [M3 và M8](../wp/V13-hai-loi-ket-qua.md) |
| 13 · V59, G03 | Phân biệt hết hạn gọi với hết hạn giữ kho. Kiểm xác nhận, thu hồi trùng lúc bấm 1, nhả, gửi lặp và xử lý thủ công khi hết tổng thời gian giữ. Không áp yêu cầu cũ giữ quá 48 giờ. Kiểm M12 không xuất hai lần. | [M3, M8, M12](../../lead/ra-soat/2026-12-17-sua-va-nghiem-thu.md) |
| 14 · V11, V31 | Đối chiếu chính sách M3 hiện hành cho đơn chỉ có email, khách tự hủy, bảng điều kiện gửi đơn và điểm chuyển nhân viên. Ghi ca thực tế trên .99 hoặc đóng tiêu chí cũ nếu không còn áp dụng. | M3, Nguyễn Quốc Toàn |
| 15 · V86 | Mã nhãn 8bb1eec38 và lý do thiếu nguồn đo đã vào bản M3 đang chạy. Kiểm lại các màn môi trường, tuyến, dừng gọi, kênh, giám sát, cấu hình pilot và hướng dẫn chuyển dòng khi khung hết chỗ. | M3, Nguyễn Phát Tài |
| 16 · V60, V69, V72, m8.176 | Đối chiếu văn bản với 3 góp ý đã được báo duyệt miệng. Chốt khi nghe không bấm, bấm sai, hết lượt buổi trưa dùng lý do chung hay riêng, tiêu chí khách mới, miễn gọi, tác động của START-OFF bên M9 và mẫu báo hủy theo lý do (CC-04, CHT-22, CC-05, V70). Chốt địa bàn, lời thoại, thời điểm hiệu lực ở M3 và nơi nhận thông báo. Nếu cần mã lý do mới, cập nhật cả hai bên. | Nguyễn Quốc Toàn và chú Dũng |
| 17 · V76, V77, V78, G04 · 22/12 | Đơn biếu trả trực tuyến đã xác nhận mới báo người nhận, COD không báo. Chốt câu đọc, tên và số lần, duyệt kịch bản hai người, dùng bộ giọng đã kiểm. Kho 531 đoạn đã duyệt và chép lên .99. Còn đồng bộ mã băm API, worker, Asterisk và cờ M3–M8 khi được phép. | [M8 và M3](../2026-12-17_ban-giao-B7-M8.md) |
| 18 · Báo quà trọn luồng | Thử đúng người, ngắt ở giây 3 và giây 9, nghe hết, lặp tác vụ, tắt cờ khi đang chờ, thu hồi nếu đơn hủy, trạng thái trên chi tiết đơn. Hai mục cuối còn cần xác nhận phạm vi M3. Chỉ mở lại lỗi thứ tự failed trước HangupRequest khi quan sát được trên tổng đài. | [M8 và M3](2026-12-17-v76-lab-ari-cup-giua-cau.md) |

## 3. Chờ nhà mạng hoặc quyết định riêng

| Việc | Kết quả còn thiếu | Đầu mối |
|---|---|---|
| 19 · V33 | Nhận giấy chứng nhận tên định danh SSAVIGROUP, dự kiến khoảng 21–22/12. Hồ sơ đã được phê duyệt. | Nguyễn Quốc Toàn |
| 20 · V82 | Đã có so sánh MobiFone và Viettel. Còn báo giá VNPT, xác nhận cước di động, hiển thị tên liên mạng, giới hạn tuyến, điều kiện SIP, cam kết, trần tiền và cách tính cuộc không nghe. Chọn gói theo lưu lượng, ký và lấy cấu hình, đầu số chính thức. | Nguyễn Quốc Toàn và nhà mạng |
| 21 · V82, V57, V13 phần thật | Khi đủ điều kiện, áp bộ cài .64, kiểm tuyến cũ, duyệt kết nối, thử ghi trên màn Nhà mạng, chọn và chuyển tuyến, định danh, phím, cước. Dùng số nội bộ được duyệt, bấm 1 qua đường Local và kiểm M3 tự xác nhận một lần trên đúng mã hàng, lô và kho. | [M8, Phúc, nhà mạng](../wp/V82-viec-cua-Toan.md) |
| 22 · V37 | Đo tải thật trong giới hạn nhà mạng, số kênh, cuộc mỗi giây, chuyển tuyến và thời gian xong. Bài mô phỏng cũ 5.000 đơn dùng 5.350 lượt, vượt trần ngày mới 350 lượt. Chốt quy mô thử phù hợp, không mặc định nâng trần. | [M8 và nhà mạng](../SAN_SANG.md) |
| 23 · V58 | Cuối đợt thử, rà ngoại lệ OTP, danh sách thử, lớp cấu hình thử và trạng thái ngắt quay số. Chỉ gỡ phần còn tồn tại khi chốt kết thúc đợt. | Nguyễn Quốc Toàn và Phúc |
| 24 · V44 | Bộ chín cặp giọng để đổi giọng giữa vùng đang hoãn. Tách khỏi việc nghe và chốt tốc độ ba miền hiện có. | Nguyễn Quốc Toàn |

## 4. Vận hành, hồ sơ và phát hành

| Việc | Kết quả còn thiếu | Đầu mối |
|---|---|---|
| 25 · V26, V36 | Khôi phục trên cấu trúc dữ liệu hiện hành, thử mất máy gồm dữ liệu, khóa và âm thanh, diễn tập tắt khẩn. Duyệt mức mất dữ liệu cho phép và thời gian phục hồi. Sao lưu ngoài máy đã gác tới trước chạy thật. | Nguyễn Quốc Toàn và anh Tuấn |
| 26 · V27 | Thiết lập cảnh báo, kiểm nhận, xác nhận và hết cảnh báo. Bổ sung nguồn đo cho sao lưu, sổ xóa và khôi phục CA. Chốt trực chính, dự phòng và quyền dừng. | Vận hành, Phúc |
| 27 · V28, V80 | Tách lịch kiểm đêm khỏi lịch triển khai 18:00 và 03:00 đang dừng. Rà quyền API. Chốt cách triển khai bản đã gộp hoặc bỏ lịch cũ và cách đồng bộ tệp triển khai theo đúng bản. | Lead và hạ tầng |
| 28 · V35, V55 | Kiểm bằng chứng thay thông tin xác thực cũ, kho lưu và quyền khôi phục CA, khóa nhà mạng. Chứng thư ARI hiện hành đến 08/03/2027, theo dõi kỳ tiếp theo. | Lead, Nguyễn Quốc Toàn |
| 29 · V54, V56 | Ghi nhận ngoại lệ nhiều container. Chuẩn bị cấu hình riêng và diễn tập mở theo danh sách, lùi về pilot giữ giờ bấm, trần và quyền. Kiểm sai vai, lỗi mạng, giám sát sau lùi. | Lead, Nguyễn Quốc Toàn, Phúc |
| 30 · V34, M8-007 | Quyền dùng giọng VieNeu, nơi lưu mô hình, duyệt lời đọc và dữ liệu, đánh giá riêng tư, hồ sơ DF-03, phê duyệt kỹ thuật và chữ ký phát hành. | Chủ hệ thống và người chịu trách nhiệm phê duyệt |
| 31 · V39, V41 | Tạo lại gói bằng chứng cùng bản sau bộ kiểm đủ. Đọc, nhận hoặc trả từng mục, gồm W-0617 và W-0619. Kết quả cũ ở 713c6cc7 có 2 đạt, 240 cần xem, 2 không đạt. Không chuyển nguyên kết luận qua bản mới. | [Nguyễn Quốc Toàn](../wp/V39-danh-sach-nghiem-thu.md) |
| 32 · M8-080, M8-007 | Ký hợp đồng đích và đối chiếu các mục còn treo trong hồ sơ phát hành bên dưới. Sửa tiêu chí SIM/eSIM cũ sang SIP trunk theo quyết định đã có. | M8, M3, hạ tầng và bên chủ quản |
| 33 · Sổ và bàn giao | Đối chiếu các dòng Sheet cũ với bằng chứng. Tệp theo dõi tuần còn các mục M8-103–106 của nhiều phiên. B7 đã đặt trên ổ chung lúc 12:49. Còn xác nhận thời điểm nhận mã, quy trình gộp và người thử chéo. | [Lead và M8](../../lead/nhat-ky/2026-12-18.md#L69) |
| 34 · V38 | Lịch dự kiến 23–24/12 diễn tập, 25–28/12 chạy lại bộ đơn cùng phiên bản, 29/12 chủ hệ thống thử và quyết. Còn máy chính thức, ký mở có giới hạn, quyền dừng, theo dõi và đối soát sau mở. Chưa chốt ngày chạy thật. | Chủ hệ thống, hạ tầng, M3 và M8 |

## 5. Đối chiếu hồ sơ để tránh giao trùng

- [Hồ sơ phát hành của M8](../../../../ginsengfood-ivr/docs/release/readiness-board.md) ở nấc 0/4. Còn 8/54 mục kế hoạch gồm P4-5 ranh giới thông báo, P4-6 phản hồi từ chối, P5-3 nghiệm thu kiểm hiệu năng và an toàn, P8-1/2 kết nối và biên bản thử, P9-1/2 quyết định mở và quay lui, P10-5 trực vận hành. Điểm 70,25% trong [sổ Project Control](../SAN_SANG.md) là lần chấm 07/12. Tám cổng G1–G8 chưa có biên bản đóng đủ.
- 11 cổng ngoài trong sổ gồm hợp đồng, dữ liệu lời đọc, quyền quay số, xác thực, chính sách, thử nhà mạng, năng lực dự phòng, pháp lý, phát hành, GitLab, hạ tầng. Hai tên cổng SIM và 32 eSIM đã lỗi thời. Yêu cầu mua SIM đã bỏ.
- [10 quyết định còn mở trên sổ](../../../../ginsengfood-ivr/specs/_review/open-decisions-register.md) gồm OD-V1-01/02/03/05/06 về tiếp nhận, trả kết quả, phiên bản, liên hệ và hết hạn. OD-V1-07/08/09/10/16 về xác thực, áp luật, tín hiệu tổng đài, năng lực và đồng bộ chính sách.
- [Sổ 645 mục](../../../../ginsengfood-ivr/docs/release/work-register.md) có 284 mục nộp bằng chứng, 20 mục chờ ngoài (W-0002–0009, 0048–0051, 0056, 0061, 0063, 0122, 0204, 0285, 0292, 0401), 3 mục hoãn (0033, 0034, 0402), 1 mục đã viết mã (0121) và 1 mục đạt kiểm (0037). Một số thuộc hạ tầng cũ. Cần đối chiếu trước khi coi là việc phát triển mới.
- [Sáu tệp quy tắc](../../../../ginsengfood-ivr/docs/quy-tac/README.md) gồm xác nhận đơn, kết quả, báo quà, lời thoại, chặn số, chọn nhà mạng. GY-M8-001–003 được báo duyệt miệng ngày 17/12. QĐ-133 A đã chốt chỉ báo quà trả trực tuyến. YC-M8-002 đã được tiếp nhận và đóng ngày 18/12, việc gọi thật hoãn. Không yêu cầu duyệt lại phần đã có quyết định.
- V61, V68, V81, V83–85, hai test NFC V87, sửa ảnh V88 và các sửa W-0654–0658 đã có bằng chứng. Không thêm lại lỗi chuỗi hỗn hợp, sửa hai dòng sáng, dựng 531 đoạn âm thanh, lấy CDR hay thay chứng thư vào danh sách làm mới. Còn kiểm kết quả trên cặp bản dùng chung theo từng mục trên.
