# M8 · Kế hoạch hoàn thiện (bản 23/12/2026)

**Đích.** Mã đủ mức 1, chạy thật trên .99, mọi màn đã thao tác, Toàn thử Đạt; rồi mới đưa chú nghiệm thu. Gọi khách thật vẫn hoãn (D-m8-221), để ở nghiệm thu thật.

**Hôm nay.** Điểm máy chú 71,7 (M8-T01 70 · M8-T02 60 · M8-T03 85; bản `397740df` 18:24 23/12). M8-T02 được tính đủ máy thử và thử Đạt thì thành 85, M8 lên 80. Bản chạy trên .99: M8 `07a10eca`, M3 `702da965`, M1–M2 `9e3e08c2`; `main` M8 `6531de55` (chỉ khác CI và khoá gói).
A: 65 dòng — XONG 2 · THỬ 35 · CHỜ 16 · MÃ 6 · HOÃN 6. B: 23 màn, 5 màn chưa mở bao giờ, 15 màn còn nút chưa bấm. Sổ chưa ghi lượt đi lại màn nào trên đúng cặp bản đang chạy.
**23/12 08:43:** cờ báo quà phía M8 (`Ivr:GiftNotice:Enabled`) BẬT trên .99 (D-m8-222). Cờ M3 còn tắt, .99 chưa có kịch bản báo quà.

**5% còn lại (code 95% → 100%) và điểm máy thử.** Không phải viết mã.

| Phần | Hiện | Đủ khi | Bằng chứng có sẵn / việc còn | Ai |
|---|---|---|---|---|
| Xây dựng M8-T03 = toàn bộ 5% | 42,5 (mức «1» + «1p») | 50 | Bài kiểm `M8_T03_CHT47_…` trên `main` ops-core `fa961e9db` (đã nằm trong bản .99), chạy lại 23/12: 1/1 đạt. Máy chú chỉ cần đổi «1p» thành «1» | Toàn báo máy chú |
| Máy thử M8-T02 | 10 (đủ bằng chứng lên 20, chờ máy chú chấm) | 20 | Đơn biếu `GFFHRE7VYVVLDBJAAP7C` đi hết đường 24/12 (E08-1 Đạt). T02-1, T02-2, T02-3 Đạt, còn E08-3 (25/12). Đã ghi phiếu M8 trên Y 11:08 24/12, chờ máy chú chấm lại | máy chú |
| Máy thử M8-T01, T03 | 20 | 20 | Rủi ro: máy chú ghi «giả lập», áp đúng chữ thì còn 10 tới khi gọi thật | gọi thật (hoãn) |
| Thử Đạt M8-T01, T02 | T01: Toàn chốt Đạt 24/12, chờ máy chú chấm. T02: 0 | 15 mỗi mục | T01 ghi phiếu M8 bước 9–14. T02 còn bước 8 sau 10:46 25/12 | máy chú; Toàn |
| E2E-08 | 52,5 (42,5/10/0) | 85 | Như M8-T02, thêm E08 ở G1 | Phúc, Toàn |

Theo dõi việc V: [VIEC_CON_LAI.md](VIEC_CON_LAI.md). Bằng chứng KPI: [bang-chung.md](ra-soat/2026-12-23-kpi/bang-chung.md) (ngoài git).

**Cách đọc.** TT: XONG · THỬ (làm được, chờ thao tác và phiếu) · CHỜ (người khác quyết hoặc làm) · MÃ (mã chưa đủ trên nhánh chính) · HOÃN (cần gọi thật). L1 = phiếu kiểm thử M8 lượt 1 (19/12). Loại thử: Toàn thử là đủ, hoặc cần chú. Nguồn viết tắt: BG = bản mô tả M1–M9; L-GOI, L-KQ, L-KB, L-SO, L-NM, L-QUA = sáu tệp trong `ginsengfood-ivr/docs/quy-tac/` (đều CHỜ DUYỆT); QT = `HO-SO-CHUNG.md`; RA = bản rà máy chú.

## A. Bảng năng lực

### 1. Nhận đơn và điều kiện gọi

| Mã | TT | Năng lực | Nguồn | Code | Bài kiểm tự động | Máy thử .99 | Thao tác trên giao diện | Loại thử | Phiếu | Còn phải làm | Chặn bởi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A01 | THỬ | M8 chỉ gọi đơn bán hàng gửi sang, nhận đúng, không trùng | BG 339; L-GOI | Đủ | TaskIntakeContractTests, TaskIntakeApiTests; M3 IvrTaskHttpClientTest | Chạy thật (đơn 624–639) | K01 đặt đơn 01/12; S02 xem 16/12 | Toàn | chưa | Đặt đơn mới trên cặp bản đang chạy, đối chiếu ở S02 | — |
| A02 | CHỜ | Chỉ gọi khách mới; miễn theo hạng; QĐ-13 A chỉ miễn khi có lịch sử giao | QT-12, QT-30; CHT-22 | Đủ (phía M3) | OrderIvrDispatchPolicyTest (M3) | Cờ QĐ-13 A tắt | S11 chỉ xem | chú | chưa | Chú chốt thay hay cộng với miễn theo hạng, rồi thử | chú; Phúc |
| A03 | HOÃN | Chỉ gọi số di động Việt Nam, chặn ở M8 và ở tổng đài | L-SO 8–11; V42 | Đủ | AsteriskAri*Tests (W-0614) | .64 chặn thật | không có màn | Toàn | chưa | Kiểm ca thật đầu khi gọi thử lại | gọi thật |
| A04 | THỬ | Số ngoài danh sách thử không đổ chuông, đơn vào hàng chờ nhân viên | L-SO 14–16 | Đủ | AsteriskAri*Tests | Chạy thật (624, 626, 637) | N01 chỉ xem 02/12 | Toàn | chưa | Đưa vào phiếu M8-T01 tình huống 1 | — |
| A05 | THỬ | Từ chối đơn thiếu dữ liệu đọc hoặc đến quá hạn | L-KB 24; L-GOI 26 | Đủ | TaskIntakeSchemaParityTests | Chưa thấy ca | CHƯA THAO TÁC | Toàn | chưa | Thử một đơn đến sát giờ đóng khung | — |
| A06 | THỬ | Kho không giữ được hàng thì thôi gọi lại | QT-13 | Thiếu bài kiểm: kho chặn bán thì thu hồi; đơn đang chờ mất hàng thì báo nhân viên | OrderIvrRevalidationStockHoldTest, OrderIvrKeyPressNoRecallAndStockCeilingTest; chưa thấy ca mất hàng giữa chuỗi gọi | Chưa thử | CHƯA THAO TÁC | Toàn | chưa | Thử đơn đang trong chuỗi gọi mà hết hàng, xem cuộc sau có bị chặn | — |
| A07 | MÃ | Đơn đóng (khách huỷ, kho chặn) thì thu hồi cuộc gọi | V31, V59 | Một phần: V31, V59 chỉ ở nhánh toandeptrai | TaskRevocationApiTests; M3 IvrTaskRevocationHttpClientTest | Ca E06-A 14/11 (bản cũ) | CHƯA THAO TÁC trên bản mới | Toàn | chưa | Gộp vào dev, lên .99, thử (F3) | AI máy chú gộp |

### 2. Lịch gọi và gọi lại

| Mã | TT | Năng lực | Nguồn | Code | Bài kiểm tự động | Máy thử .99 | Thao tác trên giao diện | Loại thử | Phiếu | Còn phải làm | Chặn bởi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A08 | THỬ | Không quay số từ 22:30 đến trước 08:00 | QT-30 | Đủ (9138ebf6) | 53/53 ca PostgreSQL | Đang chạy từ 07/12 | S10 mô phỏng 16/12 | Toàn | chưa | Mô phỏng đơn lúc 22:00 và 07:00, ghi phiếu | — |
| A09 | THỬ | Đơn thường: tối đa 3 cuộc, gọi lại trong khung 08–09, 13–14, 20–21 | QT-15; V61 | Đủ | CallRuleAdminApiTests, bài CallRules | Đang dùng bản 3 từ 16/12 | S10 duyệt, áp 16/12 | Toàn | chưa | Mô phỏng và ghi phiếu; tệp luật chờ chú | chú (tệp luật) |
| A10 | CHỜ | Giờ Vàng: gọi đầu +10 phút, ngừng sau 12 giờ, gọi lại trưa, tối, sáng hôm sau | QT-15, QT-30; V62, V68 | Đủ (87a70c1f, b1d4faf4) | unit + integration CallRules | Đang dùng bản 2 (gọi lại sáng tắt); nháp 3, 4 | S10 nháp, mô phỏng 16–18/12 | chú | chưa | Chú chốt lịch; gửi duyệt nháp; người thứ hai duyệt (F10) | chú; Phúc |
| A11 | CHỜ | Chỉ gọi lại khách không nghe; đã bấm thì thôi; nghe không bấm hoặc bấm sai tính sao | QT-15; V69, V72 | Đủ theo mẫu (đang gọi lại cả hai nhóm) | bài CallRuleEngine | Mô phỏng | S10 mô phỏng | chú | chưa | Chú chốt, chỉnh luật nếu khác (F10) | chú |
| A12 | THỬ | Không nghe máy: không huỷ ngay, giữ đơn, báo người trực | QT-11 | Đủ | OrderIvrCallback*Test | Đơn 606 01/12 (bản cũ) | N03 CHƯA THAO TÁC | Toàn | chưa | Xem và đóng báo động ở N03 | — |
| A13 | THỬ | Nghỉ tối thiểu 60 giây, không bắt đầu 120 giây cuối, trần theo đơn và theo số, cuộc tối đa 120 giây | L-GOI 15–21 | Đủ | bài Scheduler, CallRuleValidator | Cấu hình 120 giây | S09 xem 16/12 | Toàn | chưa | Đối chiếu số trên S09, S10, ghi phiếu | — |
| A14 | THỬ | Một đơn một chuỗi gọi, không gọi trùng | L-KQ 28; BG 343 | Đủ | bài idempotency | 24 đơn, 26 lượt | S02 xem | Toàn | chưa | Ghi phiếu: gửi lại cùng đơn không sinh chuỗi mới | — |
| A15 | THỬ | Lỗi kỹ thuật không tính là không nghe; vào chờ nhân viên, thử lại được | L-KQ 19 | Đủ | bài Callbacks | Chạy thật (ngoài danh sách thử) | S03 «Thử lại lỗi kỹ thuật» CHƯA THAO TÁC | Toàn | chưa | Bấm thử lại (F4, F5) | F4 |
| A16 | CHỜ | Khung giờ gọi lại sửa được ở một nơi trên giao diện | D-m12-177; V68 | Một phần: khung trong luật sửa được; RecallCallingHours còn ở env, M3 giữ bản sao | RecallCallingHours tests | env | S10 | Toàn | chưa | Toàn giao tự quyết 23/12 (D-m8-225): giữ env làm rào an toàn; khung của từng bảng luật sửa trên màn Luật gọi | Toàn |

### 3. Giọng đọc và kịch bản

| Mã | TT | Năng lực | Nguồn | Code | Bài kiểm tự động | Máy thử .99 | Thao tác trên giao diện | Loại thử | Phiếu | Còn phải làm | Chặn bởi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A17 | CHỜ | Lời xác nhận v6: xưng hô, tên, tổng tiền, phường xã và tỉnh; bấm 1 xác nhận, 0 huỷ | L-KB 8–20 | Đủ | bài Speech | v6 đã duyệt cho thử nội bộ | S09 xem | chú | chưa | Chú duyệt tệp lời thoại | chú |
| A18 | THỬ | Không đọc mã đơn, tên hàng, địa chỉ chi tiết | L-KB 22–23 | Đủ | bài Speech | Clip dựng sẵn | CHƯA THAO TÁC | Toàn | chưa | Nghe bản đọc ở S12 | — |
| A19 | THỬ | Giọng theo miền; bảng tỉnh–vùng và tốc độ đổi trên màn | L-KB 25–27; V43 | Đủ | bài Voice | Chưa có hồ sơ giọng nào | S12, S14 chỉ xem | Toàn | chưa | Tạo nháp, nghe thử, kích hoạt; chuyển vùng một tỉnh rồi trả lại (F5) | — |
| A20 | THỬ | Dựng sẵn tiếng trước khi gọi; thiếu tên thì bỏ tên, thiếu phường thì chờ | L-KB 28–31 | Đủ | SpeechPhrasePipelineTests | 522 đoạn, 3.321 cụm | S13 xem | Toàn | chưa | Thử đơn địa chỉ lạ, xem S13 | — |
| A21 | CHỜ | Duyệt hoặc từ chối cách đọc tên địa bàn (455 phường xã) | L-KB 32 | Đủ | bài SpeechPhrase | 3.321 cụm | S13 chỉ xem | chú | chưa | Toàn thử duyệt vài cụm; chú nghe 455 tên | chú |
| A22 | MÃ | Soạn, gửi, duyệt kịch bản hai vai trên giao diện | L-KB 34; D-m12-177 | Một phần: API M8 có, màn bán hàng chỉ đọc; màn ghi giao m34 (F7 mục 7) | bài ScriptLifecycle | Duyệt qua API, migration | CHƯA CÓ màn ghi | Toàn | chưa | Toàn quyết làm màn (F7) | Toàn |
| A23 | CHỜ | Không ghi âm, che số, xoá tiếng tên khách sau 365 ngày; giấy giọng đọc; đánh giá dữ liệu cá nhân | L-KB 33, 79; L-SO 13; V34 | Đủ phần mã | bài retention | Ghi âm tắt | S09 xem | chú | chưa | Chú ký giấy giọng và PIA | chú |

### 4. Bấm phím và kết quả

| Mã | TT | Năng lực | Nguồn | Code | Bài kiểm tự động | Máy thử .99 | Thao tác trên giao diện | Loại thử | Phiếu | Còn phải làm | Chặn bởi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A24 | HOÃN | Bấm 1 thì xác nhận, báo bán hàng ngay | L-KQ 10 | Đủ | CallbackDeliveryTests | Cuộc thật 01/12 (đơn 611 vào chờ vì thiếu tồn) | K01, N01 | Toàn | chưa | Trên bản mới chỉ kiểm được bằng bài kiểm cho tới khi gọi thử lại | gọi thật |
| A25 | CHỜ | Bấm 0: thu tiền khi giao thì huỷ; đã trả online thì lần đầu sang nhân viên, lần hai mới huỷ và hoàn một lần | L-KQ 11; IVR-17 | Đủ; công tắc IVR_PAID_FIRST_ZERO_REVIEW tắt | OrderIvrCallback*Test | COD bấm 0 thật 01/12 (đơn 610) | — | chú | chưa | Chú chốt, bật công tắc (F10) | chú; Phúc |
| A26 | HOÃN | Bấm sớm được, chờ 15 giây, sai thì nhắc một lần; số sai thì dừng | L-KQ 12–18 | Đủ | AsteriskAri*Tests | Lab; phím 0, 1 thật 01/12 | — | Toàn | chưa | Kiểm lại khi gọi thử lại | gọi thật |
| A27 | HOÃN | Phím nhận trong hạn giữ nguyên; tới sau hạn thì chuyển xác minh | L-KQ 20, 31 | Đủ | CallbackKeypressAndDeadlineTests | Chưa thử | CHƯA THAO TÁC | Toàn | chưa | Nghiệm thu khi gọi thật | gọi thật |
| A28 | THỬ | Giờ khách bấm phím được gửi và lưu làm ngày đặt thành công | QT-02; GY-M8-001 | Đủ | bài Keypress | Đã bật gửi giờ bấm | CHƯA xem trên màn | chú | chưa | Xem trên đơn 610, 611 ở N06 | — |
| A29 | THỬ | Bán hàng lỗi thì gửi lại kết quả; đọc được kết quả cuối; có nút gửi lại | GY-M8-001; M8-080 | Đủ; dev của M3 còn đường đọc cũ | CallbackDispatchLeaseTests, TaskResultReadApiTests | Chạy thật; còn 8 mục lỗi cũ mở | S03 «Gửi lại kết quả» CHƯA THAO TÁC | Toàn | chưa | Bấm thử, đóng 8 mục cũ (F4, F5) | F4 |

### 5. Giữ, nhả hàng và hàng chờ nhân viên

| Mã | TT | Năng lực | Nguồn | Code | Bài kiểm tự động | Máy thử .99 | Thao tác trên giao diện | Loại thử | Phiếu | Còn phải làm | Chặn bởi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A30 | THỬ | M8-T01: xác nhận, giữ, nhả, huỷ, không nghe máy | KPI M8-T01; BG 359 | Đủ | OrderIvrCallback*Test, CallbackDeliveryTests | Cuộc mô phỏng, bộ thử riêng 19/12 (bấm 1), 24/12 (bấm 0, không nghe máy) | N01 huỷ do nhân viên 4 lần (03/12) | Toàn | **Đạt 24/12** (D-m8-236) | Bấm phím từ điện thoại thật | gọi thật |
| A31 | THỬ | Nhân viên xử lý đơn chờ: xác nhận, không xác nhận, gọi lại bằng IVR | L-KQ 22; D-m12-169 | Đủ | bài OrderIvrRecall (M3) | 6 đơn đang chờ | Xác nhận, Gọi lại CHƯA THAO TÁC | Toàn | chưa | F2 | — |
| A32 | XONG | M8-T03: kết quả gửi lặp không xuất kho hai lần | KPI M8-T03; CHT-47 | Đủ (fa961e9db) | M8_T03_CHT47_…; OrderIvrCallbackPostgresTest | 19/12, 21/12 | Phiếu L1 bước 3 | Toàn | L1 Đạt | Máy chú ghi bài kiểm (F1) | AI máy chú |
| A33 | XONG | Hết giờ gọi không coi là đồng ý, không tự xuất hàng | Phiếu L1 bước 1 | Đủ | bài Callbacks | 19/12 | Phiếu L1 | Toàn | L1 Đạt | — | — |
| A34 | MÃ | Kết quả tới muộn sau khi nhân viên đã xử lý không đổi đơn lần hai | L-KQ 25; V59 | Một phần: V59 ở nhánh toandeptrai | bài V59 trên nhánh | Chưa thử | CHƯA THAO TÁC | Toàn | chưa | F3 rồi thử | AI máy chú gộp |
| A35 | THỬ | Huỷ trước khi xuất thì trả phần giữ đúng một lần; đã xuất thì ghi hàng trả | Phiếu L1 «Theo dõi» | Một phần: nhả phần giữ đủ; hàng trả sau xuất chưa đối chiếu | OrderStateMachineImplCancelBeforeShippingTest, OrderStateMachineImplStockHoldTest | Chưa thử | CHƯA THAO TÁC | Toàn | chưa | Thử cùng phiên m12, đối chiếu phần hàng trả | — |
| A36 | CHỜ | Chờ quá 48 giờ thì nhắc, quá 6 ngày báo gấp, không tự huỷ | L-KQ 24; D-m12-169 | Đủ (M3) | bài cảnh báo chờ (M3) | Cấu hình 48 giờ, 6 ngày | CHƯA THAO TÁC | chú | chưa | Chú chốt tệp luật; chụp cảnh báo khi đơn chờ tới mốc | chú |
| A37 | THỬ | Báo động đơn hết hạn; danh sách thu hồi cuộc gọi bị lỗi | V31; N02, N03 | Đủ | bài nhóm IVR của M3 | Chưa xem | N02, N03 CHƯA THAO TÁC | Toàn | chưa | F5 | — |

### 6. Đơn mua biếu

| Mã | TT | Năng lực | Nguồn | Code | Bài kiểm tự động | Máy thử .99 | Thao tác trên giao diện | Loại thử | Phiếu | Còn phải làm | Chặn bởi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A38 | THỬ | M8-T02: đơn biếu đã trả online không bị gọi xác nhận | QT-35; CHT-01 | Đủ | OrderIvrCheckoutBridgePrepaidGiftTest, OrderIvrPrepaidGiftPostgresTest | Từ 01/12 chưa có đơn biếu | CHƯA THAO TÁC | Toàn | chưa | Đơn biếu trả VNPAY thử (F2) | — |
| A39 | THỬ | Đơn biếu chưa trả vẫn gọi người mua | QT-35 | Đủ | unpaidGiftIsCalled… | Chưa thử | CHƯA THAO TÁC | Toàn | chưa | F2 | — |
| A40 | THỬ | Danh sách đơn biếu cần gọi người nhận, có trạng thái báo quà | QT-35; M3-QT-056 | Đủ (trạng thái theo kết quả M8; chưa thấy nút nhân viên tự đánh dấu) | OrderGiftRecipientNoticePostgresTest | Chưa xem | N04 CHƯA THAO TÁC | Toàn | chưa | Xem sau khi có đơn biếu; hỏi Phúc về dấu tay | Phúc (dấu tay) |
| A41 | CHỜ | Gọi người nhận báo quà, chỉ đơn đã trả online; đơn thu tiền khi giao thì không (chú duyệt 23/12; chính sách sửa qua API quản trị M8 `3135dacb`, COD cần kịch bản riêng; màn bán hàng giao m34) | M8-QT-001; QT-80; E2E-08 | Đủ; V89 ở nhánh toandeptrai | GiftNoticeIntakeTests, GiftNoticeCallTests | Cờ M8 bật 23/12 (D-m8-222), cờ M3 bật 24/12 (D-m8-230). Yêu cầu giả 08:44 23/12: COD bị từ chối `GIFT_NOTICE_REQUIRES_PREPAID`, trả online bị từ chối `IVR_SCRIPT_NOT_APPROVED` (lúc đó chưa có kịch bản); 24/12 kịch bản đã duyệt, bộ tiếng 531 đoạn chạy | E08-1 Đạt 24/12 (`GFFHRE7VYVVLDBJAAP7C`) | Toàn | Đạt trên máy thử | F3; E08-3 sau 10:46 25/12; gọi thật khi có giấy định danh | Toàn |
| A42 | CHỜ | Câu báo quà đúng chữ chú, không phím, không đổi đơn; 2 lượt trong 24 giờ, không được thì gọi tay | L-QUA | Đủ; chú duyệt 23/12; số lượt, khoảng cách, hạn sửa qua API quản trị M8 `3135dacb` | GiftNoticeCallTests | Chưa thử | CHƯA THAO TÁC | chú | chưa | Chú chốt ba ý (F9) | chú |

### 7. Nhà mạng và cước

| Mã | TT | Năng lực | Nguồn | Code | Bài kiểm tự động | Máy thử .99 | Thao tác trên giao diện | Loại thử | Phiếu | Còn phải làm | Chặn bởi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A43 | HOÃN | Gọi qua đường SIP MobiFone, không dùng SIM | HS 45 | Đủ | AriControllerOwnershipTests; telephony-vm | Cuộc thật 01/12 | — | Toàn | chưa | Ngoại mạng chờ giấy định danh | gọi thật |
| A44 | CHỜ | Một tới ba mạng: chọn theo đầu số, mạng chưa có tuyến đi tuyến rẻ nhất, đầy hoặc lỗi thì chuyển | L-NM; V82 | Đủ | Draft54ContractTests, bài chọn tuyến | Chia tuyến tắt | S15 thử số, so phương án 16/12 | chú | chưa | Chú duyệt tệp luật; có tuyến thứ hai | chú; nhà mạng |
| A45 | THỬ | Màn nhà mạng: tuyến, kết nối, đầu số, bảng giá, cách chọn (sửa và duyệt) | L-NM 19; V82 | Đủ | Draft54ContractTests | MobiFone đang dùng, hai mạng chưa ký | S15 mới gỡ đầu số 16/12 | Toàn | chưa | Thử bằng dữ liệu giả rồi trả lại (F5) | — |
| A46 | THỬ | Cước từng cuộc, báo cáo tháng, đối chiếu bảng kê nhà mạng | L-NM 18, 20; V53 | Đủ | bài đối chiếu CDR | CDR đã khớp 2/2 cuộc 01/12 | S15 đọc cước 16/12 | Toàn | chưa | Toàn điền phiếu so bảng kê MobiFone (V53) | Toàn |
| A47 | THỬ | Trần 5.000 lượt và 300.000 giây mỗi ngày, chạm thì tự dừng, người mở lại | L-GOI 22–23 | Đủ | bài DailyDialBudget | Trần 5.000 và 300.000 từ 18/12 | S06 sửa 28/11, 18/12; mở lại CHƯA | Toàn | chưa | Thử trần nhỏ, mở lại, trả số cũ (F4, F5) | F4 |
| A48 | CHỜ | Hiện tên SSAVIGROUP, gọi ngoại mạng; thêm Viettel, VNPT | HS 45; X-02, V33 | Không phải mã | — | Chưa | — | Toàn | chưa | Giấy định danh và hợp đồng | cơ quan cấp; nhà mạng |

### 8. Quản trị, quyền, báo cáo, điều khiển

| Mã | TT | Năng lực | Nguồn | Code | Bài kiểm tự động | Máy thử .99 | Thao tác trên giao diện | Loại thử | Phiếu | Còn phải làm | Chặn bởi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A49 | THỬ | Các màn IVR hiện đúng số liệu (tổng quan, danh sách, báo cáo, kênh, giám sát, cấu hình) | BG 353; RA 228–232 | Đủ | AdminReadApiTests, AdminContractParityTests | — | S01–S09 xem 16/12 (bản cũ) | Toàn | chưa | Đi lại trên cặp bản đang chạy (F5) | — |
| A50 | THỬ | Ghi nhận rà soát ngoại lệ | BG 353 | Đủ | bài Reviews | 16 mục đang mở | S04 ghi 1 lần 09/11 | Toàn | chưa | F5 | — |
| A51 | THỬ | Cắt cuộc, tạm dừng hàng đợi, ngừng cuộc mới, tắt kênh, xem nhật ký, xuất CSV | L-SO 26; BG 353 | Đủ (bật lại kênh chỉ qua API M8, cố ý) | AdminContractParityTests | Bị khoá: chưa đặt tài khoản đặc quyền | CHƯA THAO TÁC | Toàn | chưa | F4 rồi F5 | Toàn chọn tài khoản |
| A52 | THỬ | Điều kiện gửi đơn: nháp, mô phỏng, duyệt, áp dụng | QT-13, QT-33 | Đủ | OrderIvrDispatchPolicyTest | Chưa có bản áp dụng | S11 chỉ xem | Toàn | chưa | Nháp và mô phỏng; không áp bản chặn đơn (F5) | — |
| A53 | THỬ | Cài đặt giữ đơn và công tắc cho nhân viên xác nhận, huỷ thay | D-m12-169 | Đủ | bài Hold settings (M3) | Chưa đổi lần nào | N05 CHƯA THAO TÁC | Toàn | chưa | F5 | — |
| A54 | THỬ | Khách thấy câu «sẽ gọi xác nhận» hoặc «không cần gọi»; xem lại đơn có khối cuộc gọi | QT-35 | Đủ | bài checkout (M3) | Đặt đơn 01/12 | Câu chữ và K02 CHƯA THAO TÁC | Toàn | chưa | F2, F5 | — |
| A55 | THỬ | Quản lý và kinh doanh dùng được khu gộp; quyền IVR cấp theo tài khoản | QT-04 | Một phần: chưa gán sẵn theo vai | bài quyền (M3) | — | CHƯA kiểm vai thật | Toàn | chưa | Lập bảng tài khoản và quyền, thử từng vai | Toàn |
| A56 | MÃ | Lọc báo cáo theo ngày, tuần, tháng, năm | QT-33 | M8 xong `3135dacb` 23/12 (tuần, năm cho xác nhận và cước; ngày tính theo giờ Việt Nam); màn bán hàng giao m34. Trước đó một phần: gộp theo giờ, ngày (xác nhận) và ngày, tháng (cước); chưa có tuần, năm | chưa có cho tuần, năm | — | S05 xem | Toàn | chưa | Thêm lọc tuần, năm (F7) | — |
| A57 | CHỜ | Sửa luật, bật tuyến phải có người thứ hai duyệt | L-GOI 30; D-m8-186 | Đủ | CallRuleAdminApiTests | 16/12 một người đăng nhập hai tài khoản | S10 | Toàn | chưa | Người duyệt thứ hai tự đăng nhập duyệt một lần | Phúc |
| A58 | THỬ | Dừng khẩn không cần duyệt; mở lại cần bản duyệt | L-SO 26–27 | Đủ | deploy/m8/tests | Tạm dừng và mở 17/11 (bản cũ) | CHƯA THAO TÁC bản mới | Toàn | chưa | F8 | — |
| A59 | CHỜ | Công tắc gọi khách thật tắt; mở dần theo danh sách; lùi được, giữ giờ bấm | L-SO 21, 23; V54 | Đủ | deploy/m8/tests | Đang NO | CHƯA diễn tập | Toàn | chưa | Diễn tập mở theo danh sách và lùi (F8) | Phúc duyệt phiếu |

### 9. Vận hành

| Mã | TT | Năng lực | Nguồn | Code | Bài kiểm tự động | Máy thử .99 | Thao tác trên giao diện | Loại thử | Phiếu | Còn phải làm | Chặn bởi |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A60 | MÃ | Cảnh báo (kể cả gửi kết quả lỗi kéo dài) tới người trực, có nhận và xử lý | V27; GY-M8-001 (W-0543) | Một phần: 10 luật SLO có sẵn chưa nạp, không có Alertmanager | ivr-slo.*.test.yml | Prometheus chỉ nạp 5 luật, không gửi đi đâu | — | Toàn | chưa | F6 | Toàn, Phúc (người nhận) |
| A61 | CHỜ | Sao lưu đêm, khôi phục thử, duyệt mức mất dữ liệu và thời gian khôi phục | V26; E2E-07 | Đủ | deploy/backup | Khôi phục đạt 23/12 (13 giây) | — | Toàn | chưa | Toàn duyệt RPO, RTO | Toàn |
| A62 | THỬ | Triển khai lượt nhanh và quay lui, giữ lớp giờ bấm | D-lead-222; V54 | Đủ | deploy/m8/tests | Lượt nhanh mới chưa chạy thật | — | Toàn | chưa | F8 khi Toàn kêu triển khai | Toàn |
| A63 | THỬ | Mất kết nối, sự kiện trùng giữa các module không mất, không nhân đôi đơn | KPI E2E-07 | Đủ | CallbackDeliveryTests (86/86 ngày 23/12); 3 bài M3 | Tự báo lại đạt 19/12 | — | chú | chưa | Máy chú chấm lại; ngắt M3 thử trên .99 khi Toàn cho | Toàn |
| A64 | HOÃN | Chạy được Giờ Vàng 5.000 đơn | V37; WP-GV | Đủ (mô phỏng 5.000/5.000) | tools/capacity-sim | Lab | — | Toàn | chưa | Đo qua nhà mạng ở nghiệm thu thật | gọi thật |
| A65 | MÃ | Hợp đồng bán hàng–tổng đài cùng một bản trên nhánh chính | V09; draft.55 | Một phần: .99 khớp, dev của M3 còn draft.54; hợp đồng còn DRAFT | IvrContractPinTest, Draft55ContractTests | Khớp | — | Toàn | chưa | F3 | AI máy chú gộp |

## B. Màn hình và luồng giao diện

**F5, đi lại 23/12 11:08–11:17** trên M8 `07a10eca`, M3 `8b817ba62`: phần xem xong cho các màn dưới. Chi tiết: [kết quả](ra-soat/2026-12-23-f5/ket-qua.md); chỗ cần sửa là V90–V96.

Mọi màn IVR mở bằng quyền `IVR.VIEW`. «Đã làm» lấy từ nhật ký thao tác quản trị IVR trên .99 và sổ m8, m34; phần lớn trên bản cũ hơn bản đang chạy (nhật ký .99 có lượt đọc Tổng quan, Danh sách tới 23/12 và một nháp luật 22/12).

| Mã | Màn | Đã làm trên .99 | CHƯA CHẠY | Dữ liệu cần | Quyền để ghi |
|---|---|---|---|---|---|
| S01 | [Tổng quan IVR](https://ginsengfood.vn/admin/ivr) | Xem 23/12 | — | Đơn đã sang M8 | chỉ xem |
| S02 | [Danh sách xác nhận](https://ginsengfood.vn/admin/ivr/call-jobs) | Xem 23/12 | — | Đơn thu tiền khi giao đã gửi M8 | chỉ xem |
| S03 | [Chi tiết xác nhận](https://ginsengfood.vn/admin/ivr/call-jobs) | Xem 23/12 (đơn GFS5TSSTEN9J6JW2CXSQ) | Cắt cuộc, gửi lại kết quả, thử lại lỗi kỹ thuật, ghi nhận rà soát, nhật ký | Lượt lỗi kỹ thuật, kết quả gửi lỗi | IVR.DANGER, REVIEW, AUDIT |
| S04 | [Ngoại lệ cần rà soát](https://ginsengfood.vn/admin/ivr/reviews) | Ghi nhận 1 lần 09/11; xem 23/12 | — | 16 mục đang mở | IVR.REVIEW |
| S05 | [Báo cáo xác nhận](https://ginsengfood.vn/admin/ivr/reports) | Xem 23/12 | Xuất báo cáo, tải CSV (chờ F4) | Khoảng ngày có cuộc gọi | IVR.EXPORT |
| S06 | [Trần gọi mỗi ngày (thẻ Cước gọi)](https://ginsengfood.vn/admin/ivr/reports) | Sửa trần 28/11, 18/12; xem 23/12 (5.000 lượt, 300.000 giây) | Mở lại hàng đợi | Hàng đợi đang tạm dừng | IVR.COST.EDIT, DANGER |
| S07 | [Kênh gọi](https://ginsengfood.vn/admin/ivr/channels) | Xem 23/12 | Tắt kênh, nhật ký | Hai kênh sẵn có | IVR.DANGER, AUDIT |
| S08 | [Giám sát hệ thống](https://ginsengfood.vn/admin/ivr/operations) | Xem 23/12; thử mất kết nối 17/11 | Tạm dừng hàng đợi, cắt tất cả cuộc, ngừng cuộc mới | Báo trước giờ thử | IVR.DANGER |
| S09 | [Cấu hình đang áp dụng](https://ginsengfood.vn/admin/ivr/configuration) | Xem 23/12 | Nhật ký | — | IVR.AUDIT |
| S10 | [Luật gọi](https://ginsengfood.vn/admin/ivr/call-rules) | Tạo, sửa, kiểm, mô phỏng, gửi, duyệt, áp (28/11–22/12); mở 24/7 bản 3 ngày 23/12 | Trả về, Ngừng | Bản nháp; người duyệt khác người soạn | IVR.RULE.EDIT, APPROVE, ACTIVATE |
| S11 | [Điều kiện gửi đơn](https://ginsengfood.vn/admin/ivr/dispatch-rules) | Tạo nháp bản 1 và mô phỏng 23/12 (ra «Gọi») | Gửi duyệt, duyệt, áp | Đơn để mô phỏng | IVR.DISPATCH_RULE.* |
| S12 | [Giọng đọc](https://ginsengfood.vn/admin/ivr/voices) | Xem, bấm Nghe thử 23/12: máy đang tắt dựng giọng thử, màn báo rõ | Soạn nháp, kích hoạt, quay lại bản trước; nghe thử bản mới | Hồ sơ nháp | IVR.VOICE.EDIT, ACTIVATE |
| S13 | [Cụm tên địa bàn](https://ginsengfood.vn/admin/ivr/phrases) | Nghe một cụm 23/12, phát được | Duyệt, từ chối, đọc lại, dựng lại, CSV | Cụm chưa duyệt (có sẵn) | IVR.PHRASE.REVIEW |
| S14 | [Tỉnh–Vùng](https://ginsengfood.vn/admin/ivr/regions) | Xem, mở lịch sử một tỉnh 23/12 | Chuyển vùng, làm nóng, về mặc định | 34 tỉnh đã nạp | IVR.VOICE.EDIT, ACTIVATE |
| S15 | [Nhà mạng](https://ginsengfood.vn/admin/ivr/carriers) | Gỡ 8 đầu số, thử số, so phương án (16/12); xem đủ thẻ 23/12 | Sửa tuyến, trạng thái, kết nối, bảng giá, thêm sửa đầu số, cách chọn, CSV | Dữ liệu giả; hai tài khoản | IVR.CARRIER.EDIT, APPROVE |
| N01 | [Đơn chờ nhân viên hoặc chờ gọi lại](https://ginsengfood.vn/admin/orders) | Huỷ do nhân viên 4 lần (03/12); xem hàng chờ 23/12 | Xác nhận, không xác nhận, gọi lại IVR, xác nhận thay | Đơn 624, 626, 637 đang chờ | ORDER.IVR_HOLD.STAFF_OVERRIDE |
| N02 | [Thu hồi cuộc gọi bị lỗi](https://ginsengfood.vn/admin/orders) | Tìm 23/12: khối không hiện khi không có lỗi | Cả khối (tạo tình huống sau khi F3 lên máy) | Đơn đã quyết mà thu hồi lỗi | ORDER.VIEW |
| N03 | [Báo động đơn hết hạn xác nhận](https://ginsengfood.vn/admin/orders) | Xem 23/12: 24 báo động (V90) | Đóng báo động | Đơn quá hạn không có kết quả | ORDER.EDIT hoặc IVR.REVIEW |
| N04 | [Đơn biếu cần gọi người nhận](https://ginsengfood.vn/admin/orders?giftRecipientCall=1) | Xem 23/12: một đơn «Chờ gọi» | — | Đơn biếu đã trả online | ORDER.VIEW |
| N05 | [Cài đặt Giờ Vàng (giữ đơn, gọi lại)](https://ginsengfood.vn/admin/golden-hour/settings) | Xem 23/12 (V91) | Sửa, trình duyệt, rút, công tắc nhân viên | Người duyệt | ORDER.HOLD_SETTINGS.EDIT |
| N06 | [Chi tiết đơn, phần cuộc gọi](https://ginsengfood.vn/admin/orders) | Xem đơn 611 (01/12), đơn biếu 643 (23/12) | Sửa thông tin, huỷ, xác nhận | Đơn gọi và đơn đi nhân viên | ORDER.EDIT, CONFIRM_COD |
| K01 | [Khách đặt hàng và trang kết quả](https://ginsengfood.vn/vi/checkout) | Đặt đơn thật 01/12; mở trang 23/12, giỏ trống | Đọc câu «sẽ gọi» và câu đơn biếu | Đơn biếu trả VNPAY thử | khách |
| K02 | [Khách xem lại, tra cứu đơn](https://ginsengfood.vn/vi/orders/lookup) | Mở trang 23/12 | Cả khối cuộc gọi (cần số điện thoại và mã xác minh) | Đơn đã có cuộc gọi | khách |

`IVR.DANGER`, `IVR.AUDIT`, `IVR.EXPORT` trên .99 đang khoá với mọi tài khoản vì chưa đặt `privileged-user-id` (cố ý, `compose.m8-that.quan-tri.yml`). Năm màn Tổng quan, Nhà mạng, Kênh, Giám sát, Cấu hình đã đổi mã (sửa nhãn) sau lượt xem 16/12.

## C. Kết nối liên module

| Kết nối | Bên kia, ai giữ | Đang chạy | Bài kiểm hợp đồng | Đã thử đầu cuối .99 | Việc của mình · bên kia |
|---|---|---|---|---|---|
| M3→M8 yêu cầu gọi xác nhận (`POST /tasks`) | M3 · Phúc | Thật; chỉ quay số trong danh sách thử | TaskIntake*; M3 IvrTaskHttpClient* | Có (14/11, 01/12; đơn 637 ngày 22/12) | Mình: chạy lại E01–E10 trên cặp mới · M3: ký hợp đồng |
| M3→M8 thu hồi cuộc gọi (`:revoke`) | M3 · Phúc | Thật | TaskRevocationApiTests; M3 IvrTaskRevocationHttpClientTest | 14/11 (bản cũ) | Mình: F3 (V31, V59) |
| M8→M3 kết quả cuộc gọi (12 loại) | M3 · Phúc | Thật | CallbackDelivery*; M3 OrderIvrCallback* | Một phần: xác nhận, huỷ, không nghe, hết hạn, gửi lặp. Chưa thấy: bấm sai, quá tải, chặn vận hành, số sai, báo quà | Mình: thử các loại còn lại khi mô phỏng được · M3: V59 |
| M3→M8 đọc kết quả (`GET …/result`) | M3 · Phúc | .99 có bản mới, `dev` chưa | TaskResultReadApiTests, Draft55ContractTests; M3 IvrTaskResultHttpClientTest | Chưa thấy ca riêng (M8-080) | Mình: thử M8-080 trên cặp đang chạy · M3: đưa vào `dev` |
| M3→M8 gọi báo quà và kết quả | M3 · Phúc | M8 bật (23/12), M3 bật (24/12) | GiftNotice*; M3 OrderGiftRecipientNotice* | Yêu cầu: `GFFHRE7VYVVLDBJAAP7C` 24/12 10:46 đi tới cổng quay số. Kết quả trả về: chờ 10:46 25/12 | Mình: xem kết quả trả về ngày 25/12 |
| Màn quản trị M3 → API quản trị M8 | M3 · Phúc | Thật, môi trường pilot | AdminContractParityTests; M3 IvrContractPinTest | Đọc: có. Ghi: một phần (mục B) | Mình: F4, F5 |
| Token và khoá ký hai chiều | M3 · Phúc | Thật | bài Auth; M3 Jwks* | Có | Không |
| M8 → Asterisk .64 → MobiFone | Máy .64 · Toàn (sudo), Anh Tuấn (máy) | Thật trong danh sách thử | AsteriskAri*, telephony-vm | Hai cuộc 01/12 | Chứng chỉ đường nối hết 08/03/2027 (cảnh báo tự bật dưới 30 ngày) |
| Tổng đài .64 kéo cấu hình nhà mạng | .64 · Toàn | Chia tuyến tắt | Draft54ContractTests | Chưa | Khi có nhà mạng thứ hai |
| M8 → M1–M2 giữ, xuất hàng (đi qua M3) | m12 · Toàn | Thật | ExternalAllocationReserveWritePath…M8T03 | L1: lặp 4 lần, xuất một lần | Mình: F3, đối chiếu lô cùng m12 |
| Giờ bấm phím → M3 → M9 hoa hồng | M9 · Phúc | M8 đã gửi | bài Keypress | Chưa xem phía M9 | M9: dùng làm ngày đặt thành công |

- **Bốn bản sửa phía bán hàng chỉ nằm ở nhánh `toandeptrai`:** V31 `496f9ac74`, V59 `8552bf61b`, V89 `4290348b4`, V73 `e40199ace`. Chưa vào `dev`, chưa lên .99.
- Hợp đồng chính: M8 `main` và M3 trên .99 cùng `fd40ab0e` (draft.55); M3 `dev` còn draft.54.
- Bản sao hợp đồng M8 trong `ginsengfood-contracts` còn 1.0.0 (tháng 5). Phiên lead giữ kho này.

## D. Vận hành

| Việc | Đang thế nào | Cần làm, điều kiện |
|---|---|---|
| Gọi khách thật | `REAL_CUSTOMER_CALL_ALLOWED=NO`, cờ pilot tắt | Giữ tắt. Bật là quyết định phát hành riêng |
| Báo quà | M8 `Ivr:GiftNotice:Enabled` BẬT từ 08:43 23/12 (lớp phủ `noi-m3/compose.bao-qua.yml` trong `LOP_PHU`, D-m8-222). M3 `APP_IVR_GIFT_NOTICE_ENABLED` BẬT từ 08:20 24/12 (`.env` bán hàng, D-m8-230). Kịch bản `v1-gift-notice` đã duyệt, bộ tiếng 531 đoạn | Thử bằng đơn biếu mới. Chú duyệt luật 23/12. Tắt M3: đặt cờ về `false`, tạo lại be. Tắt M8: bỏ dòng lớp phủ khỏi `LOP_PHU`, tạo lại api, worker |
| Miễn gọi QĐ-13 A, bấm 0 đơn đã trả, gọi lại sáng Giờ Vàng | Đều tắt | Sau khi chú chốt (F10) |
| Chia tuyến nhiều nhà mạng | Tắt | Khi có tuyến thứ hai và chú duyệt |
| Tài khoản đặc quyền IVR | Chưa đặt | Toàn chọn tài khoản (F4) |
| Trần ngày | 5.000 lượt, 300.000 giây | Sửa trên S06 |
| Sửa trên giao diện | Luật gọi, giọng, cụm địa bàn, tỉnh–vùng, nhà mạng, trần, điều kiện gửi | Kịch bản và khung gọi lại còn ở API hoặc env (F7) |
| Vai thật | Người duyệt một Toàn, người duyệt hai Phúc; quyền cấp theo tài khoản | Lập bảng tài khoản và quyền (mã quyền ở bảng B) |
| Dữ liệu nền | Bộ tiếng 522 đoạn, 3.321 cụm, 34 tỉnh, 28 đầu số, luật 24/7 bản 3 và Giờ Vàng bản 2, kịch bản v6 | Kịch bản báo quà và bộ 531 đoạn (F9); bảng đầu số và giá chính thức khi có hợp đồng |
| Giám sát | `/health`, ops-agent, Prometheus 5 luật; không ai nhận cảnh báo | F6 |
| Sao lưu, quay lui | `pg_dump` trước triển khai, sao lưu đêm, khôi phục thử đạt 23/12; container tự lùi, CSDL không tự lùi | Duyệt RPO, RTO; diễn tập quay lui (F8). Trước mỗi lượt triển khai giữ bản sao lưu |

## E. Chờ người khác

| Ai | Việc | Chặn |
|---|---|---|
| Chú | **Đã duyệt cả sáu tệp luật 23/12** (D-m8-224, ivr `b73bb8ce`). Còn: 455 tên phường xã của lời thoại | A21 |
| Phúc (hoặc Toàn đăng nhập tài khoản Phúc IT như 16/12) | Duyệt Giờ Vàng bản 3 (mẫu V62, gửi duyệt 10:35 23/12); sau đó Toàn bấm Áp dụng | A09, A10, A11 |
| Phúc | Xong 23/12: công tắc M3 đơn đã trả bấm 0 hai lần mới huỷ (`IVR_PAID_FIRST_ZERO_REVIEW`) đã bật trên .99 | A25, A36 |
| Chú | QĐ-13 A thay hay cộng với miễn theo hạng; giấy giọng đọc, PIA | A02, A23 |
| AI máy chú | Gộp bốn bản sửa M3 vào `dev`; ghi bài kiểm CHT-47 vào thước | A07, A34, A65, A32 |
| Phúc | Đăng nhập duyệt luật bằng tài khoản mình; giữ cờ báo quà M3 khi đưa bản mới (Toàn đã báo 24/12); duyệt phiếu mở lô; nhận cảnh báo | A57, A41, A59, A60 |
| Phúc | Nút nhân viên tự đánh dấu đã gọi người nhận (nếu cần) | A40 |
| Tài | VNPAY cho chuỗi E2E-02 | E2E-02 |
| Cơ quan cấp, Viettel, VNPT | Giấy định danh tên, hợp đồng, đầu số, giá | A48, A44 và các dòng HOÃN |
| Toàn | Tài khoản đặc quyền; làm màn kịch bản hay không; khung gọi lại ở env hay màn; RPO, RTO; bảng kê MobiFone (V53) | A51, A22, A16, A61, A46 |

## F. Gói việc theo thứ tự

Gói phải viết hoặc gộp mã (F3, F6, F7) chưa mở làm tới khi Toàn duyệt kế hoạch này.

| Gói | Dòng A | Bắt đầu khi | Xong khi | Lên máy thử |
|---|---|---|---|---|
| F1 · Ghi nhận bằng chứng đã có | A32, A63, A61 | Ngay | Máy chú ghi M8-T03 đủ mức 1 (`fa961e9db`) và khôi phục thử M8 ngày 23/12 | Không |
| F2 · Toàn thử M8-T01, T02, ghi phiếu | A01, A30, A31, A04, A35, A38, A39, A40, A54 | Ngay | Phiếu M8 ghi Đạt đủ tình huống ở mục G, kèm bằng chứng | Không |
| F3 · Bản sửa bán hàng cho tổng đài | A07, A34, A65, A41 | Ngay (phiên m34, yêu cầu gộp vào `dev`) | Bốn bản sửa và ghim draft.55 nằm trong `dev` và trên .99; bài kiểm M3 đạt; thử thu hồi và kết quả tới muộn trên .99 | Có (M3) |
| F4 · Mở nút đặc quyền trên .99 | A51, A47, A15, A29 | Toàn chọn tài khoản | Nút ở S03, S05, S07, S08 bấm được bằng đúng tài khoản đó, tài khoản khác bị từ chối | Có (cấu hình M3) |
| F5 · Đi lại và thao tác mọi màn | A05, A06, A12, A18, A28, A46, A49, A50, A19, A20, A21, A45, A52, A53, A55, A37, A08, A13, A14 | Phần xem: ngay. Phần ghi đặc quyền: sau F4. Nút thu hồi: sau F3 | Bảng B không còn CHƯA CHẠY, mỗi ô ghi ngày, bản, mã chứng từ; lỗi tìm thấy thành việc V. Dùng bản nháp và dữ liệu giả, không đổi luật đang dùng | Không |
| F6 · Cảnh báo có người nhận (23/12: lớp phủ `canh-bao` xong ivr `17de244a`, chưa bật) | A60 | Mã: ngay. Gửi thư: khi có người nhận | 10 luật SLO nạp có số đo, một cảnh báo thử tới hộp thư, có xác nhận và hết cảnh báo | Có (M8) |
| F7 · Phần còn thiếu trên giao diện (thêm yêu cầu chú 23/12: mọi số, công tắc của luật cấu hình được trên màn). 23/12: phía M8 xong `3135dacb` (báo quà, lọc tuần, năm); phía bán hàng phiên m34 làm tám mục | A56, A22, A16, A25, A36, A41, A42 | Lọc tuần, năm: ngay. Kịch bản, khung gọi lại: khi Toàn quyết | S05 lọc được tuần, năm; màn soạn và duyệt kịch bản chạy trên .99, có bài kiểm; khung gọi lại còn một nơi sửa | Có (M3, M8) |
| F8 · Diễn tập vận hành | A58, A59, A62 | Dừng khẩn: ngay. Mở lô và lùi: khi Phúc duyệt phiếu. Triển khai: khi Toàn kêu | Biên bản dừng và mở, lùi giữ giờ bấm, một lượt nhanh | Có |
| F9 · Báo quà chạy thử | A41, A42, A40 | Phần máy xong 24/12 (D-m8-230): hai cờ, kịch bản, bộ tiếng | Toàn thử E2E-08 Đạt bằng một đơn biếu mới | Có (dữ liệu .99, cờ M3) |
| F10 · Luật theo lời chú | A10, A11, A25, A02, A36, A09, A17, A44, A57 | Chú chốt | Luật trên .99 đúng câu chú chốt, mô phỏng khớp, người thứ hai tự duyệt | Tuỳ (luật áp trên màn; sửa mã thì có) |

Nợ nhỏ trong mã, không chặn gói nào: 4 ghi chú `shortcut:` trong kho ivr (xem tại mã). Sổ `docs/06-tracking` của ivr đứng ở 02/11, cập nhật khi đóng F5.

## G. Thử và nghiệm thu

### G1. Toàn thử (ghi vào phiếu kiểm thử M8)

**Lượt 1: Toàn thử 23/12 10:05–10:15** trên https://ginsengfood.vn/admin; phiên đối chiếu CSDL .99 và log cổng web lúc 10:2x. Mọi đơn ghi bằng **mã đơn** (dạng `GF…`): dán vào ô «Mã đơn» ở trang Đơn hàng hoặc ô tìm ở Giữ hàng tồn kho. Không dùng số thứ tự đơn (Toàn dặn 23/12). Tổng đài chỉ quay số trong danh sách thử (2 số nội bộ), nên mọi đơn thử khác bị chặn «ngoài danh sách thử», không đổ chuông: đúng thiết kế (D-m8-217).

**Vai.** QT: tài khoản quản trị của Toàn trên https://ginsengfood.vn/admin (hồ sơ Chrome công ty). KHO: tài khoản của Toàn trên https://ops.ginsengfood.vn. KHÁCH: trang bán, số người mua là số Toàn (D-lead-179).

**Đơn thử hiện có (23/12 10:2x).** Khối «Đơn chờ nhân viên hoặc chờ gọi lại» còn 3 đơn, **không đơn nào còn hàng giữ**: `E8894…` (dòng đầu khối, đặt 01/12, trước khi nối kho), `GFPJJ8HZNLRNWJW8K22W`, `GFW48FQGVGBDCJBG4EKR` (kho tự nhả 19/12, 20/12 vì trần giữ 48 giờ). Lượt 1 đã huỷ `GF9GSVCAS8GJ8PXQ82HM`, `GFS5TSSTEN9J6JW2CXSQ`. Đơn biếu trả online: `GFEFLSEAUNU6VRH8G2SR`. **Muốn thử lại T01-2 cần đơn mới:** đặt đơn thu tiền khi giao trên trang bán; đơn vào khối khi hết thời hạn gọi, khoảng 14–18 giờ sau khi đặt (đặt 10:36 vào khối 01:00 hôm sau, đặt 14:36 vào 08:00 hôm sau); phải bấm trước khi đủ 48 giờ kể từ lúc đặt, quá hạn kho tự nhả. Kịch bản cho chú: `ra-soat/2026-12-23-kich-ban-m8-t01/kich-ban-m8-t01.md` (ngoài git).

| Mục | Tình huống | Mở · vai | Các bước | Đạt khi | Kết quả lượt 1 (23/12) |
|---|---|---|---|---|---|
| T01-1 | Tổng đài không gọi được thì đơn chờ nhân viên, hàng vẫn giữ | [Đơn hàng](https://ginsengfood.vn/admin/orders) · QT; [Giữ hàng tồn kho](https://ops.ginsengfood.vn/admin/inventory/allocations) · KHO | 1. Mở Đơn hàng, kéo xuống khối «Đơn chờ nhân viên hoặc chờ gọi lại». 2. Chép mã đơn từng dòng và cột «Giữ đến». 3. Mở Giữ hàng tồn kho, dán từng mã đơn vào ô tìm, đọc trạng thái phiếu ở dòng có mã đó trong cột «Tham chiếu nguồn» | Đơn trong khối chưa xác nhận, chưa huỷ; phiếu giữ của đơn «Đã giữ hàng», chưa xuất | **Chưa đạt phần giữ.** Khối có 5 đơn. Chỉ `GF9GSVCAS8GJ8PXQ82HM` còn phiếu `ALLOC-22122026-000007` «Đã giữ hàng». `GFPJJ8HZNLRNWJW8K22W`, `GFW48FQGVGBDCJBG4EKR`, `GFS5TSSTEN9J6JW2CXSQ`: kho tự nhả 19–20/12 (trần giữ 48 giờ) mà khối vẫn ghi «Giữ đến: Không tự hủy», không báo hàng đã nhả. `E8894…` đặt trước khi nối kho, không có phiếu. Chờ chốt luật giữ hàng và cách hiện (bán hàng, m12) |
| T01-2 | Nhân viên xác nhận đơn còn hàng giữ thì hàng giữ nguyên; đơn đã mất hàng giữ thì không cho xác nhận | như T01-1 | 1. Ở Giữ hàng tồn kho, dán mã đơn, chép số phiếu và trạng thái. 2. Ở khối chờ, dòng đơn đó bấm «Xác nhận», ghi lý do, bấm «Xác nhận» trong hộp. 3. Tải lại hai trang, so số phiếu | Đơn còn giữ: rời khối, «Đã xác nhận», vẫn đúng một phiếu, chưa «Đã xuất bán». Đơn đã mất hàng giữ: hộp báo «Không xác nhận được…», đơn ở lại khối | **Đạt phần chặn, chưa thử phần xác nhận.** 10:08 bấm Xác nhận ở `E8894…` (3 lần), `GFPJJ8HZNLRNWJW8K22W`, `GFW48FQGVGBDCJBG4EKR`: cả 5 lần bị chặn, đúng vì cả ba đơn không còn hàng giữ. Đơn duy nhất còn hàng giữ (`GF9GSVCAS8GJ8PXQ82HM`) đã dùng cho T01-3 nên chưa bấm Xác nhận. Bằng chứng gần nhất: `GFN5W7CASL9TGPG2NH8T` được xác nhận ở khối lúc 08:14:58 bằng cùng tài khoản quản trị; kho giữ nguyên một phiếu `ALLOC-22122026-000005`, kho xác nhận phiếu 08:19:46, chưa xuất. Toàn chọn: tính bằng chứng này, hoặc thử lại bằng đơn mới |
| T01-3 | Nhân viên huỷ thì nhả hàng đúng một lần | như T01-1 | 1. Chép số phiếu của đơn. 2. Dòng đơn bấm «Không xác nhận», ghi lý do, đồng ý. 3. Tải lại hai trang | Đơn «Đã hủy»; phiếu «Đã nhả giữ»; không nhả hai lần | **Đạt.** 10:09:10 huỷ `GF9GSVCAS8GJ8PXQ82HM`: đơn «Đã hủy», kho nhả `ALLOC-22122026-000007` cùng giây, đúng một lệnh nhả. 10:09:27 huỷ `GFS5TSSTEN9J6JW2CXSQ`: kho đã nhả từ 20/12, lần này nhả 0 dòng. Câu báo «đã tạo yêu cầu hoàn tiền» hiện cả với đơn thu tiền khi giao chưa trả; CSDL không có yêu cầu hoàn tiền nào của hai đơn: chỉ sai chữ (bán hàng) |
| T01-4 | Khách không nghe máy thì gọi lại đúng lịch, không gọi giờ cấm | [Luật gọi](https://ginsengfood.vn/admin/ivr/call-rules) · QT | Bản 24/7 đang dùng → phần mô phỏng: giờ nhận đơn 10:00, mỗi dòng chọn «Không nghe máy», bấm «Chạy mô phỏng». Làm lại với 22:00, rồi với Giờ Vàng đang dùng | Theo luật 24/7 bản 3: đơn 10:00 gọi 13:00, 13:07:30, 13:14:30 rồi có dòng «Kết thúc lúc …»; đơn 22:00 gọi cuộc đầu 08:00 hôm sau; không cuộc nào từ 22:30 tới 08:00 | **Đạt** (Toàn, mô phỏng) |
| T01-5 | Khách bấm 1 thì xác nhận, bấm 0 thì huỷ | [Cuộc bấm 0](https://ginsengfood.vn/admin/ivr/call-jobs/JOB-1813af2ec6ad47e6991c04c77b945e0d), [cuộc bấm 1](https://ginsengfood.vn/admin/ivr/call-jobs/JOB-0af98f4af6c348e4b3ddf04e03d38245) · QT | Mở hai liên kết, đọc «Kết quả lượt», «Phím đã bấm» | Bấm 0: «Khách từ chối», đơn `998F81152FFE4F40B561C7AB84623639` «Đã hủy». Bấm 1: «Khách đồng ý», đơn `E8894…` (dòng đầu khối chờ) vào khối vì lúc đó thiếu tồn | **Đạt phần xem lại** cuộc thật 01/12 (bản cũ). Bản đang chạy chưa gọi thật được: hoãn tới khi có giấy định danh và hợp đồng Viettel, VNPT |
| T02-1 | Đơn biếu đã trả online không bị gọi xác nhận | [Trang bán](https://ginsengfood.vn) · KHÁCH; [Đơn biếu cần gọi người nhận](https://ginsengfood.vn/admin/orders?giftRecipientCall=1), [Danh sách xác nhận](https://ginsengfood.vn/admin/ivr/call-jobs) · QT | Đặt đơn biếu, trả VNPAY bằng thẻ thử, chép mã đơn → lọc đơn biếu → Danh sách xác nhận, tab «Yêu cầu từ M3», dán mã đơn | Đơn «Đã thanh toán», «Đã xác nhận»; có ở lọc đơn biếu; Danh sách xác nhận ghi «Không cần gọi»; tab «Cuộc gọi đã tiếp nhận» không có dòng | **Đạt.** `GFEFLSEAUNU6VRH8G2SR` đặt 10:12, 229.960 đ, xác nhận 10:13. Có ở lọc đơn biếu với nhãn «Chờ gọi» (nhân viên gọi người nhận bằng tay vì cờ báo quà phía bán hàng còn tắt). Danh sách xác nhận ghi «Không cần gọi». CSDL tổng đài không có việc gọi nào của đơn |
| T02-2 | Trang của khách không hứa gọi xác nhận | KHÁCH. Mua không đăng nhập: trang kết quả thanh toán, đúng thẻ trình duyệt đã trả tiền. Mua có đăng nhập: [Đơn hàng của tôi](https://ginsengfood.vn/vi/account#don-hang) | Đọc khung «Xác nhận qua cuộc gọi» của đơn `GFFHRE7VYVVLDBJAAP7C` (Toàn mua không đăng nhập) | Có dòng «Không cần cuộc gọi xác nhận», không có câu «Hệ thống sẽ gọi điện để xác nhận đơn» | **Đạt** (Toàn, 24/12, đơn `GFFHRE7VYVVLDBJAAP7C`). Trang kết quả thanh toán: «Đã thanh toán», «Đã xác nhận», khung «Xác nhận qua cuộc gọi» ghi «Không cần cuộc gọi xác nhận cho đơn quà tặng thanh toán trực tuyến này», không có câu hứa sẽ gọi. Ảnh ở `ra-soat/2026-12-24-bao-qua/` (ngoài git). Góp ý nhỏ cho bán hàng: nhãn này đang nền hồng như báo lỗi, nên để màu trung tính |
| T02-3 | Đơn biếu không chọn được thu tiền khi giao | [Trang bán](https://ginsengfood.vn) · KHÁCH | Mua biếu (giao cho người khác), xem phần thanh toán | Nút thu tiền khi giao bị tắt, chỉ trả online | **Đạt** (Toàn: nút đã tắt khi mua biếu). Máy chủ bán hàng cũng từ chối đơn giao người khác chọn thu tiền khi giao. Bảng cũ ghi sai đề («đơn biếu chưa trả vẫn gọi người mua»): nhánh đó không xảy ra qua giao diện |
| T03 | Gửi lặp chỉ xuất kho một lần | Phiếu M8 lượt 1 | Đã thử 19/12 | Đã Đạt, máy chú đã tính | **Không cần thử lại** |
| E08-1 | Đơn biếu đã trả: đúng một cuộc báo quà cho người nhận, không gọi người mua | như T02-1 | Điều kiện đủ từ 24/12 08:24 (F9). Đặt một đơn biếu mới như T02-1 | Danh sách xác nhận có một dòng báo quà, không có dòng xác nhận; lượt quay bị chặn «ngoài danh sách thử» nên không đổ chuông; lọc đơn biếu ghi «Chờ gọi», khoảng 24 giờ sau thành «Chưa báo được» | **Đạt** (Toàn, 24/12, đơn `GFFHRE7VYVVLDBJAAP7C`, M8 `c9979f87`). Màn: «Đã xác nhận», «Chờ gọi»; Danh sách xác nhận, thẻ «Yêu cầu từ M3» ghi «Không cần gọi», thẻ «Cuộc gọi đã tiếp nhận» tìm theo mã đơn ra đúng một dòng. Lỗi màn bán hàng: dòng đó không hiện mã đơn, không ghi «báo quà», kết quả ghi «Lỗi kỹ thuật», xem chi tiết báo 404 (`IvrAdminService.requireJob` chỉ nhận mã việc của đơn cần xác nhận). Đã sửa, lên .99 13:19 24/12 (BP `dev` `08c782dad`, !126, !128), chưa xem trên màn vì Chrome chưa đăng nhập; cột kết quả ở danh sách vẫn ghi «Lỗi kỹ thuật» vì M8 chưa gửi nguyên nhân sang danh sách. Bên trong M8: một việc `GIFT_RECIPIENT_NOTICE` (JOB-47c0829f…) nhận 10:46:18, đúng kịch bản `v1-gift-notice`, đoạn tiếng mới tạo xong sau 2 giây ở lần đầu, hai lượt quay bị chặn `DESTINATION_NOT_IN_PILOT`, không có cuộc thật; bán hàng quyết định `GIFT_ONLINE`, không cần xác nhận. Còn xem nhãn «Chưa báo được» sau 10:46 25/12 |
| E08-2 | M8 từ chối báo quà cho đơn chưa trả | Không có màn (bán hàng không cho tạo đơn biếu thu tiền khi giao) | Phiên gửi yêu cầu giả tới M8 | Bị từ chối `GIFT_NOTICE_REQUIRES_PREPAID` | **Đạt phần M8** (23/12 08:44, yêu cầu giả). Toàn không cần thử |
| E08-3 | Cuộc báo quà không đổi đơn | [Đơn hàng](https://ginsengfood.vn/admin/orders), [Giữ hàng tồn kho](https://ops.ginsengfood.vn/admin/inventory/allocations) | Dán mã đơn E08-1, xem sau khi M8 báo kết quả | Đơn vẫn đã xác nhận, phiếu giữ không đổi | **Đang chờ kết quả** đơn `GFFHRE7VYVVLDBJAAP7C`: sau khi M8 chặn, đơn vẫn «Đã xác nhận», phiếu `ALLOC-24122026-000001` vẫn «Đã giữ hàng». Kho đã xác nhận phiếu 10:51 24/12 («Đã xác nhận», 1 hộp). Xem lại sau 10:46 25/12: đơn và phiếu phải không đổi. Lần trước: phiếu của `GFEFLSEAUNU6VRH8G2SR` (`ALLOC-23122026-000003`) còn «Đã giữ hàng», hết hạn 10:03 24/12; kho chưa xác nhận phiếu thì tự nhả dù đơn đã trả. Đã xảy ra với `GFLMVM9KQCRDBQR4DC9X`, `GF6GKXCYECHCLNPY2ZYU` (trả online 18/12, kho tự nhả 20/12). Khi thử, để kho xác nhận phiếu trước |

### G2. Chú thử (đưa sau khi Toàn thử Đạt)

| Mục | Mục đích | Mở | Dữ liệu và bước | Đạt khi |
|---|---|---|---|---|
| Sáu tệp luật | Chốt cách gọi, kết quả, lời thoại, số được gọi, nhà mạng, báo quà | Phiếu gửi chú | Trả lời các câu ở mục E | Mỗi tệp ghi «Chú duyệt» |
| M8-T01..T03 | Chú làm lại nếu muốn; không bắt buộc cho điểm | Link ở G1 | Như G1 | Như G1 |
| E2E-07 | Mất kết nối, gửi trùng không mất, không nhân đôi đơn | Phiếu M8 lượt 1 bước 3; biên bản khôi phục | Chú đọc bằng chứng; muốn thử trực tiếp thì ngắt M3 vài phút trên .99 (Toàn cho) | Kết quả tự gửi lại, kho trừ một lần |
| E2E-02 | Chuỗi khách mới → tư vấn → đơn → gọi → giao → hoa hồng | [Trang bán](https://ginsengfood.vn) | Chờ gọi thật và VNPAY | Đơn và tiền khớp |

### G3. Nghiệm thu thật (không thành gói việc)

Chờ giấy định danh và hợp đồng nhà mạng: gọi số thật trên cặp bản nghiệm thu (A24, A26, A27, A43, A03), tải Giờ Vàng qua nhà mạng (A64).

## H. Tổng

| TT | XONG | THỬ | CHỜ | MÃ | HOÃN | Cộng |
|---|---|---|---|---|---|---|
| Số dòng A | 2 | 35 | 16 | 6 | 6 | 65 |

| Sau gói | M8-T01 | M8-T02 | M8-T03 | **M8** | E2E-08 |
|---|---|---|---|---|---|
| Hôm nay | 70 | 60 | 77,5 | **69,2** | 52,5 |
| F1 | 70 | 60 | 85 | **71,7** | 52,5 |
| F2 | 85 | 75 | 85 | **81,7** | 52,5 |
| F9 | 85 | 85 | 85 | **85** | 77,5 tới 85 |

Cờ báo quà phía M8 đã bật 23/12 nhưng máy chú ghi «cờ tắt» cho tới khi thấy đường báo quà chạy (cờ M3, kịch bản), nên M8-T02 máy thử còn 10 tới F9. F3–F8 không đổi điểm M8 nhưng thuộc đích «mọi màn đã thao tác». E2E-07 (45) và E2E-02 (52,5) cần chú thử. Rủi ro: máy chú ghi cuộc gọi trên .99 là mô phỏng; nếu áp «giả lập = 10» thì M8-T01, T03 mỗi mục mất 10 điểm cho tới khi gọi thật.
