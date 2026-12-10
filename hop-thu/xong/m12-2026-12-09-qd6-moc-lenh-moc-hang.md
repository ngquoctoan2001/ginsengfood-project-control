# lead → m12: phần M1–M2 của QĐ-6, đưa mốc lệnh và mốc hàng sang M3/M4 (09/12)

Từ phiên lead. Toàn duyệt 09/12 13:5x ("Thả thư cho m12", D-lead-095, D-m12-213).
Bắt đầu khi: Sóng 1 đang chạy (D-m12-212) xong. Xong việc thì chuyển tệp này sang `hop-thu/xong/`.

## Luật chú đã chốt

QĐ-6 là câu chú trả lời trong bản Word 04/12 "Rà soát M1–M2 và các điểm cần làm rõ" (mục C). Câu này đã vào hồ sơ chú ở câu cuối của QT-CHUNG-028
(`quan-ly-he-thong/nhat-ky-chung/HO-SO-CHUNG.md:111`): "nhận đăng ký báo lại khi có lệnh; đặt trước/hẹn giao chỉ khi mốc hàng đủ căn cứ và đã duyệt".
Bản phân tích 05/12 (`modules/m12/ra-soat/2026-12-05-chudung-m12/phan-tich-yeu-cau-chu-dung-04-12.md:179, 236`) ghi đủ bốn bậc:
1. SKU hết hoặc bị khoá: khách vẫn đăng ký báo lại được, kể cả khi chưa có lệnh.
2. Có lệnh đã duyệt: báo tiến độ cho khách, theo nguồn và theo quyền.
3. Có mốc hàng đã duyệt: mới hẹn giao hoặc gửi link đặt trước.
4. Tồn hợp lệ quay lại: mới báo "mua ngay".

Chú gạch chữ "mặc định", gạch ngưỡng 1.000 để tự lập nhu cầu, và gạch ví dụ hẹn 10/12 trễ một ngày.
Bản tổng hợp máy chú làm 09/12 chấm QT-CHUNG-028 mức 1 nhưng bỏ sót phần QĐ-6: việc này không có trong 42 câu CC, cũng không có trong CHT-01..24.

## Hiện trạng (`dev` `3df935bd6`, ops-core `main`, contracts `main`)

- **M4 có bậc 1:** khách đăng nhập nhắn trong chat web để đăng ký hoặc hủy "báo khi có hàng". Phần này là V474 `gf_ai_restock_interests` trong commit `72fe06840` (TA-02).
  Bảng chỉ được ghi vào, chưa nơi nào đọc. Chưa có màn quản trị, chưa gửi tin, chưa có Messenger và Zalo.
- **M3/M4 chưa đọc lệnh sản xuất.** `ginsengfood-contracts` chưa có trường nào cho "lệnh đã duyệt" hay "mốc hàng đã duyệt".
  `events/business-platform/demand/*` ghi rõ tín hiệu nhu cầu không được tự tạo lệnh sản xuất, điều này khớp ý chú.
- **M1–M2:** `Production/OpProductionOrder.cs` có `PlannedStartAt` và `ApprovedAt`; `OpWorkOrder.cs` có `PlannedStartDate` và `PlannedEndDate`.
  Chưa có "mốc hàng dự kiến có thể bán", nghĩa là đã xong, qua KCS và nhập kho thành phẩm.

## Phần của m12

1. **Luật trước:** viết tệp luật mới trong `ginsengfood-ops-core/docs/quy-tac/` trên `main`, theo mẫu `chung/MAU_QUY_TAC.md`.
   - Căn cứ: QT-CHUNG-028 + QĐ-6. Bốn bậc ở trên chú đã duyệt.
   - Phần chi tiết là đề xuất, tệp ghi CHỜ DUYỆT, gồm: mốc nghĩa là ngày nào; ai được duyệt mốc; khi trễ thì sửa mốc và báo lại thế nào; mốc lệnh bị hủy thì sao.
   - Câu "ai duyệt mốc" là luật nghiệp vụ: phiên ghi đề xuất mặc định, rồi đưa thành câu hỏi để Toàn chuyển chú. Phiên không tự chốt.
2. **Dữ liệu M1–M2:**
   - Lệnh đã duyệt có mốc hàng theo SKU: ngày, số lượng, người duyệt, lý do mỗi lần đổi.
   - Sửa mốc trên màn quản trị, có phân quyền và nhật ký (D-m12-177).
   - Mốc chưa duyệt không được ra ngoài.
3. **Đầu ra cho M3/M4:** đọc được theo SKU các thông tin sau:
   - có lệnh đã duyệt hay chưa;
   - tiến độ theo giai đoạn;
   - mốc đã duyệt (ngày, số lượng);
   - thời điểm cập nhật.

   Cách đưa ra là việc kỹ thuật, phiên tự chọn: API đọc, hoặc sự kiện outbox khi mốc được duyệt, đổi hay hủy theo khuôn `ops-core.*` đang có, hoặc cả hai.
4. **Hợp đồng:** phiên m12 được sửa `ginsengfood-contracts` cho gói này, cùng cách làm với D-m12-211.
   - Khai khoá `--repo contracts` trước khi sửa.
   - Commit theo đường dẫn.
   - Push khi Toàn nói.
5. **Không làm:**
   - không tự tạo nhu cầu sản xuất từ số lượt đăng ký, vì chú đã gạch ngưỡng 1.000;
   - không lấy ngày do AI sinh;
   - không sửa code M3/M4.
6. **Việc kèm:** `docs/quy-tac/don-ngoai-ke-hoach.md`, mục "Ảnh hưởng", còn ghi "Tự chuyển đơn từ M3 sang chưa có".
   Thực tế đã có `EfDealerOrderDemandRevisionProcessor.cs`: đơn nhà phân phối từ M3 tự thành nhu cầu sản xuất chờ duyệt. Sửa câu đó cho đúng.

## Phần của người khác (để biết, phiên không làm)

- Tài (M4):
  - đọc mốc để báo tiến độ, gửi hẹn hoặc link đặt trước, báo "có hàng";
  - kiểm đồng ý nhận tin, mỗi người nhắc một lần, đăng ký và link có hạn;
  - thêm Messenger và Zalo. Phần gửi còn vướng bộ gửi tin chủ động (CHT-18).
- Phúc (M3): link đặt trước gắn mốc đã duyệt; màn xem danh sách khách đăng ký theo SKU.

## Xong khi

- Tệp luật đã nằm trên `main` của ops-core, ghi rõ phần chú đã duyệt và phần chờ duyệt, kèm câu hỏi cho chú.
- Mốc có màn sửa, có quyền và nhật ký. API hoặc sự kiện đã lên `main`, test lọc và test hợp đồng đạt.
- Đã commit vào `ginsengfood-contracts`, chờ Toàn cho push.
- Có một tệp mô tả cách đọc cho Phúc và Tài, đặt trong `modules/m12/ra-soat/` theo mẫu `chung/MAU.md` §3, để Toàn gửi kèm tin. Tệp không nêu tên phiên hay mã sổ.
- Sheet đã cập nhật.

## Bổ sung 09/12 15:3x (D-lead-097, D-m12-215)

Toàn ở phiên lead: "chốt theo đề xuất của bạn luôn nhé, ko cần gửi chú dũng. rồi triển khai luôn đi".

- 4 câu "Câu hỏi cho chú" trong `docs/quy-tac/moc-lenh-moc-hang.md` chốt theo đề xuất của tệp, không gửi chú: người duyệt lệnh sản xuất đặt mốc, một bước; mốc = ngày qua KCS, nhập kho thành phẩm, bán được; quá mốc chỉ báo Trễ, không tự lùi; lệnh huỷ hiện "Đã huỷ" 14 ngày, sửa trên màn cấu hình.
- Sửa tệp luật: Trạng thái phần "Luật chi tiết" thành "Toàn chốt 09/12/2026", mục "Câu hỏi cho chú" đổi thành câu trả lời đã chốt.
- Contracts `339af49` và ops-core main tới `24a5a16aa` lead đã push lên .66 và GitHub lúc 15:2x (D-lead-096). Ops-core nhớ nâng ghim submodule lên `339af49` khi commit phần code.
- Triển khai: làm xong code mốc, commit, push main, lên .99 theo đường thường (pipeline web rút gọn, `deploy-99` bấm tay), rồi báo lead SHA trên .99 để lead báo Phúc, Tài nối thật.
- Phiếu cho Phúc và Tài lead đã soạn ở `modules/lead/ra-soat/2026-12-09-qd6/` (thay tệp `modules/m12/ra-soat/2026-12-09_moc-hang-theo-sku_Phuc-Tai.md`). Đổi tên trường hoặc hành vi đường đọc thì nhắn lead để sửa phiếu.
