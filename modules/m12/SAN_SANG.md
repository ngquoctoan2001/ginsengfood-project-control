# Sẵn sàng — M1–M2 Operational Core

## Ưu tiên ngày 16/12/2026 · Bằng chứng app xưởng và Admin

**16/12 · Đã sửa mã đồng bộ, chờ nghiệm thu.** [Kết quả theo 21 chức năng](ra-soat/2026-12-16-sua-bang-chung.md). Admin tải và đọc khớp 378/378 tệp ở 63 tổ hợp 1, 5 và 12 tệp. Trong đó 19 đường dựng dữ liệu và lưu tệp để kiểm đọc, T15/T16 tải qua HTTP. Bộ kiểm chọn lọc qua 42 tích hợp, 395 đơn vị máy chủ, 357 app xưởng và 163 Admin. Đã kiểm độc lập ba lỗi sau lượt sửa đầu. GitLab `main` có `c48360a19` lúc 15:26. Máy dùng chung còn `00156babd` lúc 15:27. Chưa chạy 63 ca từ thiết bị, phục hồi kho, CI cùng bản hoặc đầy đủ K08.

**Cần sửa sau rà soát D-m12-228, chưa nghiệm thu.** [Kế hoạch 5 mục, 21 đường nhận, 20 điểm mở rộng và phiếu kiểm](ke-hoach/2026-12-16-bang-chung-app-xuong-admin.md). Nguyễn Quốc Toàn yêu cầu ưu tiên 14 chức năng còn thiếu và kiểm lại 7 đường đã có. Mỗi tệp nhân viên gửi phải mở và dùng được trên đúng hồ sơ Admin mà không cần tải lại.

**Rà ngày 16/12 lúc 14 giờ** · [Kết quả 12 việc](ra-soat/2026-12-16-m12-bc00-bc12.md) · [Đối chiếu từng chức năng](ra-soat/2026-12-16-m12-bc00-bc12-doi-chieu.md). Chưa bàn giao. Ưu tiên sửa T05 duyệt chênh lệch, T06/T07 nối phiếu muộn, T15/T16 dọn ảnh sớm và quyền xem từng hồ sơ. Sau đó kiểm 63 ca và K02–K07. Bốn mục tiếp theo cần thống nhất điều kiện chênh lệch, sửa đích M03/M10/M18/M19, giới hạn kho theo vai và kiểm số liệu nhắc việc. Bảng bậc bên dưới ghi nền trước khi ghép mã.

**Mốc đối chiếu 16/12.** Bản thử `.99` lúc 10 giờ 16 có Admin, app và API cùng `00156babd`, [CI .66 lượt 133 đạt 14/14 trên bản nền](wp/M12-OPS-1512.md). Chưa có bằng chứng nghiệm thu nhiều tệp trên Android và Admin. Giữ bảng H1–H10 tổng trọng số 100, mức **53% là lần chấm toàn M12 ngày 09/12**. Lần này chỉ rà phần bằng chứng, không nâng bậc toàn module. Các số liệu và kế hoạch cũ bên dưới giữ theo ngày ghi.

| Phần được rà | Hạng mục liên quan | Bậc có căn cứ cho phần nền | Khoảng trống và gói xử lý |
|---|---|---|---|
| 1. Đồng bộ đủ mọi tệp | H2–H6 | 30 · Có tải từng tệp và nối một phần, còn chọn gói đầu ở `SyncMobileOperationalEventsHandler.Dispatch.cs:227–230,466–469` | BC00–BC08. Mười bốn đường cần nối đủ, bảy đường cần kiểm lại. Đạt khi 21/21 đúng tệp, quyền và đích. |
| 2. Cấu hình yêu cầu | H1–H3 | 30 · Có phiên bản và 18 loại việc tại `MobileOperationalConfigKeys.cs:14–45` | BC09. Thiếu số lượng, điều kiện và thời điểm áp dụng thống nhất hai giao diện. |
| 3. Thêm 20 điểm | H1–H6 | 0 cho phần mở rộng mới. Có các phiếu gốc tại `formCatalog.ts:27–68` | BC10. Kiểm từng M01–M20, tận dụng tệp và phiếu gốc, giữ luật vệ sinh chỉ ghi nhận. |
| 4. Kho nội bộ | H3, H5, H6, H9 | 20 · Có nguồn tệp, liên kết và quyền đọc tại `EvidenceFileAccess.cs:95–187` | BC11. Thiếu tra cứu xuyên hồ sơ, lọc theo quyền và đếm tệp không trùng. |
| 5. Theo dõi và nhắc | H2, H10 | 10 · Có chuông việc ở `WorkItemsBell.tsx:22–66` | BC12. Thiếu mẫu số gồm cả việc chưa gửi, nhắc có người xử lý và tự đóng. |

### Cổng của phần bằng chứng ngày 16/12

| Cổng | Đánh giá | Bằng chứng để chốt |
|---|---|---|
| G1 · Chức năng | Chưa | BC08 nghiệm thu 14 + 7 đường, BC09–BC12 nghiệm thu riêng cho đủ 5 mục. |
| G2 · Liên module | Không áp dụng cho thay đổi hợp đồng ngoài M12 | Giữ nguyên hợp đồng và QR công khai. Kiểm hồi quy quyền, không tự chia sẻ sang M3/M7. Liên thông app, API và Admin kiểm ở G1 và G7. |
| G3 · Quyền | Chưa | Kiểm cả danh sách, số lượng, mở tệp, lịch sử, giới hạn theo vai và hồ sơ đã ký. |
| G4 · Dữ liệu | Chưa | Thử hàng đợi cũ, nâng dữ liệu rỗng và đang dùng, đối soát lại, phục hồi cơ sở dữ liệu cùng kho tệp có thể giải mã. |
| G5 · Triển khai | Chưa | Cùng mã ứng viên đã kiểm, tương thích hai phiên bản, có phương án lùi không mất tệp. |
| G6 · Vận hành | Chưa | Có người nhận và xử lý cảnh báo, thống kê lỗi, tệp chờ nối, dung lượng, quy trình khôi phục. |
| G7 · Kiểm thử | Chưa | 63 ca cơ sở, các tình huống riêng, kiểm quyền và thử thiết bị thật trên bản mới. |
| G8 · Ngoài mã | Chưa | Xưởng, kho, KCS tham gia trước nghiệm thu. Chú Dũng duyệt các thay đổi nghiệp vụ trước khi áp dụng. |

### Gói và đường găng ngày 16/12

[Phạm vi và điều kiện nghiệm thu từng gói](ke-hoach/2026-12-16-bang-chung-app-xuong-admin.md#7-gói-triển-khai-người-phụ-trách-và-thứ-tự-ghép). Đã ghép 5 mục tại `4b538ffa4`, sửa tại `f1eb8b26e` và `890fe432b`. [Đối chiếu BC08](ra-soat/2026-12-16-bc08-doi-chieu-bang-chung.md) kiểm 21/21 đường đọc trên dữ liệu thử. M12-194 đến M12-205 đều Cần sửa và đã chuyển về Đang làm. GitLab có bản rà, máy thử lúc 14 giờ 02 vẫn ở `00156babd`. Chưa đủ căn cứ mở cổng sản xuất.

| Sóng | Mục tiêu và phụ thuộc | Điều kiện bàn giao | Mức |
|---|---|---|---|
| 1 · BC00–BC03 | Danh mục → biên nhận API → app và Admin. Kiểm đầu tiên T05 nhận chênh lệch và T06 sơ chế. | Nhận đủ, thử lại không trùng, có thể chờ phiếu hoặc chữ ký, không dọn nháp sớm. | BC00 thường, còn lại nguy hiểm |
| 2 · BC04–BC08 | Dùng nền sóng 1 nối 5 việc nguyên liệu, 3 việc sản xuất và ca, 6 việc tem, kho và truy xuất. Kiểm 7 việc còn lại, đối soát dữ liệu cũ. | BC08 có biên bản từng đường, 14/14 và 7/7 trên một bản. Bản tối thiểu bàn giao trước các mục sau. | Nguy hiểm |
| Mở rộng · BC09–BC12 | Sau BC08, cấu hình BC09 và kho BC11 tách phạm vi. BC10 sau BC09. Báo cáo BC12 sau BC09 và BC11. | Đủ M01–M20, kho và báo cáo khớp hồ sơ, kiểm lại đồng bộ. | BC09–BC11 nguy hiểm, BC12 thường, kiểm quyền |

Nguyễn Quốc Toàn điều phối từ bước A chốt yêu cầu. Nhóm M12 trên máy chú Dũng triển khai và kiểm khi được giao. B thử hai giao diện trên môi trường được phép với xưởng, kho và KCS. C nghiệm thu theo phiếu với Nguyễn Quốc Toàn hoặc chủ dự án. D vận hành khi có người trực và đã diễn tập phục hồi. Chưa có hạn mới cho phần này. Các mốc tháng 11 đã qua.

## Mốc chấm toàn module ngày 09/12 và sổ các gói trước

**09/12/2026 11:2x · 53% sẵn sàng (07/12: 53%, 01/12: 48%) · Chạy thật ĐỎ.** Mốc 15/11 và 30/11 đã qua. Từ 07/12 làm rất nhiều mã (96 commit, sóng QT 14 gói theo luật chú, dashboard mới, chip gợi ý, UX app xưởng, CI chuyển sang .66) nhưng **không hạng mục nào lên bậc**: chưa có người xưởng thao tác trên `.99`, cổng bán M12–M3 chưa chạy lại trên cặp mới, và 18 tệp luật còn chờ chú duyệt.

- **Bản đang chạy.** ops-core `main` = `origin` = `196453cd0`, `.99` chạy bản này từ 09/12 11:00 (pipeline .66 #77 rút gọn, 4 container khoẻ, 8 migration 08–09/12 đã áp, seed 01/02/18/20/21/25 đã chạy). Bộ đủ xanh gần nhất là .66 #46 tại `cf3c277ee` (08/12, 13/13 job); 48 commit sau đó chỉ có kiểm cục bộ (governance 1137, unit 11673/11675, integration cổng 426/426, vitest admin 7058, app xưởng 1670, public-trace 426/429).
- **M3 trên `.99`.** Sổ còn ghi `d8fdd64b3` (đọc 07/12 07:43), nhiều khả năng đã là `de1f7ae1d` (M3-025, theo nhật ký tuần Phúc và `lead/viec-giao.md` G-003); chưa đọc lại. Phúc tự chạy 07/12 đơn A1 giữ → huỷ trên `.99` (3.599 → 3.598 → 3.599), thiếu ID phân bổ và SHA M12, lại trước khi M12 đổi luật giữ hàng.
- **Rủi ro mới (09/12 11:00).** M12 nay từ chối `expires_at` quá 24 giờ (422, `ExternalAllocationHoldLimitPolicy.cs:89`), trong khi M3 `.99` đặt `EXTEND_HOLD=PT26H` từ 07/12. Suy từ mã, chưa đọc log `.99`. Hợp đồng `inventory.v1.yaml` vẫn ghi 26 giờ/7 ngày; D-m12-211 cho phiên m12 sửa, chưa làm.
- **Luật chưa duyệt đã lên `.99`.** Sóng QT (D-m12-203) lên `.99` qua D-m12-209/210 khi 18 tệp `docs/quy-tac/` còn CHỜ DUYỆT, trái điều kiện "chỉ vận hành `.99` khi có dòng Chú duyệt" (D-m12-203, `CLAUDE.md` §9). Môi trường là dev/test (D-lead-066) nên đây là rủi ro quy trình, không phải sự cố. Máy chú 09/12 đã ghi "chú chưa duyệt, cả đợt chưa lên .99".

## Hạng mục lõi

Thang: 30 có mã · 50 có kiểm tự động · 75 đã chạy thử trên máy chủ · 90 chủ dự án nghiệm thu theo phiếu · 100 chạy thật. [Thang chung](../../chung/CONG_PRODUCTION.md#1-thang-sẵn-sàng)

| Hạng mục | TL | Bậc | Bằng chứng mới từ 07/12 · điều kiện lên bậc |
|---|---:|---:|---|
| H1 Dữ liệu gốc, công thức, chốt chạy thử | 10 | 50 | Pilot theo máy sấy ±2%, số vận hành có phiên bản (`c0551bb40`, `fcb8c8d2a`, `ff0175ff3`), KQCT chọn máy + ảnh KCS (`4a64cfe4b`). Máy chú 09/12: công thức nền lệch mô tả 3 điểm (nước lọc, nước dừa, mì chính), cả hai chưa phải SOP đã duyệt. **75** khi xưởng chạy Pilot thật trên `.99`; **90** khi chú duyệt KQCT. |
| H2 Kế hoạch mẻ, MRP, lệnh, app xưởng | 15 | 50 | Đợt MRP + dự báo (`2041f2abd`, `38276facf`), app xưởng UX1 (`1bcf49431`), thiết bị ngoại tuyến (`067287b97`). Lên bậc khi ca M12-145 (Trưởng ngày ký FRM-01) và 5 ca Android chạy. |
| H3 QC, quyết toán, phát hành | 10 | 50 | KCS hai người mọi đường, trả dư theo mẻ (`16969cfd9`, `0d5ac1a7b`, `c8de4f916`); cổng V4 tại `08b399267` ĐẠT (integration 426/426, đột biến 10/10). Lên bậc khi người xưởng ký QTM/KCS trên `.99`. |
| H4 Đóng gói chuẩn, QR, bao bì | 10 | 75 | Lõi giữ 75 (26 mẻ đóng gói, 26/26 QR). Phần mới ở 50: NSX theo giờ hoàn tất, QR tự bật, QR thùng, túi combo vào tồn (`4a64cfe4b`, `e0814031d`, `ffe184a7a`). Cần xưởng + KCS đối chiếu tem thật, GTIN, quy cách sau Pilot. |
| H5 Kho, tồn bán được, TPCN | 10 | 75 | Quản lý kinh doanh đọc tồn + giá vốn (`b2cd157a4`, seed 02), hàng thu hồi về cách ly (`16969cfd9`). Cần Lan xác nhận chứng từ và đối chiếu 23/23 với M3 trên cặp mới. |
| H6 Truy xuất, thu hồi, QR công khai | 10 | 50 | Cảnh báo thu hồi đúng lô (`4a64cfe4b`, rà độc lập đạt), khoá SKU quyền riêng. Cần QR túi combo theo lô (TO-08), U08 đúng kiện giao, 5 ca Android. 3 vitest public-trace đỏ do tệp icon PWA đang dở. |
| H7 Cầu nối MISA | 5 | 30 | Hoãn D-m12-002, giữ trọng số để so lần chấm trước. |
| H8 Kết nối M3 | 10 | 50 | Phía M12 qua verifier `359346380`, đã ở `.99`; webhook tồn bật từ 03/12. Phúc chạy A1 giữ/huỷ 07/12 (tự báo, thiếu ID). **75** khi chạy lại A1 + 23 mã có ID trên cặp `196453cd0` × ứng viên M3. |
| H9 Cổng phát hành, bảo mật | 10 | 50 | CI .66: bộ đủ #46 `cf3c277ee` 13/13; deploy-99 qua .66 xanh 3 lần (#33, #75, #77). Thiếu bộ đủ trên `196453cd0`, lịch đêm .66, quét ảnh/SBOM/DAST (`.gitlab-ci.yml:477-519`, ghi NOT YET RUNNABLE), nợ G3. |
| H10 Vận hành, bàn giao xưởng | 10 | 40 | Giám sát 15 phút chạy đều (07/12 đến nay 207 lượt, 198 đạt, 9 lỗi 08/12 13:30–15:47 do tên miền công khai từ máy Lead, có mail). Thiếu Phúc nhận trực, diễn tập quay lui cả bản, tập huấn xưởng. |
| **Tổng** | **100** | **53** | Không hạng mục nào đổi bậc. |

Mở rộng: in tem tại xưởng và MISA thật hoãn; icon PWA chờ logo (D-m12-166, đang làm dở trong cây); WAL/PITR xem lại khi có mẻ thật đều (D-m12-172); SVC-M7, M6, đối soát M9/AMIS theo phạm vi liên module riêng.

## Cổng G1–G8

| Cổng | Trạng thái | Còn thiếu |
|---|---|---|
| G1 Chức năng lõi | Chưa | Mọi hạng mục lõi ≥ 90; hiện cao nhất 75. Mẻ Pilot do người xưởng tự chạy: chưa có, chưa có lịch (D-m12-178). 18 tệp luật chờ chú duyệt + 12 câu. |
| G2 Liên module | Chưa | Giữ hàng nay 24 giờ/lượt, tổng 48 giờ (D-m12-207/208), hợp đồng và M3 còn 26 giờ/7 ngày. Cần ứng viên M3 trên `.99`, cấu hình M3 ≤ 24 giờ, hồ sơ đúng cặp: 23 mã, A1 giữ/nhả có ID, C9 bị chặn, U05/U06/U08/U10, webhook chạm trần, gửi lặp, xuất theo phân bổ. |
| G3 Bảo mật | Chưa | SEC-11 (M12-070 chưa bắt đầu), 3 nợ S3 (D-m12-145), cổng 80/HSTS (Anh Tuấn), quét ảnh/SBOM/DAST trên Linux, giới hạn tần suất tệp công khai, allowlist `/v1` từ /24 về /32 khi Phúc xác nhận IP. |
| G4 Dữ liệu | Chưa | Khôi phục thử 02/12 đạt (221/221 bảng, 6,3 s). Từ đó thêm 8 migration; cần khôi phục thử bản mới nhất. Sao lưu trước deploy có (07:41 55 MB; #77 qua `trien-khai.sh`). |
| G5 Triển khai | Chưa | Đường .66 → `.99` chạy được, có sao lưu và tự về bản trước khi kiểm sức khoẻ hỏng. Thiếu chốt ứng viên chính thức (bộ đủ đúng SHA), diễn tập quay lui, ngoại lệ hợp đồng triển khai với phiên lead. |
| G6 Vận hành | Chưa | Giám sát chạy nhưng lịch phụ thuộc phiên đăng nhập máy Toàn, mail cảnh báo tới 1 người. Phúc chưa nhận trực. |
| G7 Kiểm thử | Chưa | Bộ đủ trên ứng viên; WP-UAT-ME (số 07/12: 16 UI đạt, 1 lỗi, 7 API đạt, 19 một phần, 16 chặn, 50 chưa chạy; E2E-01 dừng ở FRM-20); 5 ca Android; thử tải nghiệp vụ. |
| G8 Ngoài code | Chưa | M12-010 0/11 dòng, 0/3 chữ ký (Khánh, Toàn, chú Dũng). KQCT, số Pilot theo máy sấy, giới hạn cấp đông, GTIN, tem thùng/túi combo, số máy sấy (mô tả 7, danh mục 5). |

## Gói việc đang mở

Không ghi số ngày ước tính (THOI_QUEN 08/12): mỗi gói ghi bắt đầu khi và xong khi.

| WP | Xong khi | Phạm vi ghi, tệp nóng | Mức | Bắt đầu khi | Trạng thái |
|---|---|---|---|---|---|
| [WP-L1-01](wp/WP-L1-01.md) | Chặn bổ sung bằng chứng sau xác minh cả ở màn và máy chủ | Nguồn gốc, kiểm thử | Thường | D-m12-223 | 14/12 · `1bf7d59fd` kiểm cục bộ đạt, chờ thử giao diện bản có sửa |
| [WP-L1-04](wp/WP-L1-04.md) | Gõ lọc được người nhận thiết bị, chỉ có nhân viên đang hoạt động | Bảo dưỡng, ô chọn, kiểm thử | Thường | D-m12-223 | 14/12 · `5d86abb9e` kiểm cục bộ đạt, chờ thử giao diện bản có sửa |
| WP-HD48 (D-m12-211) | `inventory.v1.yaml` và sự kiện trần tổng ghi 24/48 giờ, có `TOTAL_HOLD_CAP_REACHED`, `FINISHED_GOODS_COMBO_BAG`; commit theo đường dẫn; tin Phúc soạn sẵn (giữ ≤ 24 giờ, nhắc giờ 24, đỏ giờ 40). Sổ `WP-NKB.md`, `ra-soat/2026-12-04-m12-m3-nghiem-thu.md` sửa 26 giờ/7 ngày → 24/48. | `ginsengfood-contracts` (khoá `--repo contracts`), sổ m12 | Thường | Ngay (đã duyệt) | XONG code 09/12: contracts `8ca4e92`, ops-core `622622237` (trả `TOTAL_HOLD_CAP_REACHED`, ghim submodule). Tệp gửi Phúc `ra-soat/2026-12-09_giu-hang-24-48-gio_Phuc.md`. Chưa push contracts (chờ Toàn); ops-core chỉ push được sau contracts. |
| WP-YC6 | Sáu mục máy chú ghi "Sửa ngay" 09/12: YC-02 danh mục dược liệu thành ô chọn, YC-04 đơn vị m³ + kỳ ngày nước tưới, YC-07 nút lô trồng trong truy vết (migration), YC-38 cột "% theo gạo", YC-42 dashboard theo ngày/tuần/tháng/năm, YC-43 báo tờ trình đổi số trên Việc cần làm. Mỗi mục có test, ghi vào bảng đối chiếu của chú. | ops-core: Source/Cultivation, Trace, Recipes UI, dashboard `factory-overview`, Việc cần làm | Thường; YC-07 có migration | Ngay; luật mới (nếu có) viết `docs/quy-tac/` trước | XONG code 09/12: `7210473a6` (YC-38/42/43), `17edefa40` (YC-02/04/07, migration `20261209130000`, seed 01 đổi). Chưa lên `.99`, chưa xem bằng trình duyệt. Nguồn: `quan-ly-he-thong/work/doi-chieu-mo-ta-2026-12-09/m12-doi-chieu.md`. |
| WP-QD6 (D-m12-213/215) | QĐ-6: mốc hàng đã duyệt theo lệnh (ngày bán được, số hộp, lý do, lịch sử); màn "Mốc hàng cho bán hàng" có quyền + nhật ký; đường đọc `GET /v1/skus/{skuId}/production-availability` cho M3/M4; luật `docs/quy-tac/moc-lenh-moc-hang.md`; tệp gửi Phúc/Tài. | ops-core: Production, External V1, admin chi tiết lệnh, governance; `ginsengfood-contracts` | Thường; có migration | Sau Sóng 1 | XONG, lên `.99` 10/12: contracts `339af49`+`52a95e1`; ops-core `24a5a16aa`, `153a9c2ad` (migration `20261209150000`, seed 02 đổi), `94ee7bb7d`; pipeline .66 #79, deploy-99 xanh, migration đã áp, seed 02 hai lượt (985 → 988). Chưa xem bằng trình duyệt. |
| [WP-CI](wp/WP-CI.md) | Bộ đủ .66 xanh trên SHA đang chạy `.99`; lịch đêm 01:30 trên .66; quét ảnh/SBOM chạy được trên Linux. | `.gitlab-ci.yml`, GitLab .66 | Thường | Ngay; lịch đêm cần Toàn đồng ý | #46 xanh `cf3c277ee`; `196453cd0` chưa chạy bộ đủ. |
| [WP-UAT-ME](wp/WP-UAT-ME.md) | 109 ca + E2E-01 (A1 qua KQCT, phát hành, kho, truy xuất) chạy lại trên lab ở SHA đang chạy, ghi vai và kết quả. | catalog, sổ UAT, lab; `@bo-kiem-du` | Thường | Sau WP-YC6 hoặc song song nếu không chung khoá DB | Số 07/12 ở bảng G7; chưa chạy lại sau sóng QT. |
| WP-LUAT-CHU | Chú duyệt 18 tệp luật + trả 12 câu (m12.297); HO-SO thêm 5 luật 03–05/12; mục chú từ chối thì lùi bằng Down đã có rào. Báo xưởng chưa dùng các màn luật mới cho tới khi duyệt. | `docs/quy-tac/`, sổ m12; không ghi `quan-ly-he-thong` | Chờ người | Toàn gửi tệp `ra-soat/2026-12-08_luat-cho-duyet_chu-Dung.md` | Bản nháp tin Zalo có ở nhật ký 09/12; chưa thấy đã gửi. |
| [WP-NKB](wp/WP-NKB.md) | Hồ sơ hai sổ đúng cặp: 23/23 mã, A1 giữ → nhả có ID, C9 bị chặn, U05/U06/U08/U10, chạm trần, gửi lặp, xuất theo phân bổ, S13 trên DB thử. | Bằng chứng hai sổ; mã M3 do Phúc | Nguy hiểm ở cổng ghép | Phúc đưa ứng viên `dev` lên `.99` (G-003 trễ từ 05/12) và đổi giữ hàng ≤ 24 giờ | Phía M12 xong. |
| WP-ME2 + WP-NT2 | Xưởng tự chạy mẻ Pilot từ kế hoạch đến FRM-22; KQCT chú duyệt; tập huấn theo vai; M12-010 11/11 dòng, 3 chữ ký; 5 ca Android. | Dữ liệu thật trên `.99`, biên bản | Nguy hiểm | Chú duyệt luật (WP-LUAT-CHU) + xưởng có số liệu, người và máy | 0/11, 0/3. |
| WP-HYP2 / WP-DR | Phúc nhận trực và nhận mail cảnh báo; khôi phục thử bản `196453cd0`; diễn tập quay lui cả bản theo runbook, ghi RTO. | Lịch Windows, `tools/ops/giam-sat*`, lab DR | Nguy hiểm khi đụng DB dùng chung | Sau WP-CI (bản ứng viên chốt) | Khôi phục 02/12 đạt; quay lui chưa diễn tập. |
| WP-TO | Quy cách thùng, combo, tồn mục tiêu đúng quyền và dữ liệu xưởng. | Màn Cấu hình/Thương phẩm, QTM, FRM-29 | Nguy hiểm khi đổi quy cách đang dùng | Sau Pilot; Phúc/Tài cấp lịch sử bán cho TO-09/U12 | M12-146 Bị chặn. |

### Gói đã có bằng chứng (07–09/12)

- **Sóng QT, 14 gói** (D-m12-203/207/208): RAO, NHAP, GIAVON, HOI, QR, THIETBI, MRP, PHIENBAN, NGUON, BS1, BS2, TAILIEU, CHOT, CONG. Cổng Nguy hiểm V4 tại `08b399267` ĐẠT. Lên `.99` ở `196453cd0`. [Cổng](wp/WP-QT-CONG.md) · [Rà lại](ra-soat/2026-12-09-ra-lai-song-qt.md)
- **WP-DASH-A** (`da1924e8d`, `830fcb198`, verifier ĐẠT), **WP-UX123** (`1bcf49431`…`d27e7b997`), **chip gợi ý** 271 ô (`43c54cf5e`), **NSX/tem QR, cảnh báo thu hồi, KQCT Pilot** (D-m12-199–201): đã lên `.99`, chưa ai xem bằng tài khoản thật.
- **WP-CI66** (D-m12-197/198): CI/CD sang .66, #33 deploy xanh, #46 bộ đủ xanh. Còn 14/12 dọn chỗ cũ gitlab.com (khoá `m12-cd-99`, đăng nhập `registry.gitlab.com` trên `.99`, biến CI), mỗi việc đụng `.99` cần Toàn nói.
- Trước 07/12: WP-HDSD-ME, WP-UI-ME, WP-CFG2/TB2/CFG3, WP-48H (nay thay bằng 24/48 giờ), WP-P7T, khôi phục thử 02/12. [Nhật ký 02/12](nhat-ky/2026-12-02.md)

## Đường găng và hai sóng đề xuất

Đường găng không còn ở mã: **chú duyệt luật → xưởng chạy Pilot → ký M12-010**, và **Phúc lên M3 → ca ghép G2**. Mã chỉ cần giữ bản chạy sạch và đóng các mục chú yêu cầu.

1. **Sóng 1 (ngay, không cần người xưởng).** WP-HD48 (hợp đồng 24/48 + tin Phúc) · WP-YC6 (6 mục sửa ngay của chú) · WP-CI (bộ đủ trên `196453cd0`, lịch đêm .66). Song song phía người: Toàn gửi chú tệp luật (m12.297), trả m34.183, nhắn Phúc. Hai coder (WP-HD48 nhỏ do phiên chính làm, WP-YC6 chia backend/frontend), CI chạy trên .66 không giữ máy Lead.
2. **Sóng 2 (khi chú duyệt luật và Phúc lên M3).** WP-NKB ca ghép đúng cặp → WP-UAT-ME chạy lại → WP-ME2 + WP-NT2 buổi xưởng → WP-HYP2/WP-DR trước khi chốt ngày vận hành với chú.

Thao tác ghi trên `.99` đi từng lượt. Lab UAT, khôi phục thử và test có DB dùng `@bo-kiem-du` theo thứ tự.

## Việc ngoài code

| Việc | Ai gỡ | Bắt đầu khi | Trạng thái |
|---|---|---|---|
| Duyệt 18 tệp luật + 12 câu; KQCT; quyết YC-13/14/18/19/23/24/40 | Chú Dũng | Toàn gửi tệp (m12.297) | Chưa gửi (theo sổ). |
| Ứng viên M3 lên `.99`, giữ hàng ≤ 24 giờ, ghim hợp đồng mới, chạy ca ghép có ID | Phúc | Ngay (G-003 trễ 4 ngày) | Chờ. |
| Số Pilot theo máy sấy, giới hạn cấp đông, GTIN, tem thùng/túi combo, số máy sấy, quy trình chiết cao | Xưởng, R&D, Sang, Lan, Khánh | Trước buổi Pilot | Chờ. |
| FRM-01 `DEM-01012027-000001` cho ca M12-145 | Trưởng ngày | Trước buổi Pilot | Chờ ký. |
| Gán R-BOD/quyền khoá SKU cho tài khoản chú; m12.300 DASHBOARD_VIEW; m12.292 hotline/Zalo trang truy xuất | Toàn | Ngay | Chờ. |
| Nhận trực + mail cảnh báo; IP ổn định cho allowlist | Phúc | Trước ngày vận hành | Chờ. |
| Cổng 80/HSTS, ngoại lệ hợp đồng triển khai, SEC-11 | Anh Tuấn, phiên lead, Toàn | Trước ngày vận hành | Chờ. |

## Bản tối thiểu

- **Xưởng:** mẻ Pilot do đúng vai thao tác tới nhập kho, theo luật chú đã duyệt; truy xuất đúng lô; biên bản ba chữ ký; người trực và đường phục hồi.
- **Bán qua M3:** thêm hồ sơ WP-NKB đúng cặp (dùng tồn M12, giữ/nhả đúng hai sổ, giữ ≤ 24 giờ). In tem tại xưởng và MISA theo quyết định hoãn.
