# M12 · Đối chiếu quyết định, mã và tài liệu trước release · 07/12/2026

**Kết luận: chưa đủ điều kiện phát hành production.** Phạm vi lượt rà gồm mã backend và frontend, seed/migration, tài liệu luật đang áp dụng, hợp đồng M12–M3, runbook, cấu hình CI và bằng chứng nghiệm thu.

Ops-core `main` lúc mở lượt rà là `bca0803e3`. Đã fetch nguồn trước khi rà. Checkout ops-core có tệp đang làm nên giữ nguyên, không pull. Project Control được đọc từ `9a18f55` và đối chiếu thêm cập nhật D-lead-076 trong checkout chung. Repo hợp đồng sạch và pull fast-forward không đổi `HEAD` `84478844`. Trong lúc rà, remote hợp đồng tiến từ `1216e065` lên `84478844`, GitLab .66 và gitlab.com cùng tiến từ `6f020db5b` lên `bca0803e3`. Đã đọc lại cả ba remote. Ứng viên sau chỉnh sửa `4095c572a` còn ở máy, đi trước hai remote bốn commit.

## Đã chỉnh trên `main` cục bộ

| Chỗ lệch | Kết quả |
| --- | --- |
| SOP yêu cầu xác nhận phiếu giữ trong hạn. Handler còn cho xác nhận phiếu đã hết hạn trước lượt quét nhả. | `f7546caef` chặn theo giờ máy chủ ngay ở cổng chuyển trạng thái, trả `409 STATE_CONFLICT` đã có, giữ nguyên số lượng và sổ sự kiện khi bị chặn. Test tại trước hạn 1 giây, đúng hạn và sau hạn 1 giây. |
| Fixture lab dùng loại QC cũ và tự cố hoàn tất sau khi ký FRM-20. | `8b9b9bb0e` đọc `FINISHED_GOODS_QC` do FRM-20 đã ký tạo, dừng nếu thiếu kết quả đạt. Ca PostgreSQL chứng minh ký FRM-20 tạo đúng một inspection và đưa mẻ sang `INSPECTED`; phát hành và nhập kho là bước sau. |
| Seed 45 chưa cấp hai vai QC đã duyệt cho tài khoản mới của chú Dũng. | `3486ffbe4` bổ sung `R-QC-RAW` và `R-QC-PROD` vào seed tài khoản mới, ghim lại checksum. Bản vá `.61` giữ nội dung thời điểm triển khai cũ. Gán vai trên bản đang chạy theo màn quản trị và quyết định riêng. |
| Mục lục luật còn ghi 18 hộp/thùng và ±5%. Runbook M3 còn chỉ dẫn vận hành từ tháng 11 và chưa ghi ngoại lệ chạm trần 7 ngày. | `4095c572a` đồng bộ số hộp/thùng chờ Pilot, mặc định ±2%, 20 mẻ theo giới hạn hiệu lực và thao tác bật công khai từng QR. SOP test ghi Toàn phụ trách M12 và Phúc phụ trách M3. Bổ sung phân biệt tự lùi container và phục hồi DB, cùng kiểm `/health/ready` sau lượt lên. |
| 31 liên kết trong 5 runbook trỏ vào bằng chứng chỉ lưu cục bộ, làm guard tài liệu dừng. Hai quyết định trùng D-m12-191. | Giữ nguyên tham chiếu đường dẫn hồ sơ trong 5 runbook, bỏ liên kết Markdown tới file vắng trên clone. Giữ D-m12-191 cho duyệt `PRINTER_DEFERRED` chỉ trên lab, dùng D-m12-195 cho UI4–UI6 và cập nhật dẫn chiếu. |

## Kết quả đã kiểm

- 16/16 API trên PostgreSQL, gồm ba ca sát hạn và các ca tự nhả đã có. 1/1 ca PostgreSQL FRM-20 theo luồng ký biểu mẫu. [TRX giữ hàng](<C:/Projects/ginsengfood-ops-core/.artifacts/m12-release-review-0712/allocation-expiry.trx>) · [TRX FRM-20](<C:/Projects/ginsengfood-ops-core/.artifacts/m12-release-review-0712/form-driven-qc.trx>)
- 65/65 Governance lọc, 4/4 schema smoke roster, 56/56 test fixture. Manifest kiểm đủ 49/49 hash seed. [TRX Governance](<C:/Projects/ginsengfood-ops-core/.artifacts/m12-release-review-0712/release-governance.trx>) · [TRX roster](<C:/Projects/ginsengfood-ops-core/.artifacts/m12-release-review-0712/pilot-roster.trx>)
- Lab PostgreSQL 18 từ rỗng qua 177 migration, chạy seed hai lượt và kiểm dữ liệu seed đạt. Truy vấn xác nhận đủ hai vai QC đã duyệt. Container và tệp kết nối tạm đã được công cụ lab dọn. [Log seed](<C:/Projects/ginsengfood-ops-core/.artifacts/m12-release-review-0712/seed-lab.log>)
- OPS11 đạt, quét 56 runbook. OpenAPI 669 thao tác, 4 ngoại lệ được ghi, ba client đồng bộ. Sổ tay UAT có 639 chức năng, Markdown và Excel khớp 2.405 mã ca, 801 công thức đã tính và 0 ca mồ côi. Bộ này còn ở trạng thái mẫu `Chưa test`. [Kiểm sổ UAT](<C:/Projects/ginsengfood-ops-core/.artifacts/m12-release-review-0712/uat-catalog-verification.json>)

## Việc còn chặn release

| Cổng | Việc cần có bằng chứng |
| --- | --- |
| G7 · CI đúng SHA | Gitlink `84478844` đã có trên remote hợp đồng. Pipeline `3162170462` của `980984e66` đỏ 7 job. Cần lượt GitLab `web` đầy đủ đúng SHA ứng viên sau chỉnh sửa và biên nhận JWT. Lịch đêm API trả 403. Chuyển CI sang .66 theo WP-CI66 vẫn là việc riêng. [WP-CI](../wp/WP-CI.md) |
| G3 · Bảo mật | Candidate gate còn cần quét image/SBOM có công cụ ghim đúng môi trường và staging DAST hợp lệ. Lane DAST hiện ràng buộc Windows, có khoảng trống pin Linux cho Syft/Cosign. JWT đã xoay và thu hồi theo D-m12-150. [Gate GitLab](<C:/Projects/ginsengfood-ops-core/.gitlab-ci.yml:604>) |
| G4–G6 · Khôi phục và vận hành | Có bằng chứng khôi phục 01/12 trên bản cũ. Cần thử khôi phục đúng ứng viên và đối chiếu smoke `/health/ready`. Phần quay lui tự động của `.99` lùi container, dữ liệu có quy trình riêng. [Sẵn sàng](../SAN_SANG.md) |
| G2 · M12–M3 | Cần xác minh U05/U06/U08/U10, khớp 23 SKU và nhận/giao lại webhook có chữ ký đúng cặp bản. Phúc đã quan sát tuyến mạng và phản hồi 401 cho lượt không ký. Chưa có audit đối chiếu để quy lệnh nhả đơn 616 cho người nào. [WP-NKB](../wp/WP-NKB.md) |
| G1, G7, G8 · Xưởng | Lượt 109 mã có 16 UI đạt, 1 lỗi UI, 7 API đạt, 19 API một phần, 16 bị chặn và 50 chưa chạy. E05-F22-T04 yêu cầu lọc Kết quả phiếu vệ sinh, hiện cả trang và API danh sách thiếu bộ lọc đó. E2E-01 còn phải chạy lại mẻ A1 với fixture đã sửa qua KQCT, phát hành, nhập kho, truy xuất. M12-010 còn 0/11 và 0/3 chữ ký. [WP-UAT-ME](../wp/WP-UAT-ME.md) · [Biên bản](../wp/M12-010-bien-ban-27-11.md) |

Icon PWA chờ logo theo D-m12-166 và phần sổ tuần đang làm nằm ngoài các commit chuẩn bị release. Lượt rà dùng lab riêng và commit cục bộ, không push hoặc triển khai.
