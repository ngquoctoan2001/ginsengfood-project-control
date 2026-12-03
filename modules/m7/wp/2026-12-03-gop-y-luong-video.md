# M7 — Góp ý của Toàn cho luồng tạo video (03/12)

Ngày 03/12/2026 · phiên m7. Quyết định gốc: D-m7-207 tới D-m7-211 trong [QUYET_DINH.md](../QUYET_DINH.md). Bốn mục 1, 3, 4, 5 sửa cho **cả Muse và Flow**, vì phần đó dùng chung. Riêng mục 2 (hình mờ) chỉ sửa Flow.

## Những gì thấy trên video Flow SV-20261203-002

- **Hình mờ ✦ bị chồng đôi** ở cảnh 1 ngay từ giây 0. Cảnh 1 phải chạy 3 lần (job), và lần 2, lần 3 dùng lại dự án Flow của lần lỗi trước. Cảnh 5, 7, 9 cũng bị chồng: các cảnh 2–9 dùng chung một dự án Flow, trong đó danh sách ảnh dồn tới 8 mục cùng tên "attach-1.png" lẫn video đã tạo. Nghĩa là khung đầu đưa vào Flow không phải khung hình Codex sạch, mà là ảnh hay video đã có hình mờ.
- **Chữ trên video** gồm hai loại: phụ đề karaoke (chữ vàng), và các hộp chữ trên hình như tên sản phẩm "(MẪU)" và tên công ty "(MẪU)".
- **Tô cháo** là tô canh lớn trang trí hoa văn, to gần bằng nửa người ngồi, quá to so với một gói cháo pha.
- **Cảnh chỉ có sản phẩm:** là ảnh hộp trên nền trắng, mờ dần, không đúng khổ 9:16.

## Năm việc

| Việc | Nội dung | Phạm vi | Phần mã chính |
|---|---|---|---|
| C41 | Bật/tắt **phụ đề** và **chữ trên hình** khi tạo video; mặc định đặt ở Cấu hình, hiện TẮT cả hai | Muse + Flow (bước RENDER dùng chung) | Render worker, hồ sơ video ngắn, cài đặt, màn tạo video |
| C42 | Flow: mỗi lần tạo đoạn đầu (lần đầu, thử lại, làm lại) mở **dự án Flow mới**; tải khung hình M7 với tên riêng, chỉ chọn đúng ảnh đó; không bao giờ lấy video hay khung có hình mờ làm đầu vào | Chỉ Flow | Adapter Flow ở worker |
| C43 | **Cỡ tô cháo thật:** ghi ở hồ sơ sản phẩm (sửa trên giao diện), đưa vào lời nhắc và mục kiểm. **Shot chỉ có sản phẩm:** Codex tạo ảnh 9:16 dàn cảnh có sản phẩm (dùng ảnh bao bì thật làm tham chiếu), ví dụ tô cháo bày trên bàn, gói cháo giữa đồ trang trí, cả nhà đang ăn; rồi dựng chuyển động nhẹ từ ảnh đó. Bỏ cách dùng ảnh sản phẩm trơn | Muse + Flow | Lời nhắc kịch bản và khung hình, bước KEYFRAME, `PhotoShots`, still motion |
| C44 | **Bối cảnh theo kịch bản:** Claude ghi bối cảnh từng cảnh (ở đâu, như thế nào); mỗi video có bước Codex tạo ảnh bối cảnh, dùng làm ảnh tham chiếu cho khung hình và clip (Muse kit, Flow thành phần); không tự lấy ảnh bếp hay căn tin có sẵn | Muse + Flow | Lời nhắc kịch bản, kế hoạch lượt Studio (bước mới), bộ ảnh tham chiếu |
| C45 | **Tạo hàng loạt bằng AI:** "Tạo hàng loạt" nhân vật gọi Claude sinh 6–12 đặc tả mới, không trùng nhân vật đã có (đối chiếu cả thư viện); người xem hay sửa rồi Codex tạo bộ ảnh. **Thư viện bối cảnh** (quang cảnh, nhà máy, bếp…) có tạo một và tạo hàng loạt y như nhân vật | Thư viện (dùng chung) | Tạo nhân vật (`CharacterGeneration*`), màn `thu-vien/nhan-vat/moi`, thư viện bối cảnh mới |

## Thứ tự chạy (phiên .63, mỗi phiên một vùng tệp)

1. **Đợt 1, chạy ngay, song song:**
   - C42 (phiên `FLOW-TAOMOI`): chỉ adapter Flow.
   - C41 (phiên `CHU-TREN-HINH`): render, video ngắn, cài đặt.

   Hai vùng tệp không chồng nhau.
2. **Đợt 2:**
   - C45 (`TAO-HANG-LOAT`): thư viện.
   - C43 (`HINH-SANPHAM`): lời nhắc và khung hình.

   Hai việc này khác vùng tệp, chạy song song được.
3. **Đợt 3:** C44 (`BOI-CANH`). Việc này dùng bộ tạo ảnh bối cảnh của C45 và đụng cùng lời nhắc kịch bản với C43, nên chạy sau.
4. Mỗi đợt xong thì phiên m7 máy Lead làm tiếp:
   - Đọc diff.
   - Cài gói worker.
   - Lên bản api/web .63.
   - Chạy thử một video thật (Flow 360p) để Toàn xem.

## Lưu ý

- **Câu bắt buộc và nhãn AI** không nằm trong lựa chọn ẩn/hiện của C41, vì đó là luật. Muốn ẩn thì phải hỏi chú Dũng.
- **Cỡ tô cháo mặc định** khi chưa có số đo: 1 gói pha ra khoảng một chén ăn cơm lớn, miệng chén 12–14 cm, cầm gọn trong hai bàn tay. Toàn sửa được trên giao diện hồ sơ sản phẩm.
- **Hạn mức tuần tài khoản Claude ở .63 đang cao,** nên mỗi phiên làm gọn và không chạy bộ test đủ.
