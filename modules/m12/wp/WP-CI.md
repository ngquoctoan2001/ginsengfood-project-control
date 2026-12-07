# WP-CI — Bộ kiểm GitLab và lịch đêm

Trạng thái: ĐANG LÀM · Mức: Thường · Mốc A/C · Sheet M12-005 · SHA `980984e66`.

## Phạm vi

- Phiên chính vận hành GitLab. Chạy pipeline web bộ đủ và ghim biến đối chiếu SHA cho job JWT. Cổng `deploy-99` giữ thao tác tay theo D-m12-187.
- Tìm lịch hiện có, dùng API nếu có quyền. Cron `30 1 * * *`, `Asia/Bangkok`, nhánh `main`, lịch hoạt động, không cần biến. GitLab schedule chạy nhóm kiểm, bỏ dựng ảnh, deploy và receipt JWT theo `tools/ci/README.md`.
- Đạt khi pipeline đúng SHA trả kết quả kiểm và lịch được đọc lại với mốc chạy kế. Thử tải dùng lab và ghi kết quả riêng.

## Diễn biến

- 11:09 07/12 · [Pipeline #3162170462](https://gitlab.com/nqt20102001/ginsengfood-ops-core/-/pipelines/3162170462) tạo từ giao diện GitLab, đủ 14 job, branch `main`, SHA `980984e66c589b6a2c6c34b98e07dfc97ce51e77`. Job `deploy-99` #18702883114 hiện manual, chưa chạy.
- 07/12 · API `/user` và `/pipeline_schedules` trả HTTP 403 `insufficient_scope` khi dùng quyền Git hiện có. Giao diện Chrome đã xác thực, danh sách lịch trống, form 01:30 đã điền để Toàn tạo theo phương án A. [Form lịch](https://gitlab.com/nqt20102001/ginsengfood-ops-core/-/pipeline_schedules/new)
- 07/12 · `source-boundary` đạt. [Job lịch sử JWT](https://gitlab.com/nqt20102001/ginsengfood-ops-core/-/jobs/18702883109) dừng với `RECEIPT_BINDING`. Đối chiếu cục bộ trên đúng SHA bằng Gitleaks 8.30.1 đúng SHA-256 công cụ, profile, ignore và phạm vi lịch sử như CI cho **5 finding**, verifier tại SHA yêu cầu **3**. Mới xác nhận chênh lệch số lượng. M12-005 cập nhật Đang làm. Tới 11:29 các job khác còn chạy hoặc đang chờ, deploy manual.
- 11:40 07/12 · [Pester trên runner Linux](https://gitlab.com/nqt20102001/ginsengfood-ops-core/-/jobs/18702883102) đỏ 7 ca: GiamSat99 mail 5, CI01 tương thích Windows PowerShell 5.1 1, CI03 định dạng timestamp 1. Backend-core, frontend và lane ApiContract đang chạy. Job deploy tiếp tục ở trạng thái manual.
- 11:48 07/12 · 14 job có 1 xanh, 4 đỏ, 3 đang chạy, 2 chờ runner và 4 chưa bắt đầu, gồm deploy manual. Hai job đỏ thêm là [backend-core](https://gitlab.com/nqt20102001/ginsengfood-ops-core/-/jobs/18702883103) (3/6 bước đỏ, có 7 unit lỗi trong 11.322 ca) và [frontend](https://gitlab.com/nqt20102001/ginsengfood-ops-core/-/jobs/18702883104) (3/13 bước đỏ, có ca PWA QC và ghép máy). Lưu lỗi theo SHA để rà trước vòng CI mới.
- 07/12 · Kiểm tải khởi động trên lab PostgreSQL riêng, endpoint `/health/ready`: 30/30 trả 200, bốn lượt đồng thời. p95 49 ms ở lab clean-ops, 33 ms ở lab đầy đủ fixture. Còn thử tải nghiệp vụ trước G7. [Kết quả lab](WP-UAT-ME.md)
- 13:56 07/12 · Pipeline gốc kết thúc lỗi, 3 đạt, 7 lỗi, 4 bỏ qua. Integration có 5 lỗi trên 2.511 ca. Đã sửa và kiểm lại đạt cả 5 ca trên PostgreSQL cục bộ. `deploy-99` bị bỏ qua.
- 07/12 · Pester và scanner PowerShell kiểm lại đạt. D-m12-189 xác nhận hai dấu vân tay mẫu. Quét lịch sử độc lập giữ đúng ba phát hiện theo verifier. Còn Governance, kiểm cả bộ admin trên candidate sạch và đồng bộ hợp đồng ngoài. M12-005 tiếp tục Đang làm. [Biên bản CI](../ra-soat/2026-12-07-ci-3162170462-va-uat-lab.md)
- 07/12 · `550d7c49a` xử lý thêm năm lỗi Governance. Chuyển đúng thư mục hai tệp partial của repo phiếu, khớp namespace cấu hình EF, tách bảng trạng thái dashboard và trợ giúp validator MRP, sửa kiểm tĩnh vùng nguồn và phạm vi truy xuất. Governance đạt 1.124/1.133, còn 9 lỗi. Build hạ tầng đạt. PostgreSQL riêng đạt 10/10 ca dashboard, truy xuất cùng vùng nguồn và trần giữ 7 ngày. Ca chạm trần kiểm đúng bản ghi outbox. Lượt nhận ở web trên `.99` chưa chạy. M12-005 đã cập nhật và đọc lại trên Sheet. [TRX Governance](<C:/Projects/ginsengfood-ops-core/.artifacts/ci-3162170462-backend/governance-tiep-0712-final.trx>) · [TRX Integration](<C:/Projects/ginsengfood-ops-core/.artifacts/ci-3162170462-backend/governance-tiep-0712-integration-final.trx>)
