# M12-230 · Mở đúng trang M1 và M2 từ Word

**21/12/2026 · Chờ review** · Nguyễn Quốc Toàn · [D-m12-245](../QUYET_DINH.md) · A5 loại 2, liên quan đăng nhập. Phạm vi là trang quản trị Ops. Chưa triển khai hoặc nghiệm thu.

## Lỗi và cách sửa

Khi chưa nhận được dấu phiên, trang quản trị chuyển sang `/login` và bỏ đường dẫn gốc. Đã kiểm trên máy thử với 21 địa chỉ khác nhau trong phiếu M1. Cả 21 trả HTTP 307 không có `returnTo`. Khi trình duyệt đã đăng nhập mà nhận đường dẫn đăng nhập, mã cũ chuyển thẳng sang `/admin` rồi Dashboard. Chưa ghi nhận trực tiếp cách Word chuyển link trên máy người dùng.

Tại `main` của ops-core, từ `4c79a467b` đến `ee8989f3a`, đã sửa `apps/admin-web/proxy.ts` và `apps/admin-web/src/lib/auth/return-route.ts`. Bước mở trang và bước xử lý phiên hết hạn dùng chung cách tạo đường dẫn đăng nhập. Giữ đường dẫn, tham số và phần đánh dấu trình duyệt chuyển sang. Chỉ nhận đích nội bộ hợp lệ dưới `/admin`. Không chuyển tiếp nội dung POST vào chứng từ. Giữ kiểm phiên, quyền và đổi mật khẩu bắt buộc. Không đổi Word, API, dữ liệu, migration, seed hoặc cờ.

Căn cứ gồm yêu cầu của Nguyễn Quốc Toàn, mục SCR-LOGIN ở `docs/software-specs/ui/03_SCREEN_CATALOG.md`, mục 2 của `docs/software-specs/api/04_API_ERROR_CODE_SPEC.md` về 401 và [WP31](M12-WP30-33-gop-y-20-11.md) về phiên hết hạn.

## Kiểm trên máy

- 18 ca ban đầu trong `tests/frontend/admin-web/integration/lib-api/proxy-admin-return.test.ts` thất bại với mã cũ. Sau sửa và thêm hai ca đối chứng, đạt 236/236 ca trong 18 tệp Vitest. Đã kiểm cả mật khẩu, mã email, đường dẫn không hợp lệ và đổi mật khẩu bắt buộc.
- Đạt `typecheck`, `typecheck:tests`, ESLint hai tệp mã nguồn và `build` của Admin. Đã đối chiếu từng địa chỉ với danh sách trang của bản dựng và dọn riêng đầu ra build.
- Mô phỏng với NextRequest và hàm chọn trang sau xác minh. M1 có 80 lượt liên kết, 21 địa chỉ khác nhau. M2 có 74 lượt, 36 địa chỉ khác nhau. Hai phiếu có chung 5 địa chỉ. Cả 52 đích đều khớp trong bốn tình huống bên dưới. Chưa kiểm dữ liệu từng hồ sơ trong phiên đăng nhập thật.

## Kiểm chéo trên máy thử sau khi được phép triển khai

| Tình huống | Kết quả cần thấy |
| --- | --- |
| Có phiên, mở Nguồn sâm ở M1 hoặc phiếu sấy ở M2 | Mở đúng hồ sơ theo quyền. |
| Chưa có phiên, mở Xuất 08 hoặc Truy ngược | Đăng nhập xong phải đúng chứng từ hoặc sơ đồ truy xuất, giữ mã và bộ lọc. |
| Word kiểm tra link trước, trình duyệt có phiên nhận đường dẫn đăng nhập | Mở đúng đích. Không rơi về Dashboard. |
| Phiên hết khi đang xem một phiếu | Đăng nhập lại thấy đúng phiếu, không gửi lại thao tác ghi. |

Kiểm thêm tài khoản thiếu quyền và trường hợp buộc đổi mật khẩu. Người kiểm chéo xác nhận trên bản được duyệt. Đã đọc lại Sheet ở trạng thái Chờ review, nhật ký tuần `943663f3c`.
