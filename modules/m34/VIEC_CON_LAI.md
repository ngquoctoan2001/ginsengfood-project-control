# m34 — Theo dõi việc còn lại

Cập nhật: **05/12/2026 14:3x** (thêm V73–V77 sau rà 05/12; phần còn lại giữ từ 03/12) · trước đó **03/12/2026 07:3x** (đồng hồ máy) · phiên m34 · .99 chạy M3 `c6a5200f9` (m8 đọc 02/12 15:3x); `dev` = `toandeptrai` GitLab = `5a9fd721d` (03/12 10:4x, có README/test `dcf37acda` + nhánh chú Dũng M3/M4, V450) (03/12 07:3x, có V58, V59, V54+V56, V60+V55, V69, V57, IP be, nợ giữ hàng; gộp dev015 của Tài). m34 sẵn sàng 46% (`SAN_SANG.md`), mốc nghiệm thu bản tối thiểu **08/12** (D-m34-160).
Luật tệp: việc **mở ở trên**, chia nhóm A (m34 làm được ngay) → B (chờ Toàn) → C (chờ người khác, việc ngoài) → D (chặn bởi việc khác), trong nhóm xếp theo ưu tiên;
việc **xong xuống cuối**, mỗi việc một dòng, mới nhất ở trên. Mỗi lượt phiên m34 trả lời đều nhắc tệp này và đề xuất việc kế tiếp. Mã mới lấy số kế tiếp (V68…).
Repo công khai: không ghi số điện thoại (kể cả băm số thử), email, mật khẩu, khoá vào tệp này. Băm số thử chỉ ở `ra-soat/so-thu-rieng/` (gitignored).
Lên .99 phía M3/M4 chỉ Phúc (D-lead-060). Hệ thống đang dev/test, chưa khách thật (D-lead-066).

## Bước kế tiếp đề xuất

1. **Đã đẩy `dev` = `5a9fd721d` (03/12 10:4x).** Phúc lên .99 trong lượt LUOT-99-B: cảnh báo email + cron, restart nginx (giới hạn tần suất), `up -d` đủ bộ (IP be cố định, V70) rồi báo m12.
2. **Tin đã gửi 03/12 08:2x** (Phúc: lượt .99 + bật cờ + V49, V13, V14, V39, cảnh báo; Tài: SPX + cờ M4/M5). Chờ Phúc báo giờ lên xong → m34 đọc lại cờ.
3. **03/12:** Toàn chạy NT-99 đợt 1 theo phiếu mới (`nghiem-thu/NT-99.md`, cột "Đợt" = 1; V16) và thử màn quản trị IVR (V23).

## A. m34 làm được ngay (không chờ ai)

| # | Mã | Việc | Hạn | Ghi chú |
|---|---|---|---|---|
| 1 | V31 | Giữ hàng tới khi có kết quả, phía M3 (kế hoạch WP-48H §3) | xong mã 02/12; lên .99 04–05/12 | XONG MÃ + 2 lượt verifier: lượt 1 ĐẠT; lượt 2 CẦN SỬA 1 lỗi (dòng chạm trần còn hạn bị hỏi lại, mất dấu) → sửa `e42f78965` (1249/0 gồm Postgres, đột biến đỏ). N1 `f92f88c1f`, N3+N4 `e9c51a479`. Còn: Phúc lên .99; nợ nhẹ ở `wp/WP-48H-M3-GIU.md` |
| 2 | V68 | Giữ hàng cho đơn ĐÃ xác nhận tới khi kho chốt (CONFIRMED) hoặc xuất (ISSUED): M3 tiếp tục gia hạn, thôi khi kho chốt / đơn huỷ; trần 7 ngày của kho là lưới | trước V26 (07/12) | XONG MÃ + verifier ĐẠT; N5 `e9c51a479` (gia hạn dòng còn sống), sửa lượt 2 `e42f78965`. Sheet M3-242, M3-252 Hoàn thành. Chỉ chạy khi giữ hàng M12 bật (.99 đang tắt) |
| 3 | V73 | Sửa nhẹ sau rà 05/12: câu gợi ý ô trần ở màn Điều kiện gửi đơn ghi 'Nhập 0 để chặn cấp suất' trái cảnh báo 'để 0 thì tự xác nhận' (`PolicyEditor.tsx:18,43`); thêm `waitingLevel` vào `contracts/openapi/latest.json`; câu tiếng Việt cho 422 `ORDER_HOLD_TOO_MANY_LINES` ở FE | trước 08/12 | Thường; làm khi checkout không bị phiên Codex khoá các tệp đó |
| 4 | V74 | Verifier cổng giữ hàng lượt 3: chấm lại `e42f78965` (V31/V68) + `df6e59708` (hàng chờ giữ dòng sống), chạy lại Postgres, viết biên bản riêng ở `ra-soat/` (cổng 02/12 chỉ có tóm tắt) | trước V26 | Nguy hiểm (giữ hàng); cần khoá `@bo-kiem-du` |
| 5 | V75 | Đo proxy Caddy trên .98 **đặt** hay **nối** `X-Forwarded-For`: nginx m34 tin header từ cả dải LAN /23, nếu Caddy nối thì khách Internet né được giới hạn tần suất (V58, V69) và chặn IP by-code/webhook | trước khách thật | chỉ đọc; .98 thuộc m5/lead, cần thì nhắn phiên lead |

## B. Chờ Toàn (một lời hoặc một buổi của Toàn)

| # | Mã | Việc | Toàn cần làm | Hạn | Ghi chú |
|---|---|---|---|---|---|
| 0 | V83 | Mã xác minh: gửi Zalo trước, số không có Zalo thì SMS brandname | chốt m34.193 (tên đã chốt: SSAVIGROUP); xin báo giá; ký; sau đó mới sửa mã | sau khi ký | `ra-soat/2026-12-31-sms-va-zns.md` mục 5 |
| 1 | V14 | Quyền hàng chờ nhân viên: người trực là Toàn + Phúc | gán `ORDER.IVR_HOLD.STAFF_OVERRIDE` (+ `IVR.VIEW`) cho Phúc; Phúc gán lại cho Toàn kèm `IVR.DANGER`, `IVR.AUDIT`, `IVR.EXPORT` | 02/12 | Máy chặn tự cấp quyền nên gán chéo. Hướng dẫn bên dưới |
| 2 | V15 | Hai đơn thử trọn vòng: hàng chờ nhân viên xác nhận/huỷ, khách bấm 1 thì xác nhận | bấm thử 606 Xác nhận, 607 Gọi lại bằng IVR, 608 Không xác nhận; sau lượt .99 đặt 1 đơn bấm 1 | 02/12, 04/12 | ĐANG LÀM: 606 không nghe → hàng chờ, 610 bấm 0 → huỷ (đạt 01/12); 611 bấm 1 → ngoại lệ (V49, V52). = m8 V11 |
| 3 | V16 | Phiếu nghiệm thu NT-99 | chạy phần chạy được trên bản hiện tại (~2 giờ), phần còn lại sau lượt .99 (~1 giờ) | 03/12 | D-m34-165. A2 ĐẠT 01/12; bảng phần nào chạy được ở `ra-soat/2026-12-02-tong-hop-cho-toan.md` §4 |
| 4 | V23 | Thử các màn quản trị IVR (14 bước) | buổi ngồi máy ~40 phút, sau khi có quyền V14 | 03/12 | Hướng dẫn `ra-soat/2026-12-02-tong-hop-cho-toan.md` §3; nút tạm dừng hàng đợi chỉ thử khi đã báo m8 |
| 5 | V76 | Thu hồi khoá đọc gói GHCR `may-60-keo-image` (M3-089, còn hạn tới khoảng 02/2027, còn trong `~/m34/.docker` trên .60 đã thôi dùng) | Toàn thu hồi trên GitHub | khi rảnh | registry đã chuyển GitLab 19/11 |
| 6 | V77 | Ghi nhận bảng ngoại lệ so với chuẩn triển khai chung (`deploy/m34/README.md` mục 1.1: 5 dòng trọn + 3 dòng một phần) | Toàn đọc, chấp nhận hoặc giao sửa | trước 08/12 | M3-244 |

## C. Chờ người khác, việc ngoài

| # | Mã | Việc | Ai | Hạn | Trạng thái |
|---|---|---|---|---|---|
| 0 | V82-NM4 | Màn «Nhà mạng» M3 → Quản trị IVR (6 thẻ, API nhà mạng M8 draft.54), phiếu m8 `wp/V82-NM4.md`, brief `wp/V82-NM4-M3.md` | máy chú đưa M3 + M8 lên .99; m8 nhắn khi M8 lên; Phúc rà phần M3 | khi M8 lên .99 | ĐÃ ĐẨY 16/12: `dev` = `toandeptrai` = `f6277ad59` trên .66 (Toàn: "Push và gộp dev"). M8 bản cuối `4b55fa43` trên .66, cùng sha hợp đồng `f90266ad…`. .99 còn M8 `103d1e7` (chờ deploy token kho image). Lên .99 xong thì m34 thử đủ 6 thẻ trên giao diện, chỉ thử: luật chọn nhà mạng chờ chú duyệt. Test thang số migration đỏ sẵn trên dev (thiếu V489, V492), không do gói |
| 1 | V13 | Lượt .99 kế (LUOT-99-B): `dev` mới (V52, M3-218, Giờ Vàng COD, V31 khi xong) + phần còn lại của lượt 01/12: cron cảnh báo, `AUTH_COOKIE_SECURE=true`, khoá tài khoản mẫu; thêm 02/12 chiều: chép `canh-bao.sh` mới, điền người nhận email `M34_CANH_BAO_EMAIL_TO` trong `.env`, cài cron 5 phút, diễn tập công tắc khẩn theo `deploy/m34/DIEN_TAP_CONG_TAC_KHAN.md` | Phúc | 04–05/12 | CHỜ — tin gộp 02/12 chưa gửi. Lượt 01/12 09:42 đã lên `2890157ac`, cờ khớp (V19) |
| 1b | V70 | Lên compose ghim IP `be` 172.24.2.7 (`8dc39db70`, phải `up -d` đủ bộ vì đổi mạng `m34_app`), kiểm IP rồi báo m12 siết allowlist `/v1` của M12 về `/32` | Phúc → m12 | cùng LUOT-99-B | CHỜ — m12 nhờ 02/12, Toàn cho siết; tin Phúc do m12 soạn (`../m12/ra-soat/2026-12-02-tin-phuc-truc-va-ip.md`) |
| 1c | V71 | Bật hết cờ để test trên .99 theo `wp/BAT-CO-99.md`: mục A trong lượt LUOT-99-B; giữ hàng M12 (V31, V68 chạy thật) khi m12 nhập kho xong 19 SKU (luật giữ hàng 7 ngày đã **Chú duyệt 03/12**, ops-core `e205426ce`) | Phúc; m12; Tài | 04–05/12 | CHỜ — D-m34-171; m34 đọc lại cờ sau lượt, đặt đơn thử giữ hàng trọn vòng khi có tồn |
| 2 | V49 | Tồn thử 19 sản phẩm có dữ liệu đồng bộ kho (`inventory_wms_stock_snapshots`) để khách bấm 1 thì tự xác nhận | Phúc | 03/12 | CHỜ — 02/12 15:3x m8 đọc .99: bảng tồn chỉ 5 dòng `DEMO/...`, chưa SKU thật. Đơn thử m8 dùng A3/CS/LUON (Hà Nội/TP HCM), cần `valid_until` còn hạn. **Xong thì báo phiên m8** (m8 V57 gọi lại số thử MobiFone, khách bấm 1) |
| 3 | V50 | Giao nội bộ vùng nhà máy (Vĩnh Long, Cần Thơ) chưa cấu hình, không đặt được đơn | Phúc | 03/12 | CHƯA LÀM (m8 báo 01/12) |
| 4 | V51 | Cá Basa bị chặn sàn giá: giá vốn × 2 cao hơn giá bán trước VAT | Phúc (kiểm với kế toán) | 03/12 | CHƯA LÀM |
| 5 | V39 | Sao lưu dữ liệu M3 ra ngoài .99: tác vụ mỗi đêm kéo về máy Phúc, giữ ≥ 14 bản | Phúc; Anh Tuấn chỗ cất lâu dài | 05/12 | CHƯA LÀM (D-m34-167); máy Toàn đã có M1–M2 |
| 6 | V48 | Sửa 8 ca test thanh toán đỏ do commit Giờ Vàng nhận COD (`PaymentAttemptWindow.java:108-117`) | Phúc | 03/12 | CHƯA LÀM |
| 7 | V45 | Thang số migration hở V422–V429, V431, V449; `dev` tới V450 (V444 Tài, V445–V447 Phúc, V448 m34, V450 chú Dũng), số trống kế **V451** (không dùng V449) | Phúc | 03/12 | CHỜ |
| 8 | V46 | Mật khẩu tối thiểu 8 ký tự cho khách, mật khẩu tạm và mật khẩu nhân viên tự đặt (D-m34-147, D-m34-176) | Phúc | 03/12 | XONG MÃ `ba41c7f88` trên dev (M3-256 Đạt 05/12); chưa có trong bản .99 `251c6abe8`, lên cùng G-003 |
| 9 | V29 | Đăng nhập quản trị: bỏ báo lỗi khác nhau với email lạ (D-m34-098), bộ test đăng nhập đỏ, cổng Nguy hiểm đăng nhập/phân quyền | Phúc | 03/12 | CHƯA LÀM |
| 10 | V28 | Khách tự huỷ đơn; gán quyền huỷ đơn; bật việc tự huỷ đơn hết hạn (M3-110) | Phúc | 05/12 | CHƯA LÀM (Nguy hiểm, D-m34-125) |
| 11 | V66 | Ảnh sản phẩm 57/60 trả `/404.png` | Phúc | 03/12 | CHƯA LÀM (chưa kiểm lại trên bản .99 01/12) |
| 12 | V32 | Nộp báo cáo tuần 22–29/11, sửa 3 lệch lặp, ghi mã commit lên Sheet | Phúc | quá hạn 01/12 | CHƯA LÀM |
| 13 | V42 | 3 ca đỏ CI còn lại + dọn luật chạy thừa trong `.gitlab-ci.yml` | Phúc | 03/12 | CHỜ (phần m34 xong 30/11; CI chỉ bấm tay, D-m34-144) |
| 14 | V44 | Chặn an toàn chat web bị nới ("người già có kỵ món") | Tài | 03/12 | 05/12 D-m34-177: Tài đổi sang ra 4 món (`22ee7e5ae`, đã có trên .99), giữ trên dev/test; Tài đưa vào luật M4-A cho chú Dũng duyệt, chú không duyệt thì trả về chuyển người; XONG khi chú duyệt |
| 15 | V25 | M4 trả lời trên Page: bật AI phía M5 (.98) | Tài | quá hạn 01/12 | CHỜ — phía .99 xong, thước T2 chốt (D-m34-146); Meta chưa duyệt app |
| 16 | V35 | M4: bằng chứng khoá Claude chạy, 20 kịch bản trên .99, lưu trạng thái hội thoại, audit AI, lỗ gửi số nhà sang Claude | Tài | 03/12 | CHƯA LÀM |
| 17 | V34 | Vận chuyển: SPX báo phí + vận đơn sandbox, mọi hãng lỗi thì rơi về phí nội bộ (D-m34-151), GHN đọc "30.000" | Tài | quá hạn 01/12 | CHƯA LÀM |
| 18 | V33 | VNPAY thật + đối soát giao dịch treo, so chữ ký thời gian hằng định, khoá riêng mã truy cập đơn | Tài | trước VNPAY thật | CHƯA LÀM |
| 19 | V65 | AI M4 bỏ khoá "đúng 19 sản phẩm" để thêm 4 thực phẩm chức năng | Tài | 03/12 | CHƯA LÀM — chặn V43 |
| 20 | V43 | 4 thực phẩm chức năng nhập ngoài: tạo sản phẩm, giá web cũ (D-m34-166), nạp liên kết nguồn kho M2, câu "không phải là thuốc" + số công bố, bật bán | Tài (V65) → Phúc | 05/12 | CHỜ — kho M12 nạp xong 01/12; Phúc có `d6db1d89f` (V437) chưa lên .99 |
| 21 | V36 | Nộp báo cáo tuần 22–29/11, sửa Sheet M3-166, M3-017, M4-029, M4-030 | Tài | quá hạn 01/12 | CHƯA LÀM |
| 22 | V64 | M12 thay trần tổng 48 giờ bằng lưới an toàn 7 ngày (WP-48H phía M12) + hợp đồng | phiên m12, phiên lead | 07/12 | ĐANG LÀM — hợp đồng `bbf480e` đã lên (02/12); D-m12-168/169 |

## D. Chặn bởi việc khác

| Mã | Việc | Chờ | Ghi chú |
|---|---|---|---|
| V17 | Chạy lại bộ tình huống nối M3 → M8 (E01–E10 trừ E04, E09), Toàn ký E02/E03 | V13 lượt .99 (V52 + V49), V14 | D-m34-164; cách làm ở `ra-soat/2026-12-02-tong-hop-cho-toan.md` §2; = m8 V13 |
| V20 | Ký hợp đồng nối M3 – M8 (đang nháp) | V17 | Hạn 05/12; điều kiện cổng G2 |
| V53 | Thử tải cơ bản: cửa hàng, tạo đơn, chat | V13 lượt .99 | Hạn 08/12; cổng G7 |
| V26 | Nối kho M1-2 ↔ M3 thật: giữ/nhả hàng, báo tin kho, tách thùng ra hộp, 18 tình huống | kho M12 có tồn thật | Hạn 07/12; giữ hàng phía M3 trên .99 đang tắt |
| V27 | Gói NK-b (sửa nối kho) | V26 | D-m34-156; `wp/SUA-SAU-RA-SOAT-NKB.md` |
| V63 | M3 phát sự kiện "đơn đã xác minh" cho M6 | chưa giao người | Hạng mục mở rộng; hợp đồng có ở `asyncapi/business-platform-events.v1.yaml:138` |

## Hướng dẫn việc mở

**V31 · Giữ hàng 7 ngày phía M3.** Kế hoạch chung `../m12/wp/WP-48H-giu-hang-7-ngay.md` §1, §3. Hai chỗ 48 giờ: `OpsCoreReservationServiceImpl.java:334-348` (+ `OpsCoreReservationPort.java:69`) và `OrderIvrRecallService.java:271`, `keepStock` `:1285-1295`. Cấu hình mới: `IVR_RULES_WAITING_WARN_AFTER` (48 giờ), `IVR_RULES_WAITING_CRITICAL_AFTER` (6 ngày). Giữ hàng phía M3 trên .99 vẫn tắt; bật cùng V26 sau verifier.

**V14 · Quyền hàng chờ.** Quản trị → Nền tảng & quản trị → IAM & RBAC → Tài khoản nội bộ → chọn tài khoản → thẻ "Quyền trực tiếp" → Thêm quyền → lý do → Lưu. Toàn gán cho Phúc; Phúc gán cho Toàn. Kiểm: bấm được nút trong hàng chờ (V15).

**V15 · Hàng chờ nhân viên.** Ở Quản trị → Vận hành bán hàng → Quản trị đơn hàng, mục hàng chờ. 606 Xác nhận (lý do "đơn thử, đã gọi tay"), 607 Gọi lại bằng IVR, 608 Không xác nhận, 609 để làm mẫu. Sau lượt .99: đặt 1 đơn số thử, bấm 1 → đơn tự "Đã xác nhận". Ghi vào NT-99 ô C2, không ghi số.

**V16 · NT-99.** Theo `nghiem-thu/NT-99.md` (sửa 02/12 cho bản tối thiểu: V61 tài khoản khách + tra cứu đơn, V62 khách mới/cũ/Silver/Gold, C2 tách 4 nhánh). Mỗi ô ghi Đ / K / – kèm giờ; cột "Đợt": 1 = 03/12 trên bản hiện tại, 2 = sau lượt .99. Dấu `*` = chặn bản tối thiểu.

**V23 · Quản trị IVR.** Làm theo 14 bước ở `ra-soat/2026-12-02-tong-hop-cho-toan.md` §3. Đừng bấm "Cắt tất cả cuộc" hay "Ngừng cuộc gọi mới" khi m8 đang gọi; màn này cố ý không có nút mở lại hàng đợi.

**V17 → V20 · Bộ tình huống rồi ký.** Một buổi sáng sau lượt .99: Toàn đặt đơn E02 (bấm 1), E03 (bấm 1 và bấm 0), một đơn không nghe, một đơn sai phím, bấm "Gọi lại bằng IVR"; m8 chạy E01, E05, E06, E10. Toàn ký bảng `../m8/wp/huong-dan-bac-90-noi-m3.md`. Rồi m34 soạn biên bản (draft.52 `f47bac93…`, callback 1.1.0 `323ba1d2…`, ca đạt, E04/E09 không áp dụng) → Toàn ký → m8 đổi hợp đồng khỏi "nháp".

**V13 · Lượt .99 của Phúc.** Danh sách đầy đủ trong tin gộp `ra-soat/2026-12-02-tong-hop-cho-toan.md` §9 (kỹ thuật kèm). Sau lượt: m34 đọc lại cờ như V19 (ssh chỉ đọc, D-m34-145).

## XONG (mỗi việc một dòng, mới nhất ở trên)

| Mã | Việc | Xong | Bằng chứng |
|---|---|---|---|
| V72 | Webhook M12 → M3 chạy thật: nhập kho thành phẩm mẻ 1 A1 sinh 2 sự kiện, nginx m34 200, be nhận + xử lý (kéo lại tồn) | 03/12 12:58 | m34 đọc .99: 2 × ACCEPTED, 2 × RECHECK_REQUESTED; nginx 2 × 200 từ .99 (allow đúng); 401/503 trước đó là Phúc thử tay |
| Nợ nhẹ lượt 2 | 5 nợ verifier: hàng chờ M8 giữ dòng sống khi có dòng hết hàng, hỏi kho tối thiểu 5 phút, nginx `/spx` ≤ 64 KiB; 1 nợ đã hết, 1 nợ giữ nguyên có lý do | 03/12 08:5x | `df6e59708`, 580/0, Sheet M3-254; lên `dev` `bcf1f86b2` |
| V31 + V68 nợ | Nợ verifier N3 (LEGACY như cũ), N4 (kiểm lại phiên bản đơn trước cảnh báo trần), N5 (gia hạn dòng còn sống) + lỗi lượt 2 (dòng chạm trần còn hạn không hỏi lại) | 02/12 16:xx | `e9c51a479`, `e42f78965`; verifier lượt 2 1503/0, đột biến 6/6; Sheet M3-252 Hoàn thành |
| V70 (mã) | Compose ghim IP `be` 172.24.2.7 + dải động .128/25 cho `m34_app` để M12 siết allowlist (m12 nhờ) | 02/12 15:0x | `8dc39db70`; compose config đúng; chỉ `be` gọi M12 (đã báo m12) |
| V57 | Mở đường nhận tin trạng thái SPX trong `SecurityConfig` (kiểm chữ ký sẵn ở service) | 02/12 14:4x | `7979b0ed6`, webhook 255 ca, verifier độc lập ĐẠT, Sheet M3-250 Hoàn thành; tin Phúc + Tài trong tổng hợp §9 |
| V69 | Giới hạn tần suất kiểm SĐT chủ link (nhóm biểu mẫu) + vùng mới tải media; phí ship để be giới hạn (đã có 30/phút/IP) | 02/12 14:3x | `15c8492fe`, 17 ca, Sheet M3-251 |
| V31 + V68 cổng | Verifier độc lập cổng giữ hàng (V52, cấu hình, M3-240, M3-242): ĐẠT, nợ N1 sửa, N5 ghi giới hạn, N6 thêm test | 02/12 13:3x | unit 61/0, Postgres 37/0, OrderIvr* + OpsCoreReservation* 483/0, đột biến 5/5; `f92f88c1f`; chưa bộ đủ, chưa .99 |
| V54 + V56 | `canh-bao.sh` theo luật gọi M8 (HANG_CHO_NV, IVR_CANH_BAO(_KHAN), GIU_HANG_DA_XN; bỏ IVR_SAP_HET_HAN) + email tới người trực | 02/12 13:2x | `99642a49e`, test_canh_bao 102/102, Sheet M3-243; chưa gửi SMTP thật, Phúc cài trên .99 |
| V60 + V55 | Bảng 8 ngoại lệ so với chuẩn triển khai chung (README 1.1) + phiếu diễn tập công tắc khẩn | 02/12 13:2x | `7e180a81e`, Sheet M3-244; 6 ngoại lệ "chờ Toàn ghi nhận" |
| V58 | Giới hạn tần suất 5 đường gửi dữ liệu công khai (nginx: m34_bieu_mau 6r/m, m34_su_kien 60r/m) | 02/12 13:0x | `c1f9778cf`, 53 ca (nginx -t thật chưa chạy), Sheet M3-245 |
| V59 | Job quét bí mật gitleaks (bấm tay / lịch đêm, không chặn deploy) | 02/12 13:0x | `620fb3bab`, Sheet M3-246; chưa chạy thử trên runner |
| V61 + V62 | Phiếu NT-99 sửa cho bản tối thiểu 08/12: tài khoản khách, tra cứu đơn, khách mới/cũ/Silver/Gold, cột Đợt | 02/12 12:5x | `nghiem-thu/NT-99.md` |
| V67 | Đổi tiêu đề mục hàng chờ cho đúng nghĩa + nhãn "Chờ lâu" / đỏ "Kho nhả sau 24 giờ" (M3-241) | 02/12 09:2x | `a56bbecdb`, Sheet M3-241; chờ lên .99 |
| V47 | Toàn quyết phần gỡ "chủ hệ thống" và 4 chỗ Phúc tự chốt | 01/12 21:12 | D-m34-162 (công nhận nguyên trạng), D-m34-159 |
| V52 | Khách bấm 1 mà kiểm hàng không trả lời được thì vào hàng chờ nhân viên ngay | 01/12 17:0x | `01fbf078b` (đã lên `dev`), OrderIvr* 1.134/1.134, Sheet M3-239; chờ lượt .99 |
| V37 | Rà 51 task chờ duyệt của Phúc + Tài | 01/12 16:04 | Sheet 51/51; `ra-soat/2026-12-01-phuc-tai.md` |
| V38 | Toàn chốt 8 câu treo (thước T2, mật khẩu, 183 tệp test, V412, hạn Sheet, phí dự phòng, OWN-456, m8.164) | 01/12 14:10 | D-m34-146…156 |
| V19 | Đọc lại cờ .99 sau lượt Phúc | 01/12 10:24 | Cờ khớp; `ra-soat/evidence/2026-12-01-v19-doc-99.log`; NT-99 A2 ĐẠT |
| V18 | Gọi thật vào 2 số thử qua tổng đài .64 | 01/12 16:15 | Đơn 610, 611 (sổ m8 V17) |
| V30 | Migration điểm theo hạng lấy số mới | 01/12 | Phúc `78f88fc61` (V439) |
| V22 | Điều kiện gửi đơn: sửa T1 + T3 | 30/11 20:0x | `ccdb55332`, `dba56b590`, Sheet M3-235; trước khi bật còn verifier |
| V40 | Đưa các lớp compose của .99 vào git | 30/11 16:0x | `b7e90136f`, Sheet M3-233 |
| V21 | Trả nợ luật gọi phía M3 (N6, N3, gọi lại) | 30/11 12:0x | `af0e68d16`, `d7fd5e4fe`, `4b66bd7aa`; `wp/V21-NO-LUAT-GOI.md` |
| V41 | Đóng 15 phiếu cũ | 30/11 11:1x | Dòng ĐÓNG ở đầu mỗi phiếu |
| V24 | Sổ chung luật gọi phần M3 | 30/11 11:10 | `../lead/wp/theo-doi-luat-goi.md` hàng M3-07 |
| V10 | Ghim hợp đồng M8 bản 52 + test quyền IVR | 30/11 09:21 | `bcf862b5b`, `c557596c1`, Sheet M3-229 |
| V11 | Rà báo cáo tuần Phúc/Tài 14/11–29/11 | 29/11 21:2x | 3 bản `…-ra-soat.md` |
| V07 | Bật nối M3 → M8 + luật gọi mới trên .99 | 28/11 14:24 | Phúc; m8 bật lịch giả lập 14:26 |
| V06 | Trần cuộc gọi mỗi ngày + 2 bảng luật gọi | 28/11 14:02 | 24/7 3 cuộc, Giờ Vàng 2 cuộc; trần 1.000 cuộc / 60.000 giây |
| V01 | Chốt bản chạy "mở hết" 30/11 | 28/11 11:3x | D-m34-136 |
| V02 | Bộ đủ BE/FE trước lượt .99 | 28/11 00:19 | `ra-soat/2026-11-28-bo-du-do.md` |
| V09 | Chặn an toàn đường Page (M4) | 28/11 | Verifier 10 vòng, thước T2 chốt 01/12 (D-m34-146), Sheet M4-035 |
| V08 | Khách chỉ có email sang nhân viên + số thử + nhãn chính sách M8 | 28/11 | `19e984c6a`, `b92d17034`, `d89c6f6bd`; cổng 319/319 |
| V04 | Màn Tỉnh–Vùng hết 502 + tên 3 quyền | 28/11 | `a0cbd840d`, `cc91fc555` |
| V03 | Cổng Nguy hiểm luật gọi + sửa T2 | 28/11 | `776ab3a8f`; `ra-soat/2026-11-27-cong-nguy-hiem-luat-goi.md` |
| V12 | Cất băm 2 số thử ở chỗ riêng | 28/11 | `ra-soat/so-thu-rieng/` (gitignored) |
| V05 | Nút "Huỷ đơn" có chọn lý do | 27/11 | `ab106e2d9` |
