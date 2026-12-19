# WP-KQCT-PILOT — Hoàn thiện phiếu kết quả chạy thử

Trạng thái CHỜ NGHIỆM THU XƯỞNG · Mức Thường · Sheet M12-161 · Mã `4a64cfe4b`, kiểm `2b1010481` · D-m12-201.

## Brief

[Sóng 2 ngày 19/12](../ra-soat/2026-12-19-song-2-han-lo-va-pilot.md) · Admin `54e3f019c`, máy chủ `4ffffb830`. Đạt 51/51 ca PostgreSQL, 89/89 ca Admin và kiểm kiểu. Đối chiếu cỡ gạo khi trình, lưu và duyệt. Chờ thử thật, chú Dũng chốt phạm vi nhiều cỡ và định mức đại trà. Chưa triển khai.

1. `C:/Projects/ginsengfood-ops-core` · checkout chính `main`.
2. Phiếu hiển thị bối cảnh lệnh, ghi đủ dữ liệu thực và ký theo vai Trưởng ngày, KCS. Có đủ ba kết luận và nối bước duyệt công thức chính thức chỉ khi đủ điều kiện.
3. Giữ vùng riêng KQCT backend/admin-web, đặc tả phiếu và kiểm thử trực tiếp. Phiên chính khoá tệp sau khi nhận danh sách. Ký thật bằng tài khoản xưởng theo biên bản nghiệm thu.
4. Đọc M12-QT-022, `docs/quy-tac/san-xuat-theo-me.md` và đặc tả `pilot-run-result.md`.
5. Kiểm lọc phần thay đổi trong artifacts riêng. Kiểm DB do phiên chính giữ khoá.
6. Nộp bằng chứng dữ liệu theo lệnh, dữ liệu thiếu/thật, phân vai, ba kết luận và đường phê duyệt.
7. Theo `chung/LUAT_SUBAGENT.md` và luật repo.
8. Trả trạng thái, tệp đổi, kiểm chứng, việc còn lại.

## Thực hiện

- Lấy SKU, phiên bản công thức và kg gạo từ lệnh Pilot. Xưởng chọn máy sấy đã dùng từ danh mục thiết bị. Khi gửi ký, phiếu chụp kết quả KCS thành phẩm đã ký của đúng mẻ. Hồ sơ lưu nguyên liệu thực dùng, số gói đạt, hao hụt và cảm quan. [Đặc tả phiếu](C:/Projects/ginsengfood-ops-core/docs/operational-forms-rebuild-spec/forms/pilot-run-result.md)
- Giữ ba kết luận và hai vai ký. PostgreSQL kiểm đạt ca chọn máy, chụp kết quả KCS khi gửi ký, kiểm quyền hai vai và chặn phát hành Pilot khi thiếu phiếu đã ký. Bộ tích hợp 11/11 trên `2b1010481`. Unit 87/87, frontend 40/40, nạp seed hai lượt và kiểm seed PostgreSQL đều đạt.
- Xưởng nhập số liệu thật. Trưởng ngày và KCS ký phiếu của mẻ. Hồ sơ đạt được trình chú Dũng duyệt định mức và phiên bản công thức đại trà.
