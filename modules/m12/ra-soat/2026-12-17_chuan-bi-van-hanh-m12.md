# M1–M2 · Rà chuẩn bị vận hành (D-lead-175)

Ngày 17/12/2026 22:xx, phiên m12. Toàn giao qua phiên lead: «phân tích m12 m8 làm tiếp các việc chưa làm xong, chưa chuẩn để chuẩn bị vận hành».
Mã đối chiếu: ops-core `main` = `11f471382` (đã có giữ kho cả đơn `86ab07be2` và submodule contracts lấy từ .66).
Nguồn: sổ m12 (`SAN_SANG.md`, `TRANG_THAI.md`, [B7](2026-12-17_b7-ban-giao-m12.md)), hồ sơ chú `quan-ly-he-thong/modules/m12/HO-SO.md` (M12-QT-001…027) và `SO-GOP-Y.md` (GY-M12-001…011), pull `4df03e9` lúc 22:28.
Cách rà: hai agent chỉ đọc, đọc mã tĩnh trên `main`, kèm tệp:dòng. Chưa chạy test hay DB cho phần rà. Chưa đọc trạng thái .99 (seed, cấu hình).

**Điều cần biết trước:** nhiều dòng trong sổ đã cũ so với mã. Đó là HO-SO M12-QT-004/008/009/010 «Chưa đúng/Chưa làm», SO-GOP-Y GY-M12-005/011, phần «Còn thiếu» của bốn tệp luật, và `SAN_SANG.md` «hợp đồng 26 giờ/7 ngày». Đừng lấy các dòng đó làm căn cứ giao việc.

## Nhóm A · Code xong, chờ môi trường, người thử hoặc dữ liệu

| Việc | Bằng chứng trên `main` | Còn chờ |
|---|---|---|
| Giữ và nhả kho cả đơn (QĐ-113 C) | `86ab07be2` | Deploy .99 (đang chờ máy .63 rảnh), đo `--mode batch`, M3 MR !62 |
| Tồn M2 sang M3, webhook, thu hồi tách SKU/BATCH (QT-024) | `ExternalCheckoutV1Endpoints.cs:58`, `OutboxDeliveryRouteRegistry.cs:22`, `HttpWebhookOutboxEventDispatcher.cs:439-453` | M3 `dev` lên .99 (Phúc), `M12_OUTBOX_WEBHOOK_URL` (`deploy/m12/compose.yml:211`) |
| Kho nguyên liệu, giá, đóng phiếu (QT-004/008/009/010) | `ReceiveIntakeHandler.cs:222`, `AcceptLineHandler.cs:97`, `CloseIntakeHandler.cs:30`, các lớp `*PricingRedaction.cs` | Máy chú cập nhật HO-SO (đã vào `main` ở `9f0e40b60`) |
| App hiện trường 7 việc (GY-003) | `a10b59d9f`, `b49a97c8a` | Xác nhận seed 05c/06/21/25 đã chạy trên .99 |
| Phiếu bảo dưỡng (GY-004), MRP nhiều ngày (GY-005, QT-020), QR (GY-006, QT-019), đơn ngoài kế hoạch (GY-007), quy cách thùng (GY-008, QT-023/025) | `f6ceb4a9c`, `40d484836`, `MrpRawMaterialSupply.cs:64-69`, `e0814031d`, `b617847ea`, `123d15b04` | Số Pilot, GTIN, mẫu tem; nghiệm thu QR hai vai |
| Số điện thoại bắt buộc, Zalo, nhắc duyệt qua trạm M3 (GY-011) | `098aa8077`, `c70c1a702`, `ApprovalNoticeRelay.cs:10` | `ApprovalNotices` mặc định tắt: cần địa chỉ trạm, token, danh sách người duyệt trên .99 |
| Trả dư kiểm lại (QT-018), thu hồi cách ly, phiếu thiết bị, dự báo theo kỳ | `CreateWarehouseReturnReceiptHandler.cs:49-56`, `InventoryAdjustmentRestrictionGate.cs:71-123`, `StockAlertForecastApprovalCommands.cs:41-125` | Dự báo chờ dữ liệu bán thật; luật chờ chú duyệt |
| Hợp đồng giữ hàng 24/48 giờ | contracts `inventory.v1.yaml:451-453,540-543` | Không |
| Phiếu vệ sinh gắn mẻ, công đoạn trên web admin (QT-027) | `d13a82eed`, `EquipmentMaintenancePage.tsx:449` | Phần app xưởng ở nhóm B |

## Nhóm B · Code còn thiếu hoặc chưa chuẩn

| # | Việc | Bằng chứng | Phạm vi · A5 | Trạng thái 17/12 |
|---|---|---|---|---|
| B1 | App xưởng: phiếu vệ sinh chưa có ô Mẻ, Công đoạn (QT-027, chú dặn xong trước mẻ bán đầu tiên) | `payload-schema.ts:76-78`, `equipment-maintenance-review.ts:51` | Nhỏ, không migration · 3 | XONG `e4ff610d7` trên main .66 |
| B2 | Chưa có lệnh sửa phiếu vệ sinh | Chỉ có tạo và chuyển bước, `EquipmentMaintenanceEndpoints.cs:78,91` | Nhỏ-vừa · 3 | Chuyển sang C12: ai sửa, sửa trong bao lâu là luật |
| B3 | `/health/ready` luôn DEGRADED vì MISA hoãn; `Deploy-Stack.ps1:730` và `Test-ProductionObservabilityReadiness.ps1:226` đòi HEALTHY, máy mới sẽ đỏ | `OperationalHealthEndpoints.cs:180-189` | 4 dòng + 1 test · 3 | XONG `beedfcb73` trên main .66 |
| B4 | ADMIN_FULL huỷ được phiếu combo nháp | `PackagingComboSlip.cs:99` | Nhỏ · 2 | XONG `e711e8ff6` trên main .66, cần người thử Đạt |
| B5 | QTM duyệt hai lá: lá đầu không kiểm tách người (cổng phát hành vẫn chặn) | `ApproveRequestHandler.cs:85-100` | Nhỏ · 2 | XONG `e711e8ff6` trên main .66, cần người thử Đạt |
| B6 | T13: mã quét không nhận diện không ghi nhật ký | `ResolveMobileOperationalScanHandler.Trace.cs:62-85` | Nhỏ · 2 | XONG `9da63dd4d` trên main .66: dòng nhật ký kiểm toán có mã che, xem ở màn Nhật ký (quyền AUDIT_VIEW); app chưa mở việc T13 khi mã lạ nên chưa chụp bằng chứng được cho lượt đó |
| B7 | Kho bằng chứng BC11: thiếu lọc theo lệnh, mẻ, lô, máy, vụ thu hồi; `ListAsync` nạp hết vào bộ nhớ rồi mới lọc | `EfWorkshopEvidence.Read.cs:69-73`, `WorkshopEvidenceContracts.cs:15-17` | Vừa, có thể cần index · 2 | Làm khi có số đo dung lượng kho bằng chứng |
| B8 | Trả dư: kết quả KCS chỉ là chuỗi `EvidenceRef`, chưa nối bản ghi KCS | `CreateInventoryHoldReleaseHandler.cs:83` | Vừa · 2 | Chờ: chưa có phiếu KCS cho hàng trả để nối; gộp với C5 |
| B9 | Nhắc duyệt số vận hành quá 2 ngày chỉ hiện khi mở chuông, chưa có job nền | `EfOperationalWorkItemReader.cs:356-378`, `ApprovalNotice.cs:27-31` | Vừa · 3 | Chờ C10: gửi ngoài còn tắt và danh sách loại phiếu nhắc chưa chốt |
| B10 | Bằng chứng M18/M19 chỉ là khoá nhập tay, chưa kiểm khớp bản ghi thật; M10 chưa có thực thể phiên kiểm kê | `WorkshopCapturePoints.cs:26-72` | M18/M19 vừa · 2; M10 lớn, có migration | Chờ chú C7 |
| B11 | BC12 nhắc theo hạn và chuyển cấp: chưa có cấu hình hạn, chưa có job | `evidence-rules.ts:3-14`, `Worker/` | Vừa · 3 | Chờ chú C7 |
| B12 | Định mức hao hụt theo SKU × máy chỉ lưu, quyết toán chưa dùng | `RecipeStandardYield.cs:14-27`, `BatchSettlementFormGuards.cs:229-240` | Nhỏ-vừa · 2 | Chờ chú C4 và số Pilot |
| B13 | Tài liệu lệch mã: «Còn thiếu» của `thu-hoi-cach-ly-khoa-sku`, `tra-du-kiem-lai`, `phieu-thiet-bi`, `du-bao-theo-ky`; `giu-hang-48-gio.md:46` còn «.99 chạy 26 giờ/7 ngày»; ba câu chú của `bang-chung-app-xuong.md` chưa nằm trong tệp luật | Các tệp `docs/quy-tac/` | Chỉ tài liệu · 3 | XONG `6a7034913` trên main .66 (HO-SO, SO-GOP-Y của chú: máy chú sửa) |
| B16 | Route giữ cả đơn chưa đạt mục tiêu: 20 dòng p99 4,7 s (mục tiêu 3,5 s), 3 đơn × 20 dòng p99 14,8 s; mỗi dòng ~230 ms vì gọi lại đường một dòng và lưu sau mỗi dòng | `ReserveExternalInventoryAllocationBatchHandler.cs:61-79`, số đo mục 10 tài liệu hợp đồng | Vừa-lớn · 2 (tồn kho, Nguy hiểm: verifier độc lập) | **Xong 18/12** `2e9d67b6a` + MaxAutoPrepare `bef0861df`, verifier Đạt, .99 đo 100 dòng p99 5,5 s, 200 dòng 11,7 s; 3 đơn × 50 dòng còn 5/15 quá 7 s; chờ người thử Đạt (D-m12-236) |
| B15 | Bảng `op_mobile_event_audit` lưu thô mã phiên thiết bị (`OpMobileEventAudit.cs:17`); mã gắn thiết bị đi kèm đăng nhập người dùng, không tự đăng nhập được, và cũng là khoá chính lưu thô của `device_auth_session`. Mã QR thô còn lưu ở nhật ký truy xuất công khai và tra cứu nội bộ, lệch với T13 (che) | Rà khi soát an toàn | Nhỏ · 2 | Ghi lại, chưa làm |
| B14 | Cao chiết xuất: công thức ép 4 nhóm và gạo, 4 công đoạn cố định | `RecipeLineRules.cs:48-57,73`, `ProductionOrderConstants.cs:221-222` | Lớn, có migration · 2 (tài khoản 1555F: 1) | Chờ chú C1, không mở code trước |

Hoãn, không cần cho vận hành thử: fixture COUNT/WEIGHT (57 tệp test), `decimal?`/`int?` ra openapi không nullable, đổi 19 tệp `WorkshopEvidence/*` sang port (D-m12-230; thực tế đọc 12 miền), quét ảnh/SBOM/DAST trên Linux (`.gitlab-ci.yml:505-529`, hạ tầng của Toàn).

## Nhóm C · Cần chú hoặc Toàn quyết

**Chú Dũng** (soạn để Toàn chuyển, không tự chốt):
- C1 · Cao chiết xuất (M12-QT-002): cao làm để bán trước, làm nguyên liệu, hay cả hai? R&D gửi quy trình chiết, quy cách, giới hạn khi nào?
- C2 · Đơn nhà phân phối (GY-M12-001): có cần mẫu phiếu xuất riêng không (ai ký, ai nhận, có in không), hay dùng phiếu xuất bán theo phân bổ hiện có?
- C3 · Tạo nhanh nhà cung cấp trên app: có bắt buộc tài khoản cổng nhà cung cấp không? (mã hiện không bắt)
- C4 · Hao hụt vượt định mức theo SKU × máy (M12-QT-017): chặn quyết toán hay chỉ cảnh báo?
- C5 · Trả dư kiểm lại (M12-QT-018): ngưỡng 8 giờ và ba tiêu chí kiểm lại.
- C6 · QR công khai (M12-QT-019): gỡ khoá hoặc hết thu hồi thì QR tự bật lại hay phải bật tay?
- C7 · Bằng chứng app xưởng (3 câu): điểm nào bắt buộc và lúc nào; ai xem, duyệt, nhận nhắc; thời hạn lưu. Đề xuất: mở đính kèm cả 20 điểm, ưu tiên chênh lệch, bất thường, tiêu huỷ; quyền theo hồ sơ gốc, quá hạn chuyển người phụ trách; thời hạn lưu chốt sau khi đo dung lượng.
- C8 · Thu hồi: ai duyệt nhả cách ly; duyệt luật gỡ khoá SKU (câu 2 và 10 của `2026-12-08_luat-cho-duyet_chu-Dung.md`).
- C9 · Bảo dưỡng: tách người lập, duyệt, bàn giao (L1-08, m12.316).
- C10 · Danh sách ba loại phiếu gửi nhắc Zalo (`thong-bao-zalo-cho-duyet.md`, hiện là đề xuất của Toàn).
- C12 · Sửa phiếu vệ sinh đã lập: ai được sửa (người lập, quản lý sản xuất), sửa trong bao lâu, những ô nào, có cần duyệt không? Đề xuất: người lập hoặc quản lý sản xuất sửa Mẻ, Công đoạn, Kết quả, Mô tả trong ca, bắt ghi lý do, giữ lịch sử.
- C11 · 15 tệp luật CHỜ DUYỆT và phần sửa CHỜ DUYỆT của 4 tệp đã duyệt (`ky-kcs-hai-nguoi`, `phieu-thiet-bi`, `san-xuat-theo-me`, `truy-xuat-cong-khai`).

**Toàn:**
- T1 · m12.300: cấp `DASHBOARD_VIEW` cho R-BOD, R-PLAN, R-SALES-MGR? Đề xuất cấp, ô giá vốn đã khoá theo `COST_FIGURE_VIEW`. Sửa 3 dòng seed 02, chạy lại seed trên .99.
- T2 · Gán quyền khoá SKU và duyệt số vận hành cho tài khoản chú trên màn Vai/Quyền.
- T3 · Chọn 6 câu chữ giao diện M12-193.
- T4 · Lịch đêm CI trên .66 (m12.306) và cấu hình `ApprovalNotices` + `M12_OUTBOX_WEBHOOK_URL` trên .99 (cùng Phúc).

## Thứ tự làm tiếp

1. Lượt 17/12 đã xong: B1, B3, B4, B5, B6, B13 (đẩy main .66). B2 chuyển C12; B8, B9 chờ C5, C10.
2. Sau khi chú trả lời C4, C7: B10, B11, B12. B7 làm khi có số đo dung lượng.
3. B14 chỉ mở khi có C1.
