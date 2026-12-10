# Trả lời Tài: Open API AMIS đang trỏ SSAVIGROUP · 09/12/2026 (Toàn gửi)

Tài gửi Toàn bản nháp tin hỏi chị Giang (Open API gắn bộ nào; lấy mã riêng cho bộ testing mà không bấm Thay đổi). Toàn nhờ phiên m9 xem AMIS bằng
hồ sơ Chrome của Toàn (chỉ xem, không đổi gì, không chép mã) lúc 12:4x:

- Đang ở bộ "testing: data sync from internal apps system", Thiết lập → Kết nối ứng dụng → API Kết nối → Open API "Đã cấu hình".
- Chi tiết Open API: bật "Cho phép đẩy dữ liệu từ phần mềm khác qua kết nối API lên AMIS Kế toán"; **"Chọn dữ liệu kết nối: SSAVIGROUP"** (có nút Thay đổi riêng
  trong khung này, khác nút Thay đổi của dòng "Dữ liệu đồng bộ với các ứng dụng AMIS" trên đầu trang); "Mã kết nối của công ty" một mã (nút Sao chép, Sinh mã mới);
  "Ứng dụng đang kết nối (1)": một ứng dụng tên SSAVIGROUP, bật "Đang kết nối".
- Không phải M1–M2: ops-core chưa có `org_company_code` thật (`docs/evidence/misa/misa-production-readiness.md`: MISSING / OWNER_REQUIRED). M9 trên `dev` để cổng `none`.
- Theo hướng dẫn MISA (helpact "Kết nối với các ứng dụng khác qua API"): bộ nhận dữ liệu API chọn ở bước "Chọn dữ liệu kết nối". Suy ra: dùng mã hiện tại thì chứng từ vào SSAVIGROUP;
  đổi sang testing thì ứng dụng đang nối kia chắc cũng đẩy sang testing (chưa kiểm với MISA).

---

**Tin Toàn gửi Tài:**

Anh vô AMIS coi rồi nè em. Open API đang đẩy vô bộ SSAVIGROUP chứ hông phải testing, và đang có một ứng dụng tên SSAVIGROUP nối vô (không phải M1–M2, bên anh chưa nối thật lần nào). Nên mã kết nối hiện tại em chưa xài gửi gì hết nha, gửi là vô sổ thật.

Muốn thử trên testing thì phải đổi chỗ "Chọn dữ liệu kết nối" trong khung Open API sang bộ testing. Mà đổi thì ứng dụng đang nối kia chắc cũng bị chuyển theo, nên em sửa tin hỏi chị Giang hai câu: ứng dụng đó là phần mềm gì, còn xài hông; và trong lúc thử đổi qua testing được hông. Chị Giang ok thì em đổi, đừng bấm Sinh mã mới. Tin sửa anh để dưới cho em.

---

**Tin gợi ý Tài gửi chị Giang (thay bản nháp cũ):**

Dạ chị Giang ơi, em Tài bên phần mềm. Em đang làm phần kết nối M9 với AMIS Kế toán, chỉ thử trên bộ testing: data sync from internal apps system. Em với anh Toàn coi thì Open API hiện đang đẩy dữ liệu vô bộ SSAVIGROUP, và đang có một ứng dụng tên SSAVIGROUP kết nối. Em nhờ chị:

1. Ứng dụng SSAVIGROUP đang kết nối Open API là phần mềm nào, còn dùng không ạ?
2. Trong thời gian thử, em đổi "Chọn dữ liệu kết nối" của Open API sang bộ testing được không ạ? Em không bấm Sinh mã mới và không đụng nút Thay đổi trên đầu trang (phần đồng bộ với Tiền lương).

Bên em chưa gửi gì lên AMIS và chưa đổi thiết lập nào. Mã kết nối chị gửi thẳng anh Phúc cất giúp, đừng gửi trong nhóm nha chị. Em cảm ơn chị.

---

## Lượt 2 · 09/12 chiều: Tài hỏi chọn hướng (m9.15)

Tài bấm Thay đổi trong khung Open API, tới bước xác nhận AMIS báo: đổi bộ dữ liệu thì đổi luôn mã kết nối, ứng dụng đang nối phải nối lại bằng mã mới;
đổi về SSAVIGROUP cũng ra mã khác. Tài bấm Hủy. Chị Giang đồng ý cho đổi nhưng chưa nói ứng dụng kia là gì. Tài xin chọn: (1) đổi sang testing, để nguyên;
(2) đổi trong lúc thử rồi đổi về, người quản ứng dụng nối lại; (3) không đụng, hỏi hỗ trợ MISA.

Phiên m9 kiểm thêm (chỉ xem, hồ sơ Chrome của Toàn): sổ Project Control, hồ sơ chú, ops-core không ghi ai nối Open API; M1–M2 chưa có mã công ty thật,
M9 để cổng `none`. Khung Open API chỉ hiện tên "SSAVIGROUP", không biểu tượng, không thông tin thêm. Nhật ký truy cập bộ testing từ 01/01/2026 không có dòng nào chứa "API" hay "kết nối".

Đề xuất A (hướng 1): ứng dụng kia mất kết nối ở cả hướng 1 và 2 (đổi đi hay đổi về đều ra mã mới), nên hướng 2 chỉ thêm một lần đứt nữa.
Hướng 3 nhiều khả năng MISA trả lời giống (một mã cho công ty, một bộ nhận dữ liệu), chỉ chậm thêm.

**Tin Toàn gửi Tài (nếu chọn A):**

Ứng dụng đó bên anh hông có nối, M1–M2 với M9 chưa nối thật lần nào, sổ bên anh cũng hông ghi ai nối hết. Chị Giang ok rồi thì em đi hướng 1 nha: đổi qua testing, thử xong để nguyên. Mã mới em nhờ chị Giang đưa thẳng Phúc cất. Đổi xong em nhắn một câu trong nhóm MISA là Open API đã chuyển qua bộ testing, ai có phần mềm nào bị rớt kết nối thì báo em. Sinh mã mới thì vẫn đừng bấm nghen.

## Lượt 3 (09/12 14:55): MISA dặn làm luân phiên (D-m9-010)

Toàn hỏi kỹ thuật MISA: trên AMIS có 3 bộ DONGNAM_AUTO, SSAVIGROUP, testing (Toàn tạo). Open API chỉ trỏ một trong hai bộ SSAVIGROUP / testing. Muốn nối bộ testing thì sao lưu SSAVIGROUP trước, kế toán tạm không dùng SSAVIGROUP trong lúc nối; nối xong hoặc kế toán cần thì mở lại. Tin "thử xong để nguyên" ở lượt 2 bỏ, thay bằng tin dưới.

Hệ quả cho MISA-08: chỉ thử trên testing trong khung kế toán đã nhường; mỗi vòng đổi bộ là mã mới, Phúc phải thay mã trong kho bí mật mỗi lần.

**Tin Toàn gửi Tài:**

Tài ơi, anh mới hỏi bên kỹ thuật MISA rồi nè. Trên MISA mình đang có 3 bộ dữ liệu: DONGNAM_AUTO, SSAVIGROUP với bộ test anh tạo. Open API chỉ trỏ được 1 trong 2 bộ SSAVIGROUP hoặc test, nên mình làm luân phiên nha:
1. Trước khi chuyển qua test, em sao lưu SSAVIGROUP trước đã, sao lưu xong mới đổi. Cái này quan trọng nghen, để lỡ có sự cố còn lấy lại được.
2. Em báo vô nhóm chung cho chị Giang với chị Lan là tụi mình tạm tắt SSAVIGROUP, trong lúc đó hai chị đừng xài, khi nào cần thì nhắn em bật lại.
3. Nối xong, hoặc kế toán alo cần làm, thì em chuyển Open API về lại SSAVIGROUP rồi báo nhóm là hai chị xài lại được.
Mỗi lần đổi là ra mã mới, em nhờ chị Giang đưa thẳng Phúc cất như cũ. DONGNAM_AUTO thì hông đụng, nút Sinh mã mới vẫn đừng bấm nha.

**Tin gợi ý Tài báo nhóm chung (Tài điền giờ):**

Dạ em chào chị Giang, chị Lan. Em cần chuyển Open API của MISA qua bộ dữ liệu test để nối phần mềm công ty. Bên kỹ thuật MISA dặn trong lúc đó mình tạm hông xài SSAVIGROUP, nên em đã sao lưu SSAVIGROUP rồi mới chuyển. Từ <giờ> tới khi em báo lại, hai chị tạm đừng nhập trên SSAVIGROUP nha. Khi nào cần làm sổ thì chị nhắn em, em mở lại liền.

## Lượt 4 (09/12 15:40): gác nối MISA (D-m9-011)

Toàn hỏi chị Giang tắt SSAVIGROUP được không: chưa được, chị đang làm báo cáo cho công ty, đợi vài bữa. Tin luân phiên ở lượt 3 để dành, gửi khi chị Giang báo nhường. Trong lúc chờ Tài làm phần không cần nối thật: nộp ClientID, PR MISA-01 vào `dev`, MISA-02…07 thử bằng WireMock/giả lập.

**Tin Toàn gửi nhóm Zalo chung:**

Dạ em báo cả nhóm: chị Giang đang làm báo cáo cho công ty nên mấy bữa nay chưa tắt SSAVIGROUP được, mình gác lại vụ nối MISA nha, hiện giờ chưa nối được, chưa đổi gì hết.
Tài cứ làm trước mấy phần hông cần nối thật: nộp ClientID, đưa phần cổng MISA em làm rồi lên cho anh rà, mấy phần chứng từ thì chạy thử bằng giả lập trước. Khi nào nối được thì mình làm tiếp, hông ngồi chờ.
Chị Giang làm báo cáo xong thì nhắn tụi em một tiếng nha chị.
