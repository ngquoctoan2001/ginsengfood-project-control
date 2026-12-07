# Rà soát UI toàn diện M1–M2 · 07/12/2026

Toàn hỏi 07/12: "tiếp tục rà soát ui xem chúng ta cần sửa gì nữa không… toàn diện mọi mặt". Bản rà trên ops-core `main` `b569d24b6`.
Báo cáo chi tiết từng mục (tệp:dòng, cách sửa, công sức) nằm trong thư mục [2026-12-07-ui/](2026-12-07-ui/), thư mục này không vào git:
[admin-web.md](2026-12-07-ui/admin-web.md) (48 mục) · [app-xuong-truy-xuat.md](2026-12-07-ui/app-xuong-truy-xuat.md) (45 mục).

## Cách rà

- Hai agent chỉ đọc mã, mỗi agent rà theo 10 mặt: component, bảng, chữ, form, trạng thái, điều hướng, trợ năng, bố cục, hiệu năng, sức khoẻ mã.
  Phạm vi gồm admin-web, app xưởng, trang truy xuất và luồng WP-ME2 trên admin. Phiên chính đã tự kiểm lại 5 mục Cao (A1, C1, C7, 1.1, B3) và cả 5 đều đúng.
- Xem giao diện thật trên `.99`:
  - trang truy xuất `trace.` ở khổ máy tính và khổ điện thoại 375px;
  - màn đăng nhập app xưởng `pwa.` và màn đăng nhập admin.
  Admin bên trong chưa xem được vì Chrome chưa đăng nhập.
- Kiểm tĩnh: phiên CI sửa 10/12 ca đỏ sáng nay (`0f4ba7445`, `a957c6aaf`). Còn đỏ 2 ca vì `TradeItemsPage.dialog-components.tsx` dài 931 dòng, vượt trần 800.
  ESLint: 0 lỗi, 152 cảnh báo.

## Đếm

| Vùng | Cao | Vừa | Thấp |
|---|---|---|---|
| Admin-web | 5 | 20 | 23 |
| App xưởng | 1 | 12 | 3 |
| Trang truy xuất (kể cả 4 mục xem thật) | 3 | 6 | 7 |
| Luồng xưởng trên admin | 4 | 9 | 2 |
| **Cộng** | **13** | **47** | **35** |

Hai ca kiểm tĩnh đỏ của app xưởng và trang truy xuất (D1, D2) không tính ở đây: một ca đã sửa, một ca thuộc tệp manifest phiên khác đang làm.

## 13 mục Cao

| # | Vấn đề | Nơi | Sửa |
|---|---|---|---|
| A1 | App xưởng: số đã nhập ở form việc (sản xuất, KCS, đóng gói, xuất NL, nhập TP) chỉ nằm trong bộ nhớ. Mất khi hết phiên, khi bấm nhầm thanh đáy, hoặc khi Android đóng thẻ lúc mở camera | `shopfloor-pwa/src/lib/pwa/use-shopfloor-command-form.ts:29` | Lưu nháp theo việc vào IndexedDB, theo mẫu `raw-intake-field-capture-draft.ts`; hỏi trước khi rời việc đang dở |
| 4.1 | Admin: form toàn trang không cảnh báo khi rời trang, gồm phiếu nhập kho mới, vụ thu hồi mới, QC dòng hàng | `WarehouseReceiptCreateForm.tsx:681` và các form khác | Hook chặn rời trang dùng chung, lấy từ `useFormNavigationGuard` |
| 5.1 | Ô chọn danh mục nuốt lỗi tải và hiện "Không tìm thấy…", người dùng có thể khai trùng | `components/entity-select/*`, 53 tệp | `Combobox` thêm trạng thái lỗi tải và nút Thử lại |
| 1.1 | Hộp thoại Ngừng/Huỷ/Từ chối/Thu hồi chốt bằng nút **xanh lá**, ví dụ "Từ chối phát hành", "Thu hồi phát hành" | `components/ui/dialogs/FormDialog.tsx:175` đặt cứng `primary`; 40 chỗ | Thêm `tone="danger"`, gom 6 bản chép `StatusDialog` về một |
| 2.1 | Mở chi tiết rồi Trở về thì mất bộ lọc, trang, sắp xếp và tab; QC, kho, kế toán phải lọc lại | Chỉ 5 màn dùng `useFilterState`, khoảng 40 danh sách chưa dùng | Chuyển sang `useFilterState`, đưa trang, sắp xếp và tab lên URL |
| 3.5 | Màn bảo dưỡng báo "Yêu cầu tới máy chủ thất bại." cho mọi lỗi | `EquipmentMaintenancePage.tsx:95` | Dùng `mutationMessage` |
| C1 | Phát hành mẻ → nhập kho TP (FRM-22) là ngõ cụt: màn ghi "không có hành động nhập kho" | `qc-release/QcReleaseScreens.tsx:385` | Nút "Mở phiếu nhập kho của mẻ" |
| C2 | Phát hành mẻ làm ở hai nơi; ký FRM-21 xong không có nút đi tiếp; "Phê duyệt" giấu trong menu ⋯ và bị khoá không nói lý do | `operational-forms/board/runtime.tsx:21`, `BatchReleaseQueueScreen.tsx:110` | Nút từ FRM-21 sang chi tiết phát hành, đưa nút ra ngoài, hiện lý do khoá |
| C3 | MRP (FRM-04) không có lối sang lập lệnh sản xuất | `operational-forms/mrp-run/runtime.tsx:20` | Nút "Lập lệnh theo MRP" mở form tạo lệnh đã điền sẵn |
| C4 | Ký PHIẾU 01 xong không có nút mở Bảng nhu cầu vừa sinh | `production-demand-plan/runtime.tsx:18` | Nút "Mở bảng nhu cầu", theo mẫu `FinishedGoodsQcReleaseAction.tsx` |
| B1 | Trang truy xuất: lô **thu hồi** hiện giống "mã chưa công khai", khách không được dặn ngừng dùng | `public-trace/.../PublicTracePageView.tsx:76`; luật `docs/quy-tac/truy-xuat-cong-khai.md:17` | **Luật nghiệp vụ**: soạn sửa luật để chú Dũng duyệt trước, rồi mới làm màn "thu hồi" |
| B2 | Lô **quá hạn** vẫn hiện chip xanh "Mã truy xuất hợp lệ" ở đầu trang | `components/TraceHero.tsx:30` | Quá hạn thì chip đỏ "Đã quá hạn sử dụng" |
| B3 | Trang bảo khách "liên hệ hỗ trợ" nhưng không có hotline, Zalo hay email nào. Xem thật trên `.99`: 0 liên kết `tel:`/`mailto:`/Zalo | `PublicTraceLookupForm.tsx:4`, `TraceChrome.tsx:119` | Khối liên hệ ở chân trang và ở màn lỗi. **Cần Toàn cho số/kênh** |

Mục C7 xếp Vừa nhưng là lỗi chức năng: nút "In lệnh SX" lần nào cũng bị máy chủ chặn và hiện câu tiếng Anh `DURABLE_QUEUE_SCHEMA_REQUIRED…`
(`PackagingPrintingPorts.cs:528`). Mặc định phiên chọn: khoá nút và ghi lý do bằng tiếng Việt cho tới khi có phần in thật.

## Xem thật trang truy xuất trên `.99` (mục thêm, ngoài mã)

Phần làm tốt:
- khổ 375px không tràn ngang;
- vùng chạm đủ lớn, ảnh có `alt`, ảnh nạp lười, khoảng 1 MB cho cả trang dài;
- app xưởng: ô nhập 46px, chữ 16px, nút 48px.

Còn lệch:
- **Ngày lệch nhau trên cùng một lô** (Vừa): NSX 02/12/2026, 11 công đoạn ghi 03/12/2026, mã lô `BATCH-04122026-…` mang ngày 04/12. Khách thấy NSX trước ngày sản xuất.
  Có thể do dữ liệu mô phỏng. Cần kiểm NSX lấy từ đâu; nếu là luật thì hỏi chú.
- Mục "Định vị sản phẩm" ("Cháo sâm theo mùa, vị mặn, dạng ăn liền") là chữ nội bộ marketing hiện cho khách (Thấp). Đổi tên hoặc ẩn.
- Hai video cùng nhãn "Video trình chiếu nguyên liệu cháo A1": nhãn trùng và lộ mã "A1" (Thấp).
- "Ảnh minh hoạ" lặp khoảng 25 lần trên một trang (Thấp). Ghi một lần cho mỗi khối.
- Không có thẻ `og:` nên gửi qua Zalo không có ảnh xem trước. Chữ nhỏ nhất 10,5px (B9, B10).

## Đề xuất gói việc (mức kiểm Thường, trừ B1 phải chờ chú duyệt luật)

| Gói | Gồm | Vì sao bây giờ | Công |
|---|---|---|---|
| **UI1 Nối luồng xưởng** | C1–C6, C10–C13; C7 khoá nút và ghi câu tiếng Việt | Buổi xưởng WP-ME2 (sóng 2) chạy đúng chuỗi này; người xưởng lạc ở bước nào là buổi đó khựng ở bước đó | ~1 ngày |
| **UI2 Không mất dữ liệu nhập** | A1, 4.1, 5.1, A8 (câu "lệnh vẫn lưu trên máy" sai chỗ), A15 | Mất số đã cân hoặc đã đếm là lỗi người xưởng gặp ngay | ~1 ngày |
| **UI3 Sửa một chỗ, nhiều màn** | 1.1 + 1.4, 3.5, 2.2 canh cột ngày, 7.1/A5 token chữ phụ (3,95:1 → khoảng 5,5:1), 3.1 "Huỷ/Khoá", 3.2 thống nhất "Ngừng dùng", 4.2/A13 ô số vi-VN, 10.1 tách TradeItems (guard xanh), C15 luật in | Mỗi mục sửa một chỗ dùng chung, nhiều màn được hưởng | ~1 ngày |
| UI4 Giữ bộ lọc + xuất Excel | 2.1 (~40 danh sách), 2.5 xuất CSV cho màn kho (tồn/nhập/xuất/điều chỉnh, đã có `lib/utils/csv.ts`), 6.3 | Kế toán, thủ kho dùng hằng ngày | 1–1,5 ngày |
| UI5 Trang truy xuất cho khách | B2, B3, B4–B11, 4 mục xem thật; B1 sau khi chú duyệt luật | Mặt ngoài cho khách; chưa có khách thật (D-lead-066) nên không gấp, cần xong trước khi công khai | ~1 ngày + chờ số liên hệ |
| UI6 App xưởng tinh chỉnh | A2–A4, A6 (đèn, rung khi quét), A7, A9–A12 (báo có bản mới), A14, A16 | Trước khi tập huấn trên máy Android thật | ~1 ngày |

Mặc định kỹ thuật phiên tự chọn (Toàn đổi được):
- **Kéo ngang bảng:** giữ như hôm nay. Không gắn cho `SummaryTable` vì các bảng đó chỉ 4–7 cột. Đã biết bảng tràn ngang không bôi đen chữ bằng cách kéo được nữa (Toàn đã chấp nhận); bấm đúp vẫn chọn được một từ.
- **Từ ngữ:** "Ngừng dùng" thay cho 5 cách nói "ngừng"; "Huỷ" và "Khoá" theo bảng thuật ngữ.

## Chưa kiểm (ghi thật)

- **Admin chạy thật:** chưa đo ở khổ 1366 và 1280. Muốn đo thì chạy `tools/ui-audit` trên lab riêng ở 2 khổ, hoặc mở Chrome đã đăng nhập.
- **Thiết bị và mạng thật:** chưa thử trên máy Android thật (camera, bàn phím che nút, A6/A12/A13/A16), chưa đo tốc độ trên 4G thật.
- **Bundle theo route:** chưa có số, vì bản build trên máy là ngày 29/10.
