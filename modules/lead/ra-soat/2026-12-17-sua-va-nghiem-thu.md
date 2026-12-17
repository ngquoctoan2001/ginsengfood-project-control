# Sửa lỗi và nghiệm thu tại máy · 17/12/2026

**Nguyễn Quốc Toàn · LEAD-WP07 · Chưa mở bán.** [Kế hoạch từng việc](../ke-hoach/2026-12-17-van-hanh-toan.md) · [Đối chiếu trước sửa](2026-12-17-ket-qua-trien-khai.md) · [Nhật ký gói](../wp/LEAD-WP07.md).

Nguyễn Quốc Toàn cho đồng bộ dev vào toandeptrai, đã báo Tài về M5 và giao kiểm tại máy. Xác nhận kỹ thuật dưới đây áp dụng cho đúng bản làm việc cục bộ. Không đẩy mã, đưa bản lên máy thử, đổi cờ chạy, sửa dữ liệu dùng chung, gọi khách, gửi MISA hoặc đăng bài. Chưa ký thay người trực tiếp thực hiện.

## Đơn hàng, kho, xưởng và kế toán

| Bước | Đã làm và kiểm | Phần cần kiểm tiếp |
|---|---|---|
| K01 | Đợt A khớp 4 mã, 12 lô, 8 lượt giữ. Giữ kết quả đối chiếu này tách biệt với bản sửa tại máy. | Kho xác nhận số đầu kỳ thật. |
| K02 · M3-347 | PostgreSQL tái hiện 1 phiếu bán lẻ và 2 phiếu nhà phân phối bị đếm thành 3 phiếu web. Đã lọc cả hai nhánh trạng thái theo RETAIL. Sau sửa còn 1, vẫn tính số lượng giữ thực của cả hai kênh. | Đối chiếu lại ô tổng với danh sách trên giao diện bản chung. |
| K03 | M12 đã kiểm tranh giữ, gửi lặp một mã, giới hạn giữ, xuất, nhả và khóa bán khi thu hồi. Kiểm mỗi lần 24 giờ, gia hạn đến trần 48 giờ và ghi sự kiện khi nhả. M3 đã kiểm gia hạn và đối soát. | Chưa có đơn mới chạy xuyên cả ba dịch vụ, hủy sau xuất, tranh hộp cuối và đủ S01–18 trên cùng bản. |
| K04 | Kiểm lại mã nguồn. V529 của quà ở nhánh riêng `53051c531`, chưa nằm trong dev đã đồng bộ. | Cần bản ghép trước khi xác nhận quà trùng mã, hết suất, lỗi thanh toán, hủy và hoàn một phần, ngân sách và điểm. |
| K05 · M3-347 | Trước khi tạo hoặc gửi lại vận đơn, khớp từng dòng nhà phân phối với kho theo ID dòng, mã, lượng và trạng thái. Hỏi quyền giao DELIVERY từng mã ngoài giao dịch. Khóa và kiểm lại trước khi gửi. Hãng giả không nhận yêu cầu nếu thiếu dòng, kho chặn hoặc không trả lời. | Khi cổng DELIVERY tắt hoặc thiếu, M3 chặn tạo vận đơn. Cổng chỉ trả theo mã hàng. Còn phải thử thu hồi **một lô** khi mã đó còn lô sạch và xác nhận quy trình trả hàng, công nợ. |
| K06 | Thử HTTP tải tệp, đồng bộ lại và đọc nội dung qua Admin theo quyền. Có kiểm tệp hỗn hợp, gửi lặp, thiếu quyền. Bản cục bộ gồm thay đổi của phiên xưởng. Đợt A chỉ kiểm đường dẫn 478 tệp trên máy thử. | Kiểm 02/03/11/12, BC06/08/10/12, hai mẻ T06 → T07, 21 đường × 3 cỡ trên thiết bị, mất mạng và phục hồi thực. |
| K07 · M12-206 | Đã tái hiện lỗi sau đối soát. Nếu vẫn thiếu ánh xạ thì thử lại trở về FAILED_NEEDS_REVIEW. Thêm ánh xạ thử và đối soát lại thì tạo được bản chạy thử, vẫn chỉ 1 sự kiện, 2 lần đối soát, 5 dòng nhật ký. | 28 nguồn xuất nguyên liệu cũ chưa có ánh xạ. Đã xuất CSV nội bộ, để trống 6 trường chờ kế toán và Tài xác nhận KT-1…11. Chưa phát lại chứng từ. |
| K08 | Tách cháo khỏi bốn mã mở trước. | Phải có mẻ thử, kiểm chất lượng, cân đối lô, nhập kho và quét tem vật lý. |

## Đơn hàng và tổng đài

| Bước | Đã làm và kiểm | Phần cần kiểm tiếp |
|---|---|---|
| G01 · M3-023 | Bổ sung chuyển cờ chính sách tháng 12 vào dịch vụ bán hàng qua Compose. Kiểm trường hợp không khai, để trống, bật trong thử. Mặc định tắt. Giờ Vàng áp dụng hạn 12 giờ sau phiên khi đi đúng luồng luật. Trưa 13:00 hết hạn 01:00, tối 21:00 hết hạn 09:00 hôm sau. | Không dùng 11 cặp lịch sử làm bằng chứng cho luật mới. Cần ba cặp mới trưa, tối, 24/7 từ giờ khách chọn và ghi lại luật thực áp dụng hai bên. |
| G02 | Kiểm lịch gọi, biên hết hạn và phím trước hạn nhận muộn. | Còn E02 và E03 hai đơn cùng số, quan sát đến đơn và lô trên bản chung. |
| G03 · M3-023, M8-097 | M3 nhận nhầm số tự khai là đã xác minh và miễn gọi. Sau sửa hai tiền tố tự khai đều qua IVR, giữ trường hợp đã xác minh. M8 trước sửa trả cùng kết quả cho 6 lịch sử. Trong sáu chuỗi kết thúc bằng đổ chuông hết, sau sửa chỉ chuỗi gồm bốn lần đổ chuông hết được báo không nghe. Nếu cuộc cuối đổ chuông hết mà trước đó bận, từ chối, vắng thuê bao, nghe không bấm hoặc bấm sai thì chuyển kiểm tra. | Đã kiểm M3 chờ người xử lý bằng dữ liệu thử. Còn kiểm trường hợp hết trần giữ kho cùng lúc nhận kết quả trên bản chung. Chưa có cuộc gọi thật. |
| G04 | Kiểm báo quà trả trước, giới hạn nhận việc và tín hiệu nghe hết bằng thử nghiệm phần mềm. | Còn kiểm ngắt ở giây thứ 3 và 9 trên thiết bị. Chưa duyệt giọng đọc, đầu số, SIM, bản V88 và quét lại ảnh dịch vụ. |

**V13** · Bộ ghi kết quả M8 sinh dữ liệu cho bộ đọc và xử lý M3 trên PostgreSQL riêng. Đạt 4/4 ca bấm 0 trên đơn đã trả tiền, gửi lặp, lần 0 từ tác vụ khác, bấm trước/đúng hạn và thời gian chờ. Đã chạy lại sau sửa V73, chưa kiểm toàn tuyến tổng đài.

**V73** · Ca bổ sung dùng bộ mô phỏng luật và bộ ghi của M8, dữ liệu đơn COD Giờ Vàng theo chính sách tháng 12, bộ đọc và xử lý M3 cùng PostgreSQL riêng. Đủ 5/5 chuỗi hỗn hợp đều có 4 cuộc. Sau khi gửi kết quả hai lần, đơn vẫn chờ xác nhận, chỉ một dòng chờ xử lý, không có tác động hủy, hoàn tiền hay nhả giữ. Mốc giờ mô phỏng của luật và đồng hồ thử M3 độc lập, chưa kiểm độ trễ mạng.

## Chương trình, video và kênh đăng

| Bước | Đã làm và kiểm | Phần cần kiểm tiếp |
|---|---|---|
| N01 | Đợt A đã khớp 352 việc cho 22 mã, 286 lời đọc, đúng 64 việc của bốn mã bán trước. | 288 việc chuẩn bị cho cháo chưa được dùng để mở bán. |
| N02 | Kiểm nguồn chương trình HTTP giả lập, lưu phiên bản, tạo việc và lịch Giờ Vàng. | Cần phát lại, đổi và dừng phiên trên một bản chung với M3, đối chiếu giá và đơn. |
| N03 · M7-269 | M7 nhận mã gốc có dấu / và Đ, dùng UUID kho riêng để kiểm hồ sơ. Thiếu ánh xạ thì chặn tạo. Đổi hoặc bỏ ánh xạ thì không dùng lại duyệt cũ. Đã so bốn mã với liên kết M3, kho M12 và đường dẫn M7. Bộ đọc M7 nhận đúng 4/4 mã, UUID và đường dẫn trong tệp nháp. | Tệp JSON chỉ bổ sung vào post.product_pages, không thay toàn bảng. Cần hồ sơ đã duyệt cho bốn UUID. Không dùng hồ sơ giả, không tự mở Flow hoặc dịch vụ có phí. |
| N04–05 · M7-269, M5-208 | Hai đầu thống nhất mã gốc, kiểm mã sai, trang, bài, giới hạn chi và phản hồi bằng mô phỏng. Với `B1/CS/RM/ĐX`, đúng trần chỉ tạo nháp, vượt 1 đồng bị chặn. Kiểm tải video đã duyệt, từ chối tệp thay thế và phản hồi lặp. | Thiếu cùng một tệp hoàn chỉnh qua hai dịch vụ. Cần đối chiếu 200/206, dấu băm, hết hạn, trang thử và kết quả cuối. Chưa xuất bản. |
| GY-M7-013 | Đã xếp lại khai báo T008, cập nhật hai phép đếm từ 336 lên 337, giữ kiểm đủ danh mục có EP-352. | Kiểm lại trên CI cùng bản trước triển khai. |

## Nhật ký kiểm tại máy

- **M3** · `toandeptrai` tiến thẳng 19 commit tới `7763dc871`. Maven 71/71, 221/221 và 149/149 theo ba lượt có lớp trùng. Riêng lượt hai có 44 ca nhà phân phối. Python 12/12, danh sách 660 lớp và 466 migration không báo thiếu. Kiểm V13 tách riêng.
- **M12** · Nền `8fa3695ea` cùng thay đổi tại máy. PostgreSQL và Redis cách ly. MISA và chạy đồng thời 55/55. Năm nhóm về giữ, thu hồi và tệp xưởng 130/130, không bỏ ca. Lượt sau dùng bản biên dịch 13:07.
- **M8** · Nền `b6c60d1d`. Trước sửa V73 đạt 275 bài đơn vị và 208 bài tích hợp. Sau sửa đạt 403 bài đơn vị và 67 bài hợp đồng. Đạt 46/46 bài tích hợp sau sửa, gồm ba ca báo cần người xử lý và chỉ tạo một phản hồi cho M3.
- **M7** · Nền `6fe38351` rồi `756dbcd8` có thay đổi riêng về ghi nhật ký. Kiểm định dạng 10 tệp đạt, hợp đồng 122/122 cả sau ghép, quy tắc 162/162. Tích hợp lần đầu 20/21, lượt mở rộng 79/79, kiểm riêng 2/3, chạy lại nhóm video 22/22 và bốn lượt liên tiếp kiểm riêng đều đạt 3/3. Ca duyệt khi tắt phản hồi và ca ghi cấu hình từng không đạt, chưa đủ bằng chứng kết luận nguyên nhân.
- **M5** · Nền `13c8fd33`, sau đó `f277f88b` chỉ đổi ba tệp tài liệu. Đạt 6 nhóm kiểm API, 34/34 Vitest, kiểm kiểu máy chủ và bài kiểm, ESLint 5 tệp web. Kiểm kiểu 121 tệp web đạt với Playwright đúng phiên bản khóa cài tạm cách ly. Chưa chạy trình duyệt.
- Các lượt có giao nhau, không cộng thành số kịch bản độc lập. Mã sửa ứng dụng còn cục bộ. Cần kiểm độc lập trước khi tác động thật đến khách, tiền, kho hoặc xuất bản.

## Bàn giao

- Đã ghi và đọc lại M3-347, M3-023, M12-206, M8-097, M7-269 và M5-208 ở trạng thái chờ rà soát. M5-208 theo đầu mối Nguyễn Phát Tài. Bộ đối chiếu Project Control đạt lại 33/33.
- Thư mục nội bộ cùng ngày có danh sách và dấu kiểm 43 tệp, cấu hình nháp bốn sản phẩm, CSV 28 nguồn và kịch bản kiểm cặp hỗn hợp. Không đưa dữ liệu chi tiết lên Git.
- Các bước tiếp theo theo [kế hoạch](../ke-hoach/2026-12-17-van-hanh-toan.md). Chưa đủ căn cứ để chuyển sang vận hành.
