# M12-225 · Bảng Admin và liên kết chứng từ · 19/12/2026

**CHỜ RÀ · 17h12** · Nguyễn Quốc Toàn yêu cầu bấm dòng mở đúng hồ sơ, bỏ lối xem trùng, liên kết mã liên quan, nhận diện SKU của cả ba loại phiếu và sửa bảng lô.

| Đầu phiên 16h28 | Ghi nhận |
| --- | --- |
| Mốc | Máy cá nhân `main a8d740101`, GitLab .66 `f9ad49f04`. Giữ mốc 53% toàn module ngày 09/12 và 57,2/100 cho tám tiêu chí ngày 19/12. Chưa nghiệm thu. |
| Đang dở | M12-223 mở chi tiết theo ID, nhóm nguyên liệu. M12-224 sửa báo lỗi. Có 177 tệp đã đổi và 31 đường dẫn mới lúc nhận việc. BC06, BC08, BC10, BC12 theo sổ cũ. |
| Phối hợp | Chờ từng khoá giao nhau, giữ các thay đổi của cả hai phiên. Không dừng tiến trình. Chưa cần quyết định nghiệp vụ mới. |
| Cách kiểm | Kiểm từng bảng theo quyền, đường dẫn từ mã và thao tác chuột, bàn phím. Thử phiếu thuộc nhiều lệnh không đặt bộ lọc, cả khi thiếu liên kết. |

Theo yêu cầu ngày 19/12, đặc tả `warehouse-raw-finished/07_ADMIN_WEB_UX_SPEC.md` §2–3, `modules/08_MATERIAL_ISSUE_RECEIPT.md` §4 và `modules/16_ADMIN_UI.md` §5 của ops-core. Giữ nhóm theo M12-QT-028, quyền và điều kiện ký. Không thay đổi cách nhập, xuất, nhận, tính tồn hoặc ghi sổ.

| Gói | Phạm vi | Tiêu chí |
| --- | --- | --- |
| Hiển thị · loại 3 | Admin, các bảng thao tác và kiểm thử | Dòng mở chi tiết một lần. Mã khác mở đúng hồ sơ. Thao tác nghiệp vụ đơn lẻ vẫn dùng được. |
| Kho · loại 3 | Nhập bao bì, lô, tồn, sổ kho | Chỉ giữ thông tin chính. Hạn dùng, nguồn và bút toán dài không tràn cột. |
| Phiếu · loại 2 | Dữ liệu đọc của ba danh sách, kiểu sinh từ API và bảng phiếu | Đúng mã lệnh và SKU của từng phiếu, không gọi thêm theo từng dòng, không đổi cấu trúc cơ sở dữ liệu. |

## Cách dùng

| Bảng | Bấm vào dòng | Bấm vào mã liên quan |
| --- | --- | --- |
| Phiếu nhập bao bì | Mở phiếu nhập | “Tham chiếu mua” là số chứng từ mua do người nhận nhập. Nếu có phiếu yêu cầu mua bao bì đã xác nhận và được phép đọc, mở phiếu ấy qua khoá nhu cầu. Nếu không, mở mục chứng từ mua của phiếu nhập. Ô trống hiển thị gạch ngang. |
| Lô bao bì | Chỉ có chức năng xem. Mở hồ sơ lô, giữ mã lô nhà cung cấp và mã vật tư trong chi tiết | Danh sách còn mã lô nội bộ, tên vật tư và cột Loại hẹp hơn. Vẫn tìm được theo các mã đã ẩn. |
| Tồn nguyên liệu | Mở tồn của nguyên liệu bằng chuột, Enter hoặc phím cách | Mã lô mở đúng lô. Liên kết bút toán có đích riêng. Tên nguyên liệu hiển thị một lần và không lặp mã. |
| Lô nguyên liệu trong chi tiết tồn | Hạn dùng, nguồn và từng bút toán được xếp trên các dòng riêng, cho phép ngắt chuỗi dài | Phiếu nhập, nguồn gốc, nhà cung cấp, lô và bút toán có liên kết khi có khoá tương ứng. |
| Sổ kho nguyên liệu | Chỉ hiện tên nguyên liệu, thu cột Hướng | Dùng khoá lô của dòng ghi sổ để mở hồ sơ lô. |
| Yêu cầu, xuất và nhận nguyên liệu | Mở phiếu của dòng | Lệnh sản xuất và SKU dẫn tới hồ sơ riêng. Từ phiếu xuất mở được yêu cầu, từ phiếu nhận mở được phiếu xuất. |

Dòng có thể bấm dùng được cả bằng bàn phím. Bấm liên kết hay nút bên trong không mở kèm chi tiết dòng. Nếu bảng chỉ có một thao tác nghiệp vụ, thao tác đó nằm trong ô liên quan. Bảng có nhiều thao tác vẫn giữ cột riêng và điều kiện quyền, trạng thái của từng thao tác. Phạm vi rà thêm gồm danh mục, thiết bị, sản xuất, đóng gói, in, phát hành, kho thành phẩm, quản trị, báo cáo, MISA và phiếu vận hành.

Chỉ nối theo khoá hồ sơ thật hoặc bộ lọc được trang đích hỗ trợ. Thiếu quyền đọc hồ sơ đích thì mã vẫn là chữ. Khi chỉ có mã SKU, liên kết mở danh mục lọc theo mã. Các trường thiếu khoá như số phiếu xuất ở bảng trả dư, số phiếu nhận ở bảng chênh lệch, mã lô văn bản trong một số phiếu kế toán và MISA, mã QR túi và mã mẻ trong sổ QR vẫn là chữ. Cần bổ sung khoá từ nguồn nếu muốn mở thẳng.

## Bằng chứng trên máy cá nhân

- `ff7a77a6e` sửa ba danh sách tại API. Đọc theo nhóm yêu cầu của trang và nối với lệnh sản xuất, danh mục SKU. Phiếu nhận dùng chung lần tra phiếu xuất cho ba trường liên quan. Không lấy lệnh từ bộ lọc hiện hành. Ba hợp đồng bổ sung tổng cộng tám trường, không đổi cơ sở dữ liệu.
- `ProductionHandlerBehaviorTests` đạt 183/183, gồm hai ca mới về nhiều lệnh và thiếu liên kết. Ca tích hợp `ProductionMaterialWorkflowIntegrationTests` và ca hợp đồng `ProductionFlowEndpoints_Should_ReturnRealReferenceIds_When_CreatingFlow` đều đạt trên PostgreSQL tách riêng, không bỏ qua. Không seed hay sửa cơ sở dữ liệu dùng chung.
- `corepack pnpm run api:sync` đạt. Đã sinh lại OpenAPI, kiểm kiểu của Admin, app xưởng và truy xuất công khai. Admin dựng thành công bằng `next build` với địa chỉ API kiểm thử, không kết nối bản vận hành.
- Kiểm hợp đồng sản xuất và giới hạn độ dài loại đạt 9/11. Hai ca còn đỏ đã có trước lượt này, `EfDemandMrpRepository` dư 6 dòng và `EfSellableRepository` ngắn hơn mốc 6 dòng. Đã đối chiếu 12 tệp của hai lớp với `f9ad49f04`, không có thay đổi. Chỉ hạ mốc của hai lớp sản xuất vừa thu gọn.
- `bfe716407` sửa Admin. Chạy Vitest chọn lọc bằng `corepack pnpm --filter @ginsengfood/admin-web run test` với các tệp liên quan. Đạt 1.394/1.394 trên 130 tệp và 10/10 trên tệp kiểm tĩnh kho, tổng 1.404/1.404 trên 131 tệp khác nhau. Đã kiểm lại đủ 62 tệp kiểm thử có thay đổi. Đã tách kiểm trường gửi khi huỷ phiếu kho khỏi tên trường nhận lỗi. Chạy `typecheck:tests` đạt. Kiểm `git diff --check` từ `3c139dd96` tới `b2a86eeaa` đạt.
- Đã kiểm khi thiếu quyền, thiếu tên hoặc thiếu khoá, SKU ở nhiều lệnh không đặt bộ lọc, bấm liên kết trong dòng, Enter, phím cách và xuống dòng của ô hạn dùng cùng bút toán. Trước sửa có ca hiển thị phiếu thiếu mã và nút trùng. Kiểm kiểu xuống dòng qua thuộc tính giao diện, chưa đo hình ảnh trên Chrome.
- [M12-225 trên Sheet](https://docs.google.com/spreadsheets/d/1Fxftz_B9zQXCREcmDvvGjxqRwqI_ux1klOhoaCbIJnY/edit#gid=447650749&range=A226) đã đọc lại đúng trạng thái Chờ review, nhánh `main`, mã `bfe716407`. Sổ tuần `b2a86eeaa` chỉ thêm 11 dòng của việc này. Giữ nguyên 55 dòng M12-219 chưa lưu của phiên khác.
- Đã cập nhật đồ thị mã theo AST. Không thay đổi SQL. Kết quả kiểm trên máy trong `.artifacts/m12-bang1912/` của ops-core, gồm `final.log`, `warehouse-guard.log`, `build-final.log`, `unitplus.log`, `pg.log`, `contract.log` và `gov.log`.

## Còn kiểm

1. Kết nối lại tiện ích ChatGPT trên hồ sơ Chrome của công ty. Mở chi tiết tồn có nguồn và bút toán dài ở màn hình hẹp và rộng, xác nhận không đè chữ, thử liên kết chứng từ mua theo vai có và thiếu quyền đọc phiếu.
2. Kiểm chéo theo phân công, xác nhận đúng SKU của cùng một lệnh ở cả ba trang. Rà các mã còn thiếu khoá. Theo dõi hai lỗi ngưỡng độ dài ở phần tính nhu cầu và điều kiện bán riêng.
3. Chưa đẩy mã, chạy CI cùng phiên bản, triển khai, sửa cờ hay nghiệm thu. Điểm sẵn sàng giữ nguyên. Không có việc nhờ thay đổi dữ liệu thật.
