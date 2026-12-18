# LEAD-WP14 · Nối M3 với M7 cho cả bốn sản phẩm

Nguyễn Quốc Toàn · 18/12/2026 · **SẴN SÀNG chuẩn bị · Chưa triển khai** · Nguy hiểm do liên quan quyền, tồn kho và tiền · Mốc B–D

[Kế hoạch và tiêu chí từng ca](../ke-hoach/2026-12-18-wp14-ket-noi-m3-m7.md) · [Căn cứ WP13](../ra-soat/2026-12-18-wp13-ket-qua.md) · [Bảng sẵn sàng](../SAN_SANG.md) · Theo dõi m7.328, M3-023, M12-219, M8-080. Chưa tạo việc mới trên Sheet.

**Mục tiêu** Từ 0/8 lên 8/8 dòng BeautySAM, BojoSAM, NeuroSAM và PowerSAM ở trưa và tối đi qua M3 → M7 → M2 và M1 bằng HTTP tại máy. Chặn tráo hàng dù hai mã kho đều hợp lệ. Chấm riêng dữ liệu giả và dịch vụ thật tại máy. Đưa phần kết nối còn dở tới bậc 50 khi có mã và kiểm đạt. Chưa nâng bậc nhận chương trình, chưa chấm 75 cho toàn luồng.

## Giao việc và phạm vi dự kiến

**50 giờ công**, trong đó 34 giờ cho 01–09. Lượt theo dõi 25 giờ của 11 có thể chạy song song. Ngày bên dưới tính trong tháng 12/2026, là dự kiến nếu giao triển khai. Mỗi dòng kèm bài kiểm tương ứng. Chỉ khai khóa cho tệp cụ thể khi bắt đầu. Chưa giữ khóa mã ứng dụng.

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
2. `ginsengfood-golden-hour-video` tại `550302e78a`, `ginsengfood-ops-core` tại `398df8a137`, `ginsengfood-ivr` tại `3d88ac5008`, `module5` tại `fabe11f4f0`, `ginsengfood-contracts` tại `36d42b691e`. Chưa có SHA kiểm của WP14.
3. Đọc [luật phối hợp](../../../chung/LUAT_SUBAGENT.md), [cổng rủi ro](../../../chung/CACH_LAM.md), hướng dẫn mỗi repo, mục 2–4 và 6 trong kế hoạch. Kiểm quyền nhận mã tại m7.328 trước khi nối thật. Chưa chốt thì kiểm bằng mẫu và đánh dấu chặn 05.
4. Chỉ người giữ 01 sửa mẫu và bảng chung. 02, 03 tách đường nội bộ với phản hồi công khai. 04 bàn giao trước 06. 07 và 08 dùng bộ dữ liệu riêng. 05, 09, 10, 11, 13 tách cổng và cơ sở dữ liệu hoặc xếp nối tiếp. Tránh sửa tệp cùng người giữ M7, M8 và M12. Không giữ khóa qua đêm nếu chỉ theo dõi dữ liệu riêng.
5. Không sửa hợp đồng chung, migration, seed quyền, tệp bí mật hoặc cấu hình dùng chung theo phiếu này. M5 và M3 chỉ sửa trong phạm vi giao, phối hợp đúng chủ. Không dùng dữ liệu khách, đổi giờ máy, bật cờ thật, gửi tin, đẩy, gộp, triển khai hay chạy CI bên ngoài.
6. Kiểm nhanh M3 từ `back-end` bằng `.\mvnw.cmd "-Dtest=DailyBriefSecurityChainTomcatTest,DailyBriefControllerTest,InternalEventProgramControllerTest,GoldenHourSessionRulesGateTest" test`, thêm ca mới của phần đổi. M7 từ gốc chạy `dotnet test tests/Ginsengfood.M7.Integration.Tests --filter "FullyQualifiedName~CommerceRuntime|FullyQualifiedName~Board"` và lọc ca tương ứng trong `tests/Ginsengfood.M7.Domain.Tests`. Không tính đạt khi lọc ra 0 ca. Hai lệnh này chỉ kiểm nền.
7. Kiểm tiếp đúng kịch bản ở từng dòng và ma trận mục 4. Người sửa tái hiện lỗi trước, sửa nguyên nhân và chạy lại phần phụ thuộc. Nhóm Nguy hiểm cần người kiểm độc lập trên đúng mã đã ghim. Phiên chính giữ Git, tracker, ghép kết quả, điều phối khóa `@bo-kiem-du` khi cần. Bộ đủ theo lịch CI của dự án.
8. Nộp tệp riêng tại `C:\Projects\Project Control\modules\lead\ra-soat\<ngày>-du-lieu\wp14\<mục>\` ngoài Git. Ghi ca, lệnh, phiên bản, mã băm, mong đợi, thực tế, số đạt, lỗi, bỏ qua, chứng cứ và tiến trình đang mở. Báo tối đa 25 dòng. Chỉ dọn tiến trình thử của mình.

## Diễn biến

- 18/12 · Đã đối chiếu mã, sổ và 22/22 tệp trong danh sách nguồn WP13. Đã lập kế hoạch. Chưa chạy ca WP14, chưa sửa mã ứng dụng.

## Bước kế tiếp

Khi được giao thực hiện, phiên chính ghim lại bản ở mục 01, lập hai phiên và tái hiện 0/8. Dùng cùng mẫu để tách 02, 03 và 04. Không dùng kết quả với UUID gắn sẵn để đóng mục 05.
