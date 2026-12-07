# Dữ kiện M1–M2 cho báo cáo tuần 30/11–05/12/2026 (phiên m12, 05/12 15:32)

Nguồn: git ops-core `origin/main` = `gitlab/main` = `18951121a` (05/12 15:21), nhật ký `modules/m12/nhat-ky/2026-11-30…12-05`,
[TRANG_THAI](../TRANG_THAI.md), [SAN_SANG](../SAN_SANG.md), kế hoạch `docs/plans/2026-12-05-theo-doi-yeu-cau-chu-dung.md` trong ops-core,
[trả lời Phúc 23 câu](2026-12-05-tra-loi-phuc-23-cau-noi-kho.md). Sheet chưa đọc. Số lượt lên .99 đếm theo tệp PHIEN_BAN trên .99 (đọc 05/12 15:4x).

**Đã làm:** 79 commit (30/11: 8 · 01/12: 19 · 02/12: 8 · 03/12: 19 · 04/12: 14 · 05/12: 11), Toàn 71, chú Dũng 8, tất cả đã lên GitHub + GitLab.
.99 lên 18 bản trong kỳ (đếm theo tệp PHIEN_BAN trên .99), đang chạy `b35d2a37d` từ 05/12 09:54; mỗi lượt có sao lưu trước, health 200.
- 30/11: .99 chuyển Production, P0–P7 ĐẠT (`d9bc85b2b`, khoá JWT mới); đóng ngoại lệ JWT cũ `b81a08253` (verifier ĐẠT). Hỏi tồn theo hộp tính cả thùng `d804d4449`. 4 mã TPCN nhập theo lô, bán cho M3 `623a7f51b` `aae753fd9`. Thu hồi riêng hàng nhập ngoài khoá bán thẳng `dc670ab5f`.
- 01/12: sản xuất theo mẻ: chốt pilot trên công thức `f69052341`, kế hoạch một lệnh một mẻ `41dd53c81` `b36573233`, MRP nhân số mẻ `930922b09`, gói lẻ FRM-19 `71bc7503e`, đề nghị bao bì tay `fff233963`, phiếu quyết toán mẻ (QTM) + cổng lệch hiệu suất `97e537bfc` (verifier 2 lượt CẦN SỬA, đã sửa `c3e415a53` `a891c9f5b`). Gộp nhánh chú Dũng lần 5 (phiếu thiết bị) `a620a96c1`. HDSD + giáo án `b88006b5a`, catalog UAT 2.405 ca `f724f4d5d`.
- 02/12: giữ hàng tổng thành lưới 7 ngày + sự kiện chạm trần `5897cf589` `9e989c0ad` (verifier, lên .99 11:43). Mẻ chạy thử tới lập lệnh `e54df775f` `8cf0f424b`. Giám sát .99 mỗi 15 phút + mail `344199821` `ef0b4c97e`. Khôi phục thử sao lưu ĐẠT (CSDL về trong 6,3 giây, 221/221 bảng khớp). 4 việc tay P7 xong.
- 03/12: chú Dũng duyệt 5 luật nghiệp vụ `e205426ce`. Thùng 10 hộp + số trên màn cấu hình `2652f48c6`; đổi quy cách tự tính lại chính sách vật tư `f7b4c70c2`; màn danh mục thiết bị + mã phiếu BD/VS `089d4e234` (verifier ĐẠT); sửa FRM-29 `5265fd9eb`. Webhook M12 → M3 bật trên .99 (12:58 ĐẠT). Truy xuất công khai: 6 mục bật/tắt trên UI `4852e26b5`, thư viện ảnh/video, đợt 3 với 11 công đoạn `32849edc9` `554b71ad5` `024455170`. Việc cá nhân + tự làm mới `9fa6d852f`.
- 04/12: NK-b tự mở thùng khi giữ hộp + báo M3 khi chạm trần `071489977` `359346380` (verifier ĐẠT). FEFO/MRP trừ phần đã bị giữ `da9df69be`. Ảnh KCS trên trang truy xuất `1a0816d55`. Gộp 3 nhánh chú Dũng `158aca679`. Sửa 6 lỗi thử .99 `4d927714c`, tải phiếu theo id + danh sách gọn `215703e0e`. Kho: 28 mẻ chạy thử đi trọn chuỗi phiếu trên giao diện .99 (dữ liệu thử), nhập 41.200 hộp cháo; 4 TPCN 3.380 hộp; M3 nối 23 mã, nhận 28 sự kiện nhập kho.
- 05/12: cổng NCC sửa 3 lỗi `d64bcf049`, câu báo NCC đăng nhập nhầm trang `b35d2a37d` (3 lượt lên .99 00:09, 08:46, 09:55). Làm 11 mục yêu cầu chú Dũng 03–04/12 (dung sai 2%, thùng 18 hộp, MRP theo ngày, nhật ký lô trồng, QTM trả dư, phiếu combo, tồn mục tiêu…) `c8c295f7c` `e936359b9` `30006017b` `b4972b680` `18951121a`: kiểm PostgreSQL/API ở máy Toàn, CHƯA lên .99. Trả lời Phúc 23 câu nối kho.

**Còn lại** (30/11 đã qua, mọi trang dev/test; hết hypercare và mốc giữ hàng thật 07/12; sẵn sàng 48, chấm 01/12, chưa chấm lại):
- Cổng bán M12–M3: Phúc bật cờ (Toàn đã duyệt), chạy một đơn nội bộ giữ/nhả từ tồn thật M12, đối chiếu hai sổ. 04/12 bản chiếu website phía M3 lệch 23/23 mã, C9 hết hàng mà vẫn báo mua được.
- Lên .99 bộ 11 mục 05/12 (thêm phần đổi thùng nguyên khối đang dở trong cây), đổi dung sai/thùng bằng màn cấu hình, kiểm lại trên .99. Thùng 18 còn chờ GTIN và bao bì thật.
- Tập huấn + nghiệm thu M12-010 (11 dòng, 3 chữ ký) sau khi xong các màn (D-m12-178); lab UAT 109 ca; 5 ca camera Android; chấm việc Chờ review trên Sheet.
- Phiếu combo và tồn mục tiêu còn vướng: thiếu đối chiếu số gói theo lô và lịch sử bán từ ngày mở bán.

**CHƯA CHẠY:** đơn M3 giữ thật từ kho M12 · 11 mục 05/12 trên .99 · nghiệm thu 0/11, tập huấn 0, chữ ký 0/3 · lab UAT 109 ca + E2E-01 ·
5 ca camera Android · pipeline đủ (xanh cuối `3e84ab68b` 20/11), CI đêm chưa lịch · mẻ Pilot và mẻ đại trà có chữ ký QTM · câu báo NCC chưa xem trên màn thật.

**Kế hoạch tuần 07–12/12:** (1) Phúc chạy đơn nội bộ 1 hộp giữ/nhả, M12 đọc sổ đối chiếu, ký cổng bán M12–M3. (2) Commit phần đổi thùng dở,
lên .99 bộ 11 mục, đổi dung sai 2% + thùng 18 bằng màn cấu hình, kiểm lại. (3) Hẹn tập huấn + nghiệm thu kèm mẻ chạy thử. (4) Chạy lab UAT 109 ca,
chấm Sheet. (5) Bấm tay pipeline đủ trên HEAD.

**Khó khăn → cách giải quyết:**
- Kho đã có tồn nhưng M3 chưa chạy đơn giữ thật → Toàn đã duyệt bật cờ dev/test; Phúc chạy, M12 đọc sổ đối chiếu ngay trong lượt.
- Yêu cầu mới của chú Dũng 03–04/12 đổi số đã chạy (thùng 10 → 18, dung sai 5% → 2%) → đổi bằng màn cấu hình, thùng cũ mở đúng 10 hộp theo chứng từ, có ca kiểm thùng lịch sử.
- Nhiều phiên Claude + Codex cùng sửa một cây ops-core (05/12 15:30: 6 khoá đang mở, 20 tệp dở) → khai khoá tệp, chỉ phiên chính commit theo đường dẫn.
- Người thật (xưởng, chú Dũng, Khánh) ít giờ cho tập huấn và nghiệm thu → gom một buổi kèm mẻ chạy thử.
