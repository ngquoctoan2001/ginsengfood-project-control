# Sẵn sàng — M7 Video Giờ Vàng

Mốc 09/12/2026 14:3x · **55,3% theo trọng số** (07/12: 59,7%; 30/11: 54,4%) · **ĐỎ cho chạy thật**. Mốc 15/11 và 30/11 đã qua; chưa chạy thật, chưa có máy riêng. Các mục "bắt đầu khi / xong khi" dưới đây là điều kiện, không phải ngày cam kết.

- `origin/main` = checkout Windows = `bcd38f20` (09/12 00:30). Từ `818ad0f8` (05/12) có 26 commit: 16 chỉ sửa test, 7 CI, 3 chạm `src` (`5929d281`, `991a5707`, `145c7bdc`: hạt giống L10, dời mã đúng ranh giới module, vòng quét kill). **Không có tính năng mới cho video ngắn, xu hướng hay chương trình 70 phút.** `origin` nay lấy từ GitLab .66 và đẩy cả .66 lẫn GitHub (D-lead-076, D-lead-081).
- **CI GitLab .66 đầy đủ đã bật** (D-m7-221, DL-440): validate, 5 dự án unit, 3 mảnh integration, web, security. Pipeline #21 `76bd74b5`, #23 `15362967`, #24 `bcd38f20` xanh trọn 11/11 (#24 xong 09/12 03:20). CI chứng minh mã và test lớp 1 trên đúng SHA; nó KHÔNG chứng minh chạy thật, nghiệm thu bởi người, máy đích, ca Chrome thật hay e2e web. CI không build ảnh, không deploy.
- **.63 đang ở `818ad0f8`** theo sổ 07/12. Mã **biên nhận clip nạp tay và chạy lại từ RENDER (m7.325, D-m7-219, 61 ca lọc đạt) nằm trong cây làm việc chưa commit của .63 (kiểm trên origin/main: không có)**; ngày 09/12 Toàn cho chạm .63 một lần (m7.327, D-m7-223): đã sao lưu và xuất bản vá, commit trên Windows `32a47260` (build Release 0 cảnh báo, Domain Studio 2.339/2.339, Integration T234 và T230 35/35, `dotnet format` đạt), **CHƯA đẩy lên origin**; .63 vẫn giữ 10 tệp dở cho tới khi đồng bộ (WP53). Khi kéo bản mới lên .63 phải đặt `M7_FLOW__SCREENSIZE` trong env worker, vì `991a5707` thôi cắt cứng cửa sổ Flow ở 1920×1080.
- Nguồn: bốn lượt khảo sát chỉ đọc (lõi trong mã, nối liên module, bảo mật và hạ tầng, kiểm thử và nghiệm thu), Git, Sheet 09/12, sổ M7 và sổ các luồng khác. Lần này không chạy test, không vào .63 hay .66. **CHƯA KIỂM trực tiếp:** cây dở và cờ/env trên .63; số ca và log pipeline #21–#24 (chỉ có nhật ký 08/12, không có token đọc log); từng dòng ĐẠT của danh sách cổng có bị đổi vùng từ 01/12; còn xem được video IN_QA trên dev hay không; thư mục video trên `Y:\`.
- Chấm lại so với 07/12 theo bằng chứng, không phải mã lùi: **H4 75 → 50**, **H6 40 → 50**.

## Hạng mục lõi

| Hạng mục | Trọng số | Bậc | Bằng chứng và phần còn thiếu |
|---|---:|---:|---|
| H1 Khung hệ thống, quyền chức năng, audit, đóng gói | 11 | 50 | `3c55431` (hạn mức, khoá bọc, phiên bền), `b910bab` (ký gói), `026fa1a` (cập nhật worker), `e426bf36`, đều trong main; CI #24 xanh gồm Architecture, Contract, security. Chưa 75: bằng chứng chạy trên .63 (429 sau 120 lượt, phiên qua khởi động lại, gói ký) ghi ở `M7-WP43.md` với SHA cũ `a0e2ba4` (01/12); khoá bọc chưa bật trên .63, khoá ký riêng vẫn ở .63; chưa verifier cổng; token Sheet lịch sử chưa xoay. WP43, WP47. |
| H2 Bộ chặn nội dung và AI viết kịch bản | 11 | 75 | Claude sinh kịch bản trên dev, bộ chặn bắt cụm thời điểm cấm, mẫu kịch bản đổi ở `95d7577`; GuardCorpus xanh trên CI. Hồ sơ sản phẩm, giấy, CTA vẫn là dữ liệu MẪU. Luật `docs/quy-tac/hinh-san-pham.md` và `boi-canh-video.md` chờ chú Dũng. WP41, WP42. |
| H3 Xem, duyệt, kiểm hình và nhãn AI | 3 | 75 | Mã duyệt không đổi từ 27/11 (`5547b1cf`); duyệt kỹ thuật và gói khớp SHA có cờ AI (17/11, D-m7-115). Chưa 90: Toàn chưa duyệt theo phiếu T105 hay ký Mốc 1; sáu ứng viên IN_QA đều có trước D-m7-217; AUTO_CHECK 17/17 vẫn lọt lỗi hình bao bì. WP41. |
| H4 Studio dựng video ngắn | 20 | 50 | Đủ bước (kịch bản, nhận diện, ảnh Codex, kiểm khung hình, clip Flow/ảnh tĩnh/nạp tay, TTS, phụ đề, dựng, ASR, AUTO_CHECK 17 mục) có mã. Hạ 75 → 50: lượt Flow sạch gần nhất là 03/12, trước D-m7-217 và `95d7577f`; SV-20261204-002 đạt 15/17 và Toàn bỏ; chưa có lượt sạch trên mã hiện hành; mã m7.325 mới commit trên Windows (`32a47260`, chưa đẩy, có 2 test Domain) và chưa có lượt chạy thật. WP42, WP53, WP51, WP52. |
| H5 Video ngắn và gói xuất | 10 | 75 | Brief → Studio → gói `READY` đã chạy trên dev (17/11, 25/11); mã gói xuất và duyệt không đổi từ 25/11 và 27/11 nên bằng chứng còn giá trị. T104/T105 chưa có phiếu, chưa nghiệm thu đợt 1. WP41. |
| H6 Xu hướng nhập tay | 6 | 50 | Web chạy lượt/báo cáo `193ee9e`, ánh xạ keyword–SKU `c29b039`, chỉnh giao diện `16d1c44`; 9 trang `(xu-huong)`, API 30 route, bảng `gh_trend_*`, khoảng 20 tệp vitest; kiểm web và tích hợp xanh ở CI #24. Chưa có lượt nhập → báo cáo → ánh xạ SKU trên UI .63. Nguồn tự động: m7.311. WP45. |
| H7 Chương trình 70 phút | 16 | 50 | Không còn trang giữ chỗ. Web `(chuong-trinh)` (bảng, kế hoạch đoạn, master, phiên, lần phát), API 12 + 9 route, migration L2–L8, MASTER_VERIFY 10/10 trên bộ mẫu, TC-NPERF-003 đo 11:37 và 12:55 trên .63 (DL-401). Chưa có lượt UI phiên → bảng → master 4.200 giây; TC-NPERF-003 ≥ 15 đoạn chỉ chạy khi bật `M7_PERF__REALFFMPEG=1`. `m7-worker` đặt cpus 1,0, DL-401 cần ≥ 4. WP45, WP49. |
| H8 Lịch phát, lần phát và tín hiệu phía M7 | 16 | 50 | T162 hai lần phát thu hồi (`a0dc176`), EP-235 DB 90/90 (`fb67223`), TO-11 `c16c0b3` + `818ad0f8`; bộ gửi M7 → M6 tắt mặc định. Bên nhận M6 chưa có: tên sự kiện còn nháp (DL-O21 phía M6, Toàn giữ), hợp đồng M7 chưa có trong contracts. WP49. |
| H9 Điểm nối thật và lên máy đích | 7 | 40 | Adapter M1/M2/M3 sau cờ LAN (`3efb7c0`), kênh M6 (`0a38450`), tầng phủ triển khai (`feb20fa`, `e19f167`) đều mới thử với bên giả. **Khoá SKU:** adapter ops-core chỉ nhận UUID, phiên M3 chỉ trả mã SKU, nên chuỗi M3 → availability M2 luôn bị chặn khi cả hai ở `real` (DL-065). Ops-core chưa có tài khoản máy `SVC-M7`, chưa có danh mục câu công dụng M1. Máy chạy thật chưa có. WP46, WP48, WP50. |

Điểm = (50×11 + 75×11 + 75×3 + 50×20 + 75×10 + 50×6 + 50×16 + 50×16 + 40×7) / 100 = **55,3**. Bậc 75 của H2, H3, H5 dựa vào lượt thử trên dev đã ghi; không hạng mục nào có bằng chứng chạy thật hay trên máy đích.

**Mở rộng ngoài điểm:** WP29 kho ảnh, nhân vật, bối cảnh (EP-249 đến EP-307 và EP-310 đến EP-312, màn `thu-vien`, bảng `gh_reference_image`, `gh_character`, `gh_library_*`); WP51 loại và tỉ lệ video (chưa có lượt mẫu khác 9:16); WP52 video hội thoại nhiều người (ASR 0,958 đo trên âm thanh cũ). Số liệu: 300 hàng EP trong catalog (298 lời gọi `.Map*`; chênh 2 chưa dò; câu đầu §1 còn ghi "255 endpoint"), 59 migration đủ Down, 84 trang web, 6 dự án test .NET, 163 tệp vitest.

## Cổng G1–G8

| Cổng | Trạng thái | Điều kiện còn thiếu |
|---|---|---|
| G1 Chức năng lõi | Chưa | Một lượt video sạch trên mã hiện hành, chọn ứng viên và ký Mốc 1; dựng chương trình 70 phút đầu-cuối qua UI, chạy phiếu Mốc 2 và ký. |
| G2 Liên module | Chưa | Gỡ khoá SKU giữa M3 và ops-core; tài khoản máy `SVC-M7` và danh mục claim M1; phiên Giờ Vàng thử của M3; hợp đồng M7 trong contracts; chốt kênh và tên sự kiện M7 → M6; duyệt DL-397/398/399/400/401. |
| G3 Bảo mật | Chưa | Verifier cổng ở bản ứng viên; thêm dòng cổng cho WP43; xoay token Sheet 6 repo (phiên lead, D-m7-196; DL-442 chỉ miễn quét); chuyển khoá ký khỏi .63; đổi mật khẩu .63 (C16); xác nhận hạn mức và khoá bọc trên máy đích. |
| G4 Dữ liệu | Chưa | Sao lưu đêm trượt `BACKUP_DUMP_PERMISSION_DENIED`: `m7_backup` chưa có quyền đọc sequence (chỉ `m7_app`; CI không bắt vì fixture cấp tay). Còn lịch, nơi chép ngoài máy trên .99 (ssh .99 từ chối khoá), khoá công khai thật, sao lưu và khôi phục cả kho tệp S3, đo RTO (mới 8 giây cho DB 40 MB), diễn tập nâng lên 59 migration. |
| G5 Triển khai | Chưa | Máy đích; phụ lục hợp đồng triển khai cho stack nhiều dịch vụ; chốt danh tính S3 (m7.310); gRPC S3 chưa TLS; chứng chỉ; kho image .66 chưa dùng và CI chưa build ảnh; kiểm khói và quay lui trên máy đích. |
| G6 Vận hành | Chưa | Có log tương quan, runbook, công tắc dừng (RU-43 chưa diễn tập). Còn kênh cảnh báo tới người (hiện chỉ ghi log) và người trực (DL-O62 chưa chốt), bài quay lui, RTO toàn hệ thống. |
| G7 Kiểm thử | Chưa | Có 1/3 điều kiện: CI xanh trọn trên HEAD `bcd38f20`. Thiếu: phiếu viết sẵn và đã chạy (T163 nháp 0/9 TC-UAT ký; T104/T105 chưa có tệp phiếu); thử tải theo phạm vi; verifier cổng; ca Chrome thật và e2e web mà CI không phủ. Danh sách cổng v1.70: ĐẠT 34, CẦN SỬA 6 (bản sửa S8–S11 đã có), CHỜ 58; chưa có dòng cho gói 01–05/12. |
| G8 Ngoài code | Chưa | 0/7 việc xong, không có bằng chứng mới từ 07/12: máy chạy thật, tài khoản máy và danh mục M1/M2/M3, tên sự kiện M6, sao lưu ngoài máy, dữ liệu thật và nội dung phát công khai, xoay token, tài khoản Flow. |

Sheet 09/12 (`updatedAt` mới nhất 07/12 11:52): 261 hàng · Hoàn thành 108 · Chưa bắt đầu 137 · Chờ review 9 · Đang làm 5 · Bị chặn 1 (M7-009, T003 CI, còn ghi "CI chưa chạy") · Hủy 1. M7-110/T104, M7-111/T105, M7-169/T163 vẫn Chưa bắt đầu; M7-260 evidence cũ (video đã ARCHIVED); khoảng 93 đến 105 task có mã trong git vẫn Chưa bắt đầu (WP47).

## Gói việc

Không ghi ước lượng ngày. Làm mã M7 trên checkout chính của .63 khi Toàn cho phép, hoặc trên Windows rồi đẩy `origin`; khai khoá theo gói, một làn sửa mã tại một thời điểm, theo luật máy.

| WP | Mục tiêu và tiêu chí đạt | Phạm vi ghi, tệp nóng | Phụ thuộc, rủi ro | Bắt đầu khi · xong khi · trạng thái |
|---|---|---|---|---|
| WP53 (mới) Đưa mã biên nhận clip nạp tay lên `main` | Commit từ cây dở của .63 (EP-244 biên nhận có người nạp và SHA-256, chạy lại từ RENDER, 61 ca lọc), đưa sang Windows để push (.63 không push được), CI xanh, đồng bộ .63 tới main dưới `@dong-bo`; thêm test cho đường clip nạp tay + biên nhận + RENDER | `Application/Studio/StudioRunEditor.cs`, `Studio/Render/RenderTimelinePreparer.cs`, `ClipProductCheck.cs`, test T234 | Cần Toàn cho chạm .63 (m7.327). Rủi ro mất mã nếu cây .63 hỏng; hiện RENDER vẫn dừng ở clip nạp tay vì thiếu biên nhận | Toàn đã cho (m7.327) · bước 1 xong: commit Windows `32a47260`, chưa đẩy · còn: đẩy origin, CI xanh, đồng bộ .63 (dọn 10 tệp dở, hỏi Toàn lần chạm thứ hai) · **đang làm** |
| WP41 Nghiệm thu video ngắn | Chọn MỘT ứng viên, Toàn xem nội dung, bao bì, nhãn AI, đối chiếu gói `READY` và SHA-256; chạy T104/T105 rồi ký Mốc 1 | Phiếu UAT và bằng chứng gói; màn duyệt chỉ sửa nếu có lỗi | Sáu ứng viên IN_QA (Muse: SV-20261128-003, SV-20261130-001, SV-20261201-002, SV-20261201-004; Flow: SV-20261203-002, SV-20261203-004) đều có trước D-m7-217 và `95d7577f`; còn xem được hay không: KHÔNG KIỂM ĐƯỢC | Bắt đầu khi Toàn chọn (m7.326) · xong khi Toàn duyệt theo phiếu và ký · chờ Toàn |
| WP42 Hoàn thiện video ngắn thực tế | Một lượt sạch trên mã hiện hành (Flow hoặc ảnh tĩnh qua Studio) qua AUTO_CHECK 17/17, kiểm hình bằng mắt (bao bì, ảnh tham chiếu, quy trình pha, độ phân giải, tối đa một hình mờ); phân biệt ảnh tĩnh chủ ý với đứng hình lỗi | `Application/Studio`, `Domain/Studio/AutoCheck`, `StudioWorker/Steps`; env worker `M7_FLOW__SCREENSIZE`; dùng chung tệp với WP51/52 | Cần WP53; Flow chờ m7.324 (tài khoản Flow chưa kiểm sau cảnh báo 04/12). Hình hợp lệ dù điểm tự động đạt | Bắt đầu khi WP53 xong (hoặc Toàn chọn ca ảnh tĩnh) · xong khi một lượt ghi SHA, ảnh, 17 mục · mã nền có, phần chạy lại mở |
| WP43 Kiểm bảo mật và ký worker | Thêm dòng cổng cho T176/T180/T181/T059/WP43; verifier cổng; chuyển khoá ký khỏi .63; xác nhận hạn mức và khoá bọc trên máy đích; phối hợp xoay token Sheet | `Api/Security`, `deploy/worker-ubuntu`, `DANH_SACH_CONG.md` | Phiên lead (D-m7-196), verifier WP47 | Bắt đầu khi có ứng viên ghim · xong khi verifier đạt và token đã xoay · mã có, chờ kiểm độc lập |
| WP44 Sao lưu, khôi phục, cảnh báo | Migration cấp quyền đọc sequence cho `m7_backup` (vùng Nguy hiểm: quyền, chỉ đọc); bật lịch; chép ngoài máy; sao lưu và khôi phục cả kho tệp S3; đo RTO; diễn tập nâng 59 migration; kênh cảnh báo tới người | `deploy` phần backup, runbook, biên bản diễn tập, migration quyền | m7.309, quyền ghi `.99:/data/sao-luu/...` (D-m7-185), Anh Tuấn cho phần máy | Migration làm trước được · xong khi sao lưu đêm đạt trên đúng DB và khôi phục tách riêng đủ DB + kho · đã diễn tập máy tạm |
| WP45 Chạy web xu hướng và chương trình | Ghi số ca web xu hướng từ trx #24; chạy UI nhập xu hướng → báo cáo/ánh xạ SKU; phiên mẫu → bảng → duyệt bảng → master 4.200 giây; ghim ảnh và SHA | `web/.../(xu-huong)`, `(chuong-trinh)`, ca UI | Dev .63 phải có bản mới (WP53 và đồng bộ); dữ liệu MẪU | Bắt đầu khi .63 đồng bộ · xong khi từng ca có ảnh và SHA · mã có, chờ chạy |
| WP46 Kiểm M1/M2/M3 | Kiểm đúng hợp đồng ở hai trạng thái SKU, một lần đọc phiên M3, một ca M1 thiếu danh mục phải chặn công dụng | `Infrastructure/Integration`, cấu hình adapter dev | **Khoá SKU** (m7.328), `SVC-M7`, danh mục claim, phiên thử (m12, Phúc) | Bắt đầu khi khoá SKU gỡ và tài khoản máy có · xong khi ba ca ghi phiên bản hai phía · mã adapter có, chờ nối |
| WP47 Bộ kiểm ở bản ứng viên và dọn sổ | CI xanh là hồi quy. Còn: dòng cổng cho gói 01–05/12 (WP43, WP42 guard, WP46/49, WP50, WP52, Flow adapter, ảnh bối cảnh D-m7-213, TO-11, T178); chấm lại 6 CẦN SỬA và 58 CHỜ; nối `deploy/compose/tests` (50 ca) và `test_package_signature.sh` vào CI; dọn Sheet | `docs/06-tracking`, `.gitlab-ci.yml`, Sheet | Cần ứng viên ghim và verifier độc lập; CI không phủ Chrome thật và e2e web | Phần sổ làm ngay · xong khi verifier đạt đúng SHA ứng viên · mở |
| WP48 Lên máy chạy thật | Phụ lục hợp đồng, edge, chứng chỉ, registry/CD; lên đúng ứng viên đã nghiệm thu, kiểm khói, quay lui | `deploy` M7, `MODULE_DEPLOY_CONTRACT.md` (phiên lead) | Máy của Anh Tuấn (chưa giao, chưa có ngày), WP44/47/50, Toàn duyệt bật riêng | Bắt đầu khi có máy · chờ máy |
| WP49 Chương trình 70 phút, thu hồi, tín hiệu M6 | Master 4.200 giây từ phiên thử qua UI, TC-NPERF-003 ≥ 15 đoạn; T162 trên bản ứng viên; M6 nhận tín hiệu một ca; nâng cpus `m7-worker` theo DL-401 | `Application/Program`, `Master`, lịch phát, test T162 | WP45; Tài chốt tên và bên nhận (m7.329); duyệt DL-397/398/399/400/401 (m7.308) | Bắt đầu khi WP45 xong · xong khi ca đầu-cuối ghi bằng chứng · phía M7 có mã |
| WP50 Chuẩn bị gói triển khai phía M7 | Chốt danh tính S3 (tầng phủ đang dùng một danh tính chung, lệch SAD §13.3), TLS cho gRPC S3 cổng 18333, phiếu T171–T174, bài quay lui | `deploy/compose`, runbook RU-48 | m7.310, phiên lead giữ hợp đồng, máy Anh Tuấn | Chuẩn bị được trước máy · tầng phủ có, 50/50 ca python chưa dựng trên máy thật |
| WP51 Loại và tỉ lệ video | Một lượt mẫu khác 9:16; hồ sơ đầu ra, clip, manifest khớp tỉ lệ | Web tạo video, hồ sơ đầu ra | Ca phù hợp nhà cung cấp được phép | Mã có; chờ ca đầu-cuối |
| WP52 Video hội thoại nhiều người | Một ứng viên hai giọng, phụ đề theo người, kiểm lời và kiểm tự động đạt | Prompt, kịch bản, TTS, phụ đề | Dùng chung tệp với WP42; ASR 0,958 đo trên âm thanh cũ | Mã có; chờ nghiệm thu theo ca |
| WP54 Thư viện nhóm, địa điểm, tạo là duyệt | Nhóm nhân vật có thành viên và vai, địa điểm có khu vực là bộ ảnh kèm liên kết nhân vật, ô yêu cầu thêm khi tạo hàng loạt, tạo là duyệt cho mọi mục và kích hoạt lại, popup khít ảnh có qua trái/phải, phân trang 24 và bộ lọc, bố cục thông tin phiên bản, dòng lời đọc gọn, nghề y tế và trẻ em và lớp học, video về nhóm | Migration mới, `ImageSetService`, `CharacterGenerationService`, mẫu `LIBRARY_SPEC_SUGGEST`, bộ chặn nội dung, `web/.../thu-vien`; chi tiết ở [phiếu](wp/M7-THU-VIEN-NHOM-DIA-DIEM-phan-tich-ke-hoach.md) | Vùng Nguy hiểm (tạo là duyệt, kích hoạt lại, bộ chặn nghề y tế, video nhóm): một verifier ở cổng; luật mới CHỜ chú Dũng duyệt | Toàn đã chốt 09/12 · T248–T250 xong (`63a69c7c`), T251–T252 xong mã (`2d8c05e9`, chưa verifier), web bỏ nút Duyệt (`e5d2937e`), T256 nghề y tế và trẻ em (`f6ad8d77`), T253 nhóm nhân vật (`53043e66`), T254 địa điểm và khu vực (`a18b4da5`), web nhóm nhân vật T257 (`4a7c7b5e`), web địa điểm T258 (`bebbd9a1`), T255 tạo hàng loạt có ý đồ (`6f60980b`), web T259 form tạo hàng loạt (`278fdce3`), T261 video về nhóm và khu vực địa điểm (`e53fae7a`, vùng Nguy hiểm) xong mã, chưa verifier; web T261 (`b3937699`) và T260 tài liệu (`2f0a336b`) xong; T262 gỡ câu cấm tả bác sĩ, bệnh viện, trẻ nhỏ trong sáu mẫu kịch bản và mẫu prompt ảnh (`27081a00`) xong mã; verifier cổng đã chấm (HEAD `27081a00`): T251, T261, T262 ĐẠT (chờ bộ Integration đủ), T252 và T256 CẦN SỬA (một lỗi mỗi gói), đã sửa ở `d1839bf7`, verifier lượt 2 chấm ĐẠT (cả năm gói qua cổng); bộ Integration đủ chạy xong 7672 ca: 7645 đạt, 13 đỏ (8 lỗi nền Windows, 5 là test migration cũ đỏ vì test WP54 để lại dữ liệu nhóm/địa điểm trong DB dùng chung), đã sửa bằng hai commit test `24468e34`, `cbcdcbf9` (DB riêng cho hai lớp, chưa chạy lại bộ đủ 3 giờ); sau đó Toàn nghiệm thu 5 ca · xong khi Toàn chạy đủ 5 ca nghiệm thu của phiếu |

## Đường găng và hai sóng đầu đề xuất

| Mốc | Trình tự | Cửa kiểm |
|---|---|---|
| A. Ghim ứng viên | WP53 (mã lên main) → WP42 một lượt sạch; Toàn chọn ứng viên WP41 (m7.326) | Có tên ứng viên, SHA, phạm vi gói |
| B. Chạy đầu-cuối trên dev | WP45 → WP49; WP46 sau khi gỡ khoá SKU; WP44 phần migration quyền | Video/gói đạt phiếu nội bộ, master 4.200 giây, điểm nối ghi bằng chứng |
| C. Nghiệm thu | WP41 và T163 do người thật làm theo phiếu; WP47 verifier đúng SHA; WP44 khôi phục | Biên bản hai đợt, danh sách cổng chấm lại |
| D. Lên chạy thật | WP50 → WP48 khi máy bàn giao và Toàn chốt | Kiểm khói, quay lui, công tắc theo hợp đồng |

1. **Sóng 1** (bắt đầu ngay): WP53 khi Toàn cho chạm .63; phần phiên m7 làm không cần .63: dòng cổng cho gói 01–05/12, dọn sổ và Sheet, migration quyền sao lưu (kèm verifier), bọc `timeout` cho fixture T179, nối test deploy vào CI; Toàn xem ứng viên hoặc chọn ca (m7.326) và trả lời m7.327–m7.329.
2. **Sóng 2** (sau WP53): WP42 lượt sạch trên mã hiện hành; WP45 chạy UI xu hướng và chương trình; WP49 master và ca thu hồi; WP46 khi khoá SKU và tài khoản máy xong; verifier cổng WP47 sau khi ghim ứng viên.

## Việc ngoài code

| Việc | Ai gỡ | Cần trước | Trạng thái |
|---|---|---|---|
| Chọn ứng viên, duyệt, ký Mốc 1/Mốc 2 | Toàn | WP41, T163 | Chờ; 0/9 TC-UAT ký |
| Máy chạy thật, chứng chỉ, registry/CD | Anh Tuấn, phiên lead | WP48 | Chưa giao, chưa có ngày |
| Tài khoản máy `SVC-M7`, danh mục claim M1, phiên Giờ Vàng thử, `sku_id` trong phiên | m12 (Toàn), Phúc | WP46 | Chưa có xác nhận; hạn trong thư cũ 20–24/11 đã qua |
| Tên sự kiện và bên nhận M7 → M6 (DL-O21 của M6) | Tài, Toàn | WP49 | Chưa thấy trả lời |
| Sao lưu ngoài máy, quyền ghi, lịch, kênh cảnh báo, người trực (m7.309) | Toàn, Anh Tuấn khi cần quyền máy | WP44 | Mở, quá hạn 05/12 |
| Dữ liệu thật, câu công dụng, CTA; duyệt `hinh-san-pham.md`, `boi-canh-video.md`; phân loại 19 SKU cháo sâm (QT-CHUNG-021); MC AI cố định | Toàn, chú Dũng | Trước phát công khai | Dev dùng dữ liệu MẪU; chưa có dòng duyệt |
| Xoay token Sheet 6 repo (D-m7-196) | Toàn, phiên lead | G3 | CHƯA LÀM |
| Tài khoản Flow (m7.324); đổi mật khẩu .63 (C16); sudo một lần cho Codex vào worker chính (C10) | Toàn | WP42 | Chờ; không có tin mới |

## Các việc Toàn cần chốt

- **m7.327** · ĐÃ TRẢ LỜI 09/12: có (D-m7-223). Còn lần chạm .63 thứ hai để đồng bộ về main khi CI xanh: sẽ hỏi lại.
- **m7.328 (mới)** · Khoá SKU giữa M3 và ops-core: (a) sửa DL-065 cho M7 tự ánh xạ mã SKU sang UUID qua `GET /v1/skus` của ops-core; (b) nhờ Phúc thêm `sku_id` ops-core vào phiên Giờ Vàng. Đề xuất: (a) làm tạm để không chờ Phúc.
- **m7.329 (mới)** · Kênh M7 → M6: (a) kéo, M6 đọc EP-235 (M7 đã có, DB 90/90), không cần bên nhận webhook; (b) đẩy, M6 và contracts phải thêm bên nhận, luật `source`. Đề xuất: (a).
- **m7.326** · Chọn ứng viên WP41 hoặc lập ca mới: cả sáu ứng viên có trước D-m7-217; đề xuất xem trước, không ký Mốc 1 trên video chưa qua luật mới.
- **m7.330–m7.339** · ĐÃ TRẢ LỜI 09/12 (D-m7-224…227): nghề y tế và trẻ em tạo bình thường, lớp học có học sinh, bỏ duyệt hết, video về nhóm làm ngay, còn lại nhận đề xuất. WP54 đang làm, [phiếu](wp/M7-THU-VIEN-NHOM-DIA-DIEM-phan-tich-ke-hoach.md).
- **m7.308** · Duyệt DL-397/398/400/401 và **thêm DL-399** (số bán M3, cũng đang ĐỀ XUẤT, thiếu trong câu cũ). **m7.309, m7.310** như cũ. **m7.307, m7.311, m7.324** chờ.

## Mốc đã qua và bản tối thiểu

- **15/11 và 30/11 đã qua.** Luồng video ngắn có bằng chứng thử trên dev; chương trình 70 phút, ca nối thật, nghiệm thu và triển khai máy đích còn như trên. Mốc chạy thật đặt sau khi có máy bàn giao và đầu ra ở mốc C.
- **Bản tối thiểu hiện tại.** Dev .63 dùng dữ liệu MẪU để xem, duyệt thử và xuất gói nội bộ từ một video còn dùng được; nếu thiếu ứng viên phù hợp thì dựng ca ảnh tĩnh qua Studio. Mốc 2 tập dượt UI và master bằng hợp đồng giả lập trong lúc chờ kết nối thật.
