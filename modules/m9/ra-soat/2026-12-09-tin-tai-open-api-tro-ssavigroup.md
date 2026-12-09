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
