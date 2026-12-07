# Trạng thái — M5

Cập nhật 07/12/2026 10:05 (Asia/Bangkok), phiên m5 mở lại (`/phien m5`).
Repo chuyển hẳn sang GitLab .66 `ssavigroup/ginsengfood-marketing` 07/12 16:5x (D-lead-078); GitHub `sasamviet-ai/module5` chỉ đọc.
Fetch .66 lúc 16:52: `origin/main` = `db8e0a31`; checkout `c5f798aa` sạch, trễ 5 commit (chưa pull). M4-PLAN `ebe9da565` (27/11, Tài chưa cập nhật từ đó).
Từ lượt rà 27/11 (`f9318df5`): 34 PR gộp `main`, trong đó 26 PR M5 (#197–#229). Quyết định mới nhất: D-m5-076 (05/12).
Hạn chạy thật 30/11 đã qua; mốc đang áp là **hạn chót lô việc Tài 07/12** (D-lead-072). Chưa có Go cho khách thật.
Sẵn sàng: chưa chấm lại theo thang chung (SAN_SANG bằng chứng 27/11); không dùng % cũ.

## Thay đổi từ 27/11

- 01–04/12: Tài gộp PR #201–#211: chính sách 1.1 (D-m5-074), DL-263/264 Messenger thử, bắt mã Messenger, FinalGuard G1/G2, hotline shop (M5-177, DL-268), nhánh chú Dũng CSKH-001 (#208).
- 05–06/12 (lô 07/12): #213 M5-185 sink mail CSKH · #215 M5-188 egress M12 · #221 M5-181 mẫu env .98 · #225 M5-182 đưa SMK-006/007/008/014 vào phạm vi ·
  #226 M5-183 race đổi vai (lỗi 165) · #227 M5-184 đăng xuất giữa lúc làm mới (lỗi 168) · #228 M5-186 sổ cảnh báo · #229 M5-187 cổng tài liệu, PILOT_READINESS 0.7, Go/No-go 0.2.
- 07/12 15:43 #231 M5-189 báo giá thử trên Page pilot qua biến `M5_QUOTE_ORDER_PAGE_IDS` (trống = tắt; chỉ chế độ gửi có phạm vi), DL-269 còn nháp.
  Lệch D-m5-015/039 (chặn báo giá suốt pilot) và phiếu 4.19 (chờ chú chốt báo giá ở Hub): luật báo giá do chú duyệt (D-lead-069); rà ở lượt tới, chưa bật thì chưa chặn.
- Chú Dũng đẩy nhánh mới 07/12 09:33 `chudung/m5-07122026-tai-lieu-phan-vai-facebook-va-fanpage` (tài liệu phân vai Facebook, 43 dòng), chưa gộp.
- Sheet M5 (đọc 07/12 09:58): **16 cần rà** (M5-170…172, 174…178, 181…188), **28 Cần sửa chưa cập nhật** sau lượt 27/11.

## Việc giao M5 (sổ `modules/lead/viec-giao.md`) đối chiếu git 07/12

| Việc | Hạn | Thấy trong git | Còn thiếu |
|---|---|---|---|
| G-034 luật đang chạy vào `docs/quy-tac` trên main, gửi chú | 05/12 | nhánh `m5/docs-quy-tac-0512` (05/12 10:27), **chưa gộp main** | tệp ghi "người duyệt là Toàn, Tài không gửi thẳng chú" (m5.66) |
| G-035 câu hotline + sửa 165/168 | 07/12 | 165/168 gộp (#226, #227) | câu hotline nguyên văn + số chưa thấy gửi Toàn; verifier Nguy hiểm trước khi bật |
| G-036 sink CSKH + cảnh báo + diễn tập cờ dừng + 1 ngày pilot | 07/12 | #213, #228 gộp | chưa thấy số đo diễn tập ≤ 5 giây, ngày pilot, mail thử |
| G-037 ký DL, KPI pilot, cổng tài liệu M5-121 | 07/12 | #229 gộp | `main` còn **30 DL "CẦN XÁC NHẬN"**, gồm DL-257 (D-m5-075 bắt ký trước App Review) |
| G-023 nộp App Review `pages_messaging` | 06/12 | — | chưa có biên nhận Meta; DL-257 chưa ký |
| G-024 SMK 16 ca .98 + Go/No-go có SHA ứng viên | 06/12 | bộ chạy đã sửa (#225) | Go/No-go 07/12 còn DRAFT 0.2, chờ SMK RU-24 + SHA ứng viên |
| G-015 / G-048 token cổng trạng thái đơn (Tài .98 / Phúc .99) | 06/12 | mẫu env #221 | SMK-014 PASS chưa thấy; phụ thuộc G-064 (Toàn mở cổng 8446) |
| G-038 7 việc cho khách thật | chưa ép hạn | — | sau G-035…037 |

## Cần bạn quyết

- **m5.66** Luật M5 `docs/quy-tac`: A Tài gộp lên `main` hôm nay, chú tự kéo đọc và duyệt (đúng D-lead-069), bạn đọc song song ·
  B giữ ngoài `main` tới khi bạn duyệt rồi bạn chuyển chú (như Tài đang ghi). Đề xuất A. Hạn 07/12; trễ thì luật đang chạy trên .98 vẫn chưa ai duyệt.
- Đã chốt trước đây: m5.57–65 (D-m5-071…076). Không hỏi lại nhãn "nhân viên tư vấn" (D-m5-075) và hotline thay người trực (D-m5-076).

## Việc chặn và bước tiếp

- Lô 07/12 hôm nay: còn thiếu bằng chứng ở 6/8 việc M5 (bảng trên); Tài commit M5 cuối 06/12 02:42.
- App Review: chặn bởi DL-257 chưa ký + video; khách thật vẫn chờ pháp chế đợt 2 + bạn duyệt (D-m5-072/074).
- Go/No-go: chờ SMK RU-24 trên `main` mới + SHA ứng viên; 4 ca SMK đã đưa vào phạm vi (#225).
- Rà: 16 task chưa rà (lượt mới), 28 task Cần sửa chờ Tài cập nhật dòng Sheet.
- Phiếu M5-162 (làn UI của bạn) Tài đã nhận và gộp PR #160 (`f574a2f5`); còn Cần sửa trên Sheet từ 27/11 (receipt duyệt diff R3).

Bằng chứng lượt trước: [rà 27/11](ra-soat/2026-11-27-tai.md). [SAN_SANG](SAN_SANG.md) giữ bằng chứng 27/11, cần chấm lại sau lượt rà mới.
