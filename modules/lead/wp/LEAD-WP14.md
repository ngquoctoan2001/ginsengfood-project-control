# LEAD-WP14 · Nối M3 với M7 cho cả bốn sản phẩm

Nguyễn Quốc Toàn · 18–19/12/2026 · **ĐÃ KIỂM 14 MỤC TẠI MÁY** · Nguy hiểm do liên quan quyền, tồn kho và tiền · Mốc B–D

[Kế hoạch và tiêu chí từng ca](../ke-hoach/2026-12-18-wp14-ket-noi-m3-m7.md) · [Căn cứ WP13](../ra-soat/2026-12-18-wp13-ket-qua.md) · [Bảng sẵn sàng](../SAN_SANG.md) · Theo dõi m7.328, M3-023, M12-219, M8-080. M7-272 theo dõi từng phiên và số bán. M8-108 theo dõi kết quả M8. [Biên bản WP14](../ra-soat/2026-12-18-wp14-ket-qua.md).

**Mục tiêu** Từ 0/8 lên 8/8 dòng BeautySAM, BojoSAM, NeuroSAM và PowerSAM ở trưa và tối đi qua M3 → M7 → M2 và M1 bằng HTTP tại máy. Chặn tráo hàng dù hai mã kho đều hợp lệ. Chấm riêng dữ liệu giả và dịch vụ thật tại máy. Đưa phần kết nối còn dở tới bậc 50 khi có mã và kiểm đạt. Chưa nâng bậc nhận chương trình, chưa chấm 75 cho toàn luồng.

## Giao việc và phạm vi dự kiến

**50 giờ công**, trong đó 34 giờ cho 01–09. Lượt theo dõi 25 giờ của 11 có thể chạy song song. Ngày bên dưới tính trong tháng 12/2026, là dự kiến lúc lập kế hoạch. Mỗi dòng kèm bài kiểm tương ứng. Chỉ khai khóa cho tệp cụ thể khi bắt đầu. Các khóa mã ứng dụng đã giải.

| Mục | Phạm vi dự kiến và đầu ra cần kiểm | Sau | Giờ | Mốc |
|---|---|---|---:|---|
| 01 | Phiên chính giữ bộ mẫu, đối chiếu và danh sách phiên bản. Tái hiện 8 dòng đều dừng trước kho. Chốt nguồn mã và cách kiểm đổi chéo. | WP13 | 2 | 18/12 |
| 02 | M3, đầu đọc nội bộ mới qua kho. Hai phiên × bốn liên kết đang hiệu lực. Kiểm 401, 403, đủ quyền, hết hạn. | 01 và quyền | 5 | 21/12 |
| 03 | M3, phản hồi chi tiết Giờ Vàng và quy tắc. Trả đúng trần theo giờ mở, thử 4, 5 và hạ còn 3. | 01 | 3 | 21/12 |
| 04 | M7, `RealCommerceRuntimeAdapter` và `CommerceRuntimeResponseParser`. Nối `endpoint`, chặn sai phiên, thiếu và tráo dòng. | 01 | 4 | 21/12 |
| 05 | Phiên chính, kiểm qua HTTP bằng mã M3 cấp. M1 trả đúng hồ sơ, M2 cho bán. Tắt nguồn giả, đối chiếu từng dòng. | 02–04 | 4 | 22/12 |
| 06 | M7, `BoardSourceReader` và `BoardLifecycleService`. Kiểm lại lúc gửi, duyệt và trước phát, chặn bản cũ khi thay đổi. | 05 | 4 | 23/12 |
| 07 | M3, truy vấn bán riêng. M7, `M3SalesHttpClient`. Bốn đơn nhiều mã có 8 hộp, kiểm tổng và từng phiên, bảo toàn báo cáo cũ. | 01 | 5 | 22/12 |
| 08 | SK-05, `EventProgramSources`, `M3ApprovalHttpRelay`, `InternalAdminNotificationController`. Chỉ lấy bản phát hành, đóng đúng yêu cầu, thử gửi lặp. | 01 | 3 | 23/12 |
| 09 | Đầu nhận thử M5 và đường trả kết quả M7. Hai phiên × bốn bài, thử ngắt sau ghi, lặp và 503. Không phát ra ngoài. | 05–08 | 4 | 24/12 |
| 10 | M12, đọc chứng từ hai lô mỗi mã, thử hoàn một phần, cách ly và truy ngược. Ghi rõ nếu chưa hỗ trợ phạm vi lô. | Lượt kho riêng | 4 | 23/12 |
| 11 | M3, M8 và kho, PostgreSQL riêng. Hạn 24 và 48 giờ, hai GET, POST, callback, báo quà tắt. Kiểm liên tục 25 giờ. | 01 và máy rảnh | 4 | 21–22/12 |
| 12 | M3, `DistributorFulfillmentServiceImpl` và kiểm quà, tiền. Hủy tiền sau xuất, quà đã dùng hoặc trả thiếu. | WP13 mục 07 | 3 | 22/12 |
| 13 | M12, `EvidenceFileAccess` và kiểm hồ sơ cũ, tệp lớn. Tải dở, tráo nội dung, thiếu mã băm, sai vai. | WP13 mục 09 | 3 | 23/12 |
| 14 | Phiên chính ghép biên bản, kiểm phiên bản cuối, rà độc lập, diễn tập ngừng nhận, phục hồi, đối chiếu. | 01–13 có kết luận | 2 | 24/12 |

## Bàn giao cho lượt triển khai

1. Gốc `C:\Projects\`, dùng checkout chính. `ginsengfood-business-platform` nhánh `toandeptrai` tại `dd1dbbdebd`. Trước mỗi lần ghi hoặc commit kiểm lại nhánh. Các repo sau dùng `main` ở mốc rà, phải ghim lại cả tệp chưa commit.
2. `ginsengfood-golden-hour-video` tại `550302e78a`, `ginsengfood-ops-core` tại `398df8a137`, `ginsengfood-ivr` tại `3d88ac5008`, `module5` tại `fabe11f4f0`, `ginsengfood-contracts` tại `36d42b691e`. Các mốc này là lúc lập kế hoạch. Phiên bản dùng để kiểm và số tệp sửa có trong biên bản.
3. Đọc [luật phối hợp](../../../chung/LUAT_SUBAGENT.md), [cổng rủi ro](../../../chung/CACH_LAM.md), hướng dẫn mỗi repo, mục 2–4 và 6 trong kế hoạch. Kiểm quyền nhận mã tại m7.328 trước khi nối thật. Chưa chốt thì kiểm bằng mẫu và đánh dấu chặn 05.
4. Chỉ người giữ 01 sửa mẫu và bảng chung. 02, 03 tách đường nội bộ với phản hồi công khai. 04 bàn giao trước 06. 07 và 08 dùng bộ dữ liệu riêng. 05, 09, 10, 11, 13 tách cổng và cơ sở dữ liệu hoặc xếp nối tiếp. Tránh sửa tệp cùng người giữ M7, M8 và M12. Không giữ khóa qua đêm nếu chỉ theo dõi dữ liệu riêng.
5. Không sửa hợp đồng chung, migration, seed quyền, tệp bí mật hoặc cấu hình dùng chung theo phiếu này. M5 và M3 chỉ sửa trong phạm vi giao, phối hợp đúng chủ. Không dùng dữ liệu khách, đổi giờ máy, bật cờ thật, gửi tin, đẩy, gộp, triển khai hay chạy CI bên ngoài.
6. Kiểm nhanh M3 từ `back-end` bằng `.\mvnw.cmd "-Dtest=DailyBriefSecurityChainTomcatTest,DailyBriefControllerTest,InternalEventProgramControllerTest,GoldenHourSessionRulesGateTest" test`, thêm ca mới của phần đổi. M7 từ gốc chạy `dotnet test tests/Ginsengfood.M7.Integration.Tests --filter "FullyQualifiedName~CommerceRuntime|FullyQualifiedName~Board"` và lọc ca tương ứng trong `tests/Ginsengfood.M7.Domain.Tests`. Không tính đạt khi lọc ra 0 ca. Hai lệnh này chỉ kiểm nền.
7. Kiểm tiếp đúng kịch bản ở từng dòng và ma trận mục 4. Người sửa tái hiện lỗi trước, sửa nguyên nhân và chạy lại phần phụ thuộc. Nhóm Nguy hiểm cần người kiểm độc lập trên đúng mã đã ghim. Phiên chính giữ Git, tracker, ghép kết quả, điều phối khóa `@bo-kiem-du` khi cần. Bộ đủ theo lịch CI của dự án.
8. Nộp tệp riêng tại `C:\Projects\Project Control\modules\lead\ra-soat\<ngày>-du-lieu\wp14\<mục>\` ngoài Git. Ghi ca, lệnh, phiên bản, mã băm, mong đợi, thực tế, số đạt, lỗi, bỏ qua, chứng cứ và tiến trình đang mở. Báo tối đa 25 dòng. Chỉ dọn tiến trình thử của mình.

## Diễn biến

- 18/12 · Đã đối chiếu mã, sổ và 22/22 tệp trong danh sách nguồn WP13. Đã lập kế hoạch. Chưa chạy ca WP14, chưa sửa mã ứng dụng.

- 17:03 · Được giao cả 14 mục tại máy. M3 dd1dbbdebd, M7 0262e0370e, M8 043b1b7703, M12 và M5 như mốc rà. 22/22 tệp nguồn WP13 khớp. Lượt nền dùng Media.dll của WP13 và hai bộ DTO M3, mỗi phiên có 4 lỗi SKU_ID_INVALID, 0/8 qua kho. Đã tách ba phần ghi 02–03, 04–06, 07. Không đẩy hay đưa lên máy thử.

- 17:22 · 02–03 đã ghép M3 với quyền tắt mặc định, 140/140 JUnit, 18/18 HTTP và 10/10 giao diện. 04–06 đã chặn sai dòng, sai trần và sai hồ sơ M1. Lượt M3 và M7 qua HTTP với kho giả đạt 8/8, chưa đóng 05. 07 đã dùng PostgreSQL và HTTP, 10/10 đối chiếu. 11 đã sửa bộ đọc M3, 14/14 qua. Đang kiểm lại PostgreSQL M8 do thiếu đường dẫn tệp mẫu trong thư mục chạy riêng. 08–09, 12, 13 đang kiểm độc lập.

- 17:41 · Đã so hai nguồn bán theo ngày, đúng 4 đơn 8 hộp. M7 chạy 132/132 kiểm đọc phiên và số bán. Đã phát hiện và đang kiểm lại 7 ca tự duyệt lại khi M3 trả lỗi. M5 ghi 8 bài thử sau 24 lượt hợp lệ trên máy, đang kiểm phiên bản sai ngay lần đầu. M8 còn kiểm lại 27 ca cơ sở dữ liệu sau khi sửa cách sinh 50.001 dòng. Kho tệp M12 đạt 24/24 và 97/97. Rà chéo phát hiện nhả khi chưa có kết quả kho và nguy cơ trả quà qua hai phiếu.

- 17:59 · Đã kiểm 455/455 ca M7 trên bản ghép. M5 qua 89/89 và 62/62. Sau khi sửa chống ghi đè, khôi phục bài dở và xác thực lại trước gửi, 8 bài có đúng một kết quả, 28 phản hồi kể cả lỗi thử, không gọi kênh. M8 đạt 27/27 PostgreSQL và 122/122 nhóm nhận việc. M3 đạt 379/379 hoàn, quà và nhà phân phối. Rà lại mã nguồn, ghim theo tệp với 50 tệp sửa của WP14.

- 18:57 · Đã kiểm 12 lượt đủ quyền và 12 lượt sai quyền bằng M12. Đã tái hiện 429 ở danh mục kho và hồ sơ M1. Sửa riêng hai nhịp đọc, không tăng hạn mức kho. M3 kiểm lại 145/145, 18/18 HTTP. M12 sửa cách ly khi còn hồ sơ thu hồi và lô mới sau khi đóng, từ 12 lỗi trên 28 ca lên 41/41 đạt. Kiểm HTTP tệp xưởng 16/16.

- 19:06 · Chốt mã cho 01–10, 12–13. M3 162/162, M7 thêm 67/67 ca về đọc M1 gồm thử lại. M3 → M7 → kho đạt 8/8. 15 tình huống lỗi đều dừng, phục hồi 8/8. Cách ly A vẫn bán được B, khóa toàn mã thì 0/8. Đã rà 74 tệp tại máy, gồm 55 tệp sửa WP14. Đã đọc lại M7-272, M8-108 chờ rà và M3-023, M12-219 đang làm.

- 19:06:19 · Bắt đầu quan sát 25 giờ trên dữ liệu riêng. Mẫu đầu đủ 8 đơn và 8 phiếu. Theo dõi trong `soak/evidence` tại thư mục riêng của WP14. Lúc bắt đầu chưa chấm lượt dài.

- 19/12 · Đã kiểm bản M7 nhận phương án B với M3 đến V531.1 và M12 có kiểm hạn lô lúc xác nhận. Ba lượt 8/8 liên tiếp. Kiểm 47/47 ca thu hồi và hạn. Một lần ở lượt trước bị dừng khi máy đang biên dịch, chưa đủ dữ liệu xác định nguyên nhân.

- 19/12 · 20:06:19 · Đã đo đủ 25 giờ. 301 mẫu, 392 lần gia hạn trên cùng 8 phiếu, 8 cảnh báo, không gọi lại hoặc xuất kho. Đã đối chiếu độc lập, các tiến trình thử đã dừng. Ghi tiếp M3-023 và M12-219 đang làm, M7-272 chờ rà, giữ phần việc chung của các phiên khác.

## Bước kế tiếp

C62 còn quyền đọc từng nguồn và thống nhất quy tắc bán. Kiểm thêm tải đồng thời trước khi kết luận công suất. Còn phạm vi thu hồi theo lô, liên kết duyệt video và kênh, người có thẩm quyền cùng thiết bị thật. Xem [giới hạn](../ra-soat/2026-12-18-wp14-ket-qua.md#giới-hạn-trước-vận-hành). Chưa bật nguồn ngoài, chưa đẩy hay đưa lên máy thử.
