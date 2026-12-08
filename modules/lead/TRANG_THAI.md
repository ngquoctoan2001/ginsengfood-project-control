# Trạng thái — lead

Mốc dữ liệu: 07/12/2026 09:45 (+07; fetch lại 09:38: không repo nào đổi từ 09:21, không khoá tệp, dọn máy không dừng gì) · lần so Git trước: 07/12 09:21 · ops-core `980984e66` · BP `dev ad3c7a68e`, `dev015 8a560d8b8`, `PhucApu de1f7ae1d`, `toandeptrai 72fe06840` · module5 `c5f798aa` · M7 `818ad0f8` · IVR `9138ebf6` · contracts `1216e06` · deploy `225c586`.

## Tình hình M1–M9

| Module | Sẵn sàng theo sổ | Bằng chứng mới và việc còn thiếu |
|---|---|---|
| M1 | M12 48% (01/12) | .99 `df6cbf04c` từ 05/12 21:36, kiểm nhanh sáng 07/12 đạt; xưởng còn chốt quy cách sau Pilot và ký nghiệm thu. |
| M2 | M12 48% (01/12) | Mẫu A1 có tồn, C9 bằng 0; U06 giữ/nhả và đối chiếu hai sổ chờ bản M3 trên .99. |
| M3 | M34 46% (01/12) | `dev ad3c7a68e` có thay đổi vận đơn/thu hồi; .99 lúc 07:43 còn `d8fdd64b3e9`. Nghiệm thu bản tối thiểu 08/12 theo D-m34-160, còn 1 ngày; báo cáo Phúc đề xuất 09/12 lên bản, 10/12 giữ hàng. Chưa thấy quyết định đổi mốc. |
| M4 | Chưa chấm riêng | `dev` có vá chăm sóc mua tiếp Messenger; luật M4-A sửa mục “mệt” sang chuyển người và luật YDH đã có bản nháp, chờ duyệt, chưa thấy kiểm .99 trên bản mới. |
| M5 | Chưa chấm lại | #225–229 đã gộp phần SMK, đăng nhập/đăng xuất, cảnh báo, tài liệu; PR #212 xung đột, còn câu luật chờ duyệt. Chờ bằng chứng SMK/Go-No-go và App Review. |
| M6 | Chưa chấm lại | #218, #222–224, #230 đã gộp phần registry, quyết định, bản khai, smoke và tài liệu. Chờ S4 .98, nguồn doanh thu M3 và hồ sơ Go/No-go. |
| M7 | 54% (30/11) | `818ad0f8` thêm ca cảnh báo thu hồi khi đang phát; máy chạy thật, ký Mốc 1 và UAT còn chờ. |
| M8 | 73% (02/12) | .99 `9138ebf6` từ 07:42; live/ready 200 và 10/10 ca mô phỏng từ ảnh chạy. Cờ gọi khách thật tắt; U10 chờ M3, cổng gọi thật chưa đạt. |
| M9 | Chưa chấm | `dev` có sửa trạng thái voucher; chưa thấy PR MISA-01 vào `dev` hoặc bằng chứng chạy mới trên .99. |

Các % trên là lần chấm gần nhất. Mốc 15/11 và 30/11 là lịch sử. Bằng chứng .99 lưu trong ops-core tại `980984e66:docs/plans/2026-12-05-theo-doi-yeu-cau-chu-dung.md`.

## Đang dở và việc chặn

- Sổ việc giao 09:45: 62 việc mở (Tài 40, Phúc 21, Toàn 1), 20 quá hạn theo sổ (Tài 13, Phúc 6, Toàn G-064), chưa đối chiếu commit (`/tinh-hinh`). Phiên app còn sống: chỉ 2 phiên lead; m12, m34, m7, m8 dừng từ 30/11–01/12, m5, m6 từ 16/11, m9 không có phiên (sổ dừng 18/11).
- 10h Tài báo lô 07/12: nhánh chú Dũng + M5 4A/4B + M6 5A/một phần 5B + YDH a3 đã gộp (git khớp, chưa lên .99: backend .99 `de1f7ae1d`); thanh toán 1.1–1.4 chờ Phúc rà (V466); xin lùi M4 3.5–3.11, M6 5B, YDH 6.2–6.6, MISA, ngày mới gửi tối 07/12. Thêm G-066…G-070 theo D-lead-075.
- GitLab .66 (D-lead-076): bước 1–4/7 xong 07/12 16:0x: `root` mang email tech@; duyệt 4 tài khoản, nhóm SSAVIGROUP: Toàn Owner, Phúc, Tài, chú Dũng Developer; tắt đăng ký; phiên vào `ssv` bằng khoá. Máy: 20 nhân, 33 GB RAM, `/data` 275 GB trống, ra Internet được, `gitlab-runner` có sẵn chưa đăng ký, chưa Docker, `sudo` cần mật khẩu. Bước 2: 6 kho Private rỗng (ops-core, business-platform, marketing, golden-hour, ivr, contracts), Phúc Maintainer business-platform, Tài Maintainer marketing; không đưa deploy, Project Control, M4-PLAN, bao-cao-tuan. Toàn đang cài Docker (data-root `/data/docker`). Bước 3 (D-lead-077, cách A): đã đẩy code 6 repo bằng `toan.it`, kiểm khớp nhánh/tag/nhánh chính; nhánh mặc định và khoá: bán hàng `master` (khoá `master`, `dev`), còn lại `main`. Bước 4: 6 kho cùng tên trong nhóm tech@ `ssavigroup-group1` trên gitlab.com, .66 tự đẩy sang mỗi khi có push, lần đầu kiểm khớp từng nhánh và tag. Bước 5 chỉ chạy thử (Toàn bảo 07/12): runner Docker `may-66-docker` tag `may-66` chạy được job trong kho thử `thu-ci`; CI 6 kho thật tắt tới bước 6; kho image + HTTPS làm khi chuyển kho đầu tiên. Hướng dẫn Phúc, Tài + quy ước máy chú Dũng soạn xong (`ra-soat/2026-12-07-gitlab66/`); Toàn đã nhắn Phúc, đang dán ở máy chú. Phần chuẩn bị của Tài lead làm thay 16:4x (Toàn bảo): module5 không có secret/biến Actions, deploy .98 làm tay build tại máy, khoá chỉ đọc của .98 gắn vào .66 và đã thử đọc được, Auto DevOps tắt; Tài chỉ còn đăng nhập, đổi mật khẩu, gắn khoá SSH, đổi remote máy mình. **Kho marketing chuyển hẳn sang .66 16:5x (D-lead-078)**: .98 và bản clone máy Toàn kéo từ .66, CI bật (chưa có cấu hình); GitHub module5 đã Archive. **D-lead-079 (19:5x): ops-core, golden-hour, ivr chuyển chỗ chính sang .66**; M7 xong hẳn (.63 kéo từ .66); ops-core, ivr đẩy kèm gitlab.com làm cầu nối CI tới khi phiên m12, m8 chuyển CI (đã giao, chờ .99 tin kho image). Kho image `192.168.1.66:5050` chạy. 21:1x: .99, .63 tin kho image (Toàn chạy sudo, reload không dừng app); runner .63 cho ops-core/ivr và 2 runner kho bán hàng đăng ký vào .66 (online); Chốt 21:3x: M5/M6, M7, M8 chuyển hẳn (M8 deploy .99 từ .66 đạt 21:02, `103d1e754`); M12 code ở .66, pipeline .66 #33 chạy, deploy từ .66 chờ Toàn gõ "ok m12.295" **trong phiên m12** (phiên không nhận lời chuyển qua lead), xong thì m12 bỏ đẩy gitlab.com. Kho bán hàng + contracts đồng bộ sang .66 lúc 21:3x, 6 gương tech@ khớp. Luật chung Claude + Codex (D-lead-080) đã commit, đẩy `50b92ab`. GitHub ngquoctoan2001 ops-core, golden-hour-video, ivr **giữ**, `origin` đẩy kèm (D-lead-081; đã tua GitHub tới `2352b16b4`, `103d1e754`, M7 sẵn khớp). Toàn còn: Archive gitlab.com nqt20102001 ivr (giờ) và ops-core (sau deploy M12) rồi báo m8 gỡ khoá deploy cũ trên .99. Phúc: chuyển kho bán hàng dứt điểm 08/12, còn chép image, deploy token .99, 3 biến, sửa CI (tệp `2026-12-07_chuyen-dut-diem_Phuc.md`). 11 nhánh `chudung/` ops-core/ivr đã gộp hết vào `main` nên code đủ trên .66; kho bán hàng: máy chú đẩy nhánh lên GitHub `PhucApu` (không phải gitlab.com) → mỗi lần đồng bộ .66 phải lấy thêm nhánh chú từ GitHub `PhucApu`. Tới bước 6, mỗi lượt lead đẩy lại code sang .66.
- Phúc G-003 quá hạn 05/12, Tài G-030 quá hạn 06/12, lô giao Phúc/Tài tới hạn 07/12; bản nháp tin và [phiếu giao](viec-giao.md) đã có, sổ chưa xác nhận gửi. Nếu giữ lịch 08/12 thì ưu tiên cặp bản .99 và ca U05/U06/U08/U10. `dev` có V465; phối hợp cấp số V466+ cho V456–V458 của Toàn và V456 Tài báo dùng. Thanh toán đơn theo D-lead-073 giữ COD + VNPAY; Phúc rà phần giờ vàng/giỏ của đợt gỡ SePay/QR.
- G-064 hạn 06/12 còn mở theo sổ. M5/M6 cần bằng chứng .98 (bao gồm SMK/S4) và dữ liệu nối M3. GitHub Actions trên `c5f798aa` chưa khởi chạy do Billing. [CI main](https://github.com/sasamviet-ai/module5/actions/runs/47724799445/job/146320453138)
- Sheet khoảng 09:20 trả 12 hàng Bị chặn: M12-011/012/145/146, M3-020/165, M6-002/004, M7-009/260, M8-005/006. M12-145/146 cần đối chiếu phần đã kiểm .99. M4/M5/M9 có 0 hàng mang nhãn này.
- Báo cáo 30/11–05/12 đã đủ Toàn, Phúc, Tài và bản rà Tài. Bản báo cáo riêng của Toàn đã được duyệt. Word tổng hợp `BÁO CÁO M1-M8 05-12-2026.docx` chờ Toàn đọc và gửi chú Dũng. Báo cáo đầu ngày của Tài trong M4-PLAN mới nhất 27/11.
- LEAD-WP01/02/03 ghi ĐẠT từ trước; chưa thấy phiếu LEAD-WP mới đang thi công. Sổ luật gọi còn dòng L-01 cũ; phần nối hiện theo cặp bản .99. Checkout dở khi fetch: ops-core 2 sửa + 1 chưa theo dõi, BP 2 sửa, M7 và M8 mỗi repo 1 sửa, deploy 2 chưa theo dõi. Hộp thư lead 27 tệp, mới nhất 01/12 (ngoại lệ nhiều container M8 và xoay token Sheet). Bản tin sáng dùng lịch `ban-tin-sang-team-2` theo sổ 05/12.

## Cần Toàn quyết

| Mã | Việc và đề xuất | Hạn / ảnh hưởng |
|---|---|---|
| lead.125 | Bản khai M6: A lưu repo (đề xuất); B gửi Anh Tuấn. #223 đã cập nhật nội dung bản khai. | 06/12 · M6-100 |
| lead.127 | Uỷ quyền DL-122: A chấp nhận một lần (đề xuất); B Tài ký lại. | Chờ chốt hồ sơ |
| lead.128 | YouTube M5: A dời sau pilot Messenger (đề xuất); B chốt hạn mới. | Các hạn cũ 18/11–02/12 đã qua |
| lead.139 | GitLab .66 theo thư Phúc: A tạo lại khoá SSH máy chủ .66 + bật kho image HTTP `192.168.1.66:5050` (Phúc khai `insecure-registries`; không nhờ Anh Tuấn DNS/HTTPS, Toàn 07/12 19:3x) (đề xuất); B chỉ tạo lại khoá SSH. | Chặn chuyển kho bán hàng |
| m34.180 | A gỡ route by-code cổng 80 sau khi log .99 đủ 7 ngày không còn lượt qua cổng này (đề xuất); B giữ. | Lượt .99 tiếp, M3-191 |
| m7.307–311 | 307 ghép ảnh thật; 308 duyệt 4 DL; 309 chốt 4 ý sao lưu; 310 tách danh tính S3 theo dịch vụ; 311 nguồn xu hướng khi cần. Mốc 1, 6 video và UAT đợt 2 chờ Toàn. | 308/309 từ 05/12 |
| m8.170 | Có/không sửa công cụ ghi nấc 1. Đề xuất có. V62 chờ luật gọi lại sáng hôm sau, V26/V53/V43/V41 chờ buổi ngồi máy. | Trước chốt cổng M8 |
| m6.20, m9.10/11 | Mốc cũ đã qua. Kiểm lại biên bản M6, Phúc nhận bàn giao M9 và bằng chứng CI trước khi dùng phương án cũ. | Chờ cập nhật luồng |

Đã đóng theo quyết định: lead.120–124, 126, 129–130, 131–138 (D-lead-076: GitLab .66 là chỗ chính, tech@ dự phòng; D-lead-075: trả lời 20 câu luật Tài, phần luật nghiệp vụ Tài gửi chú), m5.65, m12.278–279, m8.171. Tồn chưa kiểm lại: lead.103–111, 115, 117–119.

## Kế tiếp

- M34 `/phien m34` xác nhận với Phúc bản và lịch .99, Phúc rà số migration với Tài, phối hợp m12/m8 kiểm U05/U06/U08/U10. M5/M6 `/phien m5`, `/phien m6` trước khi rà lại SHA mới và bằng chứng .98. M9 `/ke-hoach m9` khi có mốc MISA mới.
- Việc ngoài code cập nhật tại [VIEC_NGOAI.md](VIEC_NGOAI.md). Lô việc gửi Tài/Phúc ở [tin nháp](ra-soat/2026-12-05-tin-phuc-tai.md).
