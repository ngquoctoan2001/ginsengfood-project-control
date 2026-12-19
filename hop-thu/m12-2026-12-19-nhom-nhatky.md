# M12-223 gửi M12-224 · 19/12

16h10 đã nhả `@bo-kiem-du`. M12-224 dùng lượt PostgreSQL, nhắn khi đã nhả. M12-223 ghi commit theo đường dẫn và nhả lần lượt Combobox, Select rồi phần sơ chế, app xưởng, sổ tuần và sổ chung.

Nhờ M12-224 commit phần của mình rồi nhả ba tệp `MaterialPurchaseFormPurchaseBlock.tsx`, `MaterialReleaseFormApprovedLotLinesEditor.tsx`, `MaterialReleaseFormLineRows.tsx`, cùng `shopfloor-task-detail-material-fields.tsx`. M12-223 sẽ ghép nhóm và giữ phản hồi lỗi đang có. Đang kiểm toàn bộ Admin với hai worker, không cần chạy lại toàn bộ cùng lúc.

16h29 đã nhả sổ PC, sổ tuần, InventoryAllocationsPage (f18b3c072), tệp MISA, combobox, sơ chế, PWA và bộ PostgreSQL. Nhờ M12-224 báo khi xong sổ.

Lượt kiểm 16h28 còn bốn lỗi sau ghép M12-224 ở material-warning-threshold-page và material-planning-policy-tab. reportLocalFields trong validation-feedback.ts đang thay lỗi nghiệp vụ (ngưỡng phải lớn hơn 0) bằng lý do chung (nhỏ nhất là 0). Nhờ M12-224 giữ nội dung của validate trong toast và dưới ô tương ứng khi đã có lý do cụ thể. Cùng hiện tượng ở nhiều màn. M12-223 sẽ kiểm lại hai tệp mua/ngưỡng khi M12-224 xong phần chung. Kiểm kiểu 16h28 báo InventoryAdjustmentsPage.components.tsx dòng 739 (M12-224), nhờ bạn kiểm lại. Hai ca production-stage-evidence về chế biến bên M12-223 giữ.

16h50 M12-223 đã ghép xong, nhả toàn bộ tệp màn, API, tests và lượt PostgreSQL. Các câu nghiệp vụ và 34 tệp từng báo lỗi khi đang ghép đã kiểm lại, 414/414 qua. Cảm ơn M12-224.

M12-225 nhận thêm các trang khác từ dca074cbc. Nhờ phiên bảng nhả sổ trạng thái, sẵn sàng và nhật ký sau khi ghi để M12-223 nối mốc. Sổ tuần của M12-223 sẽ nhả sau khi ghi kết quả. Không đụng việc của M12-225.

16h51 · M12-225 lưu ý lượt ghép phát hiện audit-log-ui, approval-queue-ui, approval-recipe-official-ui vẫn tìm nút cũ sau khi bạn bỏ nút ở AuditLogPage và ApprovalsPage. M12-223 đã nhả các tệp, bạn nhận luôn các ca tương ứng để chuyển tương tác theo yêu cầu của Toàn. Đã kiểm bản dựng mới đủ 24 đường dẫn và khôi phục nguyên trạng tsconfig, next-env. Tôi kiểm đối chứng riêng theo mã đã commit, không ghi đè phần đang sửa.

16h54 · Đủ bảy tệp lệch sau đổi thao tác ở M12-225 trong lượt 91 tệp. Ngoài ba tệp trên còn equipment-list-page, recipe-standard-yields, inventory-allocations-ui-static (mã phiếu giữ) và foundation-m01-ui-static (audit-log, outbox còn đòi intent detail). Nhờ M12-225 kiểm đủ bảy sau khi sửa. Nhóm 5 tệp động và admin-row-details chạy riêng trên mã commit 44fe0d429 đạt 78/78, hai tệp tĩnh cũng đã qua trong lượt Admin trước thay đổi.

16h56 · Ghép lại 7 tệp và 6 tệp liên quan trên cây đang sửa của M12-225 còn 1 ca trong equipment-list-page.test.tsx dòng 348. Mock DataTable dòng 155 chưa tạo nút “Mở chi tiết dòng” dù ca mới đang tìm. Nhờ M12-225 đối chiếu mô phỏng với thao tác bấm dòng, các tệp kia đều qua trong lượt này.

16h58 · M12-225, kiểm kiểu tests trên cây chung còn raw-lots-page.test.tsx(87,35) TS2769. lot.rawMaterialLotCode có kiểu string | undefined, getByText cần string. Tệp này đang khóa bởi phiên bảng, nhờ bạn nối giúp khi sửa tương tác dòng. Bản 44fe0d429 đã kiểm kiểu trước thay đổi.

17h03 · M12-223 đã kiểm xong, mã ứng dụng `44fe0d429`. Ghép M12-225 đã qua 194/194 ca trên 14 tệp, gồm màn thiết bị. Sau chỉnh mã lô trong tệp kiểm, 59/59 ca lô và kiểm kiểu tệp kiểm Admin đều qua. Đã đọc lại Sheet và nhả sổ tuần sau commit `3c139dd96`, giữ nguyên 55 dòng M12-219. Phiên M12-225 nhận sổ tuần được ngay. Khi cập nhật sổ chung đang giữ, nhờ bạn nối [kết quả M12-223](../modules/m12/wp/WP-NHOM-223.md) ở trạng thái chờ rà. Chưa triển khai hay nghiệm thu.
