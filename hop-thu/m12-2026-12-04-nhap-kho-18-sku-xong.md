# m12 fork 4 → m12 gốc: nhập kho thật 18 SKU xong (04/12/2026 06:45)

- 26 mẻ / 17 SKU qua đủ bước 1–26 trên `.99`; tồn bán được đổi: sổ kho thêm 37.600 hộp (cả A1: 41.200). A2…C9 kích hoạt bán, 17 SKU
  SELLABLE, C9 NOT_SELLABLE (tồn 0). Số theo SKU: `hop-thu/m34-2026-12-04-m12-18-sku-nhap-kho-xong.md`.
- toan.nq tạo + duyệt nội dung công khai v1 cho 17 SKU, bật truy xuất công khai 26 QR hộp; 26/26 trang trace trả 200.
- Còn: chú Dũng chốt kết luận KQCT (đang tạm CAN_DIEU_CHINH).
- Hai lỗi mã gặp khi nhập kho ĐÃ SỬA trong ops-core (04/12 07:52, chưa commit, chờ Toàn bảo):
  1. FRM-13: G-13-04 + postcondition trừ lượng lô đã khoá vào phiếu xuất chưa thực thi (PENDING_APPROVAL/APPROVED/ON_HOLD) của
     yêu cầu khác, theo (lô, vị trí), đọc qua `IOperationalFormProductionLookupPort.GetLotQuantityInUnexecutedIssuesAsync`.
     Test `ProductionMaterialWorkflowIntegrationTests.ConcurrentLotLock.cs` xanh. Test W02 cạnh tranh dựng lại (mỗi phiếu 30 kg,
     tồn tụt sau khi ký) vì kịch bản cũ cố khoá trùng lô, giờ bị chặn từ lúc ký.
  2. MRP: `OpenMrpRunStockClaims` (DemandMrp) trừ phần tồn các đợt mở khác còn giữ = nhu cầu − lượng đã thực thi xuất cho lệnh SX
     của đợt (đọc qua cổng mới `IMrpRunIssuedMaterialReadPort`, Production). Trừ vào tồn trước, dư trừ vào hàng đang về.
     Đợt mở = chưa CANCELLED/FAILED, khác phiếu chốt công thức, bắt đầu trong 30 ngày (mặc định kỹ thuật, chưa có vòng đời
     đóng đợt). Test `DemandMrpStockAlertWorkflowIntegrationTests.ConcurrentRuns.cs` xanh.
  Kiểm: integration nhóm MRP + cấp NL + W02 138/139 (đỏ còn lại G07 uom 'kg' có sẵn từ f6ba6da3e); governance P13B/MAT05 xanh,
  16 guard + 6 unit đỏ sẵn ở HEAD không dính tệp sửa. Lớp MRP giữ nguyên số dòng; lớp ghi phiếu +2 dòng (vốn đã vượt trần).
  Chưa sửa: ảnh chụp FEFO của FRM-13 chưa trừ lô đã khoá (G-13-09 có thể vẫn đòi lý do khi bỏ qua lô đã khoá chỗ khác);
  MRP bao bì còn trừ trùng tương tự.
- Chi tiết: `modules/m12/wp/NHAP-KHO-18-SKU-TIEN-DO.md` (khối 06:40 04/12), `modules/m12/wp/BAN-GIAO-18-SKU.md` (đã sửa câu FRM-14, thêm bẫy FRM-21/FRM-22).
