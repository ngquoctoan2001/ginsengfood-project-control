# WP-UI4 — Admin còn lại: danh sách, xuất CSV và các mục Vừa/Thấp

Trạng thái: **XONG phần mã** · Mức: Thường · Quyết định: D-m12-195 · Nguồn: `ra-soat/2026-12-07-ui/admin-web.md`

## Phạm vi

**UI4a — danh sách:**
- 2.1: chuyển khoảng 40 danh sách sang `useFilterState`; trang, sắp xếp và tab lên URL.
- 2.5: xuất CSV cho các màn kho (tồn NL, tồn TP, nhập, xuất, điều chỉnh, sổ cái) bằng `lib/utils/csv.ts`.
- 6.3: ô mã là liên kết.
- 9.3: bật phân trang cho bảng kho.

**UI4b — các mục còn lại của admin:**
- 1.5 `DetailTabs`
- 1.6 + 3.3 màn Việc cần làm
- 1.7 `Pagination`
- 1.8 `ButtonLink`
- 2.3 `meta.kind`
- 2.6 `SummaryTable` số canh phải
- 2.8 bảng lô nhập ngoài
- 3.4 viết đủ "QTM"
- 3.6 mã trạng thái thô
- 3.7 nhãn công đoạn một nguồn
- 4.3 ô ngày gõ được
- 4.4–4.6 form bảo dưỡng, lô ngoài, phiếu combo
- 5.2–5.3 trạng thái lỗi và đang tải
- 6.1 menu bảo dưỡng/vệ sinh
- 6.2 prop `back`
- 7.2–7.3 aria
- 8.1 mô tả dài
- 10.3 deps cột
- C8 gửi duyệt nhiều lệnh
- C9 tên menu theo bước
- C14 chữ kỹ thuật
- chữ Hủy/Khóa còn sót, mục "Ngừng dùng" trong bảng thuật ngữ

## Đạt khi
- Test lọc của vùng đổi xanh, static-guards không thêm đỏ, typecheck 0 lỗi.
- Phiên chính đã đọc diff.
- Trọn bộ admin chạy một lần trước khi push.

## Nhật ký
- 07/12 15:2x mở gói, giao 2 coder.
- 16:xx UI4a `ed36c201e`: khoảng 45 danh sách giữ lọc/trang/sắp xếp/tab trên URL; nút Xuất Excel (CSV) ở 9 màn kho; ô mã thành liên kết. Shortcut: danh sách phân trang máy chủ chỉ xuất trang đang tải.
- 16:xx UI4b `92e8524f7`: màn Việc cần làm, ô ngày gõ dd/mm/yyyy, gửi duyệt nhiều lệnh nháp (gọi từng lệnh), lô ngoài, bảo dưỡng, chữ dễ hiểu, glossary "Ngừng dùng / Dùng lại".
- 16:xx UI4d `2c1d329c7`: menu Sản xuất thêm 3 mục phiếu bảo dưỡng/vệ sinh (seed 48 upsert), "Nhu cầu / MRP" → "Kế hoạch / MRP". HDSD và catalog UAT còn tên cũ.
- 16:xx UI4c `cf5b9234d`: các danh sách còn lại giữ URL, `page` thống nhất, bỏ hook chết, C14, 6.2, 1.8 và 3.6 phần lớn.
- Còn lại: 1.8 ở phiếu vận hành/MISA/MRP/QC gate (test đang ghim router.push); 3.6 gom bảng nhãn chung (cỡ M); CSV toàn bộ cần endpoint máy chủ.
- 20:5x · .99 chạy `bca0803e3`: 4 container healthy, ready 200, seed 48 chưa chạy (DB thiếu 3 màn) → m12.294.
- 20:5x seed 48 chạy trên .99 (D-m12-196): 3 màn + 3 mục menu ACTIVE, nhãn "Kế hoạch / MRP".
