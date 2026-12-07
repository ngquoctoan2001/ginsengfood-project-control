# Sẵn sàng — M7 Video Giờ Vàng

Mốc 07/12/2026 13:35 · **59,7% theo trọng số** (30/11 là 54,4%) · **ĐỎ cho chạy thật**. Mốc 15/11 và 30/11 đã qua. Còn thiếu nghiệm thu, lượt kiểm trên đúng bản ứng viên và máy chạy thật. Các mốc dưới đây là đề xuất tính từ khi giao việc.

- GitHub `main` và checkout Windows cùng `818ad0f8`. Mốc dev .63 gần nhất theo sổ là API, worker và web khỏe trên nền SHA này. Bản sửa biên nhận và chạy lại từ RENDER đã có 61 ca kiểm lọc tại .63, còn dở trên checkout chính và chưa nằm trong SHA trên GitHub.
- Nguồn theo phiên gồm ba lượt khảo sát chỉ đọc, Git, Sheet lúc 13:32, nhật ký 30/11–07/12, sổ quyết định và sổ kiểm của repo M7. Lần lập kế hoạch này không chạy lại test hay gọi dev .63.
- D-m7-220 giữ Flow ở trạng thái chờ Toàn kiểm tài khoản. Các tệp MP4 của `SV-20261204-002` và bản 17 ảnh đã được dọn khỏi kho M7 và .63. Kết quả dựng và lỗi kiểm của chúng là bằng chứng lịch sử. Bản ghi M7 còn `ARCHIVED`. Bản Windows cũ trong Thùng rác chưa xác nhận xóa.

## Hạng mục lõi

| Hạng mục | Trọng số | Bậc | Bằng chứng và phần còn thiếu |
|---|---:|---:|---|
| H1 Khung hệ thống, quyền chức năng, audit và đóng gói | 11 | 50 | T176/T180/T181 `3c55431`, gói worker ký `b910bab`, trình cập nhật worker `026fa1a` kiểm 39/39 theo nhật ký 01/12. Chờ verifier cổng và kiểm trên bản ứng viên. WP43, WP47. |
| H2 Bộ chặn nội dung và AI viết kịch bản | 11 | 75 | Claude sinh kịch bản trên dev. Bộ chặn bắt đúng cụm thời điểm cấm, phiên bản sửa qua kiểm theo nhật ký 30/11. Hồ sơ sản phẩm, giấy và CTA hiện phục vụ thử với dữ liệu MẪU. WP41, WP46, WP49. |
| H3 Xem, duyệt, kiểm hình và nhãn AI | 3 | 75 | T190/T085 đã thử duyệt kỹ thuật và xuất gói khớp SHA, có cờ AI trong manifest (nhật ký 17/11, D-m7-115). Chờ Toàn duyệt nội dung bản được chọn và ký Mốc 1. WP41, WP42. |
| H4 Studio dựng video ngắn | 20 | 75 | Đã có lượt Muse chạy đủ và hai lượt Flow tới `IN_QA` (nhật ký 01/12, 03/12). `SV-20261203-004` AUTO_CHECK 17/17 nhưng còn lỗi hình bao bì và clip tải về 360p. Bản ảnh tĩnh chỉ được dựng xem nội bộ. Chưa xác nhận một lượt Flow mới đạt cả kiểm tự động và kiểm hình sau D-m7-217. WP42, WP51, WP52. |
| H5 Video ngắn và gói xuất | 10 | 75 | Đã chạy từ brief qua Studio tới gói `READY` trên dev (nhật ký 17/11, 25/11). T104/T105 còn chờ, chưa nghiệm thu đợt 1. WP41. |
| H6 Xu hướng nhập tay | 6 | 40 | Web chạy lượt/báo cáo `193ee9e`, ánh xạ keyword–SKU `c29b039`, chỉnh giao diện `16d1c44`. Đã có tệp kiểm, chưa thấy kết quả chạy đạt. Cần ghi kết quả kiểm và ca nhập → báo cáo → ánh xạ trên dev. Nguồn tự động là m7.311. WP45, WP49. |
| H7 Chương trình 70 phút | 16 | 50 | Mã bảng sản phẩm và duyệt `5c0abad`, ráp `4895afc`, kiểm `7fd38b8` và duyệt master `2b7786a`. TC-NPERF-003 dùng bộ dữ liệu thử 30 đoạn, đủ 126.000 khung, đo 11:37 và 12:55 trên .63 (`7e555d0`, DL-401). MASTER_VERIFY 10/10 trên bộ mẫu. Còn lượt từ phiên → bảng → đoạn → master 4.200 giây qua UI và ca TC-NPERF-003 đủ ≥15 đoạn mới có lưu/tải. WP45, WP49. |
| H8 Lịch phát, lần phát và tín hiệu phía M7 | 16 | 50 | T162 fixture hai lần phát thu hồi đạt (`a0dc176`), EP-235 kiểm DB 90/90 (`fb67223`). TO-11 `c16c0b3`, test bổ sung `818ad0f8`. Bên nhận M6 và tên event còn mở. T163 và chữ ký đợt 2 còn chờ. WP49, WP47. |
| H9 Điểm nối thật và lên máy đích | 7 | 40 | Có adapter M1/M2/M3 và cờ dev/test (`3efb7c0`), kênh M6 phía M7 (`0a38450`), tầng phủ triển khai (`feb20fa`, `e19f167`). Còn tài khoản máy, dữ liệu danh mục M1, kiểm đầu-cuối thực và máy chạy thật. WP46, WP48–50. |

Tính điểm với trọng số cũ: (50×11 + 75×11 + 75×3 + 75×20 + 75×10 + 40×6 + 50×16 + 50×16 + 40×7) / 100 = **59,7**. Điểm tăng ở chương trình 70 phút, lịch phát và mã tích hợp. Web xu hướng có mã mới và còn chờ bằng chứng chạy kiểm. Bậc 75 dựa vào các lượt thử lịch sử trên dev.

**Mở rộng ngoài điểm:** kho ảnh và nhân vật (WP29), loại/tỉ lệ video (WP51), hội thoại nhiều người (WP52). Có mã và các lượt kiểm riêng, còn nghiệm thu theo loại và tỉ lệ chọn. Nhật ký 01/12 có ca đối thoại thật ASR 0,958, cần đối chiếu với loại video và phạm vi đo trước khi dùng làm bằng chứng đóng cả WP52.

## Cổng G1–G8

| Cổng | Trạng thái | Điều kiện còn thiếu |
|---|---|---|
| G1 Chức năng lõi | Chưa | Chọn ứng viên video ngắn và ký Mốc 1. Dựng chương trình 70 phút đầu-cuối, chạy phiếu Mốc 2 và ký. |
| G2 Liên module | Chưa | M3 giai đoạn thử chỉ đọc phiên theo D-m7-184. T166 số bán dùng nhập tệp, adapter hợp đồng nháp giữ tắt tới khi M3 có endpoint. M1/M2 cần tài khoản máy và danh mục câu công dụng. M6 cần chốt tên sự kiện và bên nhận với Tài. Hợp đồng triển khai tích hợp còn phải đối chiếu. |
| G3 Bảo mật | Chưa | Có các thay đổi WP43 về hạn mức, bọc khóa và ký gói. Cần verifier cổng ở bản ứng viên, xử lý phát hiện bí mật lịch sử theo D-m7-196 do phiên lead giữ, và xác nhận cấu hình hạn mức trên máy đích. |
| G4 Dữ liệu | Chưa | Diễn tập WP44 trên máy tạm đã nâng 43→46 migration, khôi phục bản sao DB cỡ dev trong 8 giây và kiểm mẫu đạt (`c35d1fd`). Còn sao lưu theo lịch, quyền đọc sequence, quyền ghi bản chép ngoài máy và kiểm khôi phục cả DB lẫn kho tệp. |
| G5 Triển khai | Chưa | Dev .63 đã chạy và WP50 có tầng phủ S3. Còn máy đích, phụ lục hợp đồng triển khai cho stack nhiều dịch vụ, chứng chỉ, registry/CD, kiểm khói và quay lui trên máy đích. |
| G6 Vận hành | Chưa | Có log tương quan, runbook, công tắc dừng và một phần diễn tập. Còn người trực, kênh cảnh báo có kiểm nhận, thời gian khôi phục toàn hệ thống và bài quay lui trên máy đích. |
| G7 Kiểm thử | Chưa | Bộ đủ xanh lần cuối 17/11. Danh sách cổng ở `818ad0f8` có 34 đạt, 6 cần sửa và 58 chờ. T163 đạt 108/108 ca kỹ thuật ngày 27/11, biên bản còn mở. Còn bộ kiểm trên đúng SHA, verifier, thử tải theo phạm vi và hai phiếu UAT đã ký. CI giữ tắt theo quyết định hiện hành. |
| G8 Ngoài code | Chưa | Anh Tuấn chưa có ngày bàn giao máy. Còn các đầu mối M1/M2/M3/M6, duyệt tài liệu nội dung phát và người trực. |

Sheet lúc 13:32 có 261 dòng, gồm 108 Hoàn thành, 137 Chưa bắt đầu, 9 Chờ review, 5 Đang làm, 1 Bị chặn và 1 Hủy. M7-110/T104, M7-111/T105 và M7-169/T163 vẫn Chưa bắt đầu. M7-260 còn Chờ review sau khi tệp video đã dọn. WP47 đối chiếu lại trạng thái với Git, bằng chứng nghiệm thu và những mẫu đã dừng. Số Sheet theo dõi tiến độ công việc.

## Gói việc

Các khoảng giờ là phần còn lại ước tính theo phạm vi từng gói. Trạng thái dưới đây giữ bằng chứng đã làm, chưa giao triển khai mới. Dùng checkout chính của .63 khi làm mã M7 và khai khóa theo gói. Giữ một làn sửa mã tại một thời điểm, tối đa hai lệnh nặng đồng thời theo luật máy. Làn đọc bằng chứng và việc người duyệt có thể chạy cùng khi không tranh tệp.

| WP | Phần còn lại và tiêu chí đạt | Phạm vi ghi và tệp nóng | Phụ thuộc, rủi ro | Mốc · ước lượng · trạng thái |
|---|---|---|---|---|
| WP41 Nghiệm thu video ngắn | Chốt một ứng viên còn mở được trên dev. Toàn xem nội dung và bao bì, duyệt, đối chiếu gói `READY`, SHA và nhãn AI. Chạy T104/T105 theo phiếu rồi ký Mốc 1. | Phiếu UAT và bằng chứng gói. Màn duyệt chỉ sửa nếu phát hiện lỗi. | Cần Toàn chọn và duyệt. Sáu ứng viên `IN_QA` là mốc ghi nhận 04/12, cần đọc lại khi vào ca. | C · 8–12 giờ · chờ Toàn |
| WP42 Hoàn thiện video ngắn thực tế | Rà phần m7.325 trên .63, giữ bằng chứng biên nhận và phân biệt ảnh tĩnh chủ ý với đứng hình lỗi. Kiểm ranh giới cảnh theo lời đọc. Với Flow, chỉ thử một cảnh 360p sau m7.324 rồi mới chạy một lượt sạch qua AUTO_CHECK 17/17. So bằng mắt ảnh tham chiếu, bao bì và quy trình pha, kiểm độ phân giải và tối đa một hình mờ. | `Application/Studio`, `Domain/Studio`, kiểm clip, dựng và các test lọc. Tệp nóng dùng chung với WP51/52. | Flow chờ Toàn. Ảnh tĩnh trên Studio là phương án nếu thiếu ứng viên WP41. Rủi ro hình hợp lệ dù điểm tự động đạt. | A/B · 12–20 giờ, chưa tính lượt nhà cung cấp chờ · mã nền đã có, phần kiểm lại mở |
| WP43 Kiểm bảo mật và ký worker | Ghi bằng chứng T176/T180/T181 và gói worker đã ký. Khép mục cổng tương ứng, đối chiếu cấu hình và kết quả xử lý bí mật với phiên lead. | `Api/Security`, `deploy/worker-ubuntu`, mục cổng. | Verifier WP47, phiên lead theo D-m7-196. | C · 4–8 giờ · mã đã có, chờ kiểm độc lập |
| WP44 Sao lưu, khôi phục và cảnh báo | Chốt quyền đọc sequence, lịch sao lưu, quyền ghi nơi chép và người nhận cảnh báo. Sao lưu DB và kho tệp, phục hồi vào môi trường tách riêng, so mẫu và đo thời gian khôi phục. | `deploy` phần backup, runbook và biên bản diễn tập. | m7.309, quyền ghi theo D-m7-185. Rủi ro bản sao không đủ kho tệp. | B/C · 8–12 giờ · đã diễn tập máy tạm |
| WP45 Chạy web xu hướng và chương trình | Ghi kết quả kiểm tự động phần xu hướng rồi chạy UI nhập xu hướng → báo cáo/ánh xạ SKU và phiên mẫu → dựng bảng → duyệt bảng. Ghim kết quả theo phiên, ảnh và SHA. | `web/src/app/(khung)/(chuong-trinh)`, web xu hướng và ca UI liên quan. | Dữ liệu MẪU và phiên thử, WP49 nối bước master. | A/B · 6–10 giờ · mã đã có, chờ chạy UI đầu-cuối |
| WP46 Kiểm M1/M2/M3 | Kiểm đúng hợp đồng ở hai trạng thái SKU, một lần đọc phiên M3, một ca M1 thiếu danh mục phải chặn công dụng. Ghi phiên bản hai phía và đầu ra. | `Infrastructure/Integration`, cấu hình adapter dev và ca hợp đồng. | M12 và Phúc gỡ tài khoản máy, danh mục và phiên thử. Cờ đúng phạm vi dev đã giao. | B · 8–14 giờ sau khi có quyền · mã adapter đã có, chờ nối thử |
| WP47 Bộ kiểm ở bản ứng viên và dọn sổ | Bổ sung các thay đổi chạm vùng cổng còn thiếu. Chấm lại 6 mục cần sửa và 58 mục chờ. Chạy một bộ kiểm được giao ở SHA đã chốt, kiểm tải theo phạm vi và đối chiếu Sheet cùng bằng chứng UAT. | `docs/06-tracking`, test còn đỏ, mã đúng vùng phát hiện. Tệp nóng dùng chung, khóa `@bo-kiem-du` khi chạy bộ đủ. | Cần ứng viên ổn định và verifier độc lập. Có thể đối chiếu sổ trước khi chạy bộ đủ. | C · 18–28 giờ · mở phần đối chiếu, còn chờ cổng cuối |
| WP48 Lên máy chạy thật | Chốt phụ lục hợp đồng, edge, chứng chỉ, registry/CD. Lên đúng ứng viên đã nghiệm thu, kiểm khói và thử quay lui trên máy đích. | `deploy` M7 và `C:/Projects/deploy/MODULE_DEPLOY_CONTRACT.md` do phiên lead giữ. | Máy Anh Tuấn, WP44/47/50, duyệt bật riêng. | D · 20–36 giờ sau bàn giao · chờ máy |
| WP49 Chương trình 70 phút, thu hồi và tín hiệu M6 | Chạy master 4.200 giây từ phiên thử theo UI, đo ráp cùng tải/lưu tệp. Chạy ca T162 hai lần phát trên bản ứng viên, đối chiếu TO-11 và một ca M6 nhận tín hiệu. Giữ nhập tệp số bán tới khi có hợp đồng phía M3. | `Application/Program`, lịch phát, tín hiệu và test T162/TC-NPERF-003. Phần adapter cùng WP46 chạy nối tiếp. | WP45, Tài chốt tên event/bên nhận và m7.308. Rủi ro đủ thời lượng kỹ thuật nhưng thiếu luồng phát thật. | B/C · 16–28 giờ · phần phía M7 có mã, chờ chứng minh đầu-cuối |
| WP50 Chuẩn bị gói triển khai phía M7 | Hoàn tất quyết định danh tính S3, khóa cờ mặc định, phiếu T171–T174 và bài quay lui. Chạy kiểm trên máy đích khi được giao. | `deploy/compose`, kiểm khói và runbook M7. Tệp nóng dùng chung WP48. | m7.310, máy Anh Tuấn và phiên lead giữ hợp đồng. | C/D · 6–12 giờ trước máy · tầng phủ đã có |
| WP51 Loại và tỉ lệ video | Đối chiếu UI tạo theo loại ACTIVE, một lượt mẫu khác 9:16, và hồ sơ đầu ra/clip/manifest khớp cùng tỉ lệ. | Web tạo/Cấu hình video ngắn, hồ sơ đầu ra và test tương ứng. | Cần chọn ca thử phù hợp nhà cung cấp được phép. | B · 4–8 giờ · mã đã có, chờ ca đầu-cuối |
| WP52 Video hội thoại nhiều người | Xác nhận một ứng viên hai giọng lấy từ mẫu giọng, phụ đề theo người và kiểm lời đọc/tự động đạt. Chốt riêng ca cần dùng cho UAT. | Prompt, kịch bản, TTS và phụ đề. Tệp nóng dùng chung WP42. | Ảnh/giọng phù hợp, tuyến tạo clip được phép. | B/C · 6–10 giờ · mã đã có, chờ nghiệm thu theo ca |

## Đường găng và hai sóng đầu đề xuất

| Mốc | Trình tự | Cửa kiểm |
|---|---|---|
| A. Ghim ứng viên | WP41 kiểm danh sách video còn duyệt được. WP42 rà diff .63 và chứng cứ biên nhận. WP47 đối chiếu sổ cổng và Sheet bằng lượt đọc. | Có tên ứng viên, SHA, phạm vi gói và quyết định về cách nghiệm thu Mốc 1. |
| B. Chạy đầu-cuối trên dev | WP45 → WP49 để dựng chủ động với dữ liệu MẪU/giả lập hợp đồng. WP46 thử những điểm nối đã đủ quyền. WP44 hoàn tất bài sao lưu trên bản được giao. | Video/gói đạt phiếu nội bộ, master 4.200 giây, ca chặn và các điểm nối ghi rõ bằng chứng. |
| C. Nghiệm thu | WP41 và T163 có người thật làm theo phiếu, WP47 có kết quả đúng SHA, WP44 ghi nhận khôi phục/cảnh báo. | Biên bản hai đợt và danh sách cổng đã chấm lại. |
| D. Lên chạy thật | WP50 → WP48 khi máy đã bàn giao và Lead chốt. | Kiểm khói, quay lui và công tắc theo hợp đồng đã duyệt. Chưa có ngày. |

1. **Sóng 1 đề xuất 08–09/12 nếu giao kịp.** Toàn xem ứng viên WP41. Một làn M7 rà phần biên nhận/RENDER m7.325 đang dở và xác định ca ảnh tĩnh cần có nếu thiếu ứng viên. Một làn chỉ đọc đối chiếu cổng và Sheet cho WP47. Chốt các đầu mối WP44/WP46. Hoạt động Flow tiếp tục chờ m7.324.
2. **Sóng 2 đề xuất 10–12/12 theo kết quả sóng 1.** Ưu tiên chạy UI WP45 và chương trình thử WP49. M1/M2/M3 thử khi đủ điều kiện WP46. Làm WP44 khi Toàn đã chốt. Chạy bộ đủ sau khi đã ghim ứng viên. Ngày 12/12 là điểm kiểm tiến độ đề xuất, chưa phải cam kết nghiệm thu hoặc lên chạy thật.

Phạm vi thời gian đề xuất cho làn kỹ thuật: sóng 1 dành 4–8 giờ rà ứng viên và phần mã dở, còn việc chọn/duyệt và đối chiếu sổ do các đầu mối riêng làm. Sóng 2 dành 6–10 giờ cho WP45 và 8–12 giờ cho lượt master đầu tiên của WP49. Phần còn lại của WP49, WP44 và bộ kiểm cuối đi theo điều kiện đã nêu ở bảng gói việc.

## Việc ngoài code

| Việc | Ai gỡ | Cần trước | Trạng thái |
|---|---|---|---|
| Chọn ứng viên, duyệt và ký Mốc 1/Mốc 2 | Toàn | WP41, T163 và mốc C | Chờ. Ứng viên lấy từ video còn mở được trên dev. |
| Kiểm tài khoản Flow trước bài thử 360p | Toàn | Trước phần Flow của WP42 | m7.324, giữ chờ theo D-m7-220. |
| Tài khoản máy ops-core, danh mục câu công dụng, phiên Giờ Vàng thử | M12, Phúc và phiên lead | Trước WP46/B | Chưa có xác nhận đủ. |
| Tên sự kiện và bên nhận M6 | Tài và Toàn | Trước thử M6/WP49 | Còn DL-O17 và m7.308. |
| Sao lưu ngoài máy, quyền ghi, kênh cảnh báo và người trực | Toàn, Anh Tuấn khi cần quyền máy | Trước WP44/C | D-m7-185 đã chốt .99 và Toàn giữ khóa. Còn m7.309 và quyền ghi. |
| Máy M7, chứng chỉ, registry/CD và phụ lục triển khai | Anh Tuấn và phiên lead | Trước WP48/D | Máy chưa có ngày. |
| Dữ liệu thật, giấy xác nhận, câu công dụng, CTA và nhãn bắt buộc | Toàn, chú Dũng hoặc người phụ trách nội dung theo thẩm quyền | Trước phát công khai | Dev dùng dữ liệu MẪU. |
| Phát hiện bí mật lịch sử của sáu repo | Toàn và phiên lead | Trước cổng G3 | D-m7-196, chưa thấy xác nhận hoàn tất. |

## Các việc Toàn cần chốt

- **m7.326 (đề xuất mới)** · Dùng một ứng viên còn xem được để bắt đầu WP41, hoặc lập một ca ảnh tĩnh chạy qua Studio và kiểm đầy đủ nếu các ứng viên hiện có không phù hợp. Đề xuất xem các ứng viên hiện có trước.
- **m7.308** · Duyệt DL-397/398/400/401 theo phiên bản hiện hành. Ưu tiên phần tên/điều kiện tín hiệu M6 và điều kiện năng lực ráp master khi chốt ca thử.
- **m7.309, m7.310** · Chốt quyền đọc, khóa/nơi lưu, lịch và cảnh báo sao lưu. Chốt danh tính S3 trước khi lên máy riêng.
- **m7.307, m7.311** · Rà cảnh người cầm sản phẩm theo D-m7-217 khi chuẩn bị ca video mới. Nguồn xu hướng giữ nhập tay tới khi Toàn chốt từng nguồn tự động.

## Mốc đã qua và bản tối thiểu

- **15/11 và 30/11 đã qua.** Bằng chứng cho luồng video ngắn hiện có trên dev. Chương trình 70 phút, ca nối thật, nghiệm thu và triển khai máy đích còn các bước ở trên. Đặt mốc chạy thật sau khi có ngày bàn giao máy và đầu ra ở mốc C.
- **Bản tối thiểu hiện tại.** Dev .63 dùng dữ liệu MẪU để xem, duyệt thử và xuất gói nội bộ từ một video còn dùng được. Nếu thiếu ứng viên phù hợp, chọn ca ảnh tĩnh qua Studio theo m7.326. Mốc 2 có thể tập dượt UI và master bằng hợp đồng giả lập trong lúc chờ kết nối thật.
