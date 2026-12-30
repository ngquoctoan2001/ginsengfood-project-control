# M8 — Theo dõi việc còn lại

**Kế hoạch hoàn thiện M8 (23/12):** [SAN_SANG.md](SAN_SANG.md): bảng năng lực, màn hình, kết nối, gói F1–F10. Tệp này tiếp tục theo dõi việc V.

**23/12 08:43 · V76/V78 báo quà:** cờ M8 `Ivr:GiftNotice:Enabled` đã bật trên .99 (D-m8-222). Kế tiếp đề xuất: kịch bản `SCRIPT-GIFT-NOTICE` và bộ tiếng ba đoạn báo quà trên .99 (Toàn duyệt), Phúc bật cờ M3, rồi Toàn thử E08 (SAN_SANG G1).

**Đồng bộ `main` M8 ngày 19/12** · GitLab `.66` vẫn ở `785fefb8`. Bản tại máy `043b1b77` đi trước 6 commit, đã qua kiểm trước khi đẩy. QT-CHUNG-083 khóa đẩy thẳng. Chờ Nguyễn Quốc Toàn cho phép tạo nhánh trên `.66` và mở yêu cầu gộp cho AI máy chú. [Nhật ký](nhat-ky/2026-12-19.md#đồng-bộ-main-m8).

**19/12/2026** · Đã sửa [V89 và V73](ra-soat/2026-12-19-v89-v73.md) trên M3 tại máy. Cặp cần kiểm là M3 `e40199ace` và M8 `043b1b77`. Lúc 10:13 trên .99 vẫn là M3 `426add084` và M8 `785fefb8`. Chưa chạy liên thông, chưa đẩy mã hoặc triển khai. [V31, V59 và M8-080 trước đó](ra-soat/2026-12-19-v31-v59-m8-080.md) · [Nhật ký](nhat-ky/2026-12-19.md). Trần ngày 5.000 lượt và 300.000 giây. [CI đầy đủ 270](http://192.168.1.66/ssavigroup/ginsengfood-ivr/-/pipelines/270) thành công trên 785fefb8, đủ tám bước bắt buộc. Ảnh phụ lỗi ở bước cho phép lỗi. W-0663 đã sửa tại máy, chưa kiểm GitLab trên bản mới. Bước triển khai vẫn thủ công.

Luật tệp: việc **mở ở trên**, chia nhóm A (m8 làm được ngay) → B (chờ Toàn) → C (chờ người khác, việc ngoài) → D (chặn bởi việc khác), trong nhóm xếp theo ưu tiên;
việc **xong xuống cuối**, mỗi việc một dòng. Mỗi lượt phiên m8 trả lời đều nhắc tệp này và đề xuất việc kế tiếp. Mã mới lấy số kế tiếp (bỏ V49 cho khỏi lẫn V49 của m34).
Repo công khai: không ghi số điện thoại, email, mật khẩu, IP nhà mạng vào tệp này.

## Việc đã đối chiếu ngày 18/12

- C1 đến C4 đã làm. C5 đã kiểm lại, governance trên pipeline 270 đạt sau W-0658. Xem [kết quả CI](ra-soat/2026-12-18-kiem-m8-080-v62-v73.md) và [đối chiếu V39](ra-soat/2026-12-18-v39.md).
- Bản đề xuất chưa ghép. Ưu tiên rà bộ đọc hai kiểu phản hồi với Phúc, kiểm đúng cặp M3–M8 rồi kiểm ba ca mới có giữ lô. Bản nháp Giờ Vàng 3 đã có bảy dòng. Chưa gửi duyệt.
- Các mốc C1 đến C5 và phần mô tả việc dở bên dưới là ghi nhận cũ. Theo [bàn giao B7](2026-12-17_ban-giao-B7-M8.md), nhánh failed trước HangupRequest vẫn đợi bằng chứng.

## Ghi nhận cũ ngày 17/12 và đầu ngày 18/12 (D-lead-175)

Đối chiếu `main` `165c363d` (đang chạy .99) với quy tắc chú đã chốt: M8-QT-001 và QT-CHUNG-080 (chỉ gọi báo quà cho đơn biếu trả trước, câu «đã thanh toán đầy đủ» ở `GiftNoticeSpeech.cs:37`) khớp mã. GY-M8-001 tới 003 chú duyệt miệng (D-m8-214), chờ máy chú ghi Xong. Không có quy tắc chú nào mà mã còn lệch.

| Nhóm | Việc | Ai / chờ gì |
|---|---|---|
| **1. Code xong, chờ môi trường hoặc người thử** | Gọi thật: V57 bấm 1, V13 E01–E10 trên .99, V37 tải qua nhà mạng, YC-M8-002 việc 2 (số của chú, lệnh `~/m8_them_so.py` sẵn) | Giấy tên định danh đã có (V33, 29/12); còn chờ hợp đồng Viettel/VNPT (D-m8-217); hiện không có số MobiFone để thử |
| | V82 tuyến Viettel/VNPT (mã đã lên .99, chia tuyến tắt) | Đã so cước MobiFone, Viettel, VNPT 29/12; Toàn chỉ dùng hai nhà mạng (D-m8-250), chờ chọn cặp (m8.205); Viettel phải đăng ký hai gói, nếu bắt gọi bằng hai số thì sửa thêm mã (mỗi nhà mạng mới đặt được một số gọi ra); nháp hợp đồng Viettel đã soát 30/12, chờ Viettel bổ sung gói liên mạng, số được cấp và số cuộc gọi đồng thời; rồi nhà mạng gửi cấu hình; Toàn sudo .64 |
| | Báo quà V76/V77/V78: mã, bank 531 đoạn đã duyệt, chú duyệt miệng GY-M8-003 | Chuyển bank và bật cờ khi Toàn cho, gọi thật theo lịch trên |
| | V53 đối soát cước, V54 diễn tập mở theo danh sách và lùi, V26 khôi phục và tắt khẩn, V43 nghe giọng, V41 đọc V39, V11 đơn chỉ email | Toàn ngồi máy |
| | V59 giữ hàng, V73 miễn gọi, V86 nhãn màn, M8-080 cổng hợp đồng, ghim draft.54 R6 | m12, m34, Phúc |
| **2. Code còn thiếu hoặc chưa chuẩn (m8 làm ngay trên `main`, D-lead-173). C1–C4 XONG, lên .99 `d711d38d` 18/12 01:02: C1 W-0654 `6125e162`, C2 W-0655 `177aced3`, C3 W-0656 `0b388119`, C4 `0951f45a`; thêm W-0657 khoá gói. C5 pipeline đủ 238: dotnet đạt, governance đỏ ghim dòng → W-0658 `b3d7272a`; còn chạy lại pipeline đủ** | C1 `HasNoAnswerProof`: chuỗi có cuộc nghe máy mà cuộc cuối hết chuông không được tính là không nghe (tệp dở của Codex nghiệm thu, đã hỏi lead ai nhận) | m8 rà, test, commit |
| | C2 Báo quà ARI: `failed` tới trước HangupRequest, hoặc `done` rồi Destroyed cause khác 16, đang ra lỗi kỹ thuật (nợ V77) | m8 |
| | C3 Claim khung gọi lại không xét `calls_made` của dòng; câu «first matching row wins» trong hợp đồng đã sai sau W-0651 | m8; đổi băm hợp đồng thì báo m34 ghim một lần cùng R6 |
| | C4 `CLAUDE.md`, `AGENTS.md` của ivr còn ghi quy tắc 3.0 (đẩy nhánh `toan/*`, không đẩy `main`), trái D-lead-173 | m8 sửa chữ, giữ hook |
| | C5 Pipeline đủ 238 trên `d711d38d` (18/12 01:1x–02:54): dotnet đạt; governance đỏ 3 ca ghim dòng lệch sau W-0650, đã sửa W-0658 `b3d7272a` | Chạy lại pipeline đủ trên `b3d7272a` khi .63 rảnh để thấy governance xanh |
| **3. Cần chú hoặc Toàn quyết** | ~~Phiên tối Giờ Vàng gọi lại hai cuộc hay một~~ Toàn chốt một cuộc (D-lead-177), W-0659 `02e1aa6b`; còn sửa nháp Giờ Vàng 3 (thêm hai dòng sáng) khi Toàn đăng nhập | Toàn |
| | Gửi duyệt bản nháp Giờ Vàng 3 (đã sửa 21:5x, Kiểm hợp lệ) sau khi chú duyệt bốn tệp luật (m8.176) | chú, rồi Toàn |
| | V72: phiên trưa hết lượt ra «hết hạn, đối soát» (`RULES_EXHAUSTED`) hay mã riêng; CC-04, CHT-22, nghe không bấm (V69) | chú |
| | V80 cách deploy tự động mới (lượt 18:00, 03:00 đang dừng, D-lead-158) | Toàn với chú |
| | V34 pháp lý giọng VieNeu, PIA/DF-03, V27 kênh cảnh báo, V28 khoá API lịch đêm, V35 xoay bí mật, V36 sao lưu ngoài máy (gác), V44 bộ giọng (hoãn) | chú, Toàn |

## Bước kế tiếp đề xuất

- **V89 và V73** · Đã sửa tại máy. Kiểm 286/286 ca máy chủ và 127/127 ca giao diện. [Bằng chứng và điều kiện nâng cấp](ra-soat/2026-12-19-v89-v73.md). Chờ thử chéo trên đúng cặp .99, giữ tắt báo quà.
- **V31 và V59** · Đã sửa và kiểm tại máy tình huống đóng gói trong lúc khách hủy, thu hồi hàng trùng phím 1 và gửi lặp. Còn đối chiếu trên .99 với phiếu giữ, lô và bút toán M12. [Kết quả](ra-soat/2026-12-19-v31-v59-m8-080.md).
- [Điều phối 19/12](../lead/ra-soat/2026-12-19-pr.md#L25) đã bỏ lượt 20:05 của PR-M3-015. Không mở lại hoặc tính đạt.

- **V62, V73** · Giờ Vàng bản 2 đang áp dụng. Đã so bản 2 với nháp số 3 tại máy, qua 5.184 đầu vào và 18 ca biên. Chờ kiểm trên màn quản trị và thử chéo. M3 trên .99 vẫn thiếu sửa số tự khai của !80. Sáu cặp mới chỉ có 24/7 theo luật cũ 48 giờ, còn thiếu ba ca chính sách tháng 12. V59 còn chờ kiểm xử lý lô khi gọi lại và khi thu hồi trùng phím.
- **M8-080** · Bộ đọc tại máy nhận cả hai kiểu JSON, loại báo quà khỏi đường quyết định đơn. Bốn mốc .50, .52, .53, .54 và callback đều qua WARN. Chờ đúng cặp trên .99 để kiểm liên thông, giữ cờ báo quà tắt. [Bốn cảnh báo ban đầu](ra-soat/2026-12-14-m8-080-canh-bao-hop-dong.md).
- **V53 · Đối soát cước MobiFone.** Đối soát hai cuộc thử ngày 01/12: ghép mã lượt M8 với CDR Asterisk và dòng bảng kê MobiFone để xác nhận giây nghe, đơn vị tính cước và số tiền. Khi có giấy định danh thì ghi thêm tên hiện trên máy nhận. Bảng kê có số đầy đủ để ở hồ sơ nội bộ.
- **Quy tắc** · GY-M8-001 đến 003 đã có xác nhận miệng theo D-m8-214. Đối chiếu văn bản ở máy chú, không xin lại quyết định đã có. V72 và các câu chưa chốt giữ mở. [Biên bản gốc](../lead/ra-soat/2026-12-14_luat-xuong-va-goi-xac-nhan_chu-Dung.md).

**10/12, lead chốt hai việc chung** (thư `hop-thu/xong/m8-2026-12-10-dong-x01-mobifone.md`): X-01/V32 MobiFone đóng (D-lead-101, D-m8-190); V36 sao lưu ngoài máy gác tới trước chạy thật (D-lead-099). Hợp đồng M3 ↔ M8 đã một hash: M3 ghim draft.52 (`f47bac93…`, `IvrContractPinTest`, `origin/dev` `4a1424c0f`) = OpenAPI `main` M8 `39d9eb67`. Kế tiếp đề xuất không đổi: V70, V71 làm ngay; V68 sau m8.177; m8.176 mang sang chú buổi thứ 6 (11/12).

**09/12, rà quy tắc chú Dũng** ([báo cáo](ra-soat/2026-12-09-quy-tac-chu/doi-chieu.md)): M8 khớp phần thuộc M8; lệch ở giữ đơn, hằng số V62 và "chỉ gọi lại khách không nghe máy". Kế tiếp đề xuất: V70 và V71 làm ngay (không chờ ai); V68 sau khi Toàn trả lời m8.177; Toàn mang bốn câu sang chú ở buổi thứ 6 (m8.176). Tới khi chú trả lời, giữ V61 làm lịch hiệu lực và V62 chưa ACTIVE.

**07/12, sóng 1:** V52 đã xanh trên `713c6cc7` và chấm lại V39 (M8-069). V62 đã soạn nội bộ (M8-074). V55 xong 08/12 21:32: cầu ARI chạy cặp CA mới, lá tới 08/03/2027. V41 đọc V39, V57/V13 chờ Phúc lên bản và nạp tồn thử. [Kế hoạch hai sóng](SAN_SANG.md#hai-sóng-và-đường-găng).

**Rà trước release 07/12.** Hai lỗi V13 đã sửa và kiểm cặp local M3 `251df81f9` / M8 `a37485dc` đạt 4/4. E01–E10 và chữ ký trên .99 còn mở. V62 cần chốt khung gọi lại, trần +12 giờ, đơn cũ và đặc tả trước khi bật QĐ-12. V54 cần bộ ứng viên cùng SHA để kiểm lùi giữ lớp phủ. W-0621 thêm hồ sơ W-0617/W-0619. V39 sẽ nhận hồ sơ mới khi có bundle cùng SHA. [Phiếu V13](wp/V13-hai-loi-ket-qua.md) · [Biên bản rà](ra-soat/2026-12-07-m8-doi-chieu-truoc-release.md).

**05/12:** .99 đã chạy `05ff02ce` từ 04/12 21:52 (6 commit 04/12). m8.171 đưa `79210b26` (Giờ Vàng gọi lại sáng hôm sau) lên và chép đồng bộ 6 tệp máy đang cũ (`compose.yml` thiếu dòng chặn bắt đầu cuộc 120 giây, lớp phủ thử nội bộ còn trần 20/1.200). Kế tiếp: Phúc làm G-006 tồn thử và duyệt V61 ([tin nháp](ra-soat/2026-12-05-tin-phuc-ton-thu-luat-goi.md)) → V57 gọi lại bấm 1 → V13. Song song là V62.

**04/12:** [Checklist M8 trước nghiệm thu M3 và mở Viettel/VinaPhone](ra-soat/2026-12-04-m8-ra-soat-truoc-nghiem-thu-va-mo-nha-mang.md) ghi trạng thái, điều kiện đóng, đầu mối và bộ ca kiểm. Đọc [bảng chốt quyết định release](ra-soat/2026-12-04-m8-doi-chieu-quyet-dinh-release.md) và [hồ sơ Viettel/VinaPhone](wp/M8-WP06.md). Trần thực tế đã kiểm 1.000/60.000 theo D-m8-187. Còn kiểm gói trên .99, CDR, cảnh báo và chuẩn bị phân tuyến.

1. **Nhóm A 02/12:** V51 verifier W-0608 ĐẠT; quét trước push `ebe10814` PASS sau W-0611 (làm mới khoá gói); `ebe10814` đã push 12:32 (GitLab = GitHub). Còn V52: chạy tối khi máy rảnh.
2. **V54:** Mở theo danh sách, phiên bản mới cần kiểm trên .99. Toàn lập phiếu, Phúc duyệt. Gắn thẻ giờ bấm và đối chiếu cổng mở dần khi diễn tập.
3. V57 gọi lại bấm 1: sáng 04/12 M3 `.99` vẫn chỉ 5 ảnh tồn DEMO, 0 SKU thật. Phúc hoàn tất V49, m8 kiểm đúng SKU/kho rồi mới chạy ca `1` tự xác nhận.

## A. m8 làm được ngay (không chờ ai)

| # | Mã | Việc | Hạn | Ghi chú |
|---|---|---|---|---|
| 1 | V62 | Luật gọi lại Giờ Vàng theo bảng chú: giữ đơn 12 giờ (QT-CHUNG-030, D-m8-208, M3 không đổi), gọi lại trong khung 13:00–14:00, 20:00–21:00 và 08:00–09:00 sáng hôm sau, khung hết chỗ thì chuyển khung kế (QT-CHUNG-015, D-m8-209). W-0651 `87a70c1f` + `cfc0dc3f` xong, verifier ĐẠT; hợp đồng draft.54 lần sáu `597531f6…` (đã báo m34). | trước khi áp dụng | Còn: W-0650/W-0651 đã lên .99 (`165c363d`, 17/12 18:23); bản nháp Giờ Vàng bản 3 trên .99 đã sửa theo mẫu mới 17/12 21:5x (5 dòng, ba khung gọi lại, 720 phút; Kiểm hợp lệ, mô phỏng phiên 13:00 và 21:00 đúng D-m8-209), chưa gửi duyệt; chú duyệt bốn tệp luật (m8.176); phiên trưa hết lượt ra «hết hạn, đối soát» chờ V72. [Phiếu V62](wp/V62-luat-goi-gio-vang.md) |
| 2 | V78 | Báo quà: bank mới 531 đoạn (`38d9ac8e…`, manifest sau duyệt `121df5a7…`): 522 đoạn trùng từng byte bank .99, 9 đoạn báo quà mới. Toàn nghe duyệt 17/12 08:52, `CLIP_BANK_PASS`, đã chép lên .99 ở `du-lieu/bank-v78-20261217` (chỉ đọc). | khi bật cờ | Còn: chuyển .99 sang bank mới (ghim ManifestSha256 api, worker, Asterisk) cùng lúc bật cờ, sau khi chú duyệt câu báo quà. Hồ sơ: `ra-soat/2026-12-17-v78-bank/` (không vào git) |
| 3 | V76 | Báo quà: Mock 62/62 IT + 160/160 UT trên `428ddb0e`; lab Asterisk 22.10.1 thật: cúp giữa câu ra `failed`, nghe hết ra `done`, M8 ghi đúng ([biên bản](ra-soat/2026-12-17-v76-lab-ari-cup-giua-cau.md)) | trước khi mở cờ | Cần thử chéo V89 trên đúng cặp. Còn kịch bản `SCRIPT-GIFT-NOTICE` duyệt hai người thật trên .99; luồng trọn M8 lab cần bộ model VieNeu đã kiểm trên máy Toàn |
| 4 | V77 | Báo quà: verifier độc lập. Vòng 1 (`428ddb0e`) CẦN SỬA hai lỗi; W-0650 `10a4f06b` + `b8cc9486`: cờ tắt ở worker dừng cuộc đã xếp hàng (IT-GIFT-CALL-12), test ARI giữ `PlayedToEnd` (UT-AST-GIFT-PLAYED-01/02). Vòng 2 ĐẠT phần logic, ba việc nhỏ đã sửa. | trước khi bật cờ | Đã duyệt miệng theo D-m8-214. Chờ V89, bộ âm V78 và điều kiện bật cờ đồng bộ. W-0655 xử lý nghe hết rồi cúp. Nhánh failed trước HangupRequest cần mẫu thực tế theo B7. |
| 5 | V90 | F5 23/12 · Báo động đơn hết hạn: đơn đã huỷ vẫn báo «cần gọi lại… giữ hàng giữ tiền» (`GF9GSVCAS8GJ8PXQ82HM`, `GFS5TSSTEN9J6JW2CXSQ`); câu đầu khối còn theo luật cũ «giữ 24 giờ và tổng đài tự gọi lại» | trước khi giao người khác xem màn | Đã sửa BP `a0df72fbd` (nằm trong nhánh hẹp `toan/m8-f3-tong-dai` `47804c97d`). Chưa đẩy, chưa lên .99 |
| 6 | V91 | F5 23/12 · Cài đặt Giờ Vàng không ghi lịch gọi lại chỉ áp đơn theo luật cũ | cùng F7 | m34 đã sửa chữ, commit BP `ca54c06f9` (F7, yêu cầu gộp riêng). Chưa đẩy |
| 7 | V92, V94, V95, V96 | F5 23/12 · Đơn thu tiền khi giao vẫn hiện câu về thanh toán thành công; số giám sát không có đơn vị; thời gian tới kết quả hiện giây thô; cụm tên địa bàn mở đầu bằng dấu phẩy | theo chuyến lên .99 kế tiếp | Đã sửa BP `484e48568`, nằm trong nhánh hẹp `toan/m8-f3-tong-dai` `47804c97d` (503 bài giao diện IVR đạt, lint sạch). Chưa đẩy, chưa lên .99, chưa xem trên màn |

## B. Chờ Toàn (một lời hoặc một buổi của Toàn)

| # | Mã | Việc | Toàn cần làm | Hạn | Ghi chú |
|---|---|---|---|---|---|
| 1 | V54 | Diễn tập `prod` mở theo danh sách và lùi về pilot giữ giờ bấm | Toàn lập phiếu, Phúc duyệt (D-m8-186) | CHỜ KIỂM .99, mã cổng và hồ sơ đã có. Còn cấu hình riêng, cặp M3–M8 và duyệt kịch bản | [REL-01](ra-soat/2026-12-04-m8-doi-chieu-quyet-dinh-release.md#các-việc-phát-hành-vẫn-mở) |
| 2 | V26 | Diễn tập khôi phục DB trên schema hiện hành + tắt khẩn trên bản mới; duyệt RPO/RTO | buổi ngồi máy | 05/12 | DB cô lập diễn tập 03/12 đạt RTO 11,8 giây. Còn tắt khẩn trên bản hiện hành và duyệt RPO/RTO. Xem C05/C10 trong checklist 04/12 |
| 3 | V53 | Đối soát 2 cuộc thật 01/12: M8 ↔ CDR .64 đã khớp 17/12 (2/2 mã kênh, ANSWERED; billsec 23 và 27 giây, M8 đo 23,5 và 27,2, tính cước 6+1 ra 24 và 28; lệch 1 giây do Asterisk cắt phần lẻ, trong dung sai). [Kết quả](ra-soat/2026-12-17-v53-cdr/) không vào git | Toàn điền [phiếu so](ra-soat/2026-12-17-v53-cdr/phieu-so-bang-ke-mobifone.md) (không vào git) hai dòng bảng kê MobiFone ngày 01/12 (khoảng 15:57 và 16:15): giây tính cước phải là 23–24 và 27–28, số tiền theo đơn giá MobiFone | khi có bảng kê | Phần cần sudo đã chạy 17/12 (Toàn). Tệp CDR trên .64 ở `~/m8-v53/` |
| 4 | V43 | Nghe tốc độ đọc trên màn M3, chọn tốc độ từng vùng, kích hoạt hồ sơ giọng | buổi ngồi máy | 05/12 | Hướng dẫn bên dưới |
| 5 | V41 | Đọc danh sách nghiệm thu V39: 2 dòng ĐẠT trước, rồi 240 dòng XEM | đọc, báo m8 dòng nào nhận | sau bộ đủ | [V39 trên `713c6cc7`](wp/V39-danh-sach-nghiem-thu.md); 2 hồ sơ luật còn thiếu bằng chứng |
| 6 | V27 | Kênh cảnh báo email cho Phúc theo Q4, Toàn trực ca | chốt đường SMTP/Alertmanager và ca nhận mail | trước mở lô | .99 chưa có Alertmanager hoạt động. C09 trong checklist 04/12 |
| 7 | V28 | Lịch kiểm tự động hằng đêm | cấp khoá GitLab quyền `api` | 05/12 | X-08 |
| 8 | V11 | Phần còn lại của lượt 2 đơn thử: đơn khách chỉ có email (không sang M8, vào thẳng hàng chờ nhân viên) | đặt 1 đơn chỉ email | 05/12 | Đơn số thử đã xong 01/12 |
| 9 | V58 | Kết thúc đợt thử nội bộ: Phúc gỡ OTP 50/ngày + dòng số thử; m8 bật lại ngắt quay số nếu dừng thường trực | báo "xong đợt thử" | khi xong đợt | Hiện thường trực theo D-m8-183 |
| 10 | V44 | Bộ giọng 9 cặp để đổi giọng giữa vùng | trả lời m8.166 | khi cần | Đề xuất B: hoãn |
| 11 | m8.176 | Trình chú bốn tệp luật, tiêu chí miễn gọi và mẫu báo huỷ theo lý do. Các ý lịch Giờ Vàng, gọi lại và báo quà theo D-m8-194. | Toàn đã đồng ý trình theo D-m8-197 | trước áp dụng luật | Chờ chú duyệt, giữ luật và cờ đang áp dụng. |
| 12 | m8.177 | Tham số V62 đổi được từ màn Luật gọi (V68). | Toàn đã chốt A theo D-m8-194 | — | Phần M8 đã có từ `b1d4faf4`. |
| 13 | M8-080 | Kiểm báo quà và kết quả thường trên cặp .99 | M8 / Phúc | Khi có đúng cặp bản | Đã qua WARN và thử HTTP tại máy. Chờ M3 `205e3c4bd` và M8 `043b1b77` trên .99. |

## C. Chờ người khác, việc ngoài

| # | Mã | Việc | Ai | Hạn | Trạng thái |
|---|---|---|---|---|---|
| 1 | V82 | Gọi qua nhiều nhà mạng (MobiFone, Viettel, VNPT), ký 1/2/3 nhà mạng đều chạy: bảng đầu số, chọn tuyến (mạng chưa có tuyến vẫn gọi qua tuyến rẻ nhất), màn "Nhà mạng" M3 (cả kết nối), .64 tới 3 nhà mạng đấu bằng một lệnh, lưu cước + đối chiếu bill + so phương án | phiên m8 tại máy Toàn (ngoại lệ D-lead-116, D-m8-202): NM1 `4f47add7`, NM3 `af9cfe50` + `e0c5792a`, NM2 `7ea280c4` + vòng 2 `19385ab0`: verifier ĐẠT, đã push .66 `4c8be7de` 15/12; NM5/NM6 (nợ lõi, đối chiếu CDR) `d47f752d`…`4b55fa43` verifier ĐẠT, push .66 ([phiếu](wp/V82-NM5.md)); **đã deploy .99 16/12** (`4b55fa43`, khoá nhà mạng đã tạo, chia tuyến tắt), m34 thử phần chỉ đọc màn Nhà mạng trên .99 đạt 16/12, thử ghi chờ chú duyệt luật; W-0643 `8b519376` chỉ giữ đầu số MobiFone, VinaPhone, Viettel (Toàn chốt 16/12, D-m8-204; .99 đã gỡ 8 đầu số trên màn), hợp đồng draft.54 sửa tại chỗ, sha cuối sau W-0644 `a229787e…` đã gửi m34 ghim; việc của Toàn: [V82-viec-cua-Toan.md](wp/V82-viec-cua-Toan.md); NM4 màn M3 phiên m34 làm (D-m34-187, [phiếu](wp/V82-NM4.md)); sửa hợp đồng draft.54 hay push V82 thì nhắn m34; Toàn: luật trình chú, đầu số/cổng/báo giá từ nhà mạng, hợp đồng, sudo .64 | trước khi bật tuyến Viettel/VNPT | D-m8-199, D-m8-201. Kế hoạch: [wp/NHIEU-NHA-MANG.md](wp/NHIEU-NHA-MANG.md). Chọn ký nhà mạng nào: Toàn so báo giá và số đơn thật theo mạng rồi trình chú (phí duy trì) **Khi push V82: ghi một dòng nhật ký m8 "đã push V82"** — mở khoá việc bỏ eSIM của AI máy chú (YC-TOAN-008, nhánh `chudung/m8-…`, sửa `readiness-board.md`, `gate-status.mjs`, `values-prod.yaml`; m8 không tự sửa) |
| 2 | V60 | Luật nghiệp vụ M8 trong `docs/quy-tac/` của ivr (4 tệp) | chú Dũng duyệt (D-lead-069) | khi chú đọc | Toàn chốt 3 câu 03/12 (D-m8-185, W-0619 `ef2ee1cf`): COD bấm 0 trong hạn thì huỷ, đơn online đã thanh toán theo IVR-17; khung 08–09, 13–14, 20–21; người duyệt thứ hai cho mở khách thật chuyển sang Phúc theo D-m8-186. Hồ sơ luật nghiệp vụ chờ chú Dũng duyệt theo D-lead-069 |
| 3 | V13 | Chạy lại bộ tình huống nối M3 → M8 (E01–E10, bấm 1/0), Toàn + M3 ký phiếu bậc 90 | Phúc lên bản M3 (m34 V49 ảnh tồn kho + `01fbf078b`), rồi m8 chạy | 05/12 | Hai lỗi đạt kiểm cặp local 4/4. Bản .99 và tồn thử còn chờ. [Phiếu V13](wp/V13-hai-loi-ket-qua.md). |
| 4 | V34 | Pháp lý giọng đọc VieNeu | chú Dũng ký | trước bật thật | CHỜ (X-03) |
| 5 | V35 | Xoay token Sheet 6 repo, đổi mật khẩu sudo đã lộ, chỗ giữ khoá CA tổng đài | phiên lead, Toàn | 05/12 | CHƯA LÀM (X-05) |
| 6 | V36 | Sao lưu ra ngoài máy (.99 hiện chỉ tự sao lưu trên chính nó) | Anh Tuấn, Toàn | — | GÁC tới trước chạy thật (D-lead-099, D-m8-190); sao lưu đêm trên .99 và khôi phục thử giữ như cũ |
| 7 | V31 | Khách tự hủy, bảng Điều kiện gửi đơn và nghiệm thu trên .99 | M3 / Phúc | Khi có đúng cặp bản | Đã sửa M3 `496f9ac74` và kiểm tại máy. Chờ kiểm trên .99. |
| 8 | V56 | Ghi ngoại lệ nhiều container của M8 vào `MODULE_DEPLOY_CONTRACT.md` | phiên lead | không gấp | CHỜ (`hop-thu/lead-2026-12-01-m8-ngoai-le-nhieu-container.md`) |
| 10 | V59 | Đối chiếu hạn xác nhận, giữ và nhả từng lô khi gọi lại, thu hồi, bấm 1, gửi lặp và nhân viên xử lý | M12, M3 / Phúc, M8 | Khi có đúng cặp bản | Đã sửa M3 `8552bf61b`. Chờ kiểm đến sổ M12. Không dùng tiêu chí cũ giữ hơn 48 giờ. |
| 11 | V72 | Chú chốt: CC-04, CHT-22/CC-05, CHT-01 (biếu), "nghe không bấm", gắn định nghĩa "New" vào luật gọi, nút START-OFF (M9-QT-034) có dừng gọi lại IVR không, chốt Xong GY-M8-001/002, 455 phường/xã và lời thoại ba miền | chú Dũng (qua Toàn, m8.176) | buổi thứ 6 | CHỜ; [báo cáo rà 09/12](ra-soat/2026-12-09-quy-tac-chu/doi-chieu.md) |
| 12 | V73 | M3/M4/M12 cùng kiểm miễn gọi theo QĐ-13 A, GIFT_ONLINE, tin báo hủy, hiệu lực M3-QT-036, thu hồi trùng lúc bấm 1 và trần giữ hàng. Thêm ca số tự khai, bốn lượt khác kết quả, địa chỉ cũ, chuông duyệt và xác minh số. | m34, Phúc, Tài, m12 | trước khi bật luật tương ứng | [Điều kiện tái hiện và nhánh cần ghép](ra-soat/2026-12-14-quy-tac-tu-12-12.md). |
| 13 | V86 | Nhãn M3 trên các màn IVR .99 (m34 thử 16/12): «Môi trường gọi thật» cho `PRODUCTION_REAL` (`IvrAdminShared.tsx:36`), «Đang gọi khách» cho tuyến ACTIVE khi bộ chọn tuyến tắt (`ivrCarrierModel.ts:14`), «Mất kết nối» cho `DIAL_KILL_SWITCH` bật (`IvrConfigurationScreen.tsx:50`), «Tình trạng SIM» và mã `SIM-*` không có tên hiển thị (`IvrChannelsScreen.tsx:51,55`), «Mất mẫu đo» cho ba mục chưa từng cấu hình (BACKUP, DELETION_LEDGER, CA_RECOVERY; `ivrOperationsModel.ts:36-51`); cấu hình .99 `app.ivr-admin.environment=lab` nên màn Cấu hình đọc hàng cờ seed thay vì `pilot`, `app.ivr-producer.execution-mode=MOCK` (`deploy/m34/compose.m8-that.quan-tri.yml:29,47`) | m34 / Phúc | trước khi cho người khác xem màn | m34 đã sửa nhãn 1, 2, 4, 5 và environment lab → pilot ở BP `8bb1eec38` (chưa đẩy, chưa lên .99, D-m34-189). `execution-mode=MOCK` giữ nguyên: đúng thiết kế thử nội bộ (`mock-lab-v4`); đổi thì M8 từ chối nhận đơn vì .99 không có `gh-247-prod-v4` đã ký. Mục «Mất mẫu đo» chuyển sang M8 (V83, xong 16/12); m34 chiếu trường `reason` ở BP `054616846`, `417a58bff` (dev .66, chưa lên .99). Không đổi mã kênh (khoá lịch sử). Báo cáo trống từ 01/12 là đúng: thử nội bộ chỉ đổ chuông số trong danh sách duyệt, ETL vẫn chạy 5 phút một lần |
| 14 | V89 | Đã sửa tại máy. Kiểm thanh toán, gửi lặp và phiên bản phản hồi | M3 và M8 thử chéo với Tài | Trước khi mở báo quà | [Biên bản](ra-soat/2026-12-19-v89-v73.md) |

## D. Chặn bởi việc khác

| Mã | Việc | Chờ | Ghi chú |
|---|---|---|---|
| V57 | Gọi lại số thử MobiFone đầu, bấm 1 (kỳ vọng M3 tự xác nhận; cũng là cuộc đầu đi qua Local `ra-nha-mang`) | m34 V49 (Phúc: tồn kho thật cho 19 sản phẩm trên .99, hạn 03/12) | Toàn 02/12 15:27: "xong hết rồi gọi lại luôn". 04/12 kiểm lại: M3 `.99` là `251c6abe8`, 5 dòng ảnh tồn DEMO, 0 SKU thật. Đơn 611 giữ 1 sản phẩm nhưng thiếu ảnh tồn đúng SKU/kho/thị trường, vẫn chờ nhân viên. M8 `.99` là `d64f1b08`, pilot sẵn sàng; chưa có cuộc mới sau triển khai. Phúc đồng bộ tồn và chỉ đúng SKU/kho thử, m8 đọc lại rồi báo Toàn đặt đơn |
| V37 | Đo tải qua nhà mạng | Quy mô, nhà mạng, trần thực còn lại trong ngày | [40 tổ hợp giới hạn](ra-soat/2026-12-19-kiem-tiep.md) đã tính tại máy. Bài cũ 5.000 đơn dùng 5.350 lượt, vượt trần ngày. Chưa thử tải thật. |
| V38 | Lên chạy thật, gọi khách thật | V54, V51, V42, V34, PIA | Toàn quyết riêng `REAL_CUSTOMER_CALL_ALLOWED` |
| V69 | Xác nhận trường hợp nghe không bấm hoặc bấm sai theo QT-CHUNG-015 | V72, chú trả lời m8.176 câu 3 | Mẫu V62 từ 12/12 đã cho gọi lại hai nhóm này theo D-m8-194 khi còn giờ và lượt. Chờ chú xác nhận trước khi áp dụng. |

## Hướng dẫn việc mở

**V89 · Kiểm lại báo quà với M3.** Đối chiếu lúc xếp hàng và lúc phát lệnh sau hoàn tiền. Thử gửi lặp nguyên nội dung, đổi hồ sơ người gửi, phiên bản IVR không khớp, phản hồi đúng đến muộn. Kiểm cờ tắt không sinh tác vụ. [Cách tái hiện và tiêu chí](ra-soat/2026-12-19-kiem-tiep.md).

**V57 · Gọi lại số thử bấm 1.** Toàn nhắn người giữ máy "nghe máy bấm phím 1", rồi đặt đơn COD bằng số đó trên ginsengfood.vn. m8 theo dõi: task → cuộc gọi → `IVR_CONFIRMED` → kết quả M3 (hiện còn `REVIEW_REQUIRED` cho tới khi Phúc lên bản, xem V13). Dừng khẩn: `~/v17_ngat.py bat` trên .99.

**V54 · Đường `prod`.** Có mã callback và cờ từ W-0612, hồ sơ Compose từ W-0613. Bản ứng viên mới chặn mở ngoài danh sách, lấy trần `GLOBAL` và giữ giờ bấm khi quay lui. Dùng [runbook 02F .99](../../../ginsengfood-ivr/deploy/m8/noi-m3/bat-prod.md), đọc lại quyền, trần và lớp phủ trước ca.

**V50 · Lên .99 (đã xong 02/12, giữ để lần sau).** Pipeline rút gọn → `deploy_m8_99` (`trien-khai.sh` sao lưu, migrate, kiểm sức khoẻ, tự lùi). Sau đó trên `/data/ginsengfood-ivr` tạo `LOP_PHU` liệt kê `noi-m3/compose.thu-noi-bo.yml` và `noi-m3/compose.luot-thu.yml` (hướng dẫn `deploy/m8/README.md` §3). Kiểm: api/worker/phrase-tts có lớp phủ, lịch BẬT, ngắt quay số giữ trạng thái cũ.

**V26 · Diễn tập khôi phục + tắt khẩn.** Toàn chạy công cụ `deploy/backup/dien-tap/` theo `deploy/backup/README.md` trên bản sao lưu đêm mới nhất, ghi RTO; tắt khẩn thử lại (mục 12 hướng dẫn .99); ghi kết quả vào `SAN_SANG.md` (sao lưu và khôi phục), trình RPO/RTO.

**V53 · Đối soát CDR.** Trên .64 với sudo: `cdr_tong_hop.py` (mặc định chạy thử, không in số) cho ngày 01/12, so với 2 cuộc trong DB M8 (giờ quay, giờ nghe, thời lượng).

**V43 · Nghe tốc độ, kích hoạt hồ sơ giọng (màn M3).** Quản trị IVR → Giọng đọc → nghe thử cụm tên địa bàn mỗi vùng ở 0,80 / 1,00 / 1,20 → chọn tốc độ (khuyến nghị 0,90–1,10) → Tạo bản nháp → Kiểm sẵn sàng (worker tự sinh bản dẫn xuất, vài phút) → Kích hoạt cả bộ (ghi lý do). Lùi: Quay lại hồ sơ trước, hoặc m8 đặt cờ `OPTIONS` (sao lưu `cau-hinh-20261130T113402Z-Fc0Z`).

**V41 · Đọc V39.** Đọc `docs/evidence/<Work ID>/README.md` theo nhóm A rồi B; báo m8 các Work ID đồng ý → m8 đổi sang `ACCEPTED`, sinh lại gate-status, commit.

**V27 · Kênh cảnh báo.** Đã chốt email cho Phúc. M8 + vận hành cấu hình luồng SMTP/Alertmanager được cấp, gắn đúng nguồn metric và xác nhận một cảnh báo thử đến hộp thư, có ACK và RESOLVED.

**V42 · Chặn số ở tổng đài (đã xong 03/12; ghi để tra).** M8 gọi `PJSIP/<đường dây>/<số>` thẳng qua ARI nên bảng quay số Asterisk không dùng. A: gọi qua `Local/<số>@ra-nha-mang`, bối cảnh chỉ cho di động trong nước (sửa mã gọi, Nguy hiểm, ~1 ngày). B: giữ như hiện tại cho thử nội bộ. Đề xuất: A trước gọi khách thật.

**V28 · Lịch đêm.** Toàn cấp khoá GitLab quyền `api`; m8 chạy `tao-lich-dem.sh` tạo lịch 03:30, kiểm lượt đầu.

**V11 · Bằng chứng liên hệ.** QĐ-24 A từ 11/12. Tách số tự khai hợp lệ (có thể gọi, không đủ để miễn) với ca chỉ có bằng chứng email mà không có bằng chứng thoại (COD chuyển nhân viên khi đủ điều kiện). Khách vãng lai chưa nhập số có thể phải bổ sung. Đã kiểm tại dịch vụ, chờ thử trên giao diện đúng bản.

**V58 · Kết thúc đợt thử.** Toàn báo xong → Phúc gỡ `compose.otp-gioi-han-thu.yml` + dòng `OTP_TEST_PHONES`; m8 bật lại ngắt quay số (`~/v17_ngat.py bat`) hoặc giữ thường trực tuỳ Toàn.

**V44 · Bộ giọng 9 cặp (m8.166).** A: dựng ~1.500 clip bằng VieNeu chế độ dựng bộ, Toàn nghe ký đúng dấu băm, đổi ghim api + worker + bộ nhận âm thanh (~1 ngày máy + 1–2 giờ nghe). B: hoãn, vẫn đổi được tốc độ và tỉnh–vùng (V43). Đề xuất B.

**V13 · Bộ tình huống nối M3.** Sau khi Phúc lên bản có ảnh tồn kho (m34 V49) + `01fbf078b`: chạy lại E01, E02, E03, E04, E05, E06-A/B, E10, không nghe, sai phím, gọi lại thủ công, bấm 1 (kỳ vọng M3 `CONFIRMED` đúng một lần), bấm 0 theo `wp/K99-E99-tren-99.md`; Toàn + M3 ký `wp/huong-dan-bac-90-noi-m3.md` §4.

**V32 · MobiFone (XONG 10/12).** MobiFone đã xác nhận 400 cuộc đồng thời/10 giây/1 IP (D-m8-106, nhắc lại D-lead-101); X-01 đóng, không hỏi lại (D-m8-190). Đối soát cước thật vẫn nằm ở V53 (CDR).

**V35, V36, V34, V33, V56:** người nêu ở bảng C gỡ; m8 chỉ ghi khi có bằng chứng.


## XONG (mỗi việc một dòng, mới nhất ở trên)

| Mã | Việc | Xong | Bằng chứng |
|---|---|---|---|
| V33 | Giấy chứng nhận tên định danh SSAVIGROUP | 29/12 | Toàn báo giấy đã về (29/12). Phiên chưa xem bản giấy |
| V93 | F5 23/12 · Tên có chữ SIM trên màn: không sửa mã. Kênh đã có tên dễ đọc (V86), mã kênh giữ làm khoá lịch sử lượt gọi và cước; `SIM_GATEWAY` là giá trị cấu hình M8 | 23/12 | `IvrChannelsScreen.tsx` |
| V87 | Hai bài kiểm Unicode báo quà W-0649 | 19/12 đối chiếu | Sửa tại `99fbbcb1`, đã có trong `785fefb8`. [Pipeline đầy đủ 270](ra-soat/2026-12-18-kiem-m8-080-v62-v73.md) qua bước dotnet. Không dùng thay cho CI của bản mới. |
| V83 | Bốn mục đo đường .64 trên màn Giám sát .99 (ARI, MEDIA_RECEIVER, MEDIA_PENDING, CERT_VM) mất mẫu từ 08/12 | 16/12 | W-0645 `f1395332` ghi lý do từng mục UNKNOWN (12 mã, `NOT_CONFIGURED` cho BACKUP, DELETION_LEDGER, CA_RECOVERY), lên .99 `8be42a07` qua pipeline 157 (D-m8-205). Log ra `TLS_CERT_INVALID`: `l34-input/ari-tls` của ops-agent còn cặp CA 15/10, cầu ARI đã đổi cặp mới ở V55 (08/12). Đã sao lưu bộ cũ và chép bộ `du-lieu/ari/tls` vào; bốn mục OK từ 22:05:57. Không đổi .64 |
| V84 | Cảnh báo chứng chỉ client đường ARI (CERT_APP) còn 27,8 ngày | 16/12 | Không cần cấp lại: cảnh báo đọc chứng chỉ cũ trong `l34-input`, cầu ARI đã chạy chứng chỉ V55 hạn 08/03/2027. Sau khi chép bộ mới (V83) CERT_APP và CERT_VM còn khoảng 81,7 ngày. Lần cấp lại tới (trước 08/03/2027, cảnh báo tự bật dưới 30 ngày) phải chép cả `du-lieu/ari/tls` lẫn `du-lieu/l34-input/ari-tls` |
| V85 | Chữ chi tiết màn Cấu hình M8 và ánh xạ môi trường cờ khi thử nội bộ | 16/12 | W-0646 `88ef5438` (+ `66521921`): DIAL_KILL_SWITCH có `detail_vi`, ORDER_CORE nói rõ worker gửi kết quả về M3, `PRODUCTION_REAL` + thử nội bộ đọc cờ `pilot`; lên .99 `8be42a07` qua pipeline 157 |
| V81 | Kiểm mẫu «Giờ Vàng: gọi lại sáng hôm sau» trên đúng cặp .99 (M3 `d3281138`, M8 `4b55fa43`): tạo từ mẫu, đọc mặc định, mô phỏng các mốc biên, sửa một tham số, lưu, mở lại | 16/12 | Chrome, tài khoản Toàn. Bản nháp Giờ Vàng bản 3 (13:54:07). Mặc định: khung 08:00–22:08, nghỉ 60 giây, gọi lại 1–3 lần trong 09:00–09:15 từ ngày thứ 1, tối đa 4 cuộc, 3 cuộc/ngày, tầm xa 1560, ngừng sau hết phiên 720, cuộc đầu chậm nhất 60, V62 bật. Mô phỏng (đơn 16/12 20:30, mọi cuộc không nghe): hết phiên 21:00 → chỉ cuộc đầu (HORIZON_REACHED); 21:01 → thêm 09:00; 21:15 → 09:00, 09:01:30, 09:03 rồi RULES_EXHAUSTED. Mốc 09:15: cuộc dài 390 giây thì cuộc thứ ba rơi đúng 09:15:00, không gọi; 389 giây gọi lúc 09:14:58. Mốc 60 phút: đơn 07:00 gọi 08:00; đơn 06:59:59 không gọi (WINDOW_EXPIRED). Sửa ngừng sau hết phiên 720 → 780, lưu, mở lại thấy 780, hết phiên 21:00 có đủ ba cuộc gọi lại; trả về 720, lưu, «Kiểm bảng luật» không lỗi. Dừng ở bản nháp; đang dùng vẫn 24/7 bản 3 và Giờ Vàng bản 2. Gửi duyệt và áp dụng đi theo V62 (chú duyệt) và V77 |
| V61 | Khung giờ gọi mới trên .99: 24/7 bản 3 và Giờ Vàng bản 2 (ba khung 08:00–09:00, 13:00–14:00, 20:00–21:00 cả tuần, tầm xa 720 phút; khớp QT-CHUNG-015 của chú, D-m8-185) | 16/12 | Quản trị IVR → Luật gọi trên ginsengfood.vn: duyệt 13:36:08 và 13:37:18 bằng tài khoản Phúc IT do Toàn đăng nhập, m8 bấm theo lời Toàn (lý do duyệt ghi «lead thao tác thay»), Phúc không tự bấm; Toàn áp dụng 13:38:59 và 13:39:28. Thẻ Đang dùng: 24/7 bản 3 (3 cuộc, 720 phút), Giờ Vàng bản 2 (2 cuộc, 720 phút); 24/7 bản 2 và Giờ Vàng bản 1 tự ngừng. Gọi lại sáng hôm sau (V62) vẫn tắt |
| V79 | Bộ sinh hồ sơ `gate-status.mjs` tự tính nấc từ sổ và ghi được nấc 1 khi đủ điều kiện, không tự ACCEPTED (m8.170, D-m8-195) | 12/12 | ivr `ab03ef78` (W-0632); selftest 13/13, đột biến 13/13; với sổ hiện tại tính ra nấc 0: 46/54 prompt đã lên kế hoạch xong (41 ACCEPTED có gói bằng chứng, 5 CANCELLED), 8 chưa: P4-5, P4-6 (DEFERRED_TARGET), P5-3 (TESTS_PASS), P8-1, P8-2, P9-1, P9-2, P10-5 (BLOCKED_EXTERNAL) |
| V80 | Lệnh deploy tự động ivr cho tác vụ 18:00 và 03:00 (D-lead-106, D-m8-196) | 12/12 | ivr `e6434b7e` (W-0631): 56 test đạt, `--chi-kiem` chạy thật; CHƯA CHẠY thật quét, push, Ruby trên .66, bấm deploy (lượt 18:00 chạy lần đầu) |
| V68 | Luật Giờ Vàng gọi lại sáng hôm sau đọc từ bản luật, cấu hình được trên màn Luật gọi, mẫu mặc định theo chú, API `call-rule-templates` | 12/12 | ivr `b1d4faf4` (W-0630), D-m8-194; unit 761, hợp đồng 59, tích hợp 365 + 88 + 269, đột biến 6 nhóm; CHƯA CHẠY verifier độc lập, ma trận API đủ; màn M3 do m34 |
| V75 | Báo quà: đổi câu đọc theo yêu cầu của chú, chốt chỉ nhận đơn trả trước (`GIFT_NOTICE_REQUIRES_PREPAID`), sửa luật, test, hợp đồng draft.53 tại chỗ | 12/12 | D-m8-193; ivr `2d3d2df2` (W-0627); test: unit 2.435 và 1.144, hợp đồng 38, tích hợp 294 đạt, `CONTRACT_FREEZE=PASS`; m34 đã được báo đổi ghim hash |
| V71 | Sửa dòng 11 `docs/chudung/2026-11-16-khung-goi-lai-moi.md`: bấm sai không mang `customer_input_at` | 12/12 | ivr `0c7d7311`; đối chiếu `CallbackOutboxSnapshotFactory.cs` |
| V70 | Dự thảo bảng mã kết quả/lý do M8 → câu báo khách để chú duyệt mẫu câu | 12/12 | ivr `0c7d7311`, [bảng](../../../ginsengfood-ivr/docs/chudung/2026-12-12-bang-ma-ket-qua-cau-bao-khach.md): 14 dòng, 3 câu hỏi cho chú; chưa chạy thử trên màn thật |
| V32 | MobiFone xác nhận kênh đồng thời (X-01) | 10/12 | MobiFone xác nhận 400 cuộc/10 giây/1 IP, ghi từ D-m8-106 (14/11); Toàn nhắc lại 10/12 (D-lead-101); đóng theo D-m8-190, thư `hop-thu/xong/m8-2026-12-10-dong-x01-mobifone.md`. Cước 6+1 đối soát ở V53, chặn quốc tế đã làm ở V42 |
| V74 | Rà quy tắc chú Dũng trong `quan-ly-he-thong` liên quan M8 (lệnh Toàn 09/12) | 09/12 | [Báo cáo](ra-soat/2026-12-09-quy-tac-chu/doi-chieu.md): 8 scout chỉ-đọc, kho chú `ffaae5e`, ivr `39d9eb67`; 20 dòng đối chiếu, 5 chỗ lệch hoặc chờ chú. Sinh V68–V73 và m8.176–177 |
| V67 | Script ký lá ARI vào `deploy/telephony-link/` của ivr, cho lần thay lá trước 08/03/2027 | 08/12 22:3x | W-0623 `ba2014d8` + `95f604fb`, M8-079; unittest 10 đạt / 3 bỏ qua, đột biến 3/3 đỏ. Thêm `39d9eb67` (kho Ubuntu đổi `linux-libc-dev` 6.8.0-151 → 155, quét trước push bắt). Quét trước push đạt (bỏ dựng image), gitleaks 0; đã đẩy .66 + GitHub `53d02e53..39d9eb67` 08/12 22:5x. Ảnh Asterisk dựng lại trên máy (không cache) + trivy đạt; CI .66 xem sáng 09/12. |
| V55 | Bảo mật phía M8: cặp CA ARI mới + hai lá, đổi hai đầu (D-m8-189); 32 tuyến quyền trên .99 (D-m8-188); trivy ảnh phụ | 08/12 21:32 | `kiem-han-chung-thu-tu-99.sh --cau-day-du` `KET_QUA=DAT` (lá tới 08/03/2027, `/healthz` 200, ARI 401); log `ari` `200 200`; lối vào 345 ĐẠT / 0 KHÔNG ĐẠT; trivy #62 0 HIGH/CRITICAL; khoá CA cũ không còn (tìm sudo .64: 0/34); gói GPG khoá CA mới sha256 `e2e2a339…2541`. [Phiếu](wp/V55-chuan-bi-chung-thu-ari.md) |
| V66 | CI đầy đủ ivr trên GitLab .66 qua đêm 07→08/12 (Toàn giao 21:2x) | 08/12 11:52 | Pipeline .66 #62 (iid 9) trên `53d02e53` XANH 9/9 job tự chạy, tổng 9.305 giây: governance 842, api_contract_diff 11, observability_rules 13, tts_candidate_selftest 317, `dotnet` 5.741 (unit 3.373, tích hợp, chaos, contract, media, lượt không ICU), security_scan 322, pii_scan 17, publish_images 1.571, publish_aux_images 2.306; `deploy_m8_99` để tay, không bấm. 8 pipeline (#34 #41 #47 #50 #53 #56 #57 #62), 9 commit sửa: `103d1e75` dind, `f81d01d2` định dạng, `1bd894b7` khoá ICU, `6f44f743` test W-0622, `c475eb62` dotnet 2 giờ, `8e739bde` + `71e5ba03` chữ tổ hợp không ICU (lỗi thật image production), `740d8bc0` log test VX-13, `64384c22` bản Python địa bàn, `53d02e53` khoá `libexpat1`. Chi tiết: nhat-ky/2026-12-08.md |
| V65 | Chuyển CI/CD ivr sang GitLab .66 (D-lead-076/079) | 07/12 21:02 | `103d1e75` (dind tin kho `192.168.1.66:5050`, cd-selftest PASS); pipeline .66 #31: `publish_images_fast` 9 phút trên runner .63, `deploy_m8_99` đạt, .99 chạy `103d1e75` kéo từ kho .66 (health 200, restarts 0, 0 lỗi, `REAL_CUSTOMER_CALL_ALLOWED=NO`); khoá deploy mới tạo trên .66, deploy token chỉ đọc; `origin` đẩy .66 + GitHub (D-lead-081), không còn gitlab.com `nqt20102001`. Còn: gỡ khoá cũ `gitlab-ci-m8-99` trên .99 khi khoá chỗ cũ |
| V52 | Sửa 8 test và 4 cổng thường, chạy bộ đủ, chấm lại V39 (W-0620, M8-069) | 07/12 17:07 | `713c6cc7`: 5.289/5.289 test, cổng thường 52/52, mở rộng 8/8. V39 có 2 ĐẠT, 240 XEM, 2 KHÔNG ĐẠT, 0 CHƯA KIỂM. [WP-HS](wp/WP-HS.md). |
| V64 | Giờ cấm gọi 22:30–08:00 cho mọi chương trình (Codex của Toàn, Sheet M8-073) | 05/12 17:01; .99 07/12 07:43 | `9138ebf6` (28 tệp mã), Codex: 53/53 PostgreSQL, unit 687 + 203; .99 qua kiểm nhanh theo nhật ký lead 07/12. Bộ đủ trên SHA sửa xem V52. V62 đã soạn bản thảo luật nội bộ. |
| V63 | Lên .99 bản `79210b26` (m8.171) + đồng bộ 6 tệp máy | 05/12 14:47 | Pipeline 3156960522 (`publish_images_fast` 42 phút), `trien-khai.sh` 5/5, không migration mới. Test lọc: unit 783, tích hợp 83, `deploy/m8/tests` 278, WP06 7. Kiểm nhanh: health 200, restarts 0, 0 lỗi, trần chỉ lấy từ `GLOBAL`, cờ pilot rev 6 không đổi |
| V42 | Chặn số ngay tại tổng đài (Local + `[ra-nha-mang]`) | 03/12 12:12 | W-0614 `589f870e`+`b959371a` (verifier, 1 lỗi trung bình đã sửa); .64 release `8060f491` (03/12 07:5x); .99 `1dc4314e` (03/12 12:12). Cuộc gọi đầu qua Local sẽ là V57 |
| V48c | Đẩy sóng 2 (W-0612…W-0615) lên GitLab + GitHub | 02/12 15:19 | GitLab = GitHub = `80cdb974`; W-0612…W-0614 lên remote ngoài phiên m8, `80cdb974` (W-0615 busybox r32, phát sinh khi quét) phiên m8 push; quét trước push PASS, gitleaks 0 |
| V50 | Lên .99 bản `ebe10814` + `LOP_PHU` giữ lớp phủ thử nội bộ | 02/12 13:56 | pipeline 3141325469; `trien-khai.sh` 5/5 với `COMPOSE_FILE` từ `LOP_PHU` (lần đầu chạy thật), api/worker `ebe10814` healthy, lịch BẬT, cờ pilot rev 6, ngắt quay số pilot TẮT, health/ready 200 |
| V48b | Đẩy `ebe10814` (W-0611 làm mới khoá gói) lên GitLab + GitHub | 02/12 12:32 | `5ba4972a..ebe10814`, Toàn "Push ebe10814"; quét trước push PASS, gitleaks 0 |
| V51 | Verifier độc lập cổng Nguy hiểm cho W-0608 (khoá trần) | 02/12 08:42 | ĐẠT, đột biến 5/5, nợ nhẹ N-a…N-e ở `cong-nguy-hiem.md` |
| V48 | Đẩy 8 commit sóng 1 lên GitLab + GitHub | 02/12 07:37 | `origin/main` = GitHub = `5ba4972a` (lượt push ngoài phiên m8); gitleaks toàn bộ + `769b28a0..5ba4972a` 0 (08:10) |
| Sóng 1 | WP-GV, WP-VH, WP-SL, WP-HS | 02/12 04:00 | W-0606…W-0610, bộ đủ `9301dbb5` xanh, phiếu `wp/WP-*.md` |
| V47 | Gói kết quả kiểm có lượt mở rộng | 01/12 13:15 | `9adb85ea` mở rộng 8/8; lần mới nhất `9301dbb5` (sóng 1) |
| V17 | Gọi thật vào số thử: bấm 0 và bấm 1 | 01/12 16:15 | Đơn 610 bấm `0` đã hủy ở M3. Đơn 611 bấm `1` qua M8 và nhà mạng, M3 trả `REVIEW_REQUIRED`, hiện chờ nhân viên. Đường gọi và nhận phím đạt, ca chốt đơn tự động theo V57 |
| V16 | Bật chế độ gọi thử nội bộ trên .99 | 01/12 13:36 | D-m8-181, W-0604 `a7a85cad`; thường trực D-m8-183 |
| V14 | Kiểm router: SIP vào, dải âm thanh, giữ IP gốc | 01/12 15:58 | Chứng minh bằng cuộc gọi thật đơn 610 (DTMF về được) |
| V15 | Bật đường dây MobiFone trên .64 + CDR tối giản | 01/12 13:15 | Release `67ca3fb2` verify PASS; W-0602, W-0603 |
| V10 | Phúc lên bản M3 mới kèm dòng số thử | 01/12 10:15 | M3 `2890157ac` |
| V46 | Nợ nhẹ verifier V19 | 01/12 09:14 | W-0600 `8e2c3d9e` |
| V45 | Ảnh phát hành backup/postgres hết HIGH | 01/12 09:05 | W-0599 `847dee8b` |
| V25 | Bật cờ giọng mới trên .99 | 30/11 18:35 | D-m8-179 |
| V40 | Danh sách nghiệm thu chấm được đủ | 30/11 18:28 | `d126b5da` |
| V21 | Trả nợ đường dây MobiFone | 30/11 16:25 | `ca1cdd94` |
| V22 | Trả nợ gọi thử và nợ cũ | 30/11 16:25 | `5f5f22d3`; N5 làm ở sóng 1 (W-0608) |
| V19 | Kiểm độc lập 3 gói chưa kiểm | 30/11 16:2x | ĐẠT trên `d126b5da` |
| V18 | Kiểm độc lập lại luật gọi | 30/11 16:05 | ĐẠT `30ceb19c` + `a8612283` |
| V39 | Danh sách dòng chờ Toàn đọc | 30/11 14:39 | Sinh lại 02/12 trên `9301dbb5`; việc đọc là V41 |
| V24 | Quét hợp đồng + toàn bộ cổng | 30/11 14:13 | oasdiff không phá; `18e862b9` |
| V20 | Bộ test đủ trên bản đang chạy | 30/11 10:45 | `556462a5`; lần mới nhất `9301dbb5` |
| V23 | Sửa 2 test tài liệu triển khai | 30/11 09:53 | `f5be90f8` |
| V29 | Hồ sơ phát hành W-0596…W-0598 | 30/11 09:53 | `463ca8f0` |
| V12 | Diễn tập quay lui trên .99 | 30/11 09:33 | D-m8-177, về bản cũ sau 84 giây |
| V30 | Dọn hộp thư cũ 10/11 | 30/11 | `hop-thu/xong/` |
| V09 | M3 ghim hợp đồng bản 52 | 30/11 09:21 | `bcf862b5b` |
| V05 | Bật lịch gọi giả lập sau khi Phúc bật nối | 28/11 19:00 | Lịch bật |
| V04 | Chế độ thử nội bộ + đường dây thường trực (mã) | 28/11 18:46 | `d50a19f2` `1f82cfb9` `b03160b7` |
| V02 | Hai bảng luật gọi (24/7 bản 2, Giờ Vàng bản 1) | 28/11 14:02 | Đọc lại trên .99 |
| V01 | Cấu hình bắt buộc trên .99 (ngân sách ngày, trần 120 giây) | 28/11 13:41 | D-m8-163, D-m8-170 |
| V03 | Báo M3 đã quay số chưa (hợp đồng bản 52) | 28/11 12:48 | `386cd917` |
| V07 | M3 tuyến email nhân viên + số thử nhận mã qua email | 28/11 | `b92d17034` `19e984c6a` |
| V06 | Truy vết mất đường dây MobiFone | 28/11 | Cửa sổ thử 23/10 tự gỡ |
| V08 | Số nội bộ thật để gọi thử | 28/11 | Băm số ở thư mục gitignored của m34 |
