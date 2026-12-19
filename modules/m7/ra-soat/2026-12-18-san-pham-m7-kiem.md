# Kiểm chứng M7 · 18/12/2026

[Đánh giá sản phẩm](2026-12-18-san-pham-m7.md) · Quan sát từ 14h42 đến 15h01, giờ Việt Nam. Chỉ dùng số đếm và dữ liệu kỹ thuật. Không lưu phiên, thông tin cá nhân, nội dung yêu cầu hay mã kênh.

## Bản đã kiểm

- Kho golden-hour trên Windows ở `main` theo `origin/main` GitLab .66. 14h43 **chưa pull** do `src/Ginsengfood.M7.StudioWorker/packages.lock.json` có dấu thay đổi sẵn, không có dòng khác trong diff. Đã fetch và đối chiếu lại HEAD cùng đầu xa lúc 14h58, đều là `3a7aa9a2148cae63fc7a895169072e3e4ceea108`. Giữ nguyên tệp. Kho hồ sơ của chú trên `main` đã kéo thẳng từ `53e79457` tới `f39dd9e0` lúc 14h43.
- GitLab dự án 5 · [#263](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/pipelines/263) tại `7829634e` đạt 22 việc, gồm triển khai. [#268](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/pipelines/268) tại `3a7aa9a2` chỉ triển khai, dừng khi máy bận rồi thành công 14h41. Giữa hai mốc chỉ đổi tệp compose truyền lịch lần phát và tài liệu biến. [D-m7-275 và 276](../QUYET_DINH.md) ghi nhận .63 cùng bản. Chưa có CI đầy đủ trên SHA cuối.
- Đối chiếu M7-QT-004 đến 010 và GY-M7-001 đến 013 trong kho hồ sơ, [kết quả liên module](../../lead/ra-soat/2026-12-17-sua-va-nghiem-thu.md), [bàn giao M7](2026-12-18_b7-ban-giao-m7.md), D-m7-270, D-lead-194 và WP60–63. M3 !42 và M5 !16 đã gộp. Đối chiếu thực tế dùng bản .63, không lấy bản ghép cũ trên .66 làm chứng cứ.
- Kiểm kê 90 tệp `page.tsx` dưới `web/src/app`. OpenAPI sinh lúc build và bản của web cùng 294 đường, 333 cặp phương thức và đường, gồm 148 GET, 160 POST, 25 PUT. Phạm vi kiểm trực tiếp dưới đây nhỏ hơn tổng danh mục.
- Không ghi quyết định duyệt, không đặt lịch, tạo việc, chạy Flow, gọi AI trả phí, phát hành, nhắn Zalo, thay cờ hay triển khai. Không xác nhận thay người nghiệm thu.

## Chrome công ty · hồ sơ dùng thử trên .63

| Màn đã mở | Quan sát |
|---|---|
| Trang đầu, chuông, Duyệt | Chuông 67, trang đầu 1, bảng duyệt 1. `review-queue-model.ts:17–47` và `approval-notices.ts:29–44` xử lý các nhóm khác nhau. |
| Chương trình, Chuẩn bị sự kiện, Lần phát | A1 bản 1 có nhãn M3, hạn chuẩn bị 17/12, cảnh giá và quyền lợi, danh sách cảnh báo dạng mã. Có thể nhập góp ý, chưa có hình hay phim thành phẩm cho người duyệt. |
| Chi tiết VIDEO của A1 | Ghi chú có chữ, nút sửa khả dụng 14h49m29. 14h50m34 ghi chú trống, nút bị khóa. Lấy lại dữ liệu mỗi 60 giây làm tháo phần chi tiết. Xem `EventPreparationScreen.tsx:115–136,207–222`, `EventDraftReviewPanel.tsx:137–141,189–205`. |
| Cùng trang ở khổ 390 × 844 | Chọn thẻ banner đầu trong 50 thẻ. Trang ở đầu, tiêu đề chi tiết y = 7.998 px. `EventPreparationScreen.tsx:165–214`. Mô phỏng kích thước trên Chrome máy tính, chưa thử thiết bị cầm tay thực. |
| Video ngắn, Tạo, Câu lệnh, ba chi tiết | Có chọn loại và tỉ lệ. Kênh M5, SKU và URL phải tự nhập. Đã thấy hai nhãn kịch bản trái nhau và hai dòng quảng cáo trái nhau trên cùng màn. `SentenceVideoDetailScreen.tsx:242–250,279–295`, `screen-sentence-video.ts:163–167`. |
| Studio, Worker, Hàng việc, Thư viện | Thấy lượt lỗi, số máy và hàng đợi. Chưa nghiệm thu thao tác lấy tư liệu từ Drive, nguồn gốc clip và làm lại từng cảnh trên bản mới. |
| Xu hướng, Nhập tệp, Báo cáo xu hướng | Chưa bật nguồn, không có lần nhập. Chưa kiểm tệp thật → báo cáo → chọn từ khóa → gắn SKU. |
| Cấu hình, mẫu kịch bản, giọng, prompt, bộ luật, nhạc | Có mẫu, có mục chưa đánh giá. `NHAC_THU_01` đang chọn được, hết hạn 19/12 lúc 23h59. PR-M7-004 đã có kết quả thử. Kiểm thêm ngày 20/12 rằng không thể bật lại nhạc hết hạn. |
| Vận hành, Tình trạng, Công tắc, Báo cáo, Outbox | Hệ thống phân biệt adapter. Thương mại thường, khả dụng, ảnh và nguồn xu hướng ghi mô phỏng. Đầu đọc chương trình M3 riêng có dữ liệu HTTP. Cờ nhà cung cấp thật chưa chứng minh có một lượt thành công. |

## Đối chiếu API bằng GET

- `/health/live` và `/health/ready` trả 200. Không có phiên, `/me` và danh sách chuẩn bị trả 401. Phiên thử có sẵn qua đăng nhập nội bộ trả 200, không dừng toàn cục, mở sinh kịch bản, `kill.video_jobs` bật. Các danh sách dưới `/api/v1/gh/` trả 200.
- `event-preparations` · Đọc tám trang cách 50 dòng, 352 mã việc riêng biệt của Tết. 22 BANNER, 22 POST, 22 VIDEO có bản soạn. 286 SESSION_READOUT chưa soạn, chỉ đến hạn khi phiên diễn ra. `approval-notices` có 66 EVENT_DRAFT, 1 SHORT_VIDEO. Đếm riêng bốn mã TPCN có 64 việc, 12 bản soạn đều `NEEDS_REVIEW`, mỗi bản 8–10 cảnh báo.
- Mở chi tiết 22 VIDEO và 22 POST. Mỗi VIDEO có 32 mục cảnh. Cả hai nhóm đều cần xem lại, đều có câu tiết kiệm bằng 0. Đối chiếu mã gốc sau giải mã URL trong 22 bài đều khớp, 22 URL riêng và chỉ một số liên hệ, trùng số thử trong bài đã duyệt. `EventFactLines.cs:80–83` luôn ghép phần tiết kiệm. `EventMc.cs:61–99` chọn MC theo nhóm đối tượng.
- `sentence-videos` · So từng chi tiết với video liên kết. Trong 17 yêu cầu có 8 `PRODUCING / PRODUCTION_FAILED`, 3 `SCRIPTING / SCRIPT_PENDING / FAILED`, 3 `SCRIPTING / SCRIPT_READY`, còn lại mỗi trạng thái duyệt, từ chối, bị chặn có 1. Hai nhóm đầu có 11 yêu cầu lỗi chưa phản ánh đúng. Chưa kết luận nguyên nhân dừng từng lượt.
- `short-videos` · 38 bản gồm 20 lỗi dựng, 3 lỗi kiểm, 6 nháp, 5 chờ kịch bản, 1 đang sản xuất, 1 chờ kiểm, 1 đã duyệt, 1 lưu trữ. Đây là kho thử có cả ca cố tình gây lỗi, không dùng để tính tỉ lệ thất bại. `studio/workers` có 2 trực tuyến và 3 ngoại tuyến. `showings` rỗng.
- `SentenceVideoService.cs:70–84` lấy trạng thái lưu, `SentenceVideoVocabulary.cs:64–78` mặc nhiên trả “đang dựng” nếu chưa vào các trạng thái duyệt. `SentenceVideoAdvancer.cs:47–84,216–247` xét lại ở vòng nền riêng. Kiểm cả khi vòng nền tắt. Chưa xác nhận cờ này tại thời điểm phát sinh từng lỗi.

## Ca kiểm bổ sung từ mã, chưa khẳng định đã xảy ra trên máy

| Tình huống | Căn cứ và kết quả cần có |
|---|---|
| Duyệt BANNER khi VIDEO bị trả sửa | Với A1, hai phần media giống nhau, mã băm nháp khác nhau. Không bên nào tải được khi chưa duyệt. `EventPreparation.cs:85–106`, `EventPreparationService.cs:28–29`, `tools/event-media/render.py:87–118,576–588`. Cần ràng buộc loại tệp, phiên bản, quyết định và sản phẩm để chặn dùng nhầm đầu vào sau khi chỉ duyệt ảnh. |
| Hết phiên cuối lúc 21h10, mở lại lúc 21h11 | Soạn mới kiểm giờ kết thúc, kho đọc và duyệt lọc ngày. `EventPreparation.cs:39–56`, `PostgresEventDraftReviewStore.cs:20–35`, `PostgresEventPreparationStore.cs:65–88`. Chặn duyệt hoặc tải bản cũ khi hết hạn trong ngày. |
| Mất tệp video, đổi giá khi người duyệt đang đọc | `SentenceVideoDetailScreen.tsx:175–191,328–341,398–409` và `EventDraftReviewService.cs:115–165`. Phải báo mất tệp và chặn chấp thuận bản không xem được, giữ góp ý khi làm mới và buộc kiểm lại đúng phiên bản. |
| Lời đúng thời lượng nhưng sai số, cảnh không chuyển động | `SyncChecks.cs:265–277,416–446` có kiểm tra không áp dụng khi thiếu dữ kiện. `MotionChecks.cs:148–178` có ngoại lệ cho cảnh ảnh chủ ý. Xem từng phép đo và nghe lời. Kết quả khớp sóng với tệp tiếng đầu vào chưa chứng minh đúng nội dung. |
| Bản đã duyệt cần dựng và thông báo | `EventProgramLoop.cs:33–70`, `EventDraftReviewService.cs:137–165`, `ApprovalNoticeDispatcher.cs:31–61`, `docs/05-reference/m3-event-program-contract.md:117–123`. Phải có mã việc kế tiếp, bản xem được, báo đúng người, không báo trùng sau đổi phiên bản. |
| Bài năm đích, chỉ hẹn riêng và thiếu một phản hồi | `SentenceVideoService.cs:414–463,597–601`, `PostgresSentenceVideoStore.cs:120–131`, `M5MediaEndpoints.cs:29–35`, `render.py:34–45,523–547`. Thử clip 90 và 91 giây, mở đúng dịch vụ trả kết quả, kiểm bìa Zalo, không chạy quảng cáo ngoài lựa chọn, chỉ đối soát kênh thiếu. |

## Kiểm tự động tại máy trên 3a7aa9a2

| Bộ kiểm chạy qua m7-heavy | Kết quả |
|---|---|
| Vitest, 2 worker, nhóm app-shell, approval-notices, event, audio-tracks, review-queue, prompt-templates, script-templates, sentence-video, short-video, showing, trend, studio-queue và wp52 | 55 tệp, 1.245/1.245 đạt trong 207 giây |
| `dotnet test tests/Ginsengfood.M7.Integration.Tests -c Release --no-restore` lọc EventProgram, SentenceVideo, ApprovalNotices, M6ShowingChange, ShowingPublicationApiTests | PostgreSQL thử cục bộ, 92/92 đạt, không bỏ qua, 6 phút 7 giây chạy test |
| `python -B -m unittest discover -s tests/event-media` | 30/30 đạt trong 66 giây, clip và tiếng tổng hợp |

Tổng 1.367 ca lọc. Bảng cổng trong `docs/06-tracking/DANH_SACH_CONG.md:18–122` có 105 dòng dữ liệu, 34 đạt, 65 chờ, 6 cần sửa theo sổ. Các dòng có thể cùng phạm vi hoặc đã sửa sau khi chấm, cần đối chiếu lại trước phát hành. Không tính các dòng này là 71 lỗi hiện hữu.
