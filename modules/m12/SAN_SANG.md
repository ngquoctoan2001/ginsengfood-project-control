# Sẵn sàng — M1–M2 Operational Core

**07/12/2026 · 53% sẵn sàng (48% ngày 01/12) · Chạy thật ĐỎ.** Mốc bàn giao 15/11 và mốc chạy xưởng 30/11 đã qua. Đóng gói chuẩn và kho thành phẩm lên bậc chạy thử nhờ 28 mẻ thử trên `.99`. Cổng bán M12–M3 và nghiệm thu xưởng vẫn chưa đạt.

- **Mã và bản đang chạy.** Mốc đầu sóng `980984e66` ở GitHub và GitLab. Sổ triển khai ghi `.99` chạy `df6cbf04c` từ 05/12 21:36. Hai SHA chỉ khác tài liệu theo dõi. Sáng 07/12 có bốn dịch vụ khoẻ, `ready` 200, 4/4 QR đúng lô, 4/4 mẫu dung sai ±2% từ ảnh API. Sóng 1 đã đọc hai màn dung sai và quy cách bằng tài khoản có quyền. Nguồn ops-core `docs/plans/2026-12-05-theo-doi-yeu-cau-chu-dung.md` và [WP-TO](wp/WP-TO.md).
- **Kho và trang bán.** 28 mẻ dữ liệu thử đã phát hành và xác nhận nhập kho 41.200 hộp cháo ở 18 SKU; C9 giữ 0; bốn SKU TPCN có 3.380 hộp. Lượt 04/12 ghi bản đồng bộ kho M3 khớp 23/23, bản chiếu phục vụ website lệch 23/23 và C9 còn báo mua được. Sổ 07/12 ghi M3 `d8fdd64b3`, hợp đồng `a3b4bbf84`. Cần đọc lại cờ và đối soát khi Phúc đưa ứng viên lên. [Hồ sơ kho](wp/NHAP-KHO-18-SKU-TIEN-DO.md) · [Cổng ghép hai sổ](ra-soat/2026-12-04-m12-m3-nghiem-thu.md) · [Mốc M3](../m34/TRANG_THAI.md)

## Hạng mục lõi

Giữ trọng số cũ. 50 = có kiểm tự động; 75 = đã qua luồng thử trên máy chủ; 90 = chủ dự án nghiệm thu theo phiếu. Lượt 28 mẻ dùng dữ liệu thử, kết hợp giao diện và API theo vai. Các nhánh mới chỉ có kiểm cục bộ giữ ở mức bằng chứng tương ứng. [Thang chung](../../chung/CONG_PRODUCTION.md#1-thang-sẵn-sàng)

| Hạng mục | TL | Bậc | Bằng chứng và điều kiện lên bậc |
|---|---:|---:|---|
| H1 Dữ liệu gốc, công thức, chốt chạy thử | 10 | 50 | Chốt pilot `f69052341`: unit 211, integration 42, SchemaSmoke 248, Vitest 141. Có dữ liệu và công thức cho 28 mẻ thử, KQCT còn kết luận tạm. WP-ME2 xác nhận dữ liệu xưởng, KQCT và đề nghị chốt chính thức. |
| H2 Kế hoạch theo mẻ, MRP, lệnh và app xưởng | 15 | 50 | `930922b09`: unit 1.206, integration 11. Chuỗi thử đã qua kế hoạch/lệnh/công đoạn; MRP theo ngày và U05 đã kiểm cục bộ, ca M12-145 và app trên Android còn mở. WP-ME2, WP-UAT-ME, WP-NT2 và WP-NKB. |
| H3 QC, quyết toán và phát hành mẻ | 10 | 50 | QTM đã qua hai lượt verifier, các lỗi đã sửa và đã kiểm đột biến băm (D-m12-186). Có 26 QTM ký theo vai trong lượt thử, 28/28 mẻ phát hành. Quyết toán trả dư và dung sai mới còn ca ký trên bản hiện tại; KQCT chờ chú Dũng. WP-ME2, WP-NT2. |
| H4 Đóng gói chuẩn, QR, bao bì và gói lẻ | 10 | 75 | Luồng đóng gói chuẩn đã chạy đủ gói/hộp/thùng và ghi in tay cho 26 mẻ, 26/26 QR công khai trả 200 đúng sản phẩm và lô. TO-03 đổi thùng và TO-08 combo còn kiểm đúng quyền, dữ liệu xưởng và tem. WP-ME2, WP-NT2, WP-TO. [Sổ chạy thử](wp/NHAP-KHO-18-SKU-TIEN-DO.md) |
| H5 Kho, tồn bán được và TPCN lô ngoài | 10 | 75 | 28/28 mẻ xác nhận FRM-22; đã đọc sổ và tồn bán được 18 SKU cháo cùng bốn SKU TPCN; C9 bằng 0. Cần Lan xác nhận chứng từ, kho, đơn vị, lượng theo mẻ và ghép đối chiếu M3. WP-ME2, WP-NT2, WP-NKB. [Hồ sơ đối chiếu](ra-soat/2026-12-04-m12-m3-nghiem-thu.md#đối-chiếu-1612-ngày-0412) |
| H6 Truy xuất, thu hồi và trang công khai | 10 | 50 | Public QR chạy thử đạt; lần kiểm 07/12 4/4 đúng lô. Luồng thu hồi phân theo lô đã kiểm PostgreSQL (TO-04), còn U08 ghép đúng kiện giao và năm ca thiết bị Android. WP-NKB, WP-NT2. |
| H7 Cầu nối MISA | 5 | 30 | UAT L 73/73, M 42/42 trên lab, adapter chạy thật còn chặn. Hoãn D-m12-002, giữ trọng số để so với các lần chấm trước. |
| H8 Kết nối M3 | 10 | 50 | NK-b phía M12 qua verifier `359346380`, nằm trong `df6cbf04c` và ghim hợp đồng `1216e0659`. M3 đọc 23 mã, đã nhận webhook kho. Chờ ứng viên M3 xử lý bản chiếu và một đơn đi qua giữ/nhả đúng hai sổ. WP-NKB. [Bằng chứng provider](wp/WP-NKB.md) |
| H9 Cổng phát hành và bảo mật | 10 | 50 | P0–P7 và JWT đã xử lý (D-m12-149/150); bốn việc tay P7 đạt 02/12. Có kiểm nguồn/DB ở lượt lên `df6cbf04c`, còn bộ đủ và các mục bảo mật ở G3/G7. WP-CI, WP-P7T. |
| H10 Vận hành và bàn giao xưởng | 10 | 40 | Đã có triển khai, giám sát, cảnh báo tới Toàn và diễn tập khôi phục DB riêng. Phần bàn giao ca trực thứ hai, diễn tập quay lui cả bản và tập huấn xưởng còn mở. WP-HYP2, WP-DR, WP-NT2. |
| **Tổng** | **100** | **53** | H4 và H5 từ 50 lên 75, mỗi hạng mục có trọng số 10. |

Mở rộng: in tem tại xưởng và MISA thật hoãn; icon PWA chờ logo (D-m12-166); quét ảnh/SBOM/DAST theo D-m12-090; WAL/PITR xem lại khi có mẻ thật đều (D-m12-172); SVC-M7 theo WP46, M6 và đối soát M9/AMIS theo phạm vi liên module riêng. M7/M8 liên quan Giờ Vàng và huỷ đơn được giữ trong các ca ghép tương ứng.

## Cổng G1–G8

| Cổng | Trạng thái | Bằng chứng và điều kiện còn thiếu |
|---|---|---|
| G1 Chức năng lõi | Chưa đạt | 28 mẻ chứng minh luồng thử. Xưởng cần tự chạy mẻ Pilot và mẫu đại trà có chữ ký QTM, chốt KQCT và hoàn thành các mục nghiệm thu. |
| G2 Liên module | Chưa đạt | Webhook tồn đã bật từ 03/12. Giữ 26 giờ/lượt, tổng mặc định 7 ngày, trần cứng 30 ngày. M3 còn bản cũ; cần hồ sơ đúng cặp và kết quả 23 SKU, A1 giữ/nhả, C9 bị chặn, U05/U06/U08/U10 và các ca bắt buộc trong WP-NKB. |
| G3 Bảo mật | Chưa đạt | Đã đóng JWT cũ, P7 thực hành đạt, escrow ngoài máy. Còn SEC-11, nợ S3, cổng 80/HSTS, giới hạn tần suất tệp công khai và allowlist `/v1` từ /24 về /32 khi Phúc xác nhận IP ổn định. Cổng ứng viên chính thức còn chặn ở quét ảnh/SBOM/DAST (ops-core `.gitlab-ci.yml:604`). |
| G4 Dữ liệu | Chưa đạt | CI kiểm DB mới và seed; deploy sao lưu và nâng DB đang chạy. Bản 01/12 khôi phục thử trên máy riêng 6,3 giây, 167 migration, 221/221 bảng khớp. Cần diễn tập khôi phục bản ứng viên gần nhất; RPO khoảng 24 giờ được chấp nhận trong giai đoạn thử. |
| G5 Triển khai | Chưa đạt | Pipeline rút gọn 05/12 ghi kiểm nguồn/DB/dựng ảnh đạt, deploy có sao lưu và migrate; smoke 07/12 đạt. Còn chốt ứng viên chính thức, xác nhận cách quay lui và ghi ngoại lệ hợp đồng triển khai với phiên lead. |
| G6 Vận hành | Chưa đạt | Giám sát 15 phút, năm nhóm kiểm, cảnh báo thử đến Toàn. Lượt đọc lịch Windows 07/12 lúc 10:44 trả kết quả 0, không bỏ lượt; lịch phụ thuộc phiên đăng nhập trên máy Toàn. Chờ Phúc nhận trực và kiểm nhận mail, phân biệt sao lưu đêm với bản deploy, diễn tập quay lui. |
| G7 Kiểm thử | Chưa đạt | Bộ đủ xanh có bằng chứng gần nhất `3e84ab68b` ngày 20/11, 13/13 job. Pipeline `3162170462` trên `980984e66` có 7 job lỗi. Bản sửa đã qua 58/58 ca Governance lọc. Còn bộ đủ trên ứng viên, 109 ca + E2E-01, năm ca Android và thử tải nghiệp vụ. |
| G8 Ngoài code | Chưa đạt | M12-010 0/11, chữ ký 0/3. Còn KQCT, quy cách/GTIN/tem, số gói theo lô, thiết bị thật và lịch cùng xưởng. [Biên bản](wp/M12-010-bien-ban-27-11.md) |

## Gói việc đang mở

| WP | Tiêu chí đạt | Phạm vi ghi và tệp nóng | Mức | Phụ thuộc và mốc | Ước lượng | Trạng thái |
|---|---|---|---|---|---|---|
| [WP-UAT-ME](wp/WP-UAT-ME.md) | Chạy 109 ca và E2E-01 trên lab DB riêng, ghi SHA, vai và kết quả từng ca. | ops-core catalog, danh sách chạy lại, sổ UAT và lab; giữ `@bo-kiem-du`. | Thường; ca phân quyền hoặc dữ liệu thật theo cổng tương ứng | Sóng 1, trước ký nghiệm thu | 1–1,5 ngày | 16 UI đạt, 1 UI lỗi, 7 API đạt, 19 API một phần, 16 bị chặn, 50 chưa chạy. E2E-01 đến QTM 12 hộp, dừng ở FRM-20. M12-131 Đang làm. |
| [WP-CI](wp/WP-CI.md) | Lưu kết quả bộ đủ theo SHA. Job deploy giữ thao tác tay. Tách lịch đêm 01:30, ghi kết quả thử tải và xử lý cổng quét ảnh/SBOM/DAST trước ứng viên chính thức. | GitLab, cấu hình CI nếu cần, phiếu bằng chứng; tải dùng lab riêng, phối hợp với WP-UAT-ME. | Thường | Sóng 1 theo D-m12-187/188; chốt G7 trước mốc C | 1–2 giờ thao tác và theo dõi, chưa kể thời gian CI | Pipeline `3162170462` kết thúc 13:56 với 3 đạt, 7 lỗi và 4 bỏ qua. Đã kiểm lại 9 lỗi Governance. Hợp đồng `84478844` đã có trên remote. Còn kiểm bộ đủ trên SHA ứng viên sau chỉnh `4095c572a`. API lịch trả 403. |
| [WP-TO](wp/WP-TO.md) | Đọc hai màn đúng quyền. Khi thử lưu hoặc đổi quy cách, xác nhận dữ liệu xưởng và GTIN/tem, giữ quy đổi đúng chứng từ thùng cũ. Ghi UAT cho FRM-29, combo và tồn mục tiêu khi đủ hồ sơ. | ops-core màn Cấu hình/Thương phẩm, QTM, FRM-29, danh mục/biên bản. | Nguy hiểm khi đổi dữ liệu hoặc quy cách đang dùng | Chú Dũng và xưởng chốt quy cách sau Pilot; Phúc/Tài cấp lịch sử cho TO-09/U12. | 0,5 ngày kiểm, cộng thời gian chờ xưởng và dữ liệu | Đã đọc dung sai 2% và ô số hộp bắt buộc để trống khi tạo thùng. Hủy form sau kiểm. Phạm vi TO còn lại giữ M12-146 Bị chặn. |
| WP-ME2 | Xưởng chạy mẻ Pilot từ dữ liệu nền, kế hoạch, MRP, xuất NL đến KCS, đóng gói, QTM, phát hành và FRM-22. Ghi mã mẻ/phiếu cho dòng 7/9, chú Dũng chốt KQCT; thêm mẫu đại trà có chữ ký QTM để kiểm trả dư. | Vai thao tác và chứng từ trên `.99`, hồ sơ M12-010; dùng chung cửa sổ với WP-TO/WP-NT2 theo thứ tự. | Nguy hiểm khi ghi dữ liệu thật | Sóng 2 sau khi màn sẵn sàng, D-m12-178. Lan, Khánh, Sang, Trưởng ngày và chú Dũng. M12-145 có ca FRM-01 riêng. | 1–2 ngày xưởng | Đã có 28 mẻ mô phỏng và sổ tồn; còn người xưởng tự thao tác, KQCT chính thức và mẫu ký theo bản mới. |
| [WP-NKB](wp/WP-NKB.md) | Ghim SHA và hợp đồng hai bên. Đối soát 23/23 mã ở kho, phía phục vụ website, giỏ/checkout; C9 tồn 0 và bị chặn. Đơn nội bộ A1 một hộp có `RESERVED`, huỷ thành `RELEASED`, khả dụng −1/+1 và tồn vật lý giữ đúng, có đối chiếu mã đơn/dòng/giữ/sự kiện. Chạy U05/U06/U08/U10 và các ca bắt buộc gồm quy đổi thùng, thu hồi đúng lô, ký webhook/chạm trần, gửi lặp và xuất theo phân bổ. Xuất trừ tồn S13 trên DB thử riêng. | Bằng chứng hai sổ, M12 Allocation/outbox/hợp đồng và phần cổng kho M3 do đúng phiên phụ trách. Mọi thay đổi từ ca kiểm tách thành phạm vi cụ thể. | Nguy hiểm ở cổng ghép và đổi cờ | Sóng 2 sau ứng viên của Phúc. Mốc lịch m34 dự kiến lên 09/12, giữ thử 10/12; m34.183 còn chờ Toàn. | 0,5–1 ngày ca ghép sau khi có ứng viên | Provider M12 đã qua verifier và lên `.99`. M3 trên `dev` có M3-025, `.99` vẫn bản cũ theo sổ. Chờ Phúc xác minh bộ commit, Flyway, ghim hợp đồng và cờ dev/test. |
| WP-NT2 | Tập huấn theo vai, chấm 11 dòng M12-010, chạy năm ca Android, ghi mã mẻ và SHA; ba chữ ký Khánh, Toàn, chú Dũng. Ghi điều kiện còn mở trong biên bản. | Biên bản và giáo án GA-2711, thiết bị của Sang. | Nguy hiểm khi ghi dữ liệu thật | Sóng 2, ghép buổi WP-ME2; dòng 9 lấy bằng chứng quan sát theo phiếu. D-m12-178 dùng điều kiện vào buổi. | 0,5 ngày chuẩn bị và một buổi | 0/11, 0/3 theo sổ. |
| WP-HYP2 | Cảnh báo thử đến người trực hai bên, ghi tên và cách liên lạc vào runbook. | Lịch Windows và `tools/ops/giam-sat*`. | Thường | Song song sóng 1; Phúc nhận trực trước bàn giao | ≤ 0,5 ngày | Lịch mỗi 15 phút và mail Toàn đã hoạt động; Phúc chưa xác nhận. |
| WP-DR / WP-P7T | Diễn tập khôi phục bản ứng viên mới trên máy riêng và quay lui theo runbook; ghi RTO, kiểm tra lược đồ và số liệu. Xác nhận nợ bảo mật G3 có người nhận và điều kiện xử lý. | Lab DR, runbook, hồ sơ bảo mật; khoá DB riêng, điều phối với lab UAT. | Nguy hiểm khi đụng cấu hình hoặc DB dùng chung | Sau lượt lab đầu, trước mốc D; Toàn, Anh Tuấn, Phúc | 0,5–1 ngày | WP-DR và P7 đã có kết quả 02/12; chỉ mở phần bổ sung cho ứng viên hiện hành. |
| [WP-SO2](wp/WP-SO2.md) | Đối chiếu M12-005/010/130/131/142/145/146 với bằng chứng, cập nhật phiếu cũ khi đủ căn cứ. | Project Control và Sheet; phiên chính ghi. | Thường | Sóng 1 | 2–3 giờ | Xong rà bảy ưu tiên, đã đọc lại M12-142 Đạt, cập nhật Sheet và ghi mốc lịch sử năm phiếu tháng 11. |

### Gói đã có bằng chứng

- **WP-HDSD-ME:** `b88006b5a`, sổ tay 1.1, giáo án GA-2711, cập nhật dòng 4 và 6 của biên bản. M12-130 Chờ review. Dùng kết quả buổi tập để cập nhật các chỗ còn nhãn cũ.
- **WP-UI-ME:** `e54df775f` có 71 ca tích hợp, `8cf0f424b` sửa nhãn, nút QTM, TPCN và HDSD. Đây là bằng chứng mã của gói.
- **WP-CFG2 / WP-TB2 / WP-CFG3:** `2652f48c6`, `089d4e234` (verifier ĐẠT), `f7b4c70c2` và `5265fd9eb` đã lên 03/12. Phần chốt quy cách sau Pilot theo TO-03.
- **WP-48H:** `5897cf589` + `9e989c0ad`, lên 02/12; trần tổng 7 ngày. Ca ghép nhận sự kiện trên M3 thuộc WP-NKB. [Phiếu](wp/WP-48H-giu-hang-7-ngay.md)
- **WP-HYP2 / WP-DR / WP-P7T:** 02–03/12 có giám sát, thử cảnh báo, escrow, dọn bảy tệp cấu hình cũ, khôi phục thử 221/221 bảng, P7 4/4 và pipeline kiểm `3141433412`. Kết quả cũ vẫn được ghi nhận. [Nhật ký 02/12](nhat-ky/2026-12-02.md)

## Đường găng và hai sóng đề xuất

1. **Sóng 1, từ 07/12. Mốc A.** Toàn chuẩn bị quyền và kiểm hai màn `.99`; chạy WP-UAT-ME trên lab riêng. Sau m12.289, chạy WP-CI ở GitLab theo SHA ghim. Rà WP-SO2 và xác nhận ca trực trong khi chờ CI và lịch xưởng. Nếu lab bắt lỗi chặn, sửa và chạy lại ca trước khi ký.
2. **Sóng 2, khi có người và ứng viên. Mốc B và C.** Phúc dự kiến lên M3 ngày 09/12 và chạy giữ thử 10/12 theo sổ m34. Khi có ứng viên, lấy số gốc → ca A1 giữ/nhả → ca ghép bắt buộc → Toàn và Phúc đọc cùng hồ sơ. Song song về chuẩn bị, mở buổi xưởng khi đủ màn, dữ liệu và người theo D-m12-178: chạy WP-ME2 rồi chấm WP-NT2. Dòng 9 lấy đối chiếu M3 theo biên bản.
3. **Mốc D.** Chốt bản, kết quả CI/lab, diễn tập phục hồi, đầu mối trực và ba chữ ký. Toàn và chú Dũng chốt ngày vận hành sau khi đọc các kết quả. Ngày 09–10/12 là dự kiến phía M3, ngày nghiệm thu xưởng theo điều kiện D-m12-178.

Hai làn có thể chạy cùng lúc gồm lab/CI và chuẩn bị quyền, tài liệu, người. Thao tác ghi trên `.99` đi từng lượt. WP-UAT-ME, phép thử tải và khôi phục dùng lab theo thứ tự để tránh trùng khoá. Các WPs mở phủ H1–H6 và H8–H10; H7 hoãn có quyết định. Khoảng 1,5–2 ngày cho chuẩn bị và hồi quy kỹ thuật, cộng 1–2 ngày xưởng, một buổi nghiệm thu và 0,5–1 ngày ghép M3 sau khi bản lên. Đường găng phụ thuộc người và cặp ứng viên.

## Việc ngoài code

| Việc | Ai gỡ | Cần trước | Trạng thái |
|---|---|---|---|
| Ghim SHA/hợp đồng/cờ M3, lên `.99`, đọc hai sổ; Tài cùng ghép IVR | Phúc, Toàn, Tài | Mốc B, dự kiến 09–10/12 | Chờ ứng viên M3 và xác nhận lịch. |
| KQCT của WP-ME2, thiết bị, mẫu giao nhận, đơn vị áp suất; quy cách/GTIN/tem sau Pilot, số gói và HSD theo lô | Chú Dũng, Sang, Lan, Khánh | Trước phần tương ứng của mẻ và ký nghiệm thu; quy cách chốt sau Pilot | KQCT tạm; hồ sơ xưởng đang chờ. |
| Xác nhận FRM-01 `DEM-01012027-000001` cho ca MRP, QR và đơn ngoài kế hoạch | Trưởng ngày | Trước ca M12-145 | Bị chặn chờ ký. |
| Điện thoại Android, tập huấn và ký M12-010 | Sang, Lan, Khánh, Toàn, chú Dũng | Khi đủ màn và dữ liệu, trước mốc C | 0/11, 0/3 theo sổ. |
| Mail và nhận trực, IP ổn định cho allowlist | Phúc, Toàn | Trước mốc D | Mail cảnh báo đã tới Toàn. |
| Lịch sử bán đã xác minh cho TO-09/U12 | Phúc, Tài | Trước nghiệm thu tồn mục tiêu | Chờ dữ liệu theo SKU, kho/kênh và ngày bán 0 đã xác nhận. |
| Cổng 80/HSTS, ngoại lệ deploy contract, SEC-11 | Anh Tuấn, phiên lead, Toàn | Trước mốc D hoặc theo quyết định ngoại lệ đã ghi | Chờ xác nhận bước tiếp theo. |

## Hai quyết định CI của Toàn ngày 07/12

1. **m12.289 · D-m12-187.** Pipeline đủ trên `980984e66` kết thúc 13:56 với 3 đạt, 7 lỗi và 4 bỏ qua. Job deploy bị bỏ qua. [Pipeline](https://gitlab.com/nqt20102001/ginsengfood-ops-core/-/pipelines/3162170462)
2. **m12.290 · D-m12-188.** Lịch đêm 01:30 qua API nếu có quyền. API trả 403 với quyền Git hiện có. Chrome đã điền sẵn form lịch hằng ngày cho `main`. [WP-CI](wp/WP-CI.md)

## Mốc đã trễ và bản tối thiểu

- 15/11 và 30/11 đã trễ do xưởng thiếu dữ liệu và người chạy theo phiếu, luồng theo mẻ đổi, và cặp bán hàng chưa đủ bằng chứng. Phần kho chạy thử đã tiến lên từ 04/12. Mốc mới theo hai sóng và điều kiện ở trên.
- Bản tối thiểu cho **xưởng** gồm mẻ Pilot do đúng vai thao tác đến nhập kho, truy xuất đúng lô, biên bản có chữ ký, người trực và đường phục hồi. Phần **bán M3** cần thêm kết quả cổng WP-NKB trên đúng cặp, gồm dùng tồn M12 và ghi giữ/nhả đúng sổ. In tem và MISA theo quyết định hoãn.

## WP-CI66 — chuyển CI/CD ops-core sang GitLab .66 (lead giao 07/12; **XONG** 21:2x, D-m12-197)
.99 đã tin kho `192.168.1.66:5050` (đọc 07/12 20:5x). Runner 7 `may-63-docker` chưa liên lạc (chờ Toàn register, cần privileged cho dind).
1. `.gitlab-ci.yml`: dind `--insecure-registry=192.168.1.66:5050`; đổi tag job `historical-jwt-source-receipt-preview` (đang `saas-linux-small-amd64`); bỏ chỗ ghi cứng registry.gitlab.com; Pester ghim CI. Runner `may-63-docker` tag `ops-core-linux`/`ginsengfood-docker`. Đẩy image bằng skopeo (crane từ chối realm IP nội bộ). **Xong `2352b16b4`**: build-images dùng `docker push` trong dind nên chỉ cần cờ dind; registry.gitlab.com chỉ còn trong chú thích compose/chuyen-99. Job JWT trên pipeline đủ ở .66 vẫn đỏ vì bộ kiểm ghim host gitlab.com + id dự án 84508457 → đã sửa `caf95b3ae` (08/12).
2. Biến CI kho .66: nhập lại biến không bí mật; khoá CD .99 tạo cặp mới (forced command `/data/ginsengfood-ops-core/cd-entry.sh`), `M12_99_SSH_KEY`/`M12_99_KNOWN_HOSTS` File, scope `m12-99`, Protected, tạo phía máy chủ, không in khoá.
3. .99: deploy token `read_registry` + `docker login 192.168.1.66:5050` cho user của `trien-khai.sh`.
4. Pipeline main + deploy-99 qua .66 đạt → bỏ push URL gitlab.com, báo lead khoá chỗ cũ. **Xong:** CI .66 bật; pipeline #33 `2352b16b4` xanh (source-boundary 194 s, database-runtime 808 s, build-images 1368 s, deploy-99 104 s); push = .66 + GitHub (D-lead-081).
5. Pipeline **đủ** trên .66 xanh 08/12: #46 `cf3c277ee` 13/13 job (sửa JWT ghim danh tính .66 `caf95b3ae`, profile seed `0cffeb50f`, test Unit `616d80471`, trần ApiContract 120 phút `cf3c277ee` D-m12-198). Còn: lịch đêm trên .66; 14/12 gỡ dòng khoá `m12-cd-99` cũ và đăng nhập registry.gitlab.com trên .99, biến CI trên gitlab.com; chú thích compose/chuyen-99 còn nhắc registry.gitlab.com.

## Việc triển khai đã duyệt ngày 08/12

- [WP-NSX-TEM-QR](wp/WP-NSX-TEM-QR.md) · D-m12-199. Đã kiểm lab ca qua nửa đêm và QR có dữ liệu cũ lệch ngày. Chờ xưởng và KCS đối chiếu tem thật.
- [WP-CANH-BAO-THU-HOI](wp/WP-CANH-BAO-THU-HOI.md) · D-m12-200. Cảnh báo QR đúng lô đã kiểm lab và được rà độc lập. Combo còn thiếu QR gắn với lô thực cấp đã ký theo TO-08.
- [WP-KQCT-PILOT](wp/WP-KQCT-PILOT.md) · D-m12-201. Đã kiểm lab dữ liệu mẻ, máy, KCS, hai vai ký và cổng phát hành. Xưởng nhập số liệu thật để ký phiếu và trình chú Dũng duyệt công thức chính thức.

## Sóng D-m12-203: đối chiếu quy tắc chú 08/12

Kế hoạch ở [bản đối chiếu](ra-soat/2026-12-08-doi-chieu-quy-tac-chu-dung.md) mục 7; luật chung [WP-QT-chung](wp/WP-QT-chung.md).

| WP | Sheet | Mức | Sóng | Trạng thái |
|---|---|---|---|---|
| [WP-QT-RAO](wp/WP-QT-RAO.md) | M12-162 | Nguy hiểm | 1 | CẦN SỬA |
| [WP-QT-NHAP](wp/WP-QT-NHAP.md) | M12-163 | Thường, migration | 1 | CẦN SỬA |
| [WP-QT-GIAVON](wp/WP-QT-GIAVON.md) | M12-164 | Nguy hiểm | 1 | CHỜ CỔNG |
| [WP-QT-HOI](wp/WP-QT-HOI.md) | M12-165 | Tài liệu | 1 | XONG |
| [WP-QT-QR](wp/WP-QT-QR.md) | M12-169 | Nguy hiểm, migration | 2 | CẦN SỬA |
| [WP-QT-THIETBI](wp/WP-QT-THIETBI.md) | M12-166 | Thường | 2 | XONG |
| [WP-QT-MRP](wp/WP-QT-MRP.md) | M12-168 | Thường | 2 | XONG |
| [WP-QT-PHIENBAN](wp/WP-QT-PHIENBAN.md) | M12-179 | Nguy hiểm, migration | 4 | CHỜ CỔNG |
| [WP-QT-NGUON](wp/WP-QT-NGUON.md) | M12-178 | Thường, migration | 3 | XONG |
| [WP-QT-BS1](wp/WP-QT-BS1.md) | M12-174 | Nguy hiểm | bổ sung (rà lại V1–V3) | XONG |
| [WP-QT-TAILIEU](wp/WP-QT-TAILIEU.md) | — | Tài liệu | bổ sung (V11–V12) | XONG |
| [WP-QT-BS2](wp/WP-QT-BS2.md) | M12-177 | Thường | bổ sung (V6–V8, V10) | XONG |
| [WP-QT-CHOT](wp/WP-QT-CHOT.md) | M12-180 | Thường | chốt (A: nốt nhỏ + governance; B: sinh lại + kiểm toàn bộ) | XONG |
| [WP-QT-CONG](wp/WP-QT-CONG.md) | — | Nguy hiểm | cổng (3 verifier) | CHƯA |

Rà lại sau sóng 1–2: [báo cáo 09/12](ra-soat/2026-12-09-ra-lai-song-qt.md), 42 mục: 13 đủ, 13 thiếu, 7 lệch luật, 9 đang làm; việc V1–V12 gom vào BS1, BS2, TAILIEU, NHAP vòng 3 (V4, V5), THIETBI vòng 3 (V9), D-m12-207.
