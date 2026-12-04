# Việc lớn của Tài để xong hệ thống · 03/12/2026

Gửi Tài · từ Toàn. Lập từ **rà mã thật** trên `gitlab/dev` `73327ac95` (repo bán hàng) và `module5` `f6b49b7f`, cộng **thử AI M4 trực tiếp** trên ginsengfood.vn (22 câu) ngày 03/12. Không dựa Sheet.
Đây là các **việc lớn phải xong** để hệ thống chạy thật. Cách làm em tự quyết. Mỗi việc có "xong khi" là bằng chứng anh sẽ kiểm.
**Em gửi anh ngày dự kiến xong của từng việc trước 17:00 ngày 04/12.** Luật nghiệp vụ mới (giá, khuyến mãi, hạch toán, câu công dụng…) viết vào `docs/quy-tac/` trên nhánh chính để chú Dũng duyệt trước khi code (CLAUDE.md Project Control §9).

**Thứ tự ưu tiên (anh chốt):** 1) M4 bán hàng được · 2) M3 vận chuyển không chặn đặt hàng · 3) M9 MISA bắt đầu có mã · 4) M5 Meta + không mất tin · 5) M6 doanh thu/ROAS.

---

## 1. M4 — AI tư vấn

**Hiện trạng (thử 03/12):** an toàn tốt (bà bầu, trẻ em, lạc đề, xin system prompt, xưng là AI đều đạt). Bán hàng còn yếu:
- Chỉ ra giá khi khách gọi đúng tên món; hỏi "có gì" ra 4 thẻ tĩnh không dấu, không giá.
- Nhu cầu thường (mệt, người già, quà biếu, "đặt 2 hộp", "gặp nhân viên") đều ra cùng một câu "chưa đủ thông tin an toàn… để CSKH hỗ trợ".
- Hỏi đơn hàng ra bảng hạng thành viên; hứa "CSKH sẽ liên hệ" khi khách chưa để số; câu chữ tự mâu thuẫn giữa các lượt.
- Câu trả lời là câu mẫu lặp lại: LLM soạn câu gần như đang tắt trên .99.
- Trong mã: không có công cụ cho tồn kho, phí ship theo địa chỉ, tra đơn trên chat web, voucher; danh sách 19 món viết cứng; trạng thái hội thoại chỉ nằm trong bộ nhớ (mất khi khởi động lại, không xoá); hai đường ống /chat (web) và /turn (Facebook) chép logic an toàn của nhau; production bị chặn cứng, chỉ chạy STAGING; nhiều cờ adapter không có trong compose.

| # | Việc | Xong khi |
|---|---|---|
| M4-A | Khách nêu nhu cầu thường nhận được 2–3 món thật từ danh mục M3 (tên có dấu, giá, ảnh, link, nút giỏ). Chỉ bệnh lý thật (tiểu đường, bầu, trẻ em…) mới chuyển CSKH | 10 câu nhu cầu thường khác nhau trên .99 đều ra món thật |
| M4-B | Danh mục sản phẩm lấy từ M3, không còn danh sách món viết cứng | thêm 1 SKU trên M3 thì AI tư vấn được ngay, không sửa mã (gồm 4 thực phẩm chức năng) |
| M4-C | AI trả lời bằng số thật từ M3/M12: tồn kho, phí ship + thời gian giao theo địa chỉ, tra trạng thái đơn, mã giảm giá/khuyến mãi, giờ phiên Giờ Vàng | hỏi từng loại trên .99 ra số khớp M3 |
| M4-D | Chuyển người thật: mọi lần chuyển CSKH có đường đi thật (hotline hoặc form để lại số); "muốn gặp nhân viên" ra đúng lối; không hứa "CSKH sẽ liên hệ" khi chưa có liên lạc | kịch bản chuyển người chạy đúng trên .99 |
| M4-E | Hiểu đúng ý và nối các lượt: tra đơn ≠ hạng thành viên, "lấy 2 hộp" sau khi hỏi giá ra thẻ số lượng 2, chính sách nhất quán mọi lượt; trạng thái hội thoại lưu bền, có hạn, không mất khi khởi động lại | bộ kịch bản nhiều lượt đạt trên .99, khởi động lại vẫn nhớ |
| M4-F | Web và Facebook dùng chung một logic an toàn (không hai bản chép nhau) | cùng bộ kịch bản cho cả hai kênh ra cùng kết quả |
| M4-G | LLM soạn câu chạy thật trên .99 (không còn câu mẫu lặp), cờ adapter có trong compose, có đường bật production bằng cờ | bằng chứng Claude chạy trên .99; đường production có cờ bật/tắt; verifier cổng Nguy hiểm đạt trước khi mở khách; chú duyệt câu công dụng |
| — | Đặt đơn ngay trong chat | **chờ anh quyết phạm vi**, chưa làm |

## 2. M3 — vận chuyển + thanh toán

**Hiện trạng (mã):** webhook + chống trùng SPX/GHN/VNPAY làm kỹ, gỡ Viettel Post sạch. Nhưng: hãng không báo được phí thì chặn đặt hàng (trả 409, chưa rơi về phí nội bộ theo D-m34-151); SPX chưa có sổ địa chỉ, SPX/GHN còn sandbox; VNPAY chỉ sandbox, chưa hoàn tiền online, chưa tự hỏi lại VNPAY khi mất IPN; SePay tắt cứng trong compose (SePay bỏ 04/12, D-lead-070); vận đơn chỉ tạo bằng nút quản trị.

| # | Việc | Xong khi |
|---|---|---|
| M3-A | Hãng vận chuyển lỗi/không báo phí thì vẫn đặt được hàng với phí nội bộ | giả lập hãng lỗi trên .99, đơn vẫn đặt được, có phí |
| M3-B | SPX và GHN chạy tài khoản thật: sổ địa chỉ SPX, khoá production, URL nhận tin đã đăng ký | một đơn thử tạo vận đơn thật và nhận cập nhật trạng thái từ hãng |
| M3-C | VNPAY cổng thật: tự đối soát khi mất IPN, hoàn tiền online | mất IPN thì đơn vẫn tự khớp; hoàn tiền chạy trên sandbox, rồi production khi VNPAY cấp thông số |
| M3-D | HUỶ 04/12 (D-lead-070): SePay không làm nữa | — |
| M3-E | Đề xuất: vận đơn tự tạo sau khi xác nhận đơn hay quản trị bấm tay | một đoạn đề xuất gửi anh duyệt |

## 3. M9 — kết nối MISA

**Hiện trạng (mã):** chưa có dòng mã MISA nào của Tài sau 16 ngày được giao (mốc cũ 30/11). Mã hiện có (Mạnh, chú Dũng) chỉ có bảng ánh xạ, hàng chờ, lập bút toán và xuất CSV chung; cổng `api` tới MISA AMIS chưa có; .99 chạy chế độ `none`.

| # | Việc | Xong khi |
|---|---|---|
| M9-A | Có tài khoản AMIS thử, ClientID, dữ liệu thử; báo ngày thật từng gói MISA-00…08 | anh nhận bảng ngày + đăng nhập được AMIS thử |
| M9-B | Cổng gửi thật tới MISA AMIS (token, đẩy chứng từ, phân loại lỗi) | đẩy 1 chứng từ thử lên AMIS thử thành công |
| M9-C | Nhận callback từ MISA, chuyển tiếp sang M12, lưu số hoá đơn | callback thử về đúng và M12 nhận được |
| M9-D | Đủ các loại chứng từ (16–17 loại) có ánh xạ và test | mỗi loại có 1 chứng từ thử đẩy đạt |
| M9-E | Tự thử 22 bước trên dữ liệu thử để chị Giang ký nghiệm thu; luật hạch toán chú duyệt trước | biên bản 22 bước + chữ ký chị Giang |

## 4. M5 — Facebook

**Hiện trạng (mã):** phần nhận webhook (kiểm chữ ký), chống trùng, gọi M4, gửi Messenger, trả lời bình luận đều có mã thật (đang ở chế độ thử giới hạn). Nhưng: tin khách có thể mất mà không ai biết (khoá chống trùng commit trước, lỗi giữa chừng chỉ ghi dead-letter, Meta gửi lại bị coi là trùng); bot không đọc đơn M3 khi chat thật; `PRODUCTION_ENABLED` là hằng số `false`; M5 → M6 quy kết vẫn là stub; YouTube mới có OAuth.

| # | Việc | Xong khi |
|---|---|---|
| M5-A | Meta duyệt quyền `pages_messaging` (App Review) | có thư duyệt của Meta |
| M5-B | Không mất tin khách: tin lỗi giữa chừng được chạy lại hoặc báo động, không bị coi là trùng | test giả lập sập giữa chừng → khách vẫn được trả lời hoặc có cảnh báo |
| M5-C | Khách hỏi đơn trên Messenger ra trạng thái thật từ M3 | hỏi trên Messenger thử ra đúng trạng thái đơn |
| M5-D | Bật/tắt production bằng cờ + gói Go/No-go gắn một bản | có cờ, quy trình bật/tắt, gói Go/No-go có mã bản |
| M5-E | M5 gửi tín hiệu quy kết thật sang M6 | M6 nhận được sự kiện từ M5 |
| — | YouTube trả lời bình luận | **chờ anh quyết phạm vi** |

## 5. M6 — đo quảng cáo / ROAS

**Hiện trạng (mã):** chi phí quảng cáo nhập CSV chạy trọn tới dashboard và M9. Doanh thu/ROAS **chưa tính được**: nguồn M3 khoá bằng hằng số, bộ nhận `ORDER_VERIFIED` chưa có route/job, M3 chưa phát sự kiện (phần M3 do Phúc). Web bán hàng chưa gửi sự kiện track. Gửi ra nền tảng quảng cáo luôn bị chặn. M6 không có commit từ 27/11.

| # | Việc | Xong khi |
|---|---|---|
| M6-A | M6 nhận doanh thu verified từ M3 và tính ROAS (Phúc phát sự kiện phía M3; công thức tiền DL-O16 chốt) | dashboard hiện doanh thu + ROAS từ một đơn thử |
| M6-B | Web bán hàng gửi sự kiện track, có nguồn đồng ý (consent) | một lượt xem/đặt trên web hiện trong M6 |
| M6-C | Sửa 10 task M6 Cần sửa còn treo + gói Go/No-go gắn một bản | Sheet cập nhật, gói Go/No-go có mã bản |
| — | Gửi sự kiện ra nền tảng quảng cáo (CAPI) | sau khi A–C xong |
