# V39 · Danh sách dòng chờ Toàn đọc để nghiệm thu (M8)

Sinh lại 30/11/2026 16:1x bằng `deploy/ci/scripts/acceptance-batches.mjs --evidence` trên commit `d126b5da` (repo `ginsengfood-ivr`, chỉ đọc), với gói bằng chứng chụp trong Linux cùng commit: bộ test đủ 5.187 kết quả đạt, quét cổng 52/52 đạt (V40). Công cụ không tự chuyển dòng nào sang `ACCEPTED`: chỉ Toàn chuyển, sau khi đọc bằng chứng. `ACCEPTED` là tự nghiệm thu của dev M8, không thay chữ ký M3, Tech Lead hay Chú.

## Tóm tắt

| Nhóm | Số dòng | Ý nghĩa | Việc tiếp |
|---|---:|---|---|
| A. ĐẠT đủ 4 điều | 2 | Bằng chứng có dấu, test của việc đạt trong gói, quét cổng đạt, không còn ghi chú việc dở | Toàn đọc README rồi báo m8 chuyển `ACCEPTED` |
| B. XEM | 201 | Test và quét cổng đạt; còn ghi chú Toàn phải đọc (cột việc còn lại, việc chạy lab, mã chỉ được nhắc, điều kiện của cổng) | Toàn đọc từng dòng; ghi chú nào còn là việc của M8 thì giữ lại |
| C. CHƯA KIỂM | 19 | Cần lượt quét mở rộng (ảnh container, K8s, quét bảo mật) mà gói này chưa chạy | m8 chạy bộ thu với `--extended` rồi sinh lại |
| D. KHÔNG ĐẠT | 0 | — | — |

## A. ĐẠT đủ 4 điều (đọc trước)

| Work ID | Trạng thái | Việc |
|---|---|---|
| `W-0587` | EVIDENCE_SUBMITTED | G-13.2 và G-13.3 (gộp W-0588): kho tỉnh–vùng, kiểm sẵn sàng theo tỉnh, làm nóng cụm của tỉ… |
| `W-0589` | EVIDENCE_SUBMITTED | G-13.4: ghim vùng và giọng theo lượt quay (một ảnh chụp cho cả 5 lần tính). |

## B. XEM (ghi chú cần đọc)

| Work ID | Việc | Ghi chú công cụ (rút gọn) |
|---|---|---|
| `W-0037` | P5-3 | PT-SOAK-02 được chứng minh bằng lượt chạy đã ghi, không phải test trong suite: docs/evidence/W-0037/pt-soak-02.json · Residual: Sửa 25/09, t… |
| `W-0171` | Doc↔code conflict audit và reconciliation (Origin=UNPLANNED, owner yêu cầu "rà soát tài li… | Việc tài liệu, không có test phần mềm (5 tài liệu có tại commit): Đối soát tài liệu theo code: sửa spec database, functional, workflow và ui… |
| `W-0335` | Xếp hàng chuẩn bị lời thoại và đo đủ đơn trên S5 (Origin=OWNER_DECISION 2026-09-21) | Residual: Bản sửa chưa deploy worker vận hành. Soak dùng15s/phần, max10.099s; recovery dùng30s/phần, max19.352s gồm busy. Chưa chốt budget c… |
| `W-0347` | Nhóm thiếu test của 5 việc trong kế hoạch (Origin=UNPLANNED, owner yêu cầu tiếp tục) | Residual: W-0012, W-0015, W-0031 đã ACCEPTED (A-0773..A-0775). Chờ Toàn quyết: W-0036 bảy ID §8 theo nhóm (OpenAPI parse/ref/enum, task sche… |
| `W-0354` | Danh sách chief 25/09: phần dev tự làm được, đợt 1 (Origin=UNPLANNED, owner: “rà soát tiếp… | Residual: C22 chờ nguyên văn bảng ivr-cancel-reason-map.v1; C23, N1, B8 (2)–(4), A1 (1)–(3), (5), (6) và B17 chờ Toàn quyết; B7, C13, C17 ch… |
| `W-0355` | Ba lỗi lộ ra khi chạy hai worker, tìm thấy trong lượt soak của W-0037 (Origin=UNPLANNED, o… | Residual: W-0055 được ghi ACCEPTED sáng 25/09 (A-1008) dựa trên BI-DRIFT-06, trong khi lỗi (3) nằm ở chính phần đó; giữ hay mở lại là Toàn q… |
| `W-0356` | Lô L1 của kế hoạch khắc phục 25/09: vệ sinh test (Origin=UNPLANNED, owner: “rà soát tiếp v… | Residual: Không còn việc IVR trong lô; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0357` | Lô L3 của kế hoạch khắc phục 25/09: tài liệu nội bộ nói sai code (Origin=UNPLANNED, owner:… | Residual: Dẫn FIX_OWNER_CORE.md:160 cho D07 chưa làm vì file không có trên máy dev; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0358` | Lô L2 của kế hoạch khắc phục 25/09: tài liệu gửi Module 3, sổ quyết định, guard biên buổi … | Residual: C22 chờ nguyên văn bảng v1 từ chief; K-52 (job CAPACITY_HELD không bao giờ đóng, không callback) tách việc riêng; gửi lại IR-07 ch… |
| `W-0359` | Lô L4 của kế hoạch khắc phục 25/09: intake và dựng lời thoại (Origin=UNPLANNED, owner: “cò… | Residual: Phần còn lại của K-31 là W-0360 (L5); chính sách guard tên hàng và tên khách là Q-12; RecordHealthy xoá chuỗi lỗi SIM là K-45 đã c… |
| `W-0361` | Lô L6 của kế hoạch khắc phục 25/09: số điện thoại và PII (Origin=UNPLANNED, owner: “tiếp t… | Residual: Lối quay production của test chặn số là Q-28.2; mã hoá hoặc xoá số sau N ngày là Q-32 (Sếp); câu “không bao giờ thấy số” của inven… |
| `W-0362` | Lô L7 của kế hoạch khắc phục 25/09: lối quay số (Origin=UNPLANNED, owner: “tiếp tục l7”; k… | Residual: Kết cục riêng cho task bị thu hồi là C13; phát hiện mới K-54 (các kiểu giữ khác của eligibility không bao giờ đóng), K-55 (JSON au… |
| `W-0363` | Lô L8 của kế hoạch khắc phục 25/09: N1, phần không phụ thuộc quyết định (Origin=UNPLANNED,… | Residual: Q-29.2..Q-29.5 (clip cho giá trị của đơn, bank, render và nghe, tài liệu) sau quyết định Q-29; K-42 ở lô L7; REAL_CUSTOMER_CALL_AL… |
| `W-0364` | Phần II của kế hoạch khắc phục 25/09: Q-22.1 (vùng tối buổi tối) và Q-24.1 (công cụ S5 tro… | Residual: Q-22.2 sau K-54 (cùng hàm sweep); Q-28.1–2 ở mã việc sau; IR-07 gửi lại (CB-01) nay đã có mốc 21:00:30; dọn tài nguyên S5 cũ theo … |
| `W-0365` | K-54…K-56 của kế hoạch khắc phục 25/09: ba phát hiện của lô L7 (Origin=UNPLANNED, owner: “… | Residual: Phát hiện mới K-57 (mất luồng ARI cộng lỗi vào SIM ở cả hai nhánh), K-58 (DisposeAsync của ARI không có timeout), K-59 (IR-06 nói … |
| `W-0366` | Phần II của kế hoạch khắc phục 25/09: Q-28.1–2, nhánh production của DispatchGate với danh… | Residual: Q-28.3 cùng SIP-04; Platform cấp khoá vân tay, Sếp ký chuyển pilot sang mở (chưa ai được báo); helm cho hai khoá mới khi trunk có … |
| `W-0367` | K-57 của kế hoạch khắc phục 25/09: mất luồng ARI không phải lỗi của SIM (Origin=UNPLANNED,… | Residual: Phát hiện mới K-62 (Asterisk không truy cập được vẫn tính vào SIM ở lần quay sau; cần quyết định vì chính việc đó đang dừng dispat… |
| `W-0368` | Phần II của kế hoạch khắc phục 25/09: Q-22.2, đơn không kịp quay vì hết giờ gọi không còn … | Residual: K-61 (lọc luật cảnh báo theo lý do) của phiên khác; trạng thái job vẫn là CAPACITY_MISSED; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0369` | K-58…K-62 của kế hoạch khắc phục 25/09: năm phát hiện của W-0365 và W-0367 (Origin=UNPLANN… | Gate đạt có điều kiện: CAP-ALERT-04 PASS_WITH_NOT_PROVEN=COST_METRIC: pool prod khớp đỉnh của mô hình; cost_per_confirmed_order chưa đo vì c… |
| `W-0370` | Phần II của kế hoạch khắc phục 25/09: Q-12.1, tên hàng intake đã nhận thì dựng được lời th… | Residual: Q-16 (render thử tại intake) làm tiếp; tên khách chờ Privacy; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0371` | Phần II của kế hoạch khắc phục 25/09: Q-16 và Q-19.1, contract 1.0.0-draft.34 (Origin=UNPL… | Residual: Chief chưa duyệt Q-16; Module 3 chưa nhận IR-07 (CB-01); REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0372` | K-63…K-65 của kế hoạch khắc phục 25/09: ba phát hiện của W-0369 (Origin=UNPLANNED, owner: … | Gate đạt có điều kiện: CAP-ALERT-04 PASS_WITH_NOT_PROVEN=COST_METRIC: pool prod khớp đỉnh của mô hình; cost_per_confirmed_order chưa đo vì c… |
| `W-0373` | Phần II của kế hoạch khắc phục 25/09: Q-15.1, bỏ ba biến "an toàn" không code nào đọc (Ori… | Residual: Chief chưa được báo về audit dòng 106, 123; lượt chạy trọn k8s-selftest và image-selftest chờ job CI; REAL_CUSTOMER_CALL_ALLOWED=N… |
| `W-0374` | Phần II của kế hoạch khắc phục 25/09: Q-17.1 hạ legal_gate, mirror và S2 về chờ ký; Q-18 g… | Residual: Chief chưa duyệt Q-18 và danh sách người build; Sếp chưa ký S2 và Legal/Privacy (tờ trình Q-08); chief chưa cấp kho mirror (C18); … |
| `W-0375` | Phần II của kế hoạch khắc phục 25/09: Q-05 thẻ kill switch, Q-04 các quyết định ghi Sếp + … | Residual: Tech Lead chưa được báo câu mới trên thẻ; chief chưa chuyển tờ trình cho Sếp; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0376` | Phần II của kế hoạch khắc phục 25/09: Q-09 phép thử schema cho database từng chạy bản drop… | Residual: Chief chưa được báo Q-09; câu thứ tự cột chưa chạy trên máy smoke audit-0907; Module 3 chưa được báo IR-08 §6A; REAL_CUSTOMER_CALL… |
| `W-0377` | Phần II của kế hoạch khắc phục 25/09: Q-14 pipeline main không thể xanh theo cấu trúc (Ori… | Residual: Chưa có pipeline hosted trên thay đổi này (cần push, ghi vào W-0121 theo CB-17); luồng tag Q-14.2 chờ Tech Lead và Platform; Q-14.… |
| `W-0379` | Dọn hồ sơ và audit đóng VieNeu/S5 (Origin=UNPLANNED, owner yêu cầu 28/09) | Việc tài liệu, không có test phần mềm (5 tài liệu có tại commit, 1 đã nghỉ dùng có quyết định ghim): Audit hiện trạng và chỉnh hướng dẫn Vie… |
| `W-0380` | Đồng bộ 24 ca verifier Python/CI (Origin=UNPLANNED, owner tách giao riêng phiên VieNeu 28/… | Residual: Gói verifier hoàn tất kiểm độc lập; phiên kia không làm lại. Chờ gộp vào image ứng viên chung, scan DB mới và S5 sau nhóm K/Q; Leg… |
| `W-0403` | Lô L10 của kế hoạch triển khai 30/09: bộ chặn địa chỉ, cắt tiếng ồn đầu clip, dựng theo câ… | Residual: PiiGuard không đổi (CRITICAL 380 symbol/45 luồng); bank VieNeu thật chưa dựng lại vì Docker máy này đang có phiên khác chạy thử tả… |
| `W-0404` | Lô L11 của kế hoạch triển khai 30/09: bộ số 3 cuộc và mốc bắt đầu muộn nhất (Origin=UNPLAN… | Residual: Khoảng cách 60 giây là đề xuất trong kế hoạch, Toàn có thể bỏ; chính sách một cuộc (mock/lab) miễn mốc bắt đầu muộn nhất; mô hình … |
| `W-0405` | Lô L12 của kế hoạch triển khai 30/09: phân loại kết quả theo C-03, C-04 (Origin=UNPLANNED,… | Residual: R-00 và MODULE_8 V0.3 (ghim) không sửa; IR-06 sửa ở L13; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0406` | Lô L16 của kế hoạch triển khai 30/09: câu sau khi bấm 1/0, nhắc lại khi bấm sai (Origin=UN… | Residual: Chế độ tổng hợp lúc gọi tốn 4 yêu cầu TTS mỗi đơn mới thay vì 1; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0407` | Lô L17 của kế hoạch triển khai 30/09: đo lúc nghe máy và lúc tắt máy (Origin=UNPLANNED, To… | Residual: Mốc cuối câu bấm phím là ước lượng trong một đoạn âm thanh (sai số cỡ một giây); REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0408` | Lô L13 của kế hoạch triển khai 30/09: hợp đồng draft.36, IR-06 và tài liệu (Origin=UNPLANN… | Residual: Luật đọc trường mới ở L14, hàng đợi đơn ngoài giờ ở L15; bản gửi M3 chưa gửi; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0409` | Lô L14 của kế hoạch triển khai 30/09: trường phiên Giờ Vàng, xưng hô và tên gọi (Origin=UN… | Residual: Hàng đợi đơn ngoài giờ ở L15; IR-06 §0.1 sửa cùng L15; bộ tên ở L19; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0410` | Lô L15 của kế hoạch triển khai 30/09: đơn ngoài giờ do IVR giữ (Origin=UNPLANNED, Toàn gia… | Residual: Bộ tên ở L19; câu sau phím trong bộ clip production (K-126); M3 gửi đơn ngoài giờ với trần (CB-103, CB-105); REAL_CUSTOMER_CALL_AL… |
| `W-0411` | Lô L18 của kế hoạch triển khai 30/09: thử tải 10.000 đơn và mô hình năng lực 3 cuộc (Origi… | Gate đạt có điều kiện: CAP-ALERT-04 PASS_WITH_NOT_PROVEN=COST_METRIC: pool prod khớp đỉnh của mô hình; cost_per_confirmed_order chưa đo vì c… |
| `W-0412` | K-116 — phiếu M3 khớp code (Origin=UNPLANNED, Toàn giao sửa từng task một phần ngày 02/10) | Việc tài liệu, không có test phần mềm (1 tài liệu có tại commit, 1 đã nghỉ dùng có quyết định ghim): Documentation correction against existi… |
| `W-0413` | K-107/R-02 — kiểm mốc ngay trước dial (Origin=UNPLANNED, Toàn giao task một phần 02/10) | Residual: Q-108/109 đã chốt W-0416; R-05/production riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0414` | K-119 — xưng hô trên API quản trị (Origin=UNPLANNED, Toàn giao task một phần 02/10) | Residual: CB-101/Q-104/105 đã chốt; bank/nghe còn CB-103/107; R-05 nghiệm thu; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0415` | K-110/Q-103 — mã 3 là lỗi kỹ thuật (Origin=UNPLANNED, Toàn chọn PA1 02/10) | Residual: Trunk B12 và R-05 riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0416` | K-107/K-118 — Q-108/109 PA1 (Origin=UNPLANNED, Toàn chọn 02/10) | Gate đạt có điều kiện: CAP-VOLUME-07 PASS_WITH_GAP=CB-106: mô hình tính theo bộ số 3 cuộc của code và khối lượng C-09; pool prod và trần một… |
| `W-0417` | K-132/R-03 — nhịp gọi (Origin=UNPLANNED, Toàn giao task một phần 02/10) | Residual: CPS từng process, trunk CB-106 riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0418` | K-132/R-04 — lease eligibility (Origin=UNPLANNED, Toàn giao task một phần 02/10) | Residual: Tải W-0431 đã kiểm; R-05/production riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0419` | K-130 — aggregate/API nghe lời thoại (Origin=UNPLANNED, Toàn giao task một phần 02/10) | Residual: R-05/nghe bank riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0420` | K-133 — giới hạn CPS trong bộ ước (Origin=UNPLANNED, Toàn giao task một phần 02/10) | Residual: Hiệu chỉnh và CB-106 riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0421` | K-107/118 — Q-111 PA1 (Origin=UNPLANNED, Toàn chốt 02/10) | Residual: R-05/production riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0422` | R-01 — đồng bộ tài liệu hiện hành (Origin=UNPLANNED, Toàn yêu cầu sạch code/tài liệu) | Việc tài liệu, không có test phần mềm (3 tài liệu có tại commit): Consolidate current documentation against source and final owner decisions… |
| `W-0423` | K-134 — profile lời thoại cuối (Origin=UNPLANNED, Toàn chốt 02/10) | Residual: Renderer/intake/registry đã kiểm W-0424/0428/0432; bank/nghe thật riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0424` | K-135 — ghép trường lời thoại cuối (Origin=UNPLANNED, Toàn chốt 02/10) | Residual: Intake/registry đã kiểm W-0428/0432; bank/nghe thật riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0426` | K-126 — phát câu phụ từ bank (Origin=UNPLANNED, Toàn yêu cầu làm tiếp một phần) | Residual: S5 W-0436 đã kiểm; bank VieNeu/nghe CB-107 riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0427` | K-137 — giới hạn playlist lời cuối (Origin=UNPLANNED, Toàn yêu cầu triển khai) | Residual: Duration VieNeu/nghe ở K-140; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0429` | K-140 — phiếu dữ liệu bank M3 trong IR-07 (Origin=UNPLANNED, Toàn chỉ định) | Việc tài liệu, không có test phần mềm (2 tài liệu có tại commit): Owner requested the M3 data question in IR-07; no runtime change or receiv… |
| `W-0430` | K-129 — mốc thời gian MOCK (Origin=UNPLANNED, phát hiện khi đối soát tải) | Residual: W-0431 đã đo trực tiếp; tải cũ giữ dial-return lịch sử; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0431` | K-132 — receipt Q-111 và seed lịch sử (Origin=UNPLANNED) | Residual: Timestamp trực tiếp đã kiểm: 0 vượt trần/spacing; sizing/trunk còn CB-106; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0432` | K-139 — registry và mặc định bank (Origin=UNPLANNED) | Residual: Bank/nghe thật riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0433` | K-124 — pipeline lời cuối (Origin=UNPLANNED) | Residual: S5 W-0436 đã kiểm; bank VieNeu/nghe riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0434` | K-125 — câu kết và nhắc từ bank (Origin=UNPLANNED) | Residual: S5 W-0436 đã kiểm; bank VieNeu/nghe riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0435` | K-127 — phím sai lần hai/im (Origin=UNPLANNED) | Residual: S5 W-0436 đã kiểm; bank VieNeu/nghe riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0436` | K-128 — SIP lời cuối và nhiều phím (Origin=UNPLANNED) | Bằng chứng chạy lab, không có test phần mềm trong sweep (1 tệp có tại commit): Synthetic SIP receipt requires review; component unit/integra… |
| `W-0437` | K-141 — metadata/tài liệu ứng viên cuối (Origin=UNPLANNED) | Residual: Full/offline/extended đã kiểm ở W-0452; owner đọc hồ sơ, nghe/M3 riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0438` | R-05 — Full/sweep/extended ứng viên sạch (Origin=UNPLANNED) | Bằng chứng chạy lab, không có test phần mềm trong sweep (3 tệp có tại commit): Clean candidate full solution and gate sweep receipt. Owner r… |
| `W-0439` | K-141 — Ma trận API listening (Origin=UNPLANNED) | Residual: Full/offline/extended đã kiểm ở W-0452; owner đọc hồ sơ, nghe/M3 riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0440` | K-141 — Khép gate registry/preflight (Origin=UNPLANNED) | Residual: Full/offline/extended đã kiểm ở W-0452; owner đọc hồ sơ, nghe/M3 riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0441` | K-141 — Evidence bank không trùng mẫu PII (Origin=UNPLANNED) | Residual: Full/offline/extended đã kiểm ở W-0452; owner đọc hồ sơ, nghe/M3 riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0444` | K-141 — Hồ sơ C2 khớp gate/test và trạng thái (Origin=UNPLANNED) | Residual: Full/offline/extended đã kiểm ở W-0452; owner đọc hồ sơ, nghe/M3 riêng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0446` | K-103 — Dựng lời cuối thật trên S5 (Origin=UNPLANNED) | Bằng chứng chạy lab, không có test phần mềm trong sweep (3 tệp có tại commit): Real VieNeu S5 render at fixed resource quota and service-pre… |
| `W-0447` | K-104 — Giữ đầu vào QA khi dựng bank bị từ chối (Origin=UNPLANNED) | Residual: W-0449 đã dựng bank mẫu hợp lệ; chờ nghe và M3; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0448` | K-102 — Cắt nhiễu trên toàn bộ clip lời cuối (Origin=UNPLANNED) | Bằng chứng chạy lab, không có test phần mềm trong sweep (2 tệp có tại commit): Measured every WAV and actual trim/sample accounting from rea… |
| `W-0450` | K-104 — QA gắn cờ clip toàn bộ quá nhỏ (Origin=UNPLANNED) | Residual: Cờ chỉ để nghe, không duyệt/cắt; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0451` | K-136 — Dung lượng bank VieNeu thật và phạm vi M3 (Origin=UNPLANNED) | Bằng chứng chạy lab, không có test phần mềm trong sweep (2 tệp có tại commit): Measures the real S5 bank and rejects a media quota one byte … |
| `W-0452` | R-05 — Kiểm sạch sau bank cuối và fast-uri (Origin=UNPLANNED) | Bằng chứng chạy lab, không có test phần mềm trong sweep (1 tệp có tại commit): Collects a clean candidate full suite, offline gates and exte… |
| `W-0454` | CB-102 — chốt lời thoại và dọn yêu cầu duyệt lặp (Origin=UNPLANNED, Toàn xác nhận 03/10) | Việc tài liệu, không có test phần mềm (4 tài liệu có tại commit): Records the user's final script decision and removes repeated approval req… |
| `W-0455` | Bộ bàn giao M3 duy nhất (Origin=UNPLANNED, Toàn 03/10) | Residual: Bộ mới READY_TO_SEND; M3 chưa phản hồi, Toàn tự gửi ZIP rồi nhận IR-07 một lần; shared E2E/auth/bank còn riêng |
| `W-0456` | Bộ M3 chính thức trong repo (Origin=UNPLANNED, Toàn 03/10) | Residual: Bộ duy nhất nằm trong repo; bản gửi cũ đã gỡ; M3 chưa phản hồi, Toàn tự gửi |
| `W-0458` | Dọn tài liệu/code drift (Origin=UNPLANNED, Toàn 05/10) | Residual: Cleanup xong; còn full-sweep môi trường/scanner và owner acceptance; không đổi runtime hoặc ký thay M3/owner; REAL_CUSTOMER_CALL_A… |
| `W-0459` | UNPLANNED | Residual: Chờ nghiệm thu; không thay full candidate |
| `W-0460` | UNPLANNED | Residual: Còn owner nghiệm thu; không thay full .NET/extended/soak |
| `W-0461` | UNPLANNED | Residual: Chờ console/shared E2E M3 và owner nghiệm thu; r1 không đổi |
| `W-0462` | UNPLANNED | Residual: Còn server/DSN/capacity thật và soak; không đặt cấu hình prod bằng số local |
| `W-0463` | UNPLANNED | Residual: Chưa cài production/không cấp quyền mở gọi; còn dữ liệu M3, môi trường và nghiệm thu |
| `W-0464` | Nghỉ dùng deliverable có ghim trong C2 (Origin=UNPLANNED, Toàn 06/10) | Residual: Chờ gói kết quả cùng SHA và Toàn nghiệm thu; W-0379/W-0412 sẽ ra XEM, Toàn đọc ghi chú nghỉ dùng; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0465` | R-05 tiếp nối: full, offline và extended cùng SHA sau các sửa 06/10 (Origin=UNPLANNED, Toà… | Bằng chứng chạy lab, không có test phần mềm trong sweep (2 tệp có tại commit): Collects the commit-bound full suite, offline and extended ga… |
| `W-0466` | K-142: bank bổ sung lab và cuộc gọi MicroSIP trên S5 (Origin=UNPLANNED, Toàn chọn bổ sung … | Bằng chứng chạy lab, không có test phần mềm trong sweep (2 tệp có tại commit): K-142 on the S5 lab: bank supplement approved by the owner, t… |
| `W-0467` | R-05: soak bốn giờ PT-SOAK-02 cùng SHA với W-0465 (Origin=UNPLANNED, owner: “ok chạy soak … | Bằng chứng chạy lab, không có test phần mềm trong sweep (4 tệp có tại commit): R-05: the four-hour PT-SOAK-02 soak on the same candidate as … |
| `W-0468` | Kho clip tự bổ sung: VieNeu đọc nền tên/địa bàn chưa có trong bank, lưu và dùng lại (Origi… | Residual: Chưa chạy với VieNeu thật trên S5, chưa đo thời gian đọc một câu, chưa nghe clip nào do kho đọc; production còn cổng W-0122 (Legal… |
| `W-0470` | R-05: full/offline/extended sau W-0468/W-0469 (Origin=UNPLANNED, bàn giao owner 09/10) | Bằng chứng chạy lab, không có test phần mềm trong sweep (2 tệp có tại commit): R-05 full suite, offline and extended gates on clean candidat… |
| `W-0471` | MicroSIP S5 với kho clip bật và đơn mới anh Phúc (Origin=UNPLANNED, owner yêu cầu và nghe … | Bằng chứng chạy lab, không có test phần mềm trong sweep (3 tệp có tại commit): S5 isolated MicroSIP lab at 1526e69d: three regional calls pl… |
| `W-0472` | R-05: soak bốn giờ PT-SOAK-02 cùng SHA với W-0470 (Origin=UNPLANNED, bàn giao owner 09/10) | Bằng chứng chạy lab, không có test phần mềm trong sweep (4 tệp có tại commit): R-05 four-hour MOCK soak at 1526e69d, same candidate as W-047… |
| `W-0473` | Kho clip tự bổ sung: cuộc đầu chờ tên mà không giữ kênh, đơn thật đọc trước, máy tự kiểm c… | Residual: Chưa dựng sẵn phường/xã (chờ Toàn cho tải danh sách công khai) và tên (D-13 của M3); hợp đồng r1 còn ghi “chờ tối đa 4 giây”, sửa … |
| `W-0474` | Gói M3 đã gửi được khóa bằng hash, gói kế tiếp dựng theo tham số (Origin=PLANNED lot L20 k… | Residual: L21 đổi current sang r2 và sửa README module-3 cùng chuỗi ghim; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0476` | M3 quyết diện gọi, IVR giữ kiểm kỹ thuật và cờ M3 không được gọi (Origin=PLANNED, lot L29,… | Residual: Local, chưa xác nhận tích hợp M3 hay production; REAL_CUSTOMER_CALL_ALLOWED=NO; không push |
| `W-0477` | Gói M3 r2, draft.44 và phản hồi IR-07 (Origin=PLANNED, lot L21, Toàn giao 10/10) | Residual: PENDING_M3_SIGNOFF; Toàn tự gửi ZIP r2 và thư; L22/L24/L25/L26 làm tiếp; chưa xác nhận tích hợp M3 hay production; REAL_CUSTOMER_C… |
| `W-0478` | L22 phần 1 — Q-203 | Residual: L22 phần 2/3 tiếp tục; REAL_CUSTOMER_CALL_ALLOWED=NO; không push |
| `W-0479` | L22 phần 2 — Q-203 | Residual: L22 phần 3 tiếp tục; REAL_CUSTOMER_CALL_ALLOWED=NO; không push |
| `W-0480` | L22 phần 3 — Q-203 | Residual: L22 xong; REAL_CUSTOMER_CALL_ALLOWED=NO; không push |
| `W-0482` | L25 — Sandbox M3 chỉ cho MOCK, issuer RS256 và HTTPS S5 | Residual: Local code checks; runtime/listening pending; REAL_CUSTOMER_CALL_ALLOWED=NO; không push |
| `W-0483` | L26 — Guard tên hành chính theo phạm vi Toàn cho phép 10/10 | Residual: Local code checks; runtime/listening pending; REAL_CUSTOMER_CALL_ALLOWED=NO; không push |
| `W-0484` | L25 — HTTPS S5 cho M3 và hồ sơ dựng clip phường/xã | Residual: S5 HTTPS/intake/media có hồ sơ runtime riêng; M3, D-16 và nghe mẫu còn chờ; REAL_CUSTOMER_CALL_ALLOWED=NO; không push |
| `W-0485` | L25 — Checksum công khai và fixture deadline chạy riêng | Residual: Checksum CI reviewed; live S5 proof W-0484; M3/listening pending; REAL_CUSTOMER_CALL_ALLOWED=NO; không push |
| `W-0486` | M8-002 WP02A — Công cụ dựng DB production .61 (Origin=UNPLANNED, Lead yêu cầu, R3) | Bằng chứng chạy lab, không có test phần mềm trong sweep (11 tệp có tại commit): Công cụ dựng DB production db_provision.py cùng test Python … |
| `W-0487` | M8-002 WP02B — Cấp và kiểm bí mật production .61/.64, mTLS (Origin=UNPLANNED, Lead yêu cầu… | Bằng chứng chạy lab, không có test phần mềm trong sweep (11 tệp có tại commit): Công cụ cấp và kiểm bí mật secret_stage.py cùng test Python … |
| `W-0488` | M8-002 WP02C — Điều phối cửa sổ cài bản thật .61/.64 (Origin=UNPLANNED, Lead yêu cầu, R2) | Bằng chứng chạy lab, không có test phần mềm trong sweep (9 tệp có tại commit): Công cụ điều phối cửa sổ cài bản thật window.py chỉ in lệnh, … |
| `W-0489` | M8-002 WP02D — Bộ ba tổng đài, sóng 1 (R3) | Bằng chứng chạy lab, không có test phần mềm trong sweep (10 tệp có tại commit): Vòng đời bộ ba tổng đài (asterisk, receiver, ari-link) trong… |
| `W-0490` | M8-007 WP07A — Khôi phục gate và kiểm secret scan (R2) | ID chỉ được nhắc, không phải claim của việc này: CT-CI-06j; lý do trong acceptance-tests.json · Residual: Một generic-api-key finding đã lọc… |
| `W-0491` | M8-004 WP04A — Nguồn địa bàn M3 và báo cáo kiểm (R2) | Bằng chứng chạy lab, không có test phần mềm trong sweep (9 tệp có tại commit): Chép nguyên blob danh mục địa bàn M3 (34 tỉnh/thành, 3.321 xã… |
| `W-0492` | M8-002 WP02E — Chuyển giám sát theo profile đã ghim (R3) | Bằng chứng chạy lab, không có test phần mềm trong sweep (9 tệp có tại commit): Entry host riêng authorized_handoff.py kiểm inventory, approv… |
| `W-0493` | M8-003 WP03A — Nối backup/recovery đủ đường đi LAB (R3) | Bằng chứng chạy lab, không có test phần mềm trong sweep (10 tệp có tại commit): Nối backup/recovery đủ chặng trong LAB: năm ref backup opt-i… |
| `W-0494` | M8-001 WP01A — Mapping E01–E10 và kiểm phía M8 (R2) | Residual: Real E01–E10 vẫn CHUA_TEST_M3, chưa producer/callback/UI thật hoặc hosted CI/production; REAL_CUSTOMER_CALL_ALLOWED=NO; không push |
| `W-0495` | M8-007 WP07B — Đóng bộ monitoring vào payload LAB (R2) | Bằng chứng chạy lab, không có test phần mềm trong sweep (11 tệp có tại commit): Đóng gói ba công cụ giám sát nguyên byte vào payload release… |
| `W-0496` | M8-002 WP02F sơ bộ LAB — nối giám sát 07B vào F0/F5/R5, tự chấm ACK/media epoch, diễn tập … | Bằng chứng chạy lab, không có test phần mềm trong sweep (8 tệp có tại commit): Nối toolset giám sát 07B và probe media-epoch vào cửa sổ cuto… |
| `W-0497` | M8-002 WP02G — M8 trên .61 về khuôn ~/m8: CI đẩy image :<commit> lên kho GitLab, job bấm t… | Bằng chứng chạy lab, không có test phần mềm trong sweep (14 tệp có tại commit): Khuôn ~/m8 cho M8 trên .61: compose.yml chỉ image, trien-kha… |
| `W-0498` | M8-002 WP02G nợ nhẹ — hạn tổng cho kéo/sao lưu/migrate trong trien-khai.sh, dọn container … | Residual: Chưa chạy m8_selftest trong image Alpine, pipeline GitLab thật, .61; runbook mục 10 nên chạy pg_terminate_backend dưới flock và lọ… |
| `W-0500` | M8-002 WP02G runbook mục 10 (pg_dump giữ khoá sau quá hạn [2/5]) — đóng 2 ghi chú NHẸ veri… | Bằng chứng chạy lab, không có test phần mềm trong sweep (5 tệp có tại commit): Runbook mục 10 trong deploy/m8/README.md: huỷ pg_dump mồ côi … |
| `W-0502` | M8-001 WP01A mock: lệnh cắt cuộc kết thúc lượt ngay thay vì chờ hết capture của SIM giả (D… | Residual: Lab M3 E35 trên M8 mock đã triển khai chưa chạy (phiên m34 chạy lại); SIM giả khác cho mock nếu bỏ qua token huỷ sẽ treo lượt như … |
| `W-0503` | M8-002 WP02G gộp và tối ưu pipeline GitLab CI: 34 job khai báo → 12, push main có mã 32 → … | Residual: Chưa chạy pipeline GitLab thật; Lead tạo lịch đêm trong GitLab UI và đặt M8_AUTO_DEPLOY=YES sau cắt .61; hai push sát nhau trước k… |
| `W-0504` | M8-002 WP02G publish image chạy song song test .NET; deploy vẫn chờ test (R2) | Residual: Chưa chạy pipeline GitLab thật; ước push mã 52 → ~32 phút với runner limit 3 (đã đổi ngoài repo); dotnet và hai job image cùng din… |
| `W-0506` | M8-002 WP02G làm mới 3 khoá deb Ubuntu 24.04 sau cập nhật kho: ca-certificates .2 (bản .1 … | Bằng chứng chạy lab, không có test phần mềm trong sweep (5 tệp có tại commit): Làm mới ba khoá deb Ubuntu 24.04 sau khi kho đổi bản (ca-cert… |
| `W-0507` | M8-001 phần M8 của nối M3 → M8 (luồng m34, làm 02–03/11) đưa vào main: WP06 hồ sơ runtime … | Residual: CHƯA CHẠY pipeline GitLab; NSwag/format/build chạy trên Windows; WP09 UI retry thật, UAT chủ hệ thống, WP10 tải là gate riêng của … |
| `W-0508` | M8-002 job dotnet CI chập chờn: một hạn regex 2 s dùng chung cho mọi regex trong src (UT-C… | Residual: CHƯA CHẠY pipeline GitLab; không tái hiện được lỗi dưới tải CPU cục bộ; integration/chaos/contract đầy đủ sau vòng 2–3 (src không … |
| `W-0509` | M8-002 job publish_images đỏ do trivy: docker-cli 29.9.2-r0 trong ivr-ops-agent (2 HIGH, s… | Bằng chứng chạy lab, không có test phần mềm trong sweep (11 tệp có tại commit): Ghim docker-cli 29.9.3 cho ops-agent, làm mới sáu khoá gói v… |
| `W-0510` | M8-002 job pii_scan đỏ ngẫu nhiên trên ci-artifacts/dotnet/api-matrix/report.json: mã tổng… | Residual: CHƯA CHẠY pipeline GitLab; integration/chaos/contract đầy đủ; còn mở: thông báo test đỏ (thân phản hồi thô) vào junit XML trong ci… |
| `W-0511` | M8-002 job governance đỏ trên pipeline fdd16e73: gate-sweep.mjs báo report-id-encoding-lib… | Residual: CHƯA CHẠY pipeline GitLab; gate-sweep đầy đủ trong Linux; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0512` | M8-002 job governance đỏ trên pipeline c788cb75: lab-converter-selftest.mjs quá hạn mặc đị… | Residual: CHƯA CHẠY pipeline GitLab; chưa đo lại governance khi runner không tải; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0513` | M8-002 CI chập chờn trên pipeline <mã dài>: job dotnet Unit 1/1654 và job governance speec… | Residual: CHƯA CHẠY pipeline GitLab; FakeTimeProvider chưa có trong lock nên dùng đồng hồ tay; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0514` | M8-002 vá CVE-2026-78661 (golang.org/x/net HIGH) trong image ivr-prometheus; pre-push-scan… | Bằng chứng chạy lab, không có test phần mềm trong sweep (5 tệp có tại commit): Vá CVE golang.org/x/net trong image ivr-prometheus (go.mod, g… |
| `W-0517` | M8-002 job tay deploy_m8_61 đỏ trên 62b0e973 với chmod: : No such file or directory: biến … | Residual: Không gì gửi tới .61; deploy thật vẫn chờ cắt .61 và tạo khoá (m8.43); CHƯA CHẠY pipeline GitLab; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0518` | M8-002 WP02F D-m8-020: quay lui trước F3 hoặc receiver chết lúc R3 không có post; Lead m8.… | Bằng chứng chạy lab, không có test phần mềm trong sweep (6 tệp có tại commit): Cutover chọn rollback-reference pre tường minh, kiểm baseline… |
| `W-0519` | M8-002 WP02H: pipeline 005bc43d đỏ ở security_scan (quét Gitleaks toàn lịch sử: 2 generic-… | Bằng chứng chạy lab, không có test phần mềm trong sweep (1 tệp có tại commit): Thêm một ngoại lệ gitleaks đúng tên tệp và đúng giá trị cho h… |
| `W-0520` | M8-004 WP04B D-m8-071 (m8.63): làm nóng 3.321 phường/xã = 3.318 cụm giao hàng, mỗi phường … | Bằng chứng chạy lab, không có test phần mềm trong sweep (16 tệp có tại commit): Làm nóng 3.321 phường/xã thành 3.318 cụm giao hàng (deploy/t… |
| `W-0521` | M8-001 WP01B D-m8-069/070 (m8.71, m8.72): bộ nối M8 .61 với M3 thật .60 — bảng cấu hình có… | Bằng chứng chạy lab, không có test phần mềm trong sweep (18 tệp có tại commit): Bộ nối M8 .61 với M3 thật .60 (deploy/m8/noi-m3, compose, tr… |
| `W-0522` | M8-003 WP03B D-m8-070 (m8.65 A): lệnh diễn tập khôi phục CSDL M8 vào Postgres tạm tách riê… | Bằng chứng chạy lab, không có test phần mềm trong sweep (13 tệp có tại commit): Lệnh diễn tập khôi phục CSDL M8 vào Postgres tạm tách riêng … |
| `W-0523` | M8-002 WP02H (D-m8-055): quét trước push trên e74e2ed9 đỏ trivy ivr-ops-agent — 16 CVE HIG… | Bằng chứng chạy lab, không có test phần mềm trong sweep (2 tệp có tại commit): Thêm một dòng ops-agent-apk.lock để quét trước push hết CVE H… |
| `W-0524` | M8-001 WP01C D-m8-069/076 (m8.74 A): bộ nghiệm thu E01–E10 cho cặp M3 .60 ↔ M8 .61, bản tố… | Bằng chứng chạy lab, không có test phần mềm trong sweep (11 tệp có tại commit): Bộ nghiệm thu E01–E10 cho cặp M3 .60 với M8 .61 (deploy/m8/n… |
| `W-0525` | M8-002 WP02J D-m8-075 (m8.73 gác lại): lệnh diễn tập tắt khẩn và cảnh báo thử trên .61 — t… | Residual: CHƯA CHẠY trên .61 (cả hai cuộc diễn tập chờ lệnh Lead); lịch gọi .61 đang tắt nên bằng chứng chặn là mệnh đề nhận việc đọc từ CSD… |
| `W-0527` | M8-001 (nối M3, hỗ trợ phiên m3-4): bảng chuẩn delivery_area_short cho 3.321 phường/xã M3 … | Bằng chứng chạy lab, không có test phần mềm trong sweep (5 tệp có tại commit): Bảng chuẩn delivery_area_short cho 3.321 phường/xã M3 và công… |
| `W-0528` | M8-001 (nối M3, giảm số lần duyệt lệnh trên .61): lan-thu.sh gói các bước của deploy/m8/no… | Bằng chứng chạy lab, không có test phần mềm trong sweep (4 tệp có tại commit): lan-thu.sh gói các bước nối M3 trên .61 để giảm số lần duyệt … |
| `W-0529` | M8-001 (nối M3): hậu kiểm .61 chỉ đọc 12/11 thấy khuôn ~/m8 còn bản trước W-0521 (deploy C… | Bằng chứng chạy lab, không có test phần mềm trong sweep (5 tệp có tại commit): lan-thu.sh kiểm khuôn ~/m8 trên .61 đã có compose.yml và trie… |
| `W-0531` | M8-001 (nối M3): bước 1 phía M8 của lượt nối M3 thật thấy ca-m8.pem chỉ có thể là chính se… | Bằng chứng chạy lab, không có test phần mềm trong sweep (6 tệp có tại commit): kiem_noi_m3.py và do_loi_vao.py từ chối dùng chứng thư lá làm… |
| `W-0532` | M8-001 (nối M3): giai đoạn E 13/11 — lan-thu.sh cai-cau-hinh --chay báo worker /healthz/ k… | Bằng chứng chạy lab, không có test phần mềm trong sweep (3 tệp có tại commit): dat-cau-hinh.sh sửa bước kiểm /healthz/ của worker để miền tì… |
| `W-0533` | M8-011 (D-lead-035/036/037, phiên phụ m8): chuyển app M8 (khuôn ~/m8 của .61, project comp… | Bằng chứng chạy lab, không có test phần mềm trong sweep (14 tệp có tại commit): Chuyển app M8 từ .61 sang .99: bộ script deploy/m8/may-99 và… |
| `W-0534` | M8-001 (nối M3): bằng chứng E02 đầu-cuối 13/11 — đơn M3 363 trên .60 → M8 .61 → một lượt g… | Bằng chứng chạy lab, không có test phần mềm trong sweep (2 tệp có tại commit): Bằng chứng E02 đầu-cuối 13/11: một đơn M3 trên .60 qua M8 .61… |
| `W-0535` | M8-011 (D-lead-035/038, phiên phụ m8): pha a thật đầu tiên (chuyen.sh a --khuon 7f12ddaf, … | Bằng chứng chạy lab, không có test phần mềm trong sweep (5 tệp có tại commit): Pha a thật đầu tiên của chuyen.sh: sửa tren-61.sh, chuyen.sh … |
| `W-0536` | M8-001 (07G, m8.78): ServiceQuotaMiddleware tính hạn mức theo mọi principal quản trị trên … | Residual: CHƯA chạy bộ Integration đủ (808 ca) và CI GitLab cho bản này; hợp đồng draft.45 và phát hiện 2 của W-0526 (400 trước 401 ở lối nộ… |
| `W-0537` | M8-011 (hạ tầng CI/CD, D-m8-055): quét trước push 7f12ddaf đỏ khi mã không đổi — kho Ubunt… | Bằng chứng chạy lab, không có test phần mềm trong sweep (4 tệp có tại commit): Làm mới ba khoá gói (runtime-packages, asterisk-build-deb, op… |
| `W-0538` | M8-012 (CI, job dotnet <mã dài> của pipeline eca6670f): IT-M3-WP06-UTF8-ADMIN-REASON ca ba… | Residual: Bộ Integration đủ và CI chưa chạy; chưa push; REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0539` | M8-013 (CI, m8.88, job pii_scan <mã dài> của pipeline eca6670f): pii_scan đỏ trên artifact… | Residual: CI chưa chạy; thân <failure> không đổi (m8.61 còn mở); REAL_CUSTOMER_CALL_ALLOWED=NO |
| `W-0540` | M8-001 (nối M3): bằng chứng nghiệm thu M3 ↔ M8 trên máy chính thức .99 ngày 14/11 sau khi … | Bằng chứng chạy lab, không có test phần mềm trong sweep (9 tệp có tại commit): Bằng chứng nghiệm thu M3 với M8 trên máy chính thức .99 ngày … |
| `W-0541` | M8-003 (sao lưu): diễn tập khôi phục CSDL M8 trên máy chính thức .99 (M8-WP03B, D-m8-105, … | Bằng chứng chạy lab, không có test phần mềm trong sweep (3 tệp có tại commit): Diễn tập khôi phục CSDL M8 trên .99: biên bản JSON khớp sha25… |
| `W-0542` | M8-WP07G phần hợp đồng (m8.81, D-m8-109 Lead "81 oke"): OpenAPI ivr-order-confirmation.v1 … | Residual: M3 phải ghim lại hash một lần (báo m34); bộ kiểm đủ chạy ở quét trước push |
| `W-0543` | M8.4 (G3) đưa nhánh chú Dũng vào main (D-m8-112, m8.89): 67a67c83 + 306e0f2c (chudung/m8-1… | Residual: M3 ghim lại hash IR-06/OpenAPI/callback một lần (báo m34); bật IncludeCustomerInputAt chỉ sau khi M3 nhận trường lạ; nợ cho chú: c… |
| `W-0544` | M8.4 (G3) đưa nhánh chú Dũng chudung/m8-16112026-khung-goi-lai-8-9-13-14-20-21-chi-goi-la … | Residual: câu mô tả recall_of_task_id trong draft.47 còn ghi khung cũ, sửa ở bản nháp kế tiếp (D-m8-119); M3 phải hẹn gọi lại trong khung mớ… |
| `W-0545` | M8-002 (D-m8-121, Lead 17/11): gỡ job CI deploy_m8_61 (deploy M8 lên máy cũ 192.168.1.61) … | Residual: Lead xoá ngoài repo biến GitLab M8_DEPLOY_SSH_KEY, M8_DEPLOY_KNOWN_HOSTS, environment m8-61, thu hồi khoá gfivr_ci_m8_61; lối lui … |
| `W-0546` | M8-WP02J (G6) diễn tập tắt khẩn chạy được trên .99 (D-m8-126): lượt đầu 17/11 trên .99 dừn… | Bằng chứng chạy lab, không có test phần mềm trong sweep (3 tệp có tại commit): Diễn tập tắt khẩn chạy được trên .99: dien-tap.sh gửi đủ head… |
| `W-0547` | M8-WP07E (G3) hạn mức yêu cầu vào mẫu cấu hình (D-m8-127): .99 bật Ivr:ServiceQuota 600 yê… | Bằng chứng chạy lab, không có test phần mềm trong sweep (4 tệp có tại commit): Mẫu cấu hình api thêm hạn mức ServiceQuota 600 yêu cầu mỗi 60… |
| `W-0548` | M8-WP02G (G7) khoá gói Alpine theo kho đang phát (D-m8-129): quét trước push 17/11 hai lần… | Bằng chứng chạy lab, không có test phần mềm trong sweep (4 tệp có tại commit): Khoá gói Alpine của ba ảnh (backup-tools, postgres, observabi… |
| `W-0549` | M8-WP02G (G7) khoá gói ảnh gốc postgres:16-alpine có CVE (D-m8-133, nợ W-0548): ảnh backup… | Bằng chứng chạy lab, không có test phần mềm trong sweep (3 tệp có tại commit): Khoá krb5-libs và libxslt bản vá cho ảnh backup và postgres; … |
| `W-0550` | M8-WP05 chuẩn bị (G3) chặn gian lận cước + trần chi phí (D-m8-137 b, D-m8-138): gọi thật c… | Residual: GRANT ivr_capacity_incidents cho ivr_monitor (tệp ghim hash), chỉ mục duy nhất sự cố tạm dừng đang mở, mẫu closed-profile 120 s, s… |
| `W-0551` | M8-WP07F (vận hành/chi phí) đo cước gọi (D-m8-135) + hợp đồng draft.48 (D-m8-119): bảng iv… | Residual: M3 ghim lại draft.48 (tab "Cước gọi" ở m34); khối tính cước thật của MobiFone; chỉ mục không CONCURRENTLY |
| `W-0552` | M8-WP08A (luật gọi cấu hình được, D-m8-143…146) bộ máy luật miền thuần: bảng quy tắc when … | Residual: nối vào lịch gọi (L-04), intake (L-05), API quản trị (L-06); chưa có ánh xạ mã SIP MobiFone; intake phải chặn thiếu session_ends_a… |
| `W-0553` | M8-WP08A (luật gọi cấu hình được, D-m8-143…146) dữ liệu: migration <mã dài>_W0553CallRuleS… | Residual: DSAR xoá phone_key + retention lượt gọi/job (L-11); nối muối phone_key và SchedulerCapacity cho job luật (L-04/L-05); chưa có ánh … |
| `W-0554` | M8-WP08A (luật gọi cấu hình được, D-m8-143…146) lịch gọi dùng bộ máy luật: job engine_mode… | Residual: trần cuộc/số/ngày chỉ kiểm lúc lên lịch (vượt tối đa số đơn song song − 1) và claim không kiểm lại khung giờ của luật — Toàn quyết… |
| `W-0555` | M8-WP08A (luật gọi cấu hình được, D-m8-143…147) API quản trị bảng luật và hợp đồng draft.4… | Residual: Auth 487/487; mọi script hợp đồng PASS; đột biến verifier 36/42 + 3 sống có ca giết + 3 sống mức thấp, coder sau sửa 6/6 |
| `W-0556` | M8-WP08A (luật gọi cấu hình được, D-m8-148, m8.115 "sửa luôn") claim của job engine_mode k… | Residual: chưa chạy: bộ đủ (CI đêm), đua trên 8 claim, hiệu năng VM thật; chi phí câu claim khi nhiều job đến hạn trong khung chưa đo ở quy … |
| `W-0557` | M8 CI nhẹ (D-lead-064): pipeline không tạo khi push (chỉ web trên main và lịch), bỏ M8_AUT… | ID chỉ được nhắc, không phải claim của việc này: IT-CD-FAST-10, IT-CD-SCHEDULE-11; lý do trong acceptance-tests.json · Residual: chưa chạy G… |
| `W-0558` | M8-WP08A (luật gọi cấu hình được, D-m8-143…147, L-05) intake chế độ luật: thân task KHÔNG … | Test lịch sử đã thay thế: IT-RULEINTAKE-API-08, IT-RULEINTAKE-DB-08, UT-RULEINTAKE-10; xem acceptance-tests.json trong gói bằng chứng · ID c… |
| `W-0559` | M8-WP08A (luật gọi cấu hình được, D-m8-143…147, L-07) gọi lại thủ công trong chế độ luật: … | ID chỉ được nhắc, không phải claim của việc này: IT-RULEINTAKE-API-08, IT-RULEINTAKE-DB-08, UT-RULEINTAKE-10; lý do trong acceptance-tests.j… |
| `W-0560` | M8-WP08A (luật gọi cấu hình được, D-m8-143…147, L-05/L-07) sửa các lỗi cổng Nguy hiểm vùng… | Residual: chưa chạy: verifier độc lập và đột biến đầy đủ (cổng Nguy hiểm chấm lại), oasdiff, gitleaks, document-links.mjs, bộ đủ, thử trên .… |
| `W-0561` | M8-WP08A (luật gọi cấu hình được, D-m8-143…147, L-11, Q-204) xoá ivr_call_jobs.phone_key k… | Residual: chưa chạy: verifier độc lập và đột biến đầy đủ (cổng Nguy hiểm chấm lại), oasdiff, gitleaks, bộ đủ, thử trên .99; rủi ro ghi sẵn: … |
| `W-0562` | M8-WP08A (luật gọi cấu hình được, D-m8-143…147, L-11, Q-204) **chỉ thêm test, không đổi mã… | Residual: chưa chạy: verifier độc lập chấm lại hai lỗ hổng (cổng Nguy hiểm), bộ đủ, oasdiff, gitleaks, thử trên .99, chạy dài nhiều lần dưới… |
| `W-0563` | Nợ nhóm C đợt 1 của luồng m8 (KE_HOACH N-01, N-02, N-03 phần mã; D-lead-064 mức Thường). *… | Residual: chưa chạy: bộ đủ, oasdiff, gitleaks, verifier độc lập (mức Thường), thử trên .99/.61/.64, pytest thật (máy không cài, dùng unittes… |
| `W-0564` | Hợp đồng draft.50 (giọng theo vùng, nghe thử, kho cụm, trần cuộc/ngày) và nối 0 của 26 tuy… | ID chỉ được nhắc, không phải claim của việc này: IT-VOICE-STUB-07; lý do trong acceptance-tests.json · Residual: hash cuối đóng băng ở W-057… |
| `W-0565` | Dữ liệu giọng/nghe thử/trần: ba bảng, trigger vòng đời, chỉ mục duy nhất một sự cố tạm dừn… | Residual: chưa chạy: bộ đủ, oasdiff, gitleaks chế độ git, thử trên .99/.64, verifier (Nguy hiểm vùng 3) |
| `W-0566` | Giọng theo vùng đọc hồ sơ ACTIVE từ kho: nguồn bất biến làm mới 2 giây, cờ OPTIONS mặc địn… | Residual: chưa chạy: bộ đủ, oasdiff, gitleaks chế độ git, thử trên .99/.64, nhánh STORE bật thật trên DB và host worker; verifier (Nguy hiểm… |
| `W-0567` | API hồ sơ giọng theo vùng, 10 tuyến thật: danh mục, nháp, sửa, readiness, làm nóng, kích h… | Residual: chưa chạy: bộ đủ, oasdiff, gitleaks chế độ git, thử trên .99/.64, verifier (Nguy hiểm) |
| `W-0568` | Nghe thử giọng: yêu cầu, dựng nền ở worker từ câu cố định, phát WAV, nghe clip bank; không… | Residual: chưa chạy: bộ đủ, oasdiff, gitleaks chế độ git, thử trên .99/.64, sidecar VieNeu thật; verifier (Nguy hiểm) |
| `W-0569` | API kho cụm tên địa bàn, 8 tuyến: danh sách, tổng hợp, CSV, một cụm kèm audio, duyệt, đọc … | ID chỉ được nhắc, không phải claim của việc này: UT-CSV-06; lý do trong acceptance-tests.json · Residual: chưa chạy: bộ đủ, oasdiff, gitleak… |
| `W-0570` | Trần cuộc/ngày nhập trên màn hình: guard đọc bảng trước cấu hình, chưa có trần thì không q… | ID chỉ được nhắc, không phải claim của việc này: IT-VOICE-STUB-07; lý do trong acceptance-tests.json · Residual: chưa có luật báo động chưa … |
| `W-0572` | CDR tối giản trên .64: chín cột không số điện thoại, volume bền, trình tổng hợp đối soát (… | Bằng chứng chạy lab, không có test phần mềm trong sweep (12 tệp có tại commit): CDR tối giản trên .64: cấu hình chín cột không số điện thoại… |
| `W-0573` | Nợ nhẹ sau cổng vùng 1 (N-09): công suất theo Block, RULES_ALLOWED thiếu muối không khởi đ… | Residual: N3 (chốt cấp đơn task không recall_of_task_id) chờ Toàn m8.140; chưa chạy: bộ đủ, oasdiff, gitleaks chế độ git, thử trên .99/.64, … |
| `W-0574` | Ghim lại gói tổng đài .64 sau W-0572: components.lock.json, window.py VM_CONFIG_NAMES. | Bằng chứng chạy lab, không có test phần mềm trong sweep (6 tệp có tại commit): Ghim lại gói tổng đài .64 sau W-0572: components.lock.json và… |
| `W-0575` | Nối sau migration W-0565: ngoại lệ rolling-deploy, đếm bảng 34, tạm dừng hàng đợi đua nhau… | Residual: chưa chạy: bộ đủ, oasdiff, gitleaks chế độ git, thử trên .99/.64, verifier |
| `W-0576` | Đóng băng hợp đồng draft.50 cho khớp mã thật của W-0565..W-0570 (G-02b); hash cuối a8852a7… | Residual: oasdiff chỉ chạy được trên CI: CHƯA CHẠY; m34 ghim hash này |
| `W-0577` | Ma trận hành vi API từ 61 lên 87 thao tác (G-12b): 26 thao tác giọng/nghe thử/kho cụm/trần… | Residual: chưa chạy: bộ đủ, oasdiff, gitleaks chế độ git, thử trên .99/.64, verifier |
| `W-0578` | Thêm dấu REAL_CUSTOMER_CALL_ALLOWED=NO vào 17 README bằng chứng cũ (KE_HOACH K-04, hồ sơ p… | Việc tài liệu, không có test phần mềm (18 tài liệu có tại commit): Thêm dòng REAL_CUSTOMER_CALL_ALLOWED=NO vào 17 README bằng chứng cũ sau k… |
| `W-0579` | G-11b.1 (m8.130 B): bộ co giãn tốc độ WSOLA thuần C# tất định, tập tốc độ 0.80 đến 1.20 bư… | Residual: Toàn nghe 0.80 và 1.20 trên câu có số tiền |
| `W-0580` | G-11b.2: bank schema 3 chín cặp vùng × giọng, tập giọng được duyệt cấu hình được (Approved… | Residual: dựng 6 cặp ở .99 và Toàn nghe duyệt (W-0584) |
| `W-0581` | G-11b.3: bảng ivr_voice_clip_variants, bộ chạy nền tạo bản dẫn xuất theo tốc độ (tắt mặc đ… | Residual: mọi pod ≥ bản này trước khi bật Variants:Enabled |
| `W-0582` | G-11b.4: luồng gọi dùng bản dẫn xuất khi tốc độ khác gốc, thiếu = TTS_CLIP_NOT_RENDERED, w… | Residual: migration chạy trước bản mới ở .99 |
| `W-0583` | G-11b.5: luật tốc độ 9 mức, readiness có bản dẫn xuất (5 boolean + variants_missing), Acti… | Residual: tuyến HTTP của kích hoạt cả bộ ở draft.51 (W-0590) |
| `W-0586` | G-13.1: bảng ivr_region_provinces seed 34 tỉnh, nguồn RegionSource OPTIONS hoặc STORE, một… | Residual: bật STORE ở .99 khi Toàn nói |
| `W-0590` | G-13.5: hợp đồng draft.51 (phiên bản mới, draft.50 giữ byte), thêm 6 thao tác, nối đủ 32 t… | ID chỉ được nhắc, không phải claim của việc này: IT-VOICE-STUB-07; lý do trong acceptance-tests.json · Residual: chữ cuối ở W-0595; oasdiff … |
| `W-0591` | Ma trận hành vi API từ 87 lên 93 thao tác. | Residual: chạy lại sau W-0595 |
| `W-0592` | Nghe thử bản co giãn của cụm đã có khi Preview:Synthesis TẮT (nợ N-13). | Residual: chưa chạy: oasdiff, gitleaks chế độ git, trivy ảnh, thử trên .99/.64, nghe bằng tai |
| `W-0593` | Nợ sau cổng phần giọng: dọn bản dẫn xuất mồ côi (dữ liệu cá nhân), tốc độ cấu hình 3 số lẻ… | Residual: chưa chạy: oasdiff, gitleaks chế độ git, trivy ảnh, thử trên .99/.64, nghe bằng tai |
| `W-0594` | Nợ sau cổng phần tỉnh–vùng: nguồn dưới 34 hàng có gauge và cảnh báo, missing_limit 1..200,… | Residual: chưa chạy: oasdiff, gitleaks chế độ git, trivy ảnh, thử trên .99/.64, nghe bằng tai |
| `W-0595` | Chốt chữ hợp đồng draft.51 cho khớp mã: missing_limit tối thiểu 1, nghe thử khi tổng hợp t… | Residual: oasdiff chỉ chạy được ở CI; m34 ghim hash này |
| `W-0596` | dial_evidence cho M3-023 (bộ đếm Điều kiện gửi đơn): cột ivr_call_attempts.dial_execution_… | Residual: Cổng Nguy hiểm vòng 2 ĐẠT 28/11 (c873bbec); đã lên .99 28/11 12:48 (386cd917, D-m8-169); M3 ghim draft.52 phần code 30/11 (BP bcf8… |
| `W-0597` | Thử nội bộ (M8-WP01D, D-m8-172): IVR_INTERNAL_PILOT_ENABLED=YES cho máy sandbox M3 chạy PR… | Residual: Cổng Nguy hiểm vòng 2 ĐẠT 28/11 (b03160b7); đã lên .99 28/11 18:46 với chế độ thử TẮT (D-m8-174); bật thử cần trunk .64 (W-0598), … |
| `W-0598` | Trunk MobiFone thường trực cho tổng đài .64 (M8-TRUNK64, D-m8-172): vm_deploy.py có khối c… | Bằng chứng chạy lab, không có test phần mềm trong sweep (6 tệp có tại commit): Trunk MobiFone thường trực cho tổng đài .64 trong vm_deploy.p… |

## C. CHƯA KIỂM (chờ lượt quét mở rộng)

**Cập nhật 30/11 18:28:** 8/8 cổng mở rộng đã chạy đạt trên cùng code `b303bb5c` (mã sản phẩm như trên): `k8s-selftest.mjs --build-images`, `prerendered-speech-helm-selftest.mjs`, `service-identity-helm-selftest.mjs`, `security-scan.sh` đạt trong container Linux; `image-selftest.mjs` (2 lượt) và `tts-container-selftest.mjs --self-test` đạt trên Windows; `selftest-oasdiff.sh` đạt trong ảnh oasdiff ghim (V24). Công cụ vẫn ghi 19 dòng này là CHƯA KIỂM vì gói chung định dạng phải chụp trên một máy chạy được cả bộ (máy runner CI); Toàn đọc được ngay với bằng chứng trên.

| Work ID | Việc | Cần |
|---|---|---|
| `W-0353` | Làm nốt phần việc IVR còn lại (Origin=UNPLANNED, owner: “tiếp đi cho full luôn”) | IT-K8S-LINT-01 cần lượt gate mở rộng của collector (--extended) |
| `W-0360` | Lô L5 của kế hoạch khắc phục 25/09: vận hành, quan sát, cấu hình (Origin=UNPLANNED, owner:… | IT-IMG-BUILD-01 cần lượt gate mở rộng của collector (--extended) |
| `W-0425` | K-136 — bank lời cuối (Origin=UNPLANNED, Toàn chốt 02/10) | UT-N1-HELM-01 cần lượt gate mở rộng của collector (--extended) |
| `W-0428` | K-138 — kiểm bank tại intake (Origin=UNPLANNED, Toàn yêu cầu triển khai) | UT-N1-HELM-01 cần lượt gate mở rộng của collector (--extended) |
| `W-0442` | K-141 — Fixture image còn đủ ba lượt (Origin=UNPLANNED) | IT-IMG-E2E-05 cần lượt gate mở rộng của collector (--extended) |
| `W-0443` | K-141 — Đối chiếu cảnh báo secret lịch sử (Origin=UNPLANNED) | CT-CI-04 cần lượt gate mở rộng của collector (--extended) |
| `W-0445` | K-141 — Vá dependency CI fast-uri (Origin=UNPLANNED) | security-scan.sh cần lượt gate mở rộng của collector (--extended) |
| `W-0449` | K-126 — Loại đoạn tổng hợp rất nhỏ, giữ nguyên lời cuối (Origin=UNPLANNED) | tts-container-selftest.mjs cần lượt gate mở rộng của collector (--extended) |
| `W-0453` | K-141 — OpenSSL đã vá trong rootfs Chisel khóa (Origin=UNPLANNED) | image-selftest.mjs cần lượt gate mở rộng của collector (--extended) |
| `W-0469` | Kho clip tự bổ sung chạy với VieNeu thật; sửa profile giải mã và thứ tự đọc (Origin=UNPLAN… | tts-container-selftest.mjs cần lượt gate mở rộng của collector (--extended) |
| `W-0475` | IVR cấp mã đăng nhập cho M3 (Origin=PLANNED lot L23 kế hoạch 30/09 §10, TN-6 Toàn 09/10; T… | UT-AUTH-ISSUER-HELM-01 cần lượt gate mở rộng của collector (--extended) |
| `W-0481` | L24 — Q-204 | k8s-selftest.mjs cần lượt gate mở rộng của collector (--extended) |
| `W-0499` | M8-002 WP02G sửa CI main — chặng validate của e79fec71 đỏ 3 job (gate_sweep, image_selftes… | IT-IMG-BUILD-01 cần lượt gate mở rộng của collector (--extended) |
| `W-0501` | M8-002 WP02G security_scan xanh: miễn dương tính giả gitleaks lịch sử và bỏ theo dõi sheet… | CT-CI-04 cần lượt gate mở rộng của collector (--extended) |
| `W-0505` | M8-002 WP02G ivr-tts: nâng Python filelock 3.32.4 → 4.2.1 (CVE-2026-112940, trivy HIGH làm… | tts-container-selftest.mjs cần lượt gate mở rộng của collector (--extended) |
| `W-0515` | M8-002 job security_scan đỏ trên pipeline <mã dài> (b0c557c0): curl tải Gitleaks từ GitHub… | security-scan.sh cần lượt gate mở rộng của collector (--extended) |
| `W-0516` | M8-002 job security_scan đỏ lần hai trên dbc4765f dù W-0515 đã thử lại: link phát hành Git… | security-scan.sh cần lượt gate mở rộng của collector (--extended) |
| `W-0526` | M8-002 WP07E (G3 Bảo mật, lối vào đã có client_credentials + RS256 + 429, chưa thử trên ho… | IT-IMG-BUILD-01 cần lượt gate mở rộng của collector (--extended) |
| `W-0530` | M8-001 (hạ tầng CI/CD): trivy báo 3 CVE HIGH (CVE-2026-114146, CVE-2026-114147, CVE-2026-1… | IT-IMG-BUILD-01 cần lượt gate mở rộng của collector (--extended) |

## Cách Toàn đọc và chuyển nghiệm thu

1. Mở `docs/evidence/<Work ID>/README.md` trong repo `ginsengfood-ivr`, đọc phần thay đổi, kiểm, còn lại.
2. Đồng ý thì báo m8 danh sách Work ID; m8 đổi trạng thái sang `ACCEPTED` trong `docs/release/work-register.md`, sinh lại gate-status, commit (không tự chuyển khi Toàn chưa nói).
3. Dòng nào còn việc của M8 trong ghi chú thì giữ nguyên trạng thái, m8 mở việc mới trong `VIEC_CON_LAI.md`.
