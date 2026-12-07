# m12 fork 4 → m12 gốc: nhập kho thật 18 SKU xong (04/12/2026 06:45)

- 26 mẻ / 17 SKU qua đủ bước 1–26 trên `.99`; tồn bán được đổi: sổ kho thêm 37.600 hộp (cả A1: 41.200). A2…C9 kích hoạt bán, 17 SKU
  SELLABLE, C9 NOT_SELLABLE (tồn 0). Số theo SKU: `hop-thu/m34-2026-12-04-m12-18-sku-nhap-kho-xong.md`.
- toan.nq tạo + duyệt nội dung công khai v1 cho 17 SKU, bật truy xuất công khai 26 QR hộp; 26/26 trang trace trả 200.
- Còn: chú Dũng chốt kết luận KQCT (đang tạm CAN_DIEU_CHINH).
- Hai lỗi mã gặp khi nhập kho ĐÃ SỬA trong ops-core, commit da9df69be trên main (04/12 09:45, chưa push):
  1. FRM-13: G-13-04 + postcondition trừ lượng lô đã khoá vào phiếu xuất chưa thực thi (PENDING_APPROVAL/APPROVED/ON_HOLD) của
     yêu cầu khác, theo (lô, vị trí), đọc qua `IOperationalFormProductionLookupPort.GetLotQuantityInUnexecutedIssuesAsync`.
     Test `ProductionMaterialWorkflowIntegrationTests.ConcurrentLotLock.cs` xanh. Test W02 cạnh tranh dựng lại (mỗi phiếu 30 kg,
     tồn tụt sau khi ký) vì kịch bản cũ cố khoá trùng lô, giờ bị chặn từ lúc ký.
  2. MRP: `OpenMrpRunStockClaims` (DemandMrp) trừ phần tồn các đợt mở khác còn giữ = nhu cầu − lượng đã thực thi xuất cho lệnh SX
     của đợt (đọc qua cổng mới `IMrpRunConsumedMaterialReadPort`, Production). Trừ vào tồn trước, dư trừ vào hàng đang về.
     Đợt mở = chưa CANCELLED/FAILED, khác phiếu chốt công thức, bắt đầu trong 30 ngày (mặc định kỹ thuật, chưa có vòng đời
     đóng đợt). Test `DemandMrpStockAlertWorkflowIntegrationTests.ConcurrentRuns.cs` xanh.
  Kiểm: integration nhóm MRP + cấp NL + W02 138/139 (đỏ còn lại G07 uom 'kg' có sẵn từ f6ba6da3e); governance P13B/MAT05 xanh,
  16 guard + 6 unit đỏ sẵn ở HEAD không dính tệp sửa. Lớp MRP giữ nguyên số dòng; lớp ghi phiếu +2 dòng (vốn đã vượt trần).
  Sửa nốt (04/12, Toàn "sửa nốt 2 chỗ trước"): mọi chỗ tính tồn trống của lô đều trừ lô đã khoá vào phiếu xuất chưa thực thi
  của yêu cầu khác — ảnh chụp lotCandidates của FRM-13, G-13-09 lúc ký (chặn trên ứng viên theo tồn trống hiện tại, nên ảnh
  chụp cũ không còn đòi lý do sai), FEFO lúc thực thi xuất, màn xem fefo-candidates. MRP bao bì B1/B2 trừ phần đợt mở khác còn
  giữ = nhu cầu − đã tiêu hao khi đóng gói (B3 dùng chung theo min/max, không giữ chỗ). Cổng đọc đổi tên
  `IMrpRunConsumedMaterialReadPort` (xuất NL đã thực thi + tiêu hao bao bì). Test mới: `...LockedEarlierLot.cs`, ca bao bì
  trong `...ConcurrentRuns.cs`. Kết quả kiểm: integration 374/375 (đỏ còn lại G07 uom có sẵn);
  guard của mình xanh; lớp ghi phiếu không phình thêm dòng (vẫn +36 có sẵn ở HEAD); 16 guard + 6 unit đỏ sẵn ở HEAD.
  Giới hạn còn lại: cửa sổ đợt mở 30 ngày là mặc định tự chọn; hai lượt ký FRM-13 cùng lúc vẫn có thể cùng đọc trước khi bên
  kia ghi (bước thực thi còn chặn); tiêu hao bao bì đọc từ dòng usage, chưa tính phiếu đảo.
- Chi tiết: `modules/m12/wp/NHAP-KHO-18-SKU-TIEN-DO.md` (khối 06:40 04/12), `modules/m12/wp/BAN-GIAO-18-SKU.md` (đã sửa câu FRM-14, thêm bẫy FRM-21/FRM-22).
