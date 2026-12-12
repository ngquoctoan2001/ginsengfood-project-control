# Rà nhánh chú Dũng: tạo video từ một câu lệnh (12/12/2026)

Nhánh `chudung/m7-11122026-tao-video-tu-mot-cau-lenh-tu-dang-va-quang-cao`, một commit `7a5d2489`, 77 tệp. Yêu cầu của chú (11/12 15:16, M7-QT-006, GY-M7-005): M7 tạo video chỉ từ một câu lệnh, tự viết mô tả, tự đăng, chạy quảng cáo; QĐ-31 A (một lần bấm duyệt trước khi đăng, quảng cáo trong trần), QĐ-28 A (link trang sản phẩm ginsengfood.vn), QĐ-33 B.

## Trước và sau

| Hạng mục | Trước (main `8febe392`) | Sau (nhánh chú) |
|---|---|---|
| Điểm bắt đầu | brief 12 ô | một câu + SKU + kênh + link + (ngân sách); loại `PRODUCT_INTRO`, CTA đầu tiên, thời lượng tự điền bằng luật cứng, không dùng Claude |
| Kịch bản | AI sinh, người chọn phiên bản | AI sinh bằng đường cũ; người bấm một nút dựng, lấy bản mới nhất |
| Bài đăng | gói xuất (caption), người đăng tay | tiêu đề = chính câu nhập (cắt 100 ký tự); mô tả = caption AI + link + câu miễn trừ; hashtag cố định `#Ginsengfood` + `#SKU`; không sửa được trong màn này |
| Guard | chấm kịch bản | chấm thêm bài đăng + luật hình dạng (câu miễn trừ, chỉ link ginsengfood.vn) |
| Đăng, quảng cáo | không có (DL-043 đăng tay) | hàng chờ gửi M5 (`PUBLISH`, `AD_LAUNCH`), adapter `mock` mặc định; M7 vẫn không gọi Meta, YouTube |
| Duyệt | QA video một bước | QA video + người duyệt bấm duyệt bài (`GH_APPROVER`) |
| Trần ngân sách | không có | hai trần ở cài đặt, mặc định 0 = từ chối quảng cáo |
| Dữ liệu, API | 89 bảng, 319 EP | +2 bảng, +7 EP (EP-335…341, EP-341 tắt mặc định) |

## Điểm đã nêu với Toàn và việc đã làm

1. Công tắc `require_approval` không nhạy cảm, `M7_ADMIN` tắt được bước duyệt: ĐÃ BỎ (kèm đường tự duyệt SYSTEM), `83effea8`.
2. Trần ngân sách chỉ kiểm lúc tạo: ĐÃ kiểm lại lúc duyệt, `83effea8`.
3. Hai bài T078 đỏ có sẵn (do cột `video_adapter_kind` của WP56): ĐÃ sửa, `048491c6`.
4. DL-O88 → DL-457; DL-043 còn cho video ngoài luồng; FR-SHV-014 hết BLOCKED-DEC; SCR-79; nhãn T262 → T263: `5521b0c2`.
5. Không làm, có lý do: đợi bài `PUBLISHED` rồi mới gửi quảng cáo, huỷ quảng cáo khi bài lỗi (M5 giữ quảng cáo ở `DRAFT`, hợp đồng không có đường huỷ).
6. Chờ người khác: sáu điểm lệch hợp đồng với M5 (C67); câu hỏi cho chú (C68); danh sách kênh từ M5 (C69); bật loại `PRODUCT_INTRO`, `GUARD_RULES` bản mới, ngưỡng thời lượng 91–240 giây (C70).

## M5 (nhánh chú `chudung/m5-11122026-dang-bai-hen-gio-quang-cao-tu-cam`, chưa gộp)

Có EP-76 (danh sách kênh), EP-77 (nhận yêu cầu đăng), EP-78 (nhận yêu cầu quảng cáo, kế hoạch `DRAFT`). Đường dẫn khớp adapter M7. Chưa nối được: M7 chưa có token gọi M5 (vai máy `M7_SERVICE`), M5 không tải được video (`/content` chỉ người dùng M7), câu miễn trừ khác chữ nên M5 trả 422, M5 đòi duyệt thêm lần nữa.

## Chưa kiểm

Không chạy web, StudioWorker, CI .66; chưa dựng video thật từ đầu tới cuối; chưa đọc `PostgresSentenceVideoStore` (SQL) và mã nhận bên M5 (`m7-inbound.controller.ts`) mà chỉ đọc tài liệu mô tả.
