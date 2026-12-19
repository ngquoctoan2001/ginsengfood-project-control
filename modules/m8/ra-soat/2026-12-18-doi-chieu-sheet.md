# M8 · Đối chiếu 106 dòng trên Sheet ngày 18/12/2026

[Danh sách việc cần làm](2026-12-18-viec-con-lai.md) · Nguồn là lệnh đọc danh sách M8 của công cụ theo dõi IVR, giờ Việt Nam. Cột hạn và tên dưới đây lưu nguyên ý của Sheet, kể cả phạm vi cũ. Trạng thái duyệt là cột Lead duyệt. Báo cáo không thay đổi kết quả trên Sheet.

**12 việc mở** gồm 7 đang làm, 3 bị chặn, 2 chưa bắt đầu. Trong đó 9 dòng quá hạn ghi trên Sheet. **90 dòng cần phân loại khi rà hồ sơ** gồm 68 chờ review và 22 hoàn thành chưa có kết quả duyệt. Bốn dòng còn lại đã Đạt.

Tên cũ cần đọc theo thay đổi sau này. M8-002 chuyển ứng dụng sang .99. M8-005 và 016 có bằng chứng gọi nội bộ ngày 01/12. M8-065 có V45–V47 trong nhóm đã xong. M8-088 ghi giữ 24 giờ, đã thay bằng 12 giờ ở M8-096. Các mục này cần đối chiếu trước khi giao lại.

## Việc mở · 12

| Mã | Nội dung trên Sheet | Trạng thái | Hạn | Cập nhật | Lead duyệt |
|---|---|---|---|---|---|
| M8-001 | Chạy chung với M3 · 10 ca xác nhận đơn và trả kết quả về M3 trên máy chủ chạy thử | Đang làm | 2026-11-18 | 2026-11-17 08:38 | Chưa duyệt |
| M8-002 | Cài bản thật IVR lên hai máy chủ .61/.64, bí mật, CSDL riêng, chính sách, giám sát, quay lui | Đang làm | 2026-11-28 | 2026-11-14 14:08 | Chưa duyệt |
| M8-003 | Sao lưu ra ngoài máy, khôi phục và khởi động lại thử | Đang làm | 2026-11-15 | 2026-11-17 09:34 | Chưa duyệt |
| M8-004 | Lời thoại chính thức 3 miền · Chú duyệt, dựng lại âm thanh, đối chiếu tên phường/xã | Đang làm | 2026-11-20 | 2026-11-14 14:07 | Chưa duyệt |
| M8-005 | MobiFone · gọi thử qua trunk, phím bấm, đầu mối (năng lực 400 cuộc/10 giây/1 IP đã có) | Bị chặn | 2026-11-24 | 2026-11-14 14:41 | Chưa duyệt |
| M8-006 | Gọi ngoại mạng và nhà mạng thứ hai (VinaPhone/Viettel) | Bị chặn | 2026-11-30 | 2026-11-14 14:08 | Chưa duyệt |
| M8-007 | Hồ sơ phát hành · cập nhật bảng sẵn sàng, nghiệm thu bằng chứng, ký pháp lý + DF-03, người duyệt thứ hai | Đang làm | 2026-11-28 | 2026-11-18 09:42 | Chưa duyệt |
| M8-008 | Đo Giờ Vàng trên máy chủ chạy thử với nhà mạng thật | Chưa bắt đầu | 2026-11-26 | 2026-11-14 14:08 | Chưa duyệt |
| M8-016 | Gọi số nội bộ thật cùng M3 trên .99 (01D) | Chưa bắt đầu | 2026-11-21 | 2026-11-14 14:07 | Chưa duyệt |
| M8-065 | V45–V47 · ảnh phát hành hết HIGH, nợ nhẹ V19, gói bằng chứng mở rộng (D-m8-180) | Đang làm | — | 2026-12-01 15:58 | Chưa duyệt |
| M8-080 | W-0633 kiểm bản M8 trước khi đẩy, lịch triển khai và kết quả báo quà | Bị chặn | — | 2026-12-14 13:13 | Chưa duyệt |
| M8-106 | WP12 · Kiểm lịch gọi lại, không nghe và quá hạn với bốn mã hàng | Đang làm | — | 2026-12-18 14:30 | Chưa duyệt |

## Chờ review · 68

| Mã | Nội dung trên Sheet | Trạng thái | Hạn | Cập nhật | Lead duyệt |
|---|---|---|---|---|---|
| M8-011 | Chuyển app M8 từ .61 sang .99 (D-lead-035) | Chờ review | 2026-11-16 | 2026-11-27 17:29 | Chưa duyệt |
| M8-014 | Diễn tập tắt khẩn và đo lối vào API 401/403/429 trên .99 (02J, 07E) | Chờ review | 2026-11-17 | 2026-11-17 11:55 | Chưa duyệt |
| M8-017 | Báo cáo tuần 09/11–14/11/2026 | Chờ review | — | 2026-11-14 14:09 | Chưa duyệt |
| M8-022 | Luật gọi cấu hình được · lịch gọi dùng bộ máy luật (W-0554, M8-WP08A L-04) | Chờ review | — | 2026-11-20 23:58 | Chưa duyệt |
| M8-023 | Luật gọi cấu hình được · API quản trị bảng luật + hợp đồng draft.49 (W-0555, M8-WP08A L-06) | Chờ review | — | 2026-11-20 23:59 | Chưa duyệt |
| M8-024 | Luật gọi · claim kiểm lại khung giờ, mốc phiên, trần số cuộc và trần cuộc/đơn (W-0556) | Chờ review | — | 2026-11-21 14:11 | Chưa duyệt |
| M8-025 | CI nhẹ · không chạy khi push, đường rút gọn M8_FAST_DEPLOY, lịch đêm (W-0557, D-lead-064) | Chờ review | — | 2026-11-21 15:12 | Chưa duyệt |
| M8-026 | Intake chế độ luật · job dựng từ bộ luật ACTIVE, cờ IntakeMode mặc định V4_ONLY (W-0558, L-05) | Chờ review | — | 2026-11-25 08:22 | Chưa duyệt |
| M8-027 | Gọi lại thủ công ở chế độ luật · recall_of_task_id chạy bộ luật ACTIVE theo khung của luật, không khung cố định, không bị mốc phiên (W-0559, L-07) | Chờ review | — | 2026-11-25 09:43 | Chưa duyệt |
| M8-028 | Cổng Nguy hiểm vùng 1 cho L-05/L-07 · verifier độc lập + sửa T1/T2/N2/N4 (W-0560) | Chờ review | — | 2026-11-25 09:44 | Chưa duyệt |
| M8-029 | L-11 · DSAR và retention xoá phone_key của job, claim chặn job chế độ luật mất khoá (W-0561) | Chờ review | — | 2026-11-25 11:40 | Chưa duyệt |
| M8-030 | Nợ nhóm C đợt 1 · sửa ghim số dòng deploy/m8, mẫu 120 giây, tạm dừng/mở lại nhiều hàng OPEN (W-0563) | Chờ review | — | 2026-11-25 22:26 | Chưa duyệt |
| M8-031 | Hợp đồng draft.50 (giọng đọc, nghe thử, kho cụm, trần cuộc/ngày) + khung 501 (W-0564) | Chờ review | — | 2026-11-25 22:45 | Chưa duyệt |
| M8-032 | CDR tối giản trên tổng đài .64 · cấu hình không số điện thoại, volume bền, verify, công cụ tổng hợp (W-0572, soạn, chưa áp) | Chờ review | — | 2026-11-25 22:45 | Chưa duyệt |
| M8-033 | W-0565 Migration giọng theo vùng, nghe thử, trần cuộc/ngày (G-03) | Chờ review | — | 2026-11-26 01:17 | Chưa duyệt |
| M8-034 | W-0567 API hồ sơ giọng theo vùng, 10 tuyến thật (G-05) | Chờ review | — | 2026-11-26 01:17 | Chưa duyệt |
| M8-035 | W-0566 Giọng theo vùng đọc hồ sơ ACTIVE từ kho (G-04) | Chờ review | — | 2026-11-26 01:18 | Chưa duyệt |
| M8-036 | W-0568 Nghe thử giọng và âm thanh bank (G-06) | Chờ review | — | 2026-11-26 01:18 | Chưa duyệt |
| M8-037 | W-0570 Trần cuộc/ngày nhập trên màn hình, không có trần thì không quay (T-01) | Chờ review | — | 2026-11-26 01:18 | Chưa duyệt |
| M8-038 | W-0573 Nợ nhẹ sau cổng vùng 1 (N-09, trừ N3) | Chờ review | — | 2026-11-26 01:18 | Chưa duyệt |
| M8-039 | W-0574 Ghim lại gói tổng đài .64 sau CDR | Chờ review | — | 2026-11-26 01:18 | Chưa duyệt |
| M8-040 | W-0575 Nối sau migration W-0565 (ngoại lệ rolling-deploy, tạm dừng hàng đợi đua nhau) | Chờ review | — | 2026-11-26 01:18 | Chưa duyệt |
| M8-041 | W-0576 Đóng băng hợp đồng draft.50 (G-02b) | Chờ review | — | 2026-11-26 04:25 | Chưa duyệt |
| M8-042 | W-0577 Ma trận hành vi API 87 thao tác (G-12b) | Chờ review | — | 2026-11-26 04:25 | Chưa duyệt |
| M8-043 | W-0578 Dấu REAL_CUSTOMER_CALL_ALLOWED=NO cho 17 README cũ (K-04) | Chờ review | — | 2026-11-26 04:25 | Chưa duyệt |
| M8-044 | K-01/K-02/K-03 Cổng Nguy hiểm vùng 2+3 và bộ đủ (M8) | Chờ review | — | 2026-11-26 04:25 | Chưa duyệt |
| M8-045 | W-0579 Bộ co giãn tốc độ WSOLA + tập tốc độ 0.80–1.20 (G-11b) | Chờ review | — | 2026-11-26 17:08 | Chưa duyệt |
| M8-046 | W-0580 Bank schema 3 chín cặp + tập giọng cấu hình được (G-11b) | Chờ review | — | 2026-11-26 17:08 | Chưa duyệt |
| M8-047 | W-0581 Bản dẫn xuất clip theo tốc độ (G-11b) | Chờ review | — | 2026-11-26 17:08 | Chưa duyệt |
| M8-048 | W-0582 Luồng gọi dùng bản dẫn xuất + ghi tốc độ phát (G-11b) | Chờ review | — | 2026-11-26 17:08 | Chưa duyệt |
| M8-049 | W-0583 Luật tốc độ, readiness, kích hoạt nguyên tử cả bộ, nghe thử co giãn (G-11b) | Chờ review | — | 2026-11-26 17:08 | Chưa duyệt |
| M8-050 | W-0586 Tỉnh thuộc vùng · bảng 34 tỉnh + nguồn + một chỗ quyết vùng (G-13) | Chờ review | — | 2026-11-26 17:09 | Chưa duyệt |
| M8-051 | W-0587 Tỉnh–vùng · kho, kiểm sẵn sàng, làm nóng, áp dụng lô, API R1–R5 (G-13) | Chờ review | — | 2026-11-26 17:09 | Chưa duyệt |
| M8-052 | W-0589 Ghim giọng/vùng theo lượt quay (G-13) | Chờ review | — | 2026-11-26 17:09 | Chưa duyệt |
| M8-053 | W-0590 Hợp đồng draft.51 + nối 32 tuyến (G-13, G-11b) | Chờ review | — | 2026-11-26 17:09 | Chưa duyệt |
| M8-054 | W-0591 Ma trận hành vi API 93 thao tác | Chờ review | — | 2026-11-26 17:09 | Chưa duyệt |
| M8-055 | W-0592 Nghe thử bản co giãn khi tổng hợp TẮT | Chờ review | — | 2026-11-26 17:10 | Chưa duyệt |
| M8-056 | W-0594 Nợ sau cổng tỉnh–vùng | Chờ review | — | 2026-11-26 17:10 | Chưa duyệt |
| M8-057 | Rà độc lập cổng Nguy hiểm phần giọng thật và tỉnh–vùng (K-02 mở rộng) | Chờ review | — | 2026-11-26 17:10 | Chưa duyệt |
| M8-058 | W-0593 Nợ sau cổng giọng · dọn bản dẫn xuất mồ côi, chặn tốc độ cấu hình sai, ba ca thiếu test | Chờ review | — | 2026-11-26 17:57 | Chưa duyệt |
| M8-074 | V62 · Soạn nội bộ luật gọi Giờ Vàng và giờ cấm chung | Chờ review | — | 2026-12-14 13:35 | Chưa duyệt |
| M8-076 | Rà soát và dọn M8 trước release (W-0621) | Chờ review | — | 2026-12-07 19:54 | Chưa duyệt |
| M8-077 | V13 M8 - Giờ phím và kiểm cặp M3-M8 (W-0622) | Chờ review | — | 2026-12-07 20:34 | Chưa duyệt |
| M8-081 | V82-NM1 Lõi M8 nhiều nhà mạng · tuyến, đầu số, giá, chọn tuyến, lưu cước | Chờ review | — | 2026-12-15 15:55 | Chưa duyệt |
| M8-082 | V82-NM3 Bộ cài .64 tới 3 nhà mạng + lệnh kéo cấu hình từ M8 | Chờ review | — | 2026-12-15 15:55 | Chưa duyệt |
| M8-083 | V82-NM2 API quản trị nhà mạng M8 + bản xuất cấu hình cho .64 + hợp đồng draft.54 | Chờ review | — | 2026-12-15 15:56 | Chưa duyệt |
| M8-084 | V82-NM5 Hoàn thiện M8 nhiều nhà mạng, tuyến thiếu số hiển thị, cước cuộc nghe rồi lỗi, cột provider_call_id | Chờ review | — | 2026-12-16 08:49 | Chưa duyệt |
| M8-085 | V82-NM6 Đối chiếu cước M8 với CDR tổng đài .64 theo mã cuộc | Chờ review | — | 2026-12-16 08:49 | Chưa duyệt |
| M8-086 | W-0642 chia CI .66/.63 · sáu job không cần Docker sang may-66, pipeline đủ qua lại cổng hợp đồng | Chờ review | — | 2026-12-17 00:13 | Chưa duyệt |
| M8-087 | W-0643 chỉ giữ đầu số MobiFone, VinaPhone, Viettel | Chờ review | — | 2026-12-16 15:26 | Chưa duyệt |
| M8-088 | W-0644 mẫu Giờ Vàng gọi lại sáng hôm sau giữ đơn 24 giờ | Chờ review | — | 2026-12-16 15:26 | Chưa duyệt |
| M8-089 | W-0645 V83 · lý do từng check UNKNOWN trong snapshot vận hành | Chờ review | — | 2026-12-16 20:12 | Chưa duyệt |
| M8-090 | W-0646 V85 · chữ trạng thái chặn gọi, ORDER_CORE và cờ pilot trong màn cấu hình | Chờ review | — | 2026-12-16 20:12 | Chưa duyệt |
| M8-091 | W-0647 · job dotnet của pipeline đủ xanh lại (mốc draft.53, regex có timeout) | Chờ review | — | 2026-12-16 20:13 | Chưa duyệt |
| M8-092 | W-0648 · vá 7 lỗ HIGH của image ivr-prometheus (Go 1.27.5, x/net 0.64.0) | Chờ review | — | 2026-12-16 20:13 | Chưa duyệt |
| M8-093 | W-0649 V87 hai test NFC báo quà chạy được ở lượt globalization invariant của job dotnet | Chờ review | — | 2026-12-17 07:44 | Chưa duyệt |
| M8-094 | W-0650 V77 cờ báo quà tắt ở worker dừng cuộc đã xếp hàng, test ARI giữ PlayedToEnd | Chờ review | — | 2026-12-17 09:31 | Chưa duyệt |
| M8-095 | V78 V76 báo quà · bank 531 đoạn duyệt và chép lên .99, lab Asterisk thật cúp giữa câu | Chờ review | — | 2026-12-17 09:31 | Chưa duyệt |
| M8-096 | W-0651 V62 gọi lại Giờ Vàng ba khung (13-14, 20-21, 08-09 hôm sau), giữ đơn 12 giờ | Chờ review | — | 2026-12-17 11:08 | Chưa duyệt |
| M8-097 | LEAD-WP07 · Nghiệm thu cục bộ giờ gọi và báo quà với M3 | Chờ review | — | 2026-12-17 22:53 | Chưa duyệt |
| M8-098 | W-0652, W-0653 V88 ảnh Asterisk bỏ login/passwd (CVE-2026-150246), khoá gói Alpine 3.24 theo bản mới, sqlite-libs vá CVE-2026-119586 | Chờ review | — | 2026-12-17 14:53 | Chưa duyệt |
| M8-099 | W-0655 báo quà nghe hết câu là đã giao dù cúp máy kèm mã gì (nợ V77) | Chờ review | — | 2026-12-17 22:53 | Chưa duyệt |
| M8-100 | W-0656 bộ kiểm luật buộc dòng gọi lại sáng hôm sau lồng nhau, hợp đồng draft.54 lần bảy | Chờ review | — | 2026-12-17 23:17 | Chưa duyệt |
| M8-101 | W-0657 khoá gói Asterisk, W-0658 ghim dòng test tắt khẩn (pipeline đủ 238) | Chờ review | — | 2026-12-18 03:08 | Chưa duyệt |
| M8-102 | W-0659 Giờ Vàng phiên tối gọi lại một cuộc (D-lead-177) | Chờ review | — | 2026-12-18 08:35 | Chưa duyệt |
| M8-103 | WP11 · Tổng đài xác nhận và hủy đơn COD bốn mã tại máy | Chờ review | — | 2026-12-18 09:46 | Chưa duyệt |
| M8-104 | W-0660 Trần ngày mặc định 5.000 cuộc, 300.000 giây (D-m8-220) | Chờ review | — | 2026-12-18 09:52 | Chưa duyệt |
| M8-105 | W-0661 busybox r35 cho bốn ảnh Alpine (CVE-2026-124747) | Chờ review | — | 2026-12-18 11:02 | Chưa duyệt |

## Hoàn thành, chưa duyệt · 22

| Mã | Nội dung trên Sheet | Trạng thái | Hạn | Cập nhật | Lead duyệt |
|---|---|---|---|---|---|
| M8-012 | CI · sửa test chập chờn bare-cr của IT-M3-WP06 (W-0538) | Hoàn thành | — | 2026-11-14 13:11 | Chưa duyệt |
| M8-013 | CI · pii_scan đỏ ngẫu nhiên vì mã Docker trong log junit (W-0539) | Hoàn thành | — | 2026-11-14 13:40 | Chưa duyệt |
| M8-015 | Tổng đài .64 lên bản mới, đồng bộ âm thanh .99 → .64 (02I) | Hoàn thành | 2026-11-19 | 2026-11-20 11:09 | Chưa duyệt |
| M8-020 | Luật gọi cấu hình được · bộ máy luật miền thuần (W-0552, M8-WP08A L-03) | Hoàn thành | — | 2026-11-20 17:30 | Chưa duyệt |
| M8-021 | Luật gọi cấu hình được · dữ liệu luật + bất biến lịch + kho lưu (W-0553, M8-WP08A L-02) | Hoàn thành | — | 2026-11-20 19:17 | Chưa duyệt |
| M8-059 | W-0596 dial_evidence cho M3 (hợp đồng draft.52) | Hoàn thành | 2026-11-29 | 2026-11-28 12:49 | Chưa duyệt |
| M8-060 | V12 diễn tập quay lui .99, V23 sửa 2 test hướng dẫn, V29 sổ đăng ký + bằng chứng W-0597/W-0598 | Hoàn thành | — | 2026-11-30 09:54 | Chưa duyệt |
| M8-061 | V20 bộ test đủ trên 556462a5 (code = b03160b7 trên .99) | Hoàn thành | — | 2026-11-30 10:46 | Chưa duyệt |
| M8-062 | V24 quét còn treo · oasdiff 50→52, gate-sweep, ghim lại dấu băm tệp nhận đơn | Hoàn thành | — | 2026-11-30 14:13 | Chưa duyệt |
| M8-063 | V39 danh sách dòng bằng chứng chờ Toàn đọc nghiệm thu | Hoàn thành | — | 2026-11-30 14:39 | Chưa duyệt |
| M8-064 | V40 hồ sơ nghiệm thu + gói bằng chứng Linux, V18, V19 kiểm độc lập ĐẠT, V21 test đường dây, V22 ghim ngưỡng chặn | Hoàn thành | — | 2026-12-01 09:05 | Chưa duyệt |
| M8-066 | WP-GV · trần quay số không vượt khi nhiều tiến trình (N5) + mô phỏng lại 5.000 đơn Giờ Vàng | Hoàn thành | 2026-12-05 | 2026-12-02 08:42 | Chưa duyệt |
| M8-067 | WP-VH · lên bản .99 không mất lớp phủ thử nội bộ + runbook .99 | Hoàn thành | 2026-12-05 | 2026-12-02 13:58 | Chưa duyệt |
| M8-068 | WP-SL · diễn tập khôi phục không báo lệch giả (CHECK ARRAY) | Hoàn thành | 2026-12-05 | 2026-12-01 21:52 | Chưa duyệt |
| M8-069 | WP-HS · gói bằng chứng nghiệm thu --extended trên commit cuối sóng 1 | Hoàn thành | 2026-12-05 | 2026-12-07 17:09 | Chưa duyệt |
| M8-070 | WP-PROD-A · đường prod trong mã (callback prod, cờ prod có duyệt, prod chỉ số trong danh sách) | Hoàn thành | 2026-12-05 | 2026-12-02 14:17 | Chưa duyệt |
| M8-071 | WP-PROD-B · lớp phủ compose prod .99 + hướng dẫn bật prod | Hoàn thành | 2026-12-05 | 2026-12-02 13:44 | Chưa duyệt |
| M8-072 | WP-V42 · chặn số ngay tại tổng đài (Local channel + dialplan chỉ di động VN) | Hoàn thành | 2026-12-05 | 2026-12-03 12:13 | Chưa duyệt |
| M8-073 | TO-10 · Luật gọi Giờ Vàng và phản hồi xác nhận theo QĐ-12/13 | Hoàn thành | — | 2026-12-07 07:48 | Chưa duyệt |
| M8-075 | V55 · Chuẩn bị bảo trì hai chứng thư lá ARI ngày 08/12 | Hoàn thành | — | 2026-12-07 11:11 | Chưa duyệt |
| M8-078 | V65 Chuyển CI/CD ivr sang GitLab .66 | Hoàn thành | — | 2026-12-07 21:03 | Chưa duyệt |
| M8-079 | V55 tiếp · script ký lá ARI tại nơi giữ CA (deploy/telephony-link/ky-la-ari.sh) | Hoàn thành | — | 2026-12-08 23:07 | Chưa duyệt |

## Đã được duyệt · 4

| Mã | Nội dung trên Sheet | Trạng thái | Hạn | Cập nhật | Lead duyệt |
|---|---|---|---|---|---|
| M8-009 | Báo cáo tuần 26/10–31/10 | Hoàn thành | — | 2026-11-03 14:49 | Đạt |
| M8-010 | Báo cáo tuần 02/11–07/11/2026 | Hoàn thành | — | 2026-11-11 05:38 | Đạt |
| M8-018 | Chặn gian lận cước + trần chi phí gọi (W-0550, D-m8-137/138) | Hoàn thành | 2026-11-21 | 2026-11-18 14:34 | Đạt |
| M8-019 | Đo cước gọi · tổng giây theo ngày/tháng + CSV đối soát MobiFone (W-0551, D-m8-135) | Hoàn thành | 2026-11-25 | 2026-11-20 08:54 | Đạt |
