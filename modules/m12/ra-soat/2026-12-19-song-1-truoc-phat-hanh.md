# M12 · Kết quả sóng 1 trước phát hành

Nguyễn Quốc Toàn · 19/12/2026 · [Kế hoạch sáu vấn đề](../ke-hoach/2026-12-19-sau-van-de-truoc-phat-hanh.md) · [Bảng sẵn sàng](../SAN_SANG.md)

**Đã sửa hai lỗi tại máy và lập bộ đối chiếu cho lỗi thứ ba.** Có 252/252 ca chọn lọc đạt sau sửa. Chưa đẩy mã, chạy CI, đổi dịch vụ hoặc triển khai. Kết quả này chưa đủ để mở bán.

| Việc | Commit tại `main` của ops-core | Đã kiểm | Phần còn mở |
|---|---|---|---|
| [2 · Nhả cách ly](../wp/M12-CACH-LY-1912.md) | `0503f171f` | 51/51 ca kho bằng HTTP và PostgreSQL tạm | Vai duyệt, kiểm chéo và thao tác với M3 cùng bản |
| [3 · Đơn theo lô](../wp/M12-DOI-SOAT-1912.md) | `46efae63c` | 27/27 ca dữ liệu giả. 10/10 ca hợp đồng V1 hiện tại | Chưa sửa danh sách khách trong ứng dụng. Chờ duyệt trước khi nối nguồn M3 |
| [6 · Đổi hồ sơ xưởng](../wp/BC10.md) | `71f05f2e9` | 164/164 ca trên app xưởng, kiểm kiểu và build | Thiết bị xưởng, Admin, tệp thật và người thử theo vai |

## Hai việc cần chú Dũng chốt

1. **Ai được duyệt phiếu nhả tồn cách ly.** Giữ yêu cầu người lập và người duyệt khác nhau, có lý do, bằng chứng, không còn hồ sơ hiệu lực hoặc khóa bán lúc áp dụng. Sóng này không cấp thêm quyền.
2. **Phạm vi lô nhập ngoài và cách xác định đơn liên quan.** Đề xuất chỉ rõ định danh lô nhập ngoài riêng, lần theo từng phân bổ tới chứng từ xuất. Tách lượng đang giữ, đã xuất chưa rõ giao, đã giao và đã trả. Thiếu nguồn thì hiện chưa xác định. Chỉ đếm mỗi đơn một lần ở phần tổng, giữ chi tiết từng dòng. Nguyễn Quốc Toàn và Phúc cần thống nhất nguồn M3. [Đề xuất ở mục 3](../ke-hoach/2026-12-19-sau-van-de-truoc-phat-hanh.md#3-từ-lô-nhập-ngoài-tìm-đúng-các-đơn-liên-quan) chưa được áp vào ứng dụng.

## 2. Hàng trả và lô nhập sau

Giữ nguyên phần xử lý của [WP14 mục 10](../../lead/ra-soat/2026-12-18-wp14-ket-qua.md). Tệp `EfInventoryRestrictionReader.cs` có SHA-256 `6172ba517272daff30c9e60283f6f1ff80732720e145d643cd464d221f8277ad`, khớp bản đã bàn giao. Đã mở rộng bài kiểm phạm vi và thêm hai ca đóng qua API.

Trên mã kho `398df8a13`, 18/41 ca trượt, gồm 12/28 ca của bốn sản phẩm và 6/11 ca kiểm phạm vi. Hai ca khóa bán đã đạt. Sau sửa, cả 41 ca đạt. Thêm hai ca đóng nghiệp vụ và tám ca cách ly, nhả một phần, gửi lặp, áp dụng đồng thời, kiểm số dư và bút toán. Tổng là 51 ca.

| Tình huống áp cho BeautySAM, BojoSAM, NeuroSAM và PowerSAM | Trước sửa | Sau sửa |
|---|---|---|
| C1 · Nhận trả bình thường, không có hồ sơ | Bán được 8 | Vẫn 8 |
| C2 · Đã phân tích, chưa khóa mã | Áp dụng 200, bán được 8 | 409, giữ 2, bán được 0 |
| C3 · Đang khóa mã | 409, bán được 0 | Vẫn 409 và 0 |
| C4 · Đã gỡ khóa mã, hồ sơ còn mở | Áp dụng 200, bán được 8 | 409, giữ 2, bán được 0 |
| C5 · Hồ sơ đã đóng, nhận hàng trả của A | Cách ly 2, nhả riêng mới bán được 8 | Giữ nguyên |
| C6 · Nhập B khi chưa có hồ sơ | B khả dụng 3 | Vẫn 3 |
| C7 · Nhập B sau lúc đóng, có đủ chứng cứ phạm vi | B bị giữ cả 3 | B khả dụng 3, không bị giữ |

Hai dòng C2 và C4 có 6 hộp khả dụng trên sổ và 2 hộp cách ly sau khi bị chặn. Số bán được của cả lô là 0. Không phát sinh bút toán hay nhật ký áp dụng thành công. Tính trên bốn mã, C2, C4 và C7 đổi đúng 12 dòng, giữ nguyên 16 dòng còn lại.

**Phân biệt dữ liệu dựng và đường nghiệp vụ.** Bộ C1–C7 dùng cách dựng hồ sơ đã đóng của WP14, gồm thời điểm đóng. Thiếu thời điểm đóng có ca riêng, vẫn giữ hàng để kiểm. Hai ca mới trong `ExternalFinishedGoodsLotIntegrationTests.RecallClosure.cs` dùng HTTP để mở và phân tích hồ sơ, khóa SKU, nhận trả, thu hồi, duyệt hướng xử lý, tải và duyệt bằng chứng khắc phục (CAPA), gỡ khóa và đóng. Chưa duyệt bằng chứng thì không đóng được CAPA. Không cập nhật trực tiếp trạng thái đóng bằng SQL ở hai ca này.

- Trả 2 hộp đã xuất từ lô A có 10 hộp. Người lập tự duyệt bị từ chối. Người khác duyệt nhưng hồ sơ còn mở thì áp dụng trả 409. Đóng hồ sơ vẫn giữ 2 hộp, không tự nhả. Nhập B mới 3 hộp, số bán được là 3.
- Không có hồ sơ khác thì áp dụng một lần, A bán được 10, B bán được 3. Gửi lại không cộng trùng. Nếu phát sinh hồ sơ mới ngay trước lúc áp dụng, A vẫn cách ly 2, tổng bán được chỉ có 3 từ B. Số bút toán của A không đổi.

## 3. Đơn theo lô

Bảng dự kiến được viết độc lập với phép đối chiếu trong `tools/uat/lab-fixtures/recall-lot/`. Đơn 01 có B ở phân bổ đầu và A ở phân bổ thứ hai. Với A, chỉ 01 đã giao 2, trả 1, còn 1. Đơn 02 giữ 1. Đơn 03 chỉ có B nên bị loại. Thử cả bán lẻ, nhà phân phối và quà. Khi mất chứng từ giao, kết quả là chưa xác định. Bổ sung lại và phát lại sự kiện vẫn chỉ có một dòng. Đã phát hiện và chặn hai trường hợp thiếu mã đơn hoặc số dòng trong bộ mẫu.

**Giới hạn hiện tại.** Lược đồ `recall-case-create-request.schema.json` của hợp đồng `36d42b691` liệt kê `LOT`. Kiểm HTTP của `POST /v1/recall-cases` xác nhận máy chủ từ chối bằng 422 và `RECALL_SCOPE_TYPE_NOT_SUPPORTED` trước khi tạo hồ sơ. Đường khóa bán dùng `LOT` cho lô nguyên liệu. Chưa có căn cứ dùng nó cho lô thành phẩm nhập ngoài. Mười ca đạt xác nhận hành vi hiện tại. Lỗi danh sách khách trống vẫn mở.

## 6. Đổi hồ sơ xưởng

Trước sửa, 7/18 ca thành phần trượt, gồm cả bốn ca đổi trực tiếp. Sau sửa đạt 18/18 trong 164 ca liên quan. M03 vệ sinh, M10 kiểm kê, M18 hao hụt và M19 tiêu hủy đều qua cả hai cách chuyển, đổi thẳng và tìm lại.

- Chọn lại cùng hồ sơ giữ nội dung. Chuyển sang hồ sơ khác xóa thời điểm, dữ liệu nhập tạm và ghi chú. Hai loại hồ sơ trùng mã định danh vẫn tách riêng.
- Tệp được chọn muộn từ màn trước không đi vào hồ sơ đang mở. Nháp đã lưu giữ đúng tệp, mở lại được khi mất mạng. Nháp M18 cũ giữ thời điểm gốc khi chọn lại công đoạn.
- Còn thử trên thiết bị và Admin cùng bản với 1, 5, 12 tệp, đúng vai, so nội dung và kiểm lại đủ 21 đường. Lỗi liên kết vị trí M10 ở Admin theo dõi riêng.

## Cách kiểm lại và phạm vi bằng chứng

- Kho dùng bản nền `398df8a1374bda8ab107d6579d0a57eeb232dab8` với riêng thay đổi mục 2. Cấu hình MSBuild tạm loại 14 tệp C# ngoài phạm vi, lấy bản nền của tệp đã theo dõi. Bản đối chứng dùng cả bộ đọc hạn chế tồn từ mã nền. Nạp thêm `Lot14.cs` của WP14. PostgreSQL 18 và Redis do Testcontainers tạo cục bộ. Không dùng DB chung.
- Bộ lọc tích hợp gồm `Wp14ExternalRecallCheck`, `ExternalFinishedGoodsRecallScope14Tests`, `ExternalFinishedGoodsRecallSaleLockIntegrationTests` và hai nhóm `HoldRelease_`, `Quarantine_` trong `WarehouseInventoryWritePathIntegrationTests`. Kiểm V1 chọn các ca phạm vi, tạo hồ sơ và khóa bán của `RecallCaseV1ScopeApiContractTests`.
- Chạy `node --test tools/uat/lab-fixtures/recall-lot/reconcile.test.mjs` và `node --check` trên cả ba tệp.
- Dùng `pnpm --filter @ginsengfood/shopfloor-pwa run test --no-cache` với tám tệp trong `tests/frontend/shopfloor-pwa/unit/`. Các nhóm là `evidence-points-component`, `evidence-points`, `evidence-rules`, `evidence-draft-recovery`, `evidence-sync-receipts`, `evidence-reuse`, `offline-evidence-metadata-write` và `offline-sync-ownership`. Kiểm `tsc --noEmit --incremental false` và `next build` với địa chỉ HTTPS dành cho thử nghiệm. Đã đối chiếu hai tệp Next tự sinh với bản trước sau khi hoàn nguyên.
- Kết quả chi tiết tại máy nằm trong `modules/m12/ra-soat/evidence/2026-12-19-song-1/` và `.artifacts/m12-s1912/` của ops-core. Không đưa nhật ký thô vào kho công khai.
- Đã đọc lại M12-203 và M12-219 đang làm, M12-220 chờ rà. Sổ tuần `9bc47ed7d` ghi riêng sáu mục. Đưa BC10 và phần cách ly vào cổng Nguy hiểm. Hạn cháo, Pilot và hạn combo thuộc các sóng tiếp theo.
