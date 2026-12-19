# WP-NSX-TEM-QR — Ngày sản xuất theo mốc hoàn tất

Trạng thái CHỜ NGHIỆM THU XƯỞNG · Mức Thường · Sheet M12-159 · Mã `4a64cfe4b`, `2b1010481` · D-m12-199.

## Brief

1. `C:/Projects/ginsengfood-ops-core` · checkout chính `main`.
2. Tem và QR cùng dùng ngày thực tế hoàn tất đóng gói cấp 1 của cháo gói theo giờ Việt Nam. Kiểm ca qua nửa đêm, thiếu mốc, in lại và đọc lịch sử.
3. Giữ phần nguồn NSX, đóng gói/in tem và kiểm thử trực tiếp liên quan. Phiên chính khoá tệp sau khi nhận danh sách. API OpenAPI sinh lại tập trung.
4. Đọc `docs/quy-tac/ngay-san-xuat.md`, luật đóng gói, hồ sơ tem và các bước đóng gói cấp 1.
5. Kiểm lọc phần thay đổi trong artifacts riêng. Kiểm DB chỉ trên lab do phiên chính giữ khoá.
6. Nộp mốc nghiệp vụ lấy từ đâu, đường dẫn, kết quả kiểm và tình huống lịch sử.
7. Theo `chung/LUAT_SUBAGENT.md` và luật repo.
8. Trả trạng thái, tệp đổi, kiểm chứng, việc còn lại.

## Thực hiện

- 19/12 · [Sóng 2](../ra-soat/2026-12-19-song-2-han-lo-va-pilot.md) `5be4ee554` đạt 21/21 ca PostgreSQL. H1–H6, chốt hạn theo ngày Việt Nam, giữ hết hoặc một phần qua nửa đêm, lệnh in lại, thẻ xưởng, cảnh báo và giữ cả đơn V1. Chờ đối chiếu tem thật, ngoại lệ lịch sử và đồng bộ M3. Chưa triển khai.

- Lệnh hoàn tất PACKET lưu giờ thực tế. Hồ sơ FRM-18/19 lưu NSX/HSD cùng nguồn dùng cho tem. Lượt quét ưu tiên cặp ngày của chứng từ tem đã in gắn với đúng QR, kể cả khi bản chiếu còn dữ liệu cũ. [Luật NSX](C:/Projects/ginsengfood-ops-core/docs/quy-tac/ngay-san-xuat.md)
- Kiểm PostgreSQL đã qua ca 07/12 → 08/12, chặn lệnh chưa hoàn tất, nháp lập trước khi ghi giờ và tem lịch sử. Lượt tích hợp qua 11/11 ca. Ca API có chỉ mục cũ lệch ngày đã qua trên `2b1010481`. Unit lọc 46/46.
- Khi đối soát vận hành, xưởng và KCS xác nhận giờ kết thúc và tem thật. Lệnh in đã xếp hàng trước bản này giữ nội dung khi xếp hàng. QR lịch sử thiếu chứng từ tem giữ ngày đã công khai để đối soát. HSD ở cổng tồn/bán nằm ở nguồn riêng.
