# Trạng thái — m8

Mốc dữ liệu: **10/12/2026 13:3x** (+07; fetch 13:15) · ivr `origin/main` = máy `39d9eb67` (08/12 22:53, không có commit mới) · contracts `52a95e1` · BP `origin/dev` `4a1424c0f` (Phúc 10/12 11:49) · hồ sơ chú `ca0611c` (bảng M8 trong HO-SO vẫn trống) · .99 M8 `103d1e75`, .64 `8060f491` theo sổ (phiên m8 không SSH, chưa kiểm lại 10/12) · [Việc còn lại](VIEC_CON_LAI.md).
Mọi trang và module vẫn dev/test (D-lead-066): lỗi là lỗi thử, không có việc "gấp vì khách".

## Báo quà cho người nhận (M8-QT-001), 12/12
- **Code xong, cờ TẮT, chưa push:** ivr `e9a2c3ef`, `769a18b4`, `6cbe1f31`, `8f1d687e`, `2d3d2df2` (W-0624…W-0627), `0c7d7311` (V70, V71). Gọi người nhận đọc một chiều không phím, 2 lượt cách 30 phút trong 24 giờ, kết quả `IVR_NOTICE_DELIVERED` về M3 chỉ để ghi dấu. Contracts `50e07b2`. Luật `docs/quy-tac/goi-bao-qua-nguoi-nhan.md` CHỜ DUYỆT chú.
- **Kiểm:** unit 3.310, hợp đồng 34, `GiftNoticeCallTests` 17/17 (DB thật), `CONTRACT_FREEZE=PASS`. **CHƯA CHẠY:** ARI thật khi người nhận cúp giữa câu; `oasdiff`.
- **Còn trước khi gọi thử:** dựng 3 đoạn âm thanh cố định (mỗi giọng), duyệt kịch bản `SCRIPT-GIFT-NOTICE`, M3 lên .99 (Phúc) và bật hai cờ, chú xác nhận hai mặc định. Câu đọc đã chốt 12/12 theo yêu cầu của chú (bản A, D-m8-193), kèm chốt chỉ nhận đơn trả trước; đoạn cuối đổi chữ nên phải dựng lại bản kê clip (V78). Cổng Nguy hiểm: verifier độc lập một lần trước khi bật cờ.

## V62 cấu hình được trên UI (D-m8-194), 12/12
- **Code M8 xong, chưa push:** ivr `b1d4faf4` (W-0630). Số V62 đọc từ bản luật; mẫu `GOLDEN_HOUR_NEXT_MORNING_V1` theo chú; `GET call-rule-templates`; draft.53 SHA `edda337f…f582d` (m34 ghim lại). Chưa verifier độc lập (Nguy hiểm), chưa ma trận API đủ.
- **Còn:** m34 làm nút «Tạo từ mẫu» và ghim SHA (màn M3 `f1481fe4d` trên `toandeptrai`); tạo bản nháp, Phúc duyệt, Toàn áp dụng trên màn (V81); verifier trước khi áp; chú xác nhận gọi lại nghe-không-bấm/bấm-sai.
- **Deploy tự động** 18:00 và 03:00 (D-lead-106): lệnh `deploy/tu-dong/deploy_tu_dong.py` ivr `e6434b7e`; lượt đầu 18:00 sẽ đẩy 4 commit và deploy lên .99.

## Đổi từ mốc 09/12
- **Lead chốt 10/12, áp vào sổ m8 lúc 13:3x** (thư `hop-thu/xong/m8-2026-12-10-dong-x01-mobifone.md`; sổ m8 chưa được sửa trước đó, phiên này làm): X-01/V32 MobiFone đóng (400 cuộc/10 giây/1 IP, D-lead-101, D-m8-190); V36 sao lưu ngoài máy gác tới trước chạy thật (D-lead-099). Đã sửa `SAN_SANG.md` (đầu tệp, bậc tổng đài, G4, G8, WP-SL/GV/PROD, việc ngoài) và `VIEC_CON_LAI.md` (V32 → XONG, V36 → GÁC). % không đổi.
- **Hợp đồng M3 ↔ M8 một hash** (đối chiếu 13:2x): M3 `IvrContractPinTest` trên `origin/dev` ghim draft.52 `f47bac93…8e04` = SHA-256 OpenAPI `main` M8 (commit `36a28a55`, 27/11). Số "ba hash lệch" của `modules/lead/SAN_SANG.md` LM-01 (25/11) đã cũ. Chỉ là ghim trong mã; chưa kiểm bản M3 đang chạy trên .99 (sổ 05/12: `d8fdd64b3e9`).
- **Quy tắc chú mới sau báo cáo rà 09/12** (máy chú, người gõ ghi là Toàn, "chưa xác minh chú chọn"): QT-CHUNG-035 (09/12, QĐ-1 A) miễn gọi đơn biếu đã thanh toán VNPAY, M3 quyết diện gọi, M8 không đổi mã; QT-CHUNG-037/038 (10/12) không chạm M8. GY-M8-001 "Đã giao", GY-M8-002 "Chờ chú duyệt": chưa Xong.

## Rà quy tắc chú Dũng 09/12
- [Báo cáo](ra-soat/2026-12-09-quy-tac-chu/doi-chieu.md): M8 khớp phần thuộc M8 (giờ bấm, giờ cấm 22:30–08:00, khung gọi lại, bấm trễ, thu hồi, tách lỗi kỹ thuật). **Lệch hoặc chờ chú:** giữ đơn (D-m8-182/184 trái QT-CHUNG-011/016/030); hằng V62 (60 phút, 09:00–09:15, 3 lần) không phải lời chú; "chỉ gọi lại khách không nghe máy" (code vẫn gọi lại nghe không bấm, bấm sai); tiêu chí miễn gọi (QĐ-13 A, CHT-01).
- Việc V68–V73 ở [VIEC_CON_LAI](VIEC_CON_LAI.md).

## Máy thật
- **.99:** M8 `103d1e75` từ 07/12 21:02 (deploy đầu tiên từ .66, pipeline #31; health 200, restarts 0, `REAL_CUSTOMER_CALL_ALLOWED=NO`). `LOP_PHU` = thử nội bộ + lượt thử + giờ bấm; trần `GLOBAL` 1.000/60.000; cờ `pilot` rev 6 (ngắt quay số TẮT, gọi khách thật TẮT), `prod` ngắt quay số BẬT. Dừng gọi: `~/v17_ngat.py bat`. Luật ACTIVE: 24/7 bản 2, Giờ Vàng bản 1; 24/7 bản 3 + Giờ Vàng bản 2 chờ Phúc duyệt (V61, theo sổ 05/12). M3 `d8fdd64b3e9` theo sổ 05/12; BP `dev` nay đi xa hơn, chưa thấy bản mới lên .99.
- **.64:** release `8060f491`; lùi `67ca3fb2`. Cầu ARI chạy cặp CA mới từ 08/12 21:32 (D-m8-189): lá hết 08/03/2027, CA hết 08/12/2027; bộ cũ giữ để lùi tới 13/01/2027. [Phiếu V55](wp/V55-chuan-bi-chung-thu-ari.md).

## Repo ivr (`main`)
- Checkout dở 2 tệp, của người khác, không đụng: `docs/quy-tac/goi-xac-nhan-don.md` (bản thảo V62, +45/−10) và `docs/weekly-tracking/nguyen-quoc-toan.md` (+427, tệp tuần Codex). Không khoá tệp nào đang giữ. Dọn máy 13:15: 0 tiến trình, 0 container phải dừng.
- CI .66 xanh 08/12 (#62, 9/9 job). `39d9eb67` lên .66 + GitHub 08/12 22:5x; sáng 09/12 chưa xem lại CI.

## Sẵn sàng
- **70,25%** (chấm lại 07/12, không đổi sau rà 09/12 và sau đóng X-01: không có bằng chứng chạy mới). Gọi khách thật: **ĐỎ**. `production_accepted=false`, `deployable=false`. [SAN_SANG.md](SAN_SANG.md).

## Kiểm
- `713c6cc7`: bộ đầy đủ **5.289/5.289**, cổng thường **52/52**, mở rộng **8/8**; V39 chấm 2 ĐẠT, 240 XEM, 2 KHÔNG ĐẠT, 0 CHƯA KIỂM ([V39](wp/V39-danh-sach-nghiem-thu.md)). V13 cặp local M3 `251df81f9` / M8 `a37485dc` **4/4**.
- **CHƯA CHẠY:** đơn thử thật sau `9138ebf6`; gọi lại bấm 1 khi M3 có tồn thật (V57); E01–E10 cặp bản mới (V13); cuộc thật qua `ra-nha-mang`; đối soát CDR (V53); diễn tập khôi phục + tắt khẩn (V26); đo tải qua nhà mạng; Viettel/VinaPhone thật; M3 trên .99 chưa kiểm lại 10/12.

## Chặn
- V57/V13: Phúc nạp tồn thử 19 SKU trên .99 (G-006, hạn 03/12) và lên bản `dev` (G-003, hạn 05/12): trễ 5 ngày theo bản tin sáng 10/12.
- V61: Phúc duyệt 24/7 bản 3 + Giờ Vàng bản 2, Toàn áp dụng (hạn 05/12).
- V60/V62: hồ sơ luật chờ chú; khung 09:00–09:15, trần +12 giờ, đơn cũ chưa chốt, V62 chưa ACTIVE.
- Release cần bộ ứng viên cùng SHA, image digest, diễn tập lùi giữ lớp cấu hình (V54); cảnh báo V27 và phê duyệt release còn mở.

## CẦN TOÀN
- m8.176 Toàn đã trả lời 12/12 (D-m8-194): 1 CC-04 A, 3 gọi lại nghe-không-bấm/bấm-sai tối đa 3 lần, 4 và 5 oke, 6 chỉ tên. Còn câu 2 (CC-05 duyệt 4 tệp luật + CHT-22): Toàn quyết sau khi trình bày. Các câu trên vẫn ghi CHỜ CHÚ xác nhận (câu 3 khác nguyên văn QT-CHUNG-015).
- m8.177 A chốt 12/12 (D-m8-194): V62 thành tham số trên UI, mặc định theo chú (V68 đang làm).
- Không gấp: chép hai gói dự phòng 08/12 (khoá CA ARI, khoá M8 .99) ra USB; là custody khoá chứ không phải sao lưu dữ liệu nên D-lead-099 không gác, nhưng vẫn "không gấp". [Custody](wp/custody-khoa-m8.md).
- Việc ngoài: X-02 định danh, X-03 pháp lý VieNeu, PIA, X-04 kênh cảnh báo, X-05 xoay token/khoá CA. (X-01 MobiFone đã đóng.)

## Quyết định đang hiệu lực
- D-m8-181, 183, 184, 185 (phím/khung giờ), 186 (Toàn + Phúc duyệt), 187 (trần ngày), 189 (CA ARI), 190 (đóng X-01, gác V36), 191 (D-lead-105 nhánh chú, deploy cuối ngày), 192 (báo quà), 193 (câu báo quà bản A, chỉ đơn trả trước), 194 (trả lời m8.176/177), 195 (m8.170 có, push và deploy cuối ngày), 196 (deploy tự động 18:00 và 03:00, contracts đã đẩy); D-lead-060, 063, 064, 065, 066, 068, 069, 071, 074, 099, 101.
- Số W: `NEXT_WORK_ID` theo `docs/release/work-register.md` §2 (`NEXT_WORK_ID` = W-0628; W-0627 đổi câu báo quà và chốt trả trước, W-0626 cuộc gọi báo quà chỉ đọc, W-0625 kịch bản và clip tên, W-0624 nhận yêu cầu báo quà).

## Nợ và sổ
- Nợ nhẹ ở [cong-nguy-hiem.md](cong-nguy-hiem.md). Không còn `hop-thu/m8-*` chờ xử lý.
