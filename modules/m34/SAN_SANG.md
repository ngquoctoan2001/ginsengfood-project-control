# Sẵn sàng — m34 (M3 bán hàng, vận chuyển, thanh toán, M3 → M8 và M4 tư vấn)

Mốc đối chiếu **07/12/2026 (+07)** · Sẵn sàng **45,5% (làm tròn 46%)** · **ĐỎ cho nghiệm thu 08/12** theo D-m34-160. Phúc dự kiến đưa bản mới lên .99 ngày **09/12**, thử giữ hàng thật **10/12**. Giữ 08/12 để chạy phần NT-99 làm được. Đề xuất **10/12** chốt nghiệm thu bản tối thiểu nếu lượt lên bản và các ca chặn đạt, chờ Toàn quyết m34.183. Mọi trang tiếp tục ở dev/test (D-lead-066).

- **Git đã kiểm 07/12.** GitLab và GitHub `dev` cùng `ad3c7a68e` (09:01 +07, V465). `dev015` `8a560d8b8` và `PhucApu` `de1f7ae1d` đã vào `dev`. `toandeptrai` và nhánh cùng tên trên GitLab cùng `72fe06840`, có 1 commit riêng và thiếu 25 commit của `dev`. Sổ ghi 8 tệp xung đột và gitlink hợp đồng khi thử gộp. Tài giữ **V466**, 4 migration riêng của Toàn đã đổi sang **V473–V476** và vào dev 08/12 (`5074ce259`, D-m34-181). M4-PLAN `ebe9da565` (27/11) trùng remote. [Sổ phiên](TRANG_THAI.md) · [Quyết định](QUYET_DINH.md)
- **Mốc .99 từ lần đọc 07:43 ngày 07/12.** M3 `d8fdd64b3` (V455, gitlink `a3b4bbf84`), M8 `9138ebf6`, M12 `df6cbf04c`. `dev` có 38 commit sau bản M3 này, gồm M3-025 `a999909bf` (V460–V463, V465). Lượt lập kế hoạch kiểm lịch sử Git và dùng bằng chứng .99 đã ghi trong sổ. [Nhật ký lead](../lead/nhat-ky/2026-12-07.md) · [Rà Phúc/Tài 05/12](ra-soat/2026-12-05-phuc-tai.md) · [Việc giao](../lead/viec-giao.md)

## Hạng mục lõi (tổng trọng số 100)

| # | Hạng mục | Chủ | Trọng số | Bậc | Bằng chứng và tiêu chí lên bậc |
|---|---|---|---|---|---|
| 1 | Cửa hàng web, giỏ và xác thực khách | Phúc | 15 | 50 | Đã có lượt COD và OTP email trên .99 ngày 01/12. Mã giới hạn mật khẩu 8 ký tự `ba41c7f88` có trong bản .99 đã ghi, M3-256 Đạt theo D-m34-176. Lên 75 khi hoàn tất luồng web, OTP, đặt hàng, tài khoản và tra cứu theo NT-99 B; còn phí giao V50 và ảnh V66. |
| 2 | Tạo đơn, vòng đời, huỷ và hết hạn | Phúc | 10 | 40 | Đã tạo đơn trên .99. `a999909bf` thêm huỷ nội bộ khi kho chặn trên `dev`; huỷ tay vẫn giới hạn ở `CONFIRMING` (`OrderStateMachineImpl.java`), còn quyền, nhả hàng, hoàn tiền, hết hạn và trả hàng. G-017/G-065, NT-99 C3–C6 và cổng Nguy hiểm. |
| 3 | Khuyến mãi, thành viên, khách hàng và cộng tác viên | Phúc | 10 | 40 | Điểm hạng M3-218 `78f88fc61` có trong bản .99 đã ghi; bằng chứng lớp 1 của gói là unit 170/170, Postgres 9/9 và FE 40/40 (rà 01/12). Còn các ca khách mới/cũ, Silver/Gold theo V62 và kiểm tiền/điểm trên đúng bản; FE cộng tác viên từng có ca đỏ. |
| 4 | Quản trị, đăng nhập và quyền nhân viên | Phúc | 10 | 40 | Toàn từng vào admin và xem đơn/ngoại lệ IVR. Luồng mã email admin vẫn có nhánh 404/423 ở `AdminEmailCodeLoginServiceImpl.java`; G-018 còn test đăng nhập và đọc lại trên .99. Kiểm quyền hàng chờ V14, NT-99 A5/D và cổng quyền. |
| 5 | COD, VNPAY, hoàn tiền và đối soát | Tài | 15 | 50 | VNPAY sandbox từng PAID, IPN 200 (27/11); có bộ lọc lớp 1 (rà 01/12). Còn V33/G-021 so chữ ký và đối soát khi mất IPN, G-022 hoàn tiền sandbox, V48 và chạy lại NT-99 B6. Tài gỡ hai phương thức thanh toán đã bỏ theo G-030; G-069 chuyển ưu đãi sang VNPAY theo cấu hình M3. |
| 6 | Phí giao nội bộ, vận đơn tay, GHN và SPX | Tài, Phúc | 10 | 50 | Có bằng chứng phí nội bộ và phí GHN trên .99, kiểm lọc GHN/SPX ngày 01/12. Mã mở webhook SPX V57 `7979b0ed6` có trong bản .99 đã ghi; còn đăng ký URL và ca có ký G-013. VTP đã gỡ bằng `edb738c43`. Còn V50, G-020 dùng phí nội bộ khi hãng lỗi và kiểm phí vận đơn, NT-99 B7/C4. |
| 7 | Gọi xác nhận đơn M3 → M8 | Toàn | 15 | 50 | V52 `01fbf078b` có trong bản .99 đã ghi, từng qua 1.134 test lọc; đã thấy bấm 0 huỷ và không nghe vào hàng chờ. Chưa có ca bấm 1 tự xác nhận trọn vòng và nhân viên xử lý hàng chờ trên cặp bản mới. V14/V15/V17/V20/V23, NT-99 C2/D và sổ M8. |
| 8 | AI tư vấn web và Page qua M5 | Tài | 10 | 40 | `dev` có các bản sửa an toàn, giá và chuyển người, nhưng chưa có bộ ca web/Page xanh đúng SHA. Bộ ngày 01/12 có 6 ca `DietAvoidPhrasesChatTest` đỏ. V44 còn duyệt ví dụ “người già” theo D-m34-177. Còn lưu bền trạng thái, audit, lối chuyển người, thử .98 → .99 và các câu công dụng được duyệt. D-m34-178 chốt giá ở thẻ món và tư vấn 4 TPCN bằng câu đã duyệt. |
| 9 | Giờ Vàng và bán theo tồn kho M12 | Phúc | 5 | 40 | M3 đọc khớp M12 **23/23 SKU**; webhook nhập kho đã tới M3. Đối chiếu 04/12 thấy **23/23 số lượng lệch ở lớp cấp cho web**. Lượt đọc 05/12 vẫn thấy C9 ở kho bằng 0, web cấp 2.000 từ `MANUAL_ADMIN`, các cờ chặn/giữ đang tắt và làm mới tồn thử đang bật. Chưa có bằng chứng đơn thử giữ/nhả sau lượt đó; `a999909bf` mới ở `dev`. Qua V26 khi cửa hàng và checkout khớp 23 SKU, C9 bị chặn, đơn có tồn đi trọn giữ/nhả; sau đó V27/NK-b. |

**Cách tính:** (15×50 + 10×40 + 10×40 + 10×40 + 15×50 + 10×50 + 15×50 + 10×40 + 5×40) / 100 = **45,5%**. Giữ trọng số và bậc 01/12. Các commit mới và kiểm rời từng bước chưa đủ bằng chứng nâng bậc. [Thang sẵn sàng](../../chung/CONG_PRODUCTION.md) · [Bằng chứng kho 04/12](../m12/ra-soat/2026-12-04-m12-m3-nghiem-thu.md) · [Sổ M8](../m8/TRANG_THAI.md) · [Lượt rà 01/12](ra-soat/2026-12-01-phuc-tai.md)

## Hạng mục mở rộng

- **YDH (40, ngoài trọng số).** Backend, API, V444 và bộ ca đã vào `dev` tới `87cdf4278`. Còn màn hỏi đáp, quản lý gói, cấu hình và nhật ký, kiểm tự động đúng SHA và chạy nội bộ. Theo D-m34-178, mọi nhân viên đã đăng nhập và khách đã có tài khoản được hỏi. Tài thêm màn và hạn mức riêng cho khách, luật phần khách cần chú Dũng duyệt trước khi mở. G-027 còn lệch giữa tiêu chí `YDH.ASK` và API hiện dựa vào đăng nhập nội bộ. Compose chưa truyền hai cờ YDH, cấu hình khởi động của YDH chưa chấp nhận profile `demo` hiện dùng ở .99. Phúc vận hành .99 sau khi có smoke và kiểm quyền theo phạm vi duyệt. [G-025…027, G-031…033, G-066](../lead/viec-giao.md)
- **Page Hub nhận đơn trong Messenger.** G-067 (Tài) + G-068 (Phúc) chốt hợp đồng tạo đơn từ chat, dùng giá/tồn/phí M3, thử COD/VNPAY và thấy đơn trên .99. Các Page khác theo luồng hotline đã chốt. [D-m34-178](QUYET_DINH.md)
- **M3 → M5 trạng thái đơn và M3 → M6 doanh thu, sự kiện web, consent, phiên Giờ Vàng.** G-048…054 đã giao Phúc; Tài xử lý phía nhận, Toàn gỡ hợp đồng/quyền G-064. V63 vẫn mở, cần đơn xác minh và ca hoàn/thu hồi ra đúng doanh thu ở .98. M3 ↔ M7, M3 ↔ M9, OTP SMS và tích hợp đối tác thật tiếp tục theo sổ liên module. [Sổ việc giao](../lead/viec-giao.md)

## Cổng G1–G8

| Cổng | Kết quả | Bằng chứng còn thiếu |
|---|---|---|
| G1 Chức năng lõi | Chưa | Không hạng mục nào đạt 90. Thiếu luồng COD trọn vòng, quyền xử lý ngoại lệ và huỷ sau xác nhận. |
| G2 Liên module | Chưa | M8 còn V15/V17/V20. M12 đã có 22 SKU có tồn, C9 chủ động bằng 0; cần ghim đúng hợp đồng, đối soát lớp cấp tồn cho web, thử giữ/nhả thật và nhận thông báo chạm trần. M5 → M4 chưa có ca đạt trên cặp bản .98/.99; M6 và Hub còn việc giao đang mở. |
| G3 Bảo mật | Chưa | V57/V58/V59/V69 đã có mã; còn chứng cứ nginx/runner, quyền và HTTPS/cookie trên ứng viên, V29, chữ ký VNPAY V33, khoá tài khoản mẫu và bỏ OTP thử trước khách thật. |
| G4 Dữ liệu | Chưa | V455 là mốc đã ghi ở .99, `dev` tới V465; kiểm thang migration (có khoảng trống V456–V459, V464), nâng từ bản đang chạy và dựng sạch đúng ứng viên. Cần sao lưu ngoài .99, kiểm băm và thử khôi phục. |
| G5 Triển khai | Chưa | Bản dev/test đã chạy trên .99. V60 đã có bảng 8 ngoại lệ, còn 6 chờ Toàn ghi nhận (V77); cần phiếu phiên bản, health và bằng chứng quay lui của ứng viên. |
| G6 Vận hành | Chưa | V54/V56 có mã `99642a49e`, 102/102 test; V55 có phiếu. Phúc còn chứng minh cron, mail tới người trực, diễn tập công tắc và chốt người trực. |
| G7 Kiểm thử | Chưa | Bằng chứng bộ đủ 01/12 trên `5a5bc08dc` có BE 74/FE 7 đỏ. Lượt rà 05/12 ghi 5 job test bị huỷ trong đợt gộp 04/12. Cần BE/FE và kiểm migration đúng SHA ứng viên, phiếu NT-99 ký và V53 thử tải. Phiếu có 46 ô, 28 ô chặn, chỉ A2 có kết quả trên bản 01/12. |
| G8 Ngoài code | Chưa | Chờ lịch Phúc, luật nghiệp vụ, tài khoản đối tác và điều kiện nhà mạng/Meta theo bảng dưới. |

## Gói việc

L1 là Toàn/phiên m34 phối hợp m8 và m12. L2 là Phúc, người đưa business-platform lên .99. L3 là Tài. Thời lượng là ước tính lập kế hoạch. Phạm vi ghi dưới đây dùng để chuẩn bị phiếu và khóa tệp khi giao. Các phiếu đang chạy giữ lịch sử và trạng thái riêng. [Sổ mã V](VIEC_CON_LAI.md) · [Mẫu lượt .99](wp/LUOT-99.md) · [Phiếu cờ](wp/BAT-CO-99.md)

| WP | Tiêu chí đạt | Làn · mức | Phạm vi ghi / tệp nóng | Phụ thuộc · sóng | Ước lượng · trạng thái |
|---|---|---|---|---|---|
| LUOT-99-B | Chốt SHA/ảnh, ghim hợp đồng phù hợp, kiểm V45/V48, sao lưu, health, OTP, tồn thử IVR, phí giao và quyền hàng chờ. Phúc gửi bằng chứng G-003/G-006…012. | L2 + L1 đọc · Nguy hiểm | Phúc: cấu hình .99, compose theo phiếu; m34: phiếu lượt | BO-DU-99, G-003 · chuẩn bị S1, lên bản S2 | Phúc 0,5 ngày, m34 2 giờ · **ĐANG LÀM**, .99 ở V455, lịch đề xuất 09/12 |
| BO-DU-99 | Một bộ BE/FE đúng SHA ứng viên, gồm kiểm migration từ V455 và dựng sạch; nêu rõ ca đỏ đăng nhập, tiền, kho, an toàn chat. | L1/Phúc · Thường | Bằng chứng trong phiếu, khóa `@bo-kiem-du` nếu chạy tại máy | SHA chốt · trước LUOT-99-B | ~4 giờ máy · **CHỜ** |
| NT-99-CHAY | Điền các ô chạy được trên bản hiện tại; sau lượt lên bản chạy ô còn lại hoặc bị ảnh hưởng. Toàn ký khi đủ ca chặn và có checksum/cron mail. | Toàn + Phúc · Thường | `nghiem-thu/NT-99.md` | S1 đợt 1 → LUOT-99-B → S2 đợt 2 và E-M8 | 2 giờ + 1–2 giờ · phiếu đã xong, **CHỜ CHẠY** |
| E-M8 | Một đơn bấm 1 chuyển Đã xác nhận, một đơn qua hàng chờ nhân viên chốt đúng quyền, kiểm bấm 0 và ngoại lệ. Chạy E01–E10 theo D-m34-164, E04/E09 KAD, ký E02/E03 rồi V20. | L1 + m8 · Thường ở dev/test | Phiếu E-M8, bằng chứng V17/V23 | V14/V49, LUOT-99-B; kiểm bản luật đã áp dụng · S2 | 0,5 ngày · **CHỜ** |
| NOI-KHO-99 (V26) | Đọc API đối soát 23 SKU, C9 hết và tạo đơn bị chặn. Một đơn nội bộ 1 hộp ở SKU có hàng như A1 phải có giữ và nhả đúng dòng, đúng số ở hai sổ. Kiểm tiếp thông báo chạm trần, U05/U06/U08/U10 và S01–S18 theo phạm vi thử. | L2 + m12/L1 · Nguy hiểm | Phúc: cờ tồn kho .99 theo phiếu; hai luồng ghi kết quả API và sổ | M3-025, ghim hợp đồng, phạm vi 23 mã đã chốt cho lượt thử và G-003 · sau S2 | Kiểm nhanh 1–2 giờ, bộ ca hẹn riêng · **CHỜ** lịch 10/12 |
| NK-b (V27) | Các ca còn mở trong phiếu NK-b về giữ, nhả và đồng bộ qua kiểm hợp đồng; ghi bằng chứng theo từng ca. | L1 + L2/m12 · Nguy hiểm | Theo phiếu `wp/SUA-SAU-RA-SOAT-NKB.md` | V26 · sau S2 | Chốt lại khi biết kết quả V26 · **TẠM DỪNG** theo phiếu |
| PHUC-LOI | G-017/G-065 huỷ sau xác nhận, hết hạn, trả hàng và G-018 đăng nhập/phân quyền có test; chọn ca chặn để đưa vào ứng viên. | L2 · Nguy hiểm | `order/`, `identity/`, quyền/compose, migration nếu cần | Hạn G-017/018 06/12, G-065 07/12 · S1 | 3–4 ngày cho cả gói · **ĐANG LÀM** theo sổ giao |
| TAI-TIEN-SHIP | G-020 phí fallback, G-021 chữ ký/đối soát, G-022 hoàn sandbox, G-013 webhook có ký. G-030 gỡ SePay/QR bằng V466, Phúc rà G-056. G-069 thử mức và công tắc VNPAY từ cấu hình M3 ở bán thường/Giờ Vàng sau duyệt luật. | L3 + L2 rà · Nguy hiểm | `shipping/`, thanh toán và checkout/Giờ Vàng; V466 dành G-030 | G-013 cần lượt .99; G-069 cần luật duyệt · S1–S2 | ~2 ngày cho nhóm sửa phí/tiền, các việc mới theo lịch Tài · **ĐANG LÀM**, G-030 quá hạn 06/12 |
| TAI-AN-TOAN | V44/G-058 có quyết định câu mẫu; G-028 có số ca web/Page đúng SHA; G-029 lưu bền và audit; G-059 chuyển CSKH có trạng thái lưu; G-070 dùng đúng câu công dụng đã duyệt. V25 có lượt M5 → M4 thử đạt. | L3 + Phúc G-057 · Nguy hiểm | `ai/`, `advisorsales/`, widget/admin, `docs/quy-tac/` | Chú duyệt luật, Phúc lên .99, Tài chuẩn bị .98/Meta · S1–S2 | 2–3 ngày cho phần sửa đã biết · **ĐANG LÀM** theo sổ giao |
| TAI-YDH | G-025/026/027/031/032/033 hoàn tất màn hỏi, gói, cấu hình có quyền và audit, tài liệu, bộ ca, cờ/khởi động và thử quyền nội bộ trên .99. G-066 bổ sung màn cho khách đã đăng nhập, hạn mức riêng và duyệt luật trước khi mở cho khách. | L3 + L2 lên .99 · Nguy hiểm | `ydh/`, màn nhân viên/khách, `docs/quy-tac/`, migration cấp số riêng | Toàn cấp khoá khi Tài xin, chú duyệt theo phạm vi · S1–S2 | ~2 ngày phần nội bộ theo kế hoạch cũ, G-066 chờ Tài báo lịch · **ĐANG LÀM** |
| HUB-TAO-DON | G-067/G-068 chốt hợp đồng, thử đặt COD và VNPAY từ Page Hub; đơn hiện trong M3 và giá, phí, tồn khớp. | L2 + L3 · Nguy hiểm | Phúc: API tạo đơn; Tài: luồng M4/M5 và hợp đồng đề xuất | Cửa .98/.99, hợp đồng và ứng viên đã kiểm · nhánh song song S1–S2 | Chờ lịch Phúc/Tài · **ĐANG LÀM** theo sổ giao |
| BAO-MAT-CONG | V57/V58/V59/V69 đã có mã; thu kết quả webhook có ký, kiểm nginx và lần quét gitleaks trên runner. | L1 + L2/L3 · Thường ở dev/test | Bằng chứng, `SecurityConfig.java` và nginx nếu phát hiện lỗi; `.gitlab-ci.yml` nếu runner cần sửa | G-013/G-003 · S2 | 0,5 ngày · **XONG MÃ**, chờ kiểm môi trường |
| VAN-HANH-2 | Phúc chứng minh email/cron G-009, sao lưu ngoài máy G-010, diễn tập G-011; Toàn ghi nhận ngoại lệ V60. | L2 + L1 · Thường ở dev/test | Runbook `deploy/m34/`, bằng chứng .99 | LUOT-99-B · S1 chuẩn bị, S2 kiểm | 0,5–1 ngày · **XONG MÃ** V54/V55/V56/V60, chờ vận hành |
| CONG-NH-2 | Kiểm độc lập trên SHA chốt cho huỷ/hoàn, quyền, điểm hạng, IVR V22, giữ hàng V74, OTP thử và chat an toàn trước khi dùng thật. | L1 + verifier · Nguy hiểm | Báo cáo kiểm/phiếu | Gói liên quan hoàn tất · sau S2 | 1–2 giờ mỗi vùng · **CHỜ**; cổng mã giữ hàng 02/12 đã ĐẠT cho phạm vi đã kiểm |
| THU-TAI | Tải cơ bản cửa hàng, tạo đơn và chat trên bản thử; ghi tỷ lệ lỗi và độ trễ. | L1 · Thường | Bằng chứng V53, công cụ thử nếu cần | Ứng viên ổn định · sau S2 | 0,5 ngày · **CHỜ** |

**Kiểm chéo:** #1–4 có NT-99/PHUC-LOI/CONG-NH-2, #5–6 có TAI-TIEN-SHIP, #7 có E-M8, #8 có TAI-AN-TOAN và #9 có V26/NK-b. PHUC-LOI và TAI-TIEN-SHIP chia trước tệp `order/`, phần checkout/Giờ Vàng và lịch migration; nếu dùng cùng tệp thì chạy tuần tự. TAI-AN-TOAN và TAI-YDH dùng phiếu riêng, thống nhất tệp quyền/cấu hình chung trước khi giao. Phúc giữ lượt thay đổi .99 và chạy tuần tự nhánh tồn thử IVR với nhánh tồn thật M12 để biết mỗi ca dùng nguồn nào.

## Đường găng tới nghiệm thu

1. **Sóng 1, 07–08/12.** Toàn chạy phần NT-99 làm được trên bản hiện tại theo D-m34-165. Phúc chốt SHA, kiểm đúng ứng viên và chuẩn bị quyền, tồn thử IVR, sao lưu, cảnh báo; Tài tiếp tục các gói phí/tiền, an toàn M4 và YDH theo sổ riêng. Hạn A/B/C/D tháng 11 và hạn chạy thật 30/11 đã qua.
2. **Sóng 2, từ lượt Phúc dự kiến 09/12.** Ghép cặp SHA M3/M8, kiểm health và quyền, chạy NT-99 đợt 2 cùng E-M8; chốt V20 khi đủ ca điều kiện. Mốc nghiệm thu bản tối thiểu **10/12** là đề xuất nếu mọi ô chặn đạt. Ca giữ/nhả thật M12 dự kiến riêng ngày 10/12, theo kết quả ứng viên, cấu hình và đối chiếu tồn.
3. **Trước khi chạy thật.** Hoàn thành các cổng còn mở, verifier vùng Nguy hiểm, diễn tập quay lui và ký nghiệm thu. Lịch chạy thật theo quyết định của Toàn.

## Việc ngoài code (đối chiếu với sổ lead 07/12)

| Việc | Ai gỡ | Cần trước | Trạng thái |
|---|---|---|---|
| Lịch lên bản .99, quyền hàng chờ, tồn thử, mail và sao lưu ngoài máy | Phúc; Toàn xác nhận lịch và người trực | Trước NT-99 đợt 2 | G-003/G-006…012; 09/12 là lịch dự kiến, chưa có bằng chứng bàn giao đủ. |
| Lịch kiểm tồn thật và giữ/nhả | Phúc + Toàn/phiên m12 | Trước V26 dự kiến 10/12 | Luật giữ 7 ngày đã được chú Dũng duyệt 03/12. Phạm vi thử đủ 19 mã cháo và 4 TPCN, 22 mã có tồn, C9 chủ động 0 để kiểm chặn mua. Phúc bật cờ thử theo lượt đã được duyệt và ghi lượng trước/sau ở hai sổ. |
| Luật an toàn M4-A/YDH, câu công dụng TPCN, giảm 2% VNPAY, huỷ/hoàn | Tài hoặc Phúc gửi theo phần việc; chú Dũng duyệt | Trước mở theo phạm vi luật | G-025/G-058/G-066/G-069/G-070 và G-017. D-lead-075 đã chốt đường chuyển luật và phần nghiệp vụ của Toàn. |
| VNPAY thật, IP IPN, GHN báo giá/tài khoản, SPX hợp đồng/URL | Tài, chị Lan và đối tác | Trước từng tích hợp thật; thử SPX G-013 | Có bằng chứng kỹ thuật hoặc nền mã; chờ thông số/tài khoản và ca SPX có ký. |
| Meta App Review, cấu hình M5 .98, Page Hub | Tài, Phúc, Toàn; Meta | Trước thử đủ và mở Page cho khách | G-023/G-024/G-064/G-067/G-068; cần biên nhận và ca đạt hai phía. |
| Định danh, xác nhận kênh/CPS/ngoại mạng và pháp lý giọng M8 | Toàn và phiên m8, nhà mạng/đơn vị dịch vụ | Trước gọi khách thật | Có cuộc nội mạng bằng số thử; còn xác nhận đối tác và pháp lý theo X-01/02/03. |

## Bản tối thiểu và phần dời

**Mốc lịch sử 14–15/11.** Phạm vi thử khi đó là bản UAT `.60` ở MOCK. Hồ sơ 15/11 ghi nhận kiểm cục bộ và dựng ảnh, vẫn thiếu nghiệm thu đầu-cuối và bằng chứng vận hành thật. [Phiếu triển khai tháng 11](wp/DEPLOY-60-13-11.md) · [Nhật ký 15/11](nhat-ky/2026-11-15.md)

D-m34-160 giữ phạm vi web, khách vãng lai OTP email, COD, giao nội bộ và vận đơn tay, M8 xác nhận/huỷ/đưa hàng chờ, nhân viên huỷ có lý do, kiểm kho lúc xác nhận, cảnh báo tới người và sao lưu ngoài .99. Toàn ký các ô chặn trong NT-99 trên bản đủ điều kiện. VNPAY/hãng thật, Giờ Vàng và tồn kho M12 thật, Silver/Gold, M4/YDH cho khách, Meta/Page Hub và các tích hợp mở rộng đi theo cổng riêng. [Phiếu NT-99](nghiem-thu/NT-99.md) · [Việc ngoài của lead](../lead/VIEC_NGOAI.md)

**Câu Toàn cần quyết**

- **m34.183** — Đề xuất chạy phần NT-99 làm được ngày 08/12 và dời buổi chốt sang 10/12 nếu lượt .99 ngày 09/12 hoàn tất.
- **m34.181** — Chốt riêng việc đưa `72fe06840` vào `dev`. D-m34-178 đã chốt số migration, còn lựa chọn mốc gộp và điều kiện luật của phần đơn phân phối/nhắc mua lại.
