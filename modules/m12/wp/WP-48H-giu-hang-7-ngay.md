# WP-48H · Giữ hàng tới khi có kết quả, lưới an toàn 7 ngày (M12 + M3 + M8 + hợp đồng)

Lập 02/12/2026 · phiên m12 gốc · trạng thái: **ĐÃ DUYỆT 02/12** (D-m12-169: m12.285 hạn xử lý 48 giờ / 6 ngày, m12.286 gửi các phiên + code M12)

## 0. Căn cứ
- **D-m34-153** (01/12 14:10): đơn `M8_RULES` chờ xác nhận / chờ nhân viên được gia hạn giữ hàng tới khi có kết quả, cả 24/7 và Giờ Vàng.
- **D-m34-157 = D-m12-167** (01/12 21:05, m12.275 "A: sửa M12"): M12 sửa mã bỏ trần tổng 48 giờ.
- **D-m12-168** (02/12, m12.284 "oke"): thay bằng lưới an toàn **7 ngày** đặt được bằng cấu hình + sự kiện khi tới trần + danh sách
  "giữ hàng lâu" ở M12 + hạn xử lý đơn chờ ở M3 + báo chú Dũng.
- Luật cũ bị thay phần con số: **QT-CHUNG-016** (chú Dũng, chủ hệ thống, 16/11 13:23: "tổng tối đa 48 giờ, hết thì kho tự nhả").
  Chú chưa được báo (m34.175).

## 1. Luật chung sau khi xong (ba bên phải khớp)
| Điểm | Luật | Ai giữ |
|---|---|---|
| Mỗi lượt giữ | tối đa **26 giờ** từ lúc gọi (1560 phút, như cũ). M3 im lặng ⇒ kho tự nhả trong ≤ 26 giờ | M12 |
| Gia hạn | M3 gọi lại cùng đơn bằng khoá mới, hạn lùi ra (như cũ). M3 gia hạn **chỉ khi đơn còn đang chờ** | M3 |
| Trần tổng | **7 ngày** (10080 phút) từ lần giữ đầu, cấu hình `M12_ALLOCATION_MAX_TOTAL_HOLD_MINUTES`; trần cứng máy chủ **30 ngày** (43200). Tết: nâng cấu hình | M12 |
| Tới trần | kho vẫn nhả, nhưng **ghi sự kiện** "tới trần tổng" + lý do nhả riêng; M3 thấy hạn bị cắt thì báo nhân viên "kho sẽ nhả" | M12 + M3 |
| Nhìn thấy | màn kho có cột "đã giữ" + lọc **giữ hàng lâu** (quá 48 giờ vàng, quá 5 ngày đỏ) | M12 |
| Có kết quả | xác nhận ⇒ M3 chốt giữ hàng (CONFIRMED, không tự hết hạn); không xác nhận / huỷ ⇒ M3 **nhả ngay**, không đợi hết hạn | M3 |
| Hạn xử lý đơn chờ | đơn chờ nhân viên: quá **48 giờ** ⇒ nhắc; quá **6 ngày** ⇒ cảnh báo đỏ "kho nhả sau 24 giờ", buộc chốt (Toàn duyệt D-m12-169) | M3 |
| Bật thật | giữ hàng phía M3 trên `.99` đang TẮT (cờ `OPS_CORE_GOLDEN_HOUR_ALLOCATION_ENABLED`); chỉ bật cùng V26/NK-b khi kho có tồn thật (D-m34-156) | m34 |

Thứ tự lên máy không ràng buộc: bên nào lên trước cũng an toàn vì **số nhỏ hơn thắng** (M12 còn 48 giờ thì M3 bị cắt ở 48 giờ; M3 còn tự chặn
48 giờ thì không xin quá 48 giờ).

## 2. M12 — phiên m12 (Toàn code) · mức **Nguy hiểm** (giữ hàng), verifier ở cổng · ước 0,5–1 ngày AI
| # | Việc | Tệp chính (ops-core) | Đạt khi |
|---|---|---|---|
| M12-1 | Tách trần: cửa sổ mỗi lượt giữ trần cứng 48 giờ như cũ; trần TỔNG có trần cứng riêng `ServerMaximumTotalHoldMinutes = 43200`; mặc định `MaximumTotalHoldMinutes = 10080`; `Validate()` đòi tổng ≥ cửa sổ mỗi lượt và ≤ 43200 | `Application/Commands/WarehouseInventory/ExternalAllocationHoldLimits.cs`; chú thích ở `ReserveExternalInventoryAllocation/ReserveExternalInventoryAllocationHandler.cs` (~:425, :453, :478, :500) | đặt 10080 khởi động được; 43201 không khởi động; mặc định không đặt biến = 7 ngày |
| M12-2 | Compose: `M12_ALLOCATION_MAX_TOTAL_HOLD_MINUTES:-10080` + sửa chú thích (D-m12-168) | `deploy/m12/compose.yml:138-150`; guard `tests/governance/.../M12ComposeExternalAllocationSettingsStaticGuardTests.cs` | guard xanh |
| M12-3 | Sự kiện tới trần: lượt gia hạn bị cắt ở trần (đã có cờ `CappedAtTotalHold` trong log ~:528) ghi thêm sự kiện kiểm toán; lượt quét tự nhả (`Worker/InventoryAllocationExpiry/*`) ghi lý do nhả "tới trần tổng" khi `expires_at` = `requested_at` + trần | handler + `InventoryAllocationExpiryRunner.cs`; nhãn sự kiện admin-web `lib/ui/value-labels/audit-events-ops.ts`, sổ chuyển trạng thái nếu đụng | 1 ca unit + 1 ca integration: giữ → gia hạn chạm trần → quét nhả → có sự kiện + lý do |
| M12-4 | Màn kho "giữ hàng lâu": cột "Đã giữ" (từ lần giữ đầu), lọc Giữ lâu (> 48 giờ, > 5 ngày); thêm `requestedAt` vào DTO danh sách giữ hàng của admin nếu chưa có | `apps/admin-web/src/features/warehouse-inventory/InventoryAllocationsPage*.tsx`, hook + contract danh sách giữ hàng admin, `api:sync` | vitest: cột + lọc; typecheck sạch |
| M12-5 | Test đổi số: unit `Warehouse/ExternalAllocationHoldLimit*Tests.cs`, integration `ExternalAllocationReserveWritePathIntegrationTests.HoldLimits*.cs`, api-contract `ExternalAllocationReserveSchemaApiContractTests.HoldLimits.cs`; bộ ca M3 `tools/integration/m3-acceptance/lib/cases-scenarios-gio-vang.mjs` (`TOTAL_MS` 48 giờ → 7 ngày, câu kỳ vọng) + `test/scenarios-s15-s19.test.mjs` | như cột trái | test lọc xanh; ca biên: chạm đúng 7 ngày, gia hạn vượt bị cắt đúng mốc |
| M12-6 | Tài liệu: hồ sơ quyết định mới `docs/decisions/02-12-…-giu-hang-luoi-an-toan-7-ngay-owner-decision.md` (thay số của QT-CHUNG-016, dẫn D-m34-153/157, D-m12-167/168); HDSD mục giữ hàng (màn kho mới); README quyết định | `docs/decisions/**`, `docs/runbooks/release/huong-dan-su-dung/**` | guard tài liệu xanh |
| M12-7 | Lên `.99`: dựng 5 ảnh từ commit, `trien-khai.sh` (không migration nếu M12-3 không thêm bảng), `.env` KHÔNG đặt biến ⇒ nhận mặc định 7 ngày; kiểm live/ready, M3 vẫn gọi 200 | `deploy/m12/` | sau verifier ĐẠT + lệnh Toàn |

Hợp đồng (`x-provider-limits`) do phiên lead sửa; M12 chỉ nâng gitlink sau khi lead commit (mục 5).

## 3. M3 — phiên m34 **tự code** (D-m34-169, thay Phúc), Phúc chỉ lên `.99` (D-lead-060) · gói M3-240 + M3-241; cấu hình `ce501dde2`
Scout m34 02/12 08:0x: M3 có **hai** chỗ 48 giờ phải sửa cùng lúc.
| # | Việc | Chỗ (business-platform) | Đạt khi |
|---|---|---|---|
| M3-1 | Bỏ kẹp 48 giờ từ lần giữ đầu khi gia hạn (QT-CHUNG-016) — nhưng **chỉ cho đơn còn đang chờ xác nhận / chờ nhân viên**; dựa vào trần của kho (7 ngày) làm lưới an toàn, không tự đặt trần riêng | `OpsCoreReservationServiceImpl.java:334-348` (`MAX_HOLD_SINCE_FIRST_HOLD`), `OpsCoreReservationPort.java:69` | đơn chờ qua 48 giờ vẫn được gia hạn |
| M3-2 | Bỏ `MAX_STOCK_HOLD` 48 giờ ở vòng giữ hàng của luồng gọi xác nhận | `OrderIvrRecallService.java:271`, `:723-726`, `keepStock` `:1285-1295` | `keepStock` không dừng ở 48 giờ |
| M3-3 | Hạn bị kho cắt (phản hồi `expires_at` sớm hơn hạn xin) ⇒ hiểu là "kho sắp nhả vì tới trần tổng": báo nhân viên trên hàng chờ, không coi là lỗi kết nối, không hỏi lại mỗi phút vô ích | `OpsCoreReservationServiceImpl` (`extend` / `sendExtension`), `OrderIvrRecallService.keepStock` / `stockLapsed` / `onStockLost` | 1 ca: hạn bị cắt ⇒ cảnh báo đúng, không vòng hỏi lại |
| M3-4 | **Hạn xử lý hàng chờ nhân viên** (luật mới, D-m12-168 (4)): quá 48 giờ ⇒ nhãn "chờ lâu" + nhắc; quá 6 ngày ⇒ đỏ "kho nhả sau 24 giờ", buộc nhân viên chốt Xác nhận / Không xác nhận; hai mốc cấu hình theo chương trình (cạnh cài đặt Giờ Vàng / 24/7) | màn hàng chờ nhân viên (D-m8-144) + cài đặt chương trình | màn hiện đúng 2 mức; đổi cấu hình có hiệu lực |
| M3-5 | Có kết quả ⇒ nhả hoặc chốt ngay: kiểm lại đường Không xác nhận / huỷ có gọi nhả M12 ngay (không đợi hết hạn) | luồng xác nhận đơn | ca: không xác nhận ⇒ M12 thấy RELEASED trong vài giây |
| M3-6 | Test + nghiệm thu: đồng hồ giả lập — đơn chờ qua cuối tuần (> 48 giờ) vẫn giữ; tới 7 ngày kho nhả ⇒ M3 báo mất hàng, không huỷ đơn; cập nhật luật `wp/luat-goi-m3.md` §5a | test M3, sổ m34 | test xanh; Phúc lên `.99` |

Cờ giữ hàng M3 trên `.99` vẫn TẮT sau khi lên bản; bật cùng V26/NK-b khi có tồn thật (D-m34-156).

## 4. M8 — phiên m8 · **không sửa mã**
- M8 chỉ gọi IVR và trả M3 kết quả cuối; hàng chờ nhân viên nằm ở giao diện M3 (D-m8-144). Luật gọi M8 không giữ hàng, không có mốc 48 giờ.
- Việc của m8: (a) ghi D-m8 trỏ D-m12-168 (luật giữ hàng mới: lưới 7 ngày, M3 có hạn xử lý); (b) kiểm khi hết luật gọi M8 trả "kết quả cuối"
  đúng lúc, để đơn vào hàng chờ nhân viên ngay (hạn xử lý M3 đếm từ đó); (c) cùng nghiệm thu chung mục 7.

## 5. Hợp đồng — phiên lead
- `ginsengfood-contracts`, hợp đồng nối M3 (ops-core ghim `a57a11f`): `x-provider-limits` trần tổng **2880 → 10080 phút** (cấu hình, trần cứng
  43200), cửa sổ mỗi lượt giữ **1560** như cũ; câu mô tả "tới mốc thì kho tự nhả" giữ, thêm "nhả vì tới trần có lý do riêng".
- Cùng lượt: 5 câu chữ quy đổi hộp/thùng (`hop-thu/lead-2026-11-30-m12-hop-dong-quy-doi-hop.md`).
- Sau commit: m12 nâng gitlink ops-core; Phúc nâng ghim M3 (M3-131, đang `a3b4bbf84`). Hộp thư: `hop-thu/lead-2026-12-01-m12-bo-tran-48-gio.md`.

## 6. Chú Dũng — Toàn báo
Thêm một đoạn vào tin `ra-soat/2026-12-01-tin-chudung.md`: luật giữ hàng tối đa 48 giờ chú chốt 16/11 nay đổi thành lưới an toàn 7 ngày, vì đơn
chờ gọi xác nhận qua cuối tuần bị nhả oan; M3 có hạn xử lý để đơn không treo; kho có danh sách giữ hàng lâu để thấy.

## 7. Thứ tự và mốc đề xuất
| Ngày | M12 | M3 (Phúc) | M8 | Lead |
|---|---|---|---|---|
| 02/12 | Toàn duyệt m12.285/286 → coder M12-1…6 | nhận kế hoạch, ước giờ | ghi D-m8 | sửa hợp đồng |
| 03/12 | verifier Nguy hiểm → lên `.99` (lệnh Toàn) | làm M3-1…5 | kiểm trả kết quả cuối | — |
| 04–05/12 | nâng gitlink hợp đồng | test M3-6, Phúc lên `.99` (cờ vẫn tắt) | — | — |
| trước 07/12 (V26) | nghiệm thu chung: đơn thử `M8_RULES` khách không nghe máy → hàng chờ nhân viên → giữ hàng còn sau 48 giờ (đồng hồ giả lập ở lab hoặc cấu hình trần ngắn trên lab) → nhân viên chốt → M12 thấy CONFIRMED / RELEASED đúng | | | |

## 8. Rủi ro
- **Đổi luật chủ hệ thống mà chú chưa biết** (D-lead-051: giữ luật chú) ⇒ mục 6 phải gửi trước khi lên máy.
- Cấu hình tỷ lệ tồn đang **100%** (`M12_ALLOCATION_MAX_SHARE_PERCENT`, D-m12-162): giữ 7 ngày nghĩa là một đơn chờ có thể chiếm hết một SKU tới
  7 ngày ⇒ M3-4 (hạn xử lý) và M12-4 (danh sách giữ lâu) là bắt buộc, không phải phần thêm.
- Lệch số giữa M12, M3, hợp đồng trong lúc lên lệch nhau: không gây lỗi (số nhỏ hơn thắng) nhưng nghiệm thu mục 7 chỉ đúng khi cả ba đã lên.
- Không có tồn thật trên `.99` ⇒ nghiệm thu thật phải chờ mẻ đầu (WP-ME2); trước đó chỉ kiểm ở lab.
