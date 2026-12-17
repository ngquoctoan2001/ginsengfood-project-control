# Bàn giao phiên lead · 17/12/2026 14:56

Phiên lead cũ sắp hết lượt dùng của tài khoản. Phiên mới mở ở `C:\Projects\Project Control`, gõ `/phien lead`, đọc tệp này trước.
Tệp công khai: không có khoá, số điện thoại hay dữ liệu khách.

## 1. Luật mới hôm nay (đã ghi vào `CLAUDE.md`, `chung/THOI_QUEN.md`)

- **Quy tắc 3.0 của chú** (QĐ-128 A, từ 14:00 17/12; D-lead-157, D-lead-159).
  - Chỉ AI máy chú gộp vào nhánh chính, qua yêu cầu gộp. Phiên máy Toàn không gộp tay, không đẩy thẳng `main`/`dev`.
  - Sửa code thì làm trên nhánh `toan/<luồng>-<việc>` và mở yêu cầu gộp, ghi loại thay đổi theo A5 (loại 2 kho, dữ liệu, cấu hình: Toàn kiểm thử Đạt).
  - Kho có hook «chỉ một nhánh main» (ops-core, ivr, có thể M7) chặn tạo nhánh trên máy. Cách vượt: dựng commit không tạo nhánh cục bộ rồi đẩy thẳng lên `refs/heads/toan/…` của .66.
- **D-lead-152:** trước khi đề xuất dựng hay deploy, chạy `bash tools/ci_dang_chay.sh [kho]`. Lệnh báo .63, .66 RẢNH/BẬN; máy BẬN thì chờ.
- **D-lead-158:** tác vụ hẹn giờ `deploy-tu-dong-2` (18:00, 03:00) **đang tạm dừng**, vì nó tự đẩy `main`, trái 3.0. Tác vụ hẹn giờ nằm theo tài khoản Claude: tài khoản mới không có tác vụ này, cũng không có `ban-tin-sang`.
- **D-lead-153:** .63 đã có sudo không mật khẩu cho ssv. Giờ cả .66, .98, .99, .63 đều có; .64 thì chưa.

## 2. Việc đang chạy

| Việc | Đã xong | Còn lại | Ai |
|---|---|---|---|
| **YC-M7-004** nối M7 ↔ M3, M5 (kế hoạch: `modules/lead/ra-soat/2026-12-17_yc-m7-004.md`) | Việc 1 đạt: M7 .63 nhận chương trình Tết Dương lịch từ M3 .99, tạo 352 việc. Việc 2: thông hai chiều. Hai chìa đã đặt, CA M7 đã nối vào M5, MR 24 module5 đã gộp, .98 chạy M5 `6a94b909`, cờ hai bên đã bật, verifier ĐẠT cả hai phía | Chưa có video thử: tải 720p của Flow lỗi lúc 14:39. Chờ Toàn chọn: sửa 720p trên nhánh `toan/m7-…` **và** dùng tạm bản 360p (`flow.download_quality=ORIGINAL`) để thử ngay. Có video thì Toàn bấm QA, Duyệt trong Studio M7, Tài duyệt ở M5 `/admin/lich-dang`. Đăng thật chờ Toàn cho phép; token trang thử còn thiếu `pages_manage_posts`. Phiếu Word chưa điền, điền khi xong | phiên M7, Tài, Toàn |
| **YC-M3-008 / QĐ-113 C** giữ kho cả đơn (D-lead-155…157) | Hợp đồng `ginsengfood-contracts` `1a68cf7` đã đẩy .66. Có số đo nền: một đơn tối đa 25 dòng xong trong 7 giây; 3 đơn cùng lúc thì không cỡ nào đạt. Phiếu đã điền Việc 1 và Việc 2 (đang làm), chưa ghi Zalo, chưa gửi | M12: code hai route batch trên nhánh `toan/m12-giu-kho-ca-don`. Commit sửa 28 bài đỏ đã dựng, **chờ Toàn cho phép trong phiên M12** để đẩy lên `toan/m12-sua-28-bai-do` kèm MR. M34: commit `a7ed79dc5` (28 tệp, migration V530) đang chờ verifier, rồi đẩy `toan/m34-giu-kho-ca-don` kèm MR vào `dev`, gửi Phúc tệp `modules/m34/2026-12-17_giu-kho-ca-don_Phuc.md`. Sau đó đo lại, chốt trần mới (p99 dưới 3,5 giây khi 3 đơn cùng lúc, tối đa 100), ghi vào phiếu. Principal đo SVC-M12-PERF hết hạn 19/12 13:47 | phiên M12, M34 |
| **YC-HT-005** runner .63 | Xong, đã gửi AI: `may-63-docker` limit 4, concurrent 6, `service_cpus=2`; đã xoá mục `may-63` cũ trỏ gitlab.com (D-lead-149, 150) | AI máy chú đo ba ngày; đạt thì lên 5 | — |
| **YC-HT-006** khoá Zalo trên máy chú | Toàn đã nạp ba biến; `zalo-kiem` báo SẴN SÀNG GỬI. Phiếu đã điền | Tin thử lỗi -1241 `Invalid appsecret_proof`: công cụ `cong-cu/zalo_zns.py` của chú không gửi header `appsecret_proof`, AI máy chú sửa. **Toàn ghi số Zalo rồi bấm «Xong – gửi AI».** Secret Key đã lộ trong chat: sau khi chạy được, nhờ Tài đặt lại | Toàn, AI máy chú |
| **M8** ivr | V62, V77, V88 đã lên `main` .66 trước 14:00. Nhánh `toan/m8-w0653-khoa-alpine` (`3552ba1e`) và [MR !1](http://192.168.1.66/ssavigroup/ginsengfood-ivr/-/merge_requests/1) đã mở | Chờ AI máy chú gộp và đưa lên .99; chưa gộp thì mọi lượt dựng ảnh ivr đỏ. Sau đó M8 sửa bản nháp Giờ Vàng bản 3 trên .99 (cần Chrome của Toàn) và M34 ghim hash draft.54 `597531f6…`. V53 đối soát CDR: còn Toàn so hai dòng bảng kê MobiFone | phiên M8, AI máy chú |
| **M7 fork** nút Claude soạn đặc tả | Chạy trên .63. [MR !8](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/8) sửa lỗi loại Giờ Vàng | Chờ AI máy chú gộp | phiên M7 fork |
| **GY-M7-013** bài đỏ main M7 | Codex đang sửa (khoá `m7/cdx-gy013`) | Theo 3.0 phải đi nhánh + MR | Codex |
| **M5 / Tài** | Chìa trạm báo việc M3 đã đặt trên .98 (`M3_ADMIN_NOTIFICATION_TOKEN`, D-lead-154) | Tài dựng lại container và bật `M5_M3_NOTICE_MODE=real`. Tài chờ video M7 để duyệt | Tài |

## 3. Chờ Toàn quyết hoặc tự làm

1. Video M7: sửa 720p trên nhánh **và** dùng 360p thử nối M5 hôm nay (phiên lead đề xuất cả hai).
2. Trong phiên M12: cho đẩy commit 28 bài lên `toan/m12-sua-28-bai-do` kèm MR.
3. YC-HT-006 và YC-M3-008: ghi số Zalo; bấm gửi khi xong.
4. Bàn với chú cách deploy theo 3.0 để bật lại lượt 18:00, 03:00 (D-lead-158).
5. Chưa chốt: chuyển job không cần Docker từ .63 sang .66 (bước 1), bật lại Sysbox trên .66 bằng overlay2 (bước 2); nâng GitLab 19.6.4 và giảm puma vào một tối rảnh.
6. Sửa hook «chỉ một nhánh main» và `AGENTS.md` của ops-core, ivr, M7 cho nhận `toan/*`: Toàn tự làm hoặc AI máy chú qua MR.

## 4. Phiên đang mở (app Claude, máy Toàn)

phien-m7 `local_c8db6ec3-66dd-441a-aeee-67a9e76196b0` · phien-m7-fork-2 `local_bee3b806-49fe-4cf1-b27d-30d82a13905b` ·
phien-m8 `local_1a2cf66a-fb86-4963-ad56-42cc758cb6dd` · phien-m12 `local_d233361a-7db9-4dcb-b387-5cc083490f69` ·
phien-m34 `local_b08917e0-7fa9-464d-8d46-a036ff4bbf3b` · phien-m5 `local_ddcfe589-06a1-4ee8-895d-6d47667db116`.
Nếu tài khoản mới không thấy các phiên này thì mở lại từng luồng bằng `/phien <mã>` và đọc nhật ký 17/12 của luồng.

## 5. Sổ và tệp

- Quyết định hôm nay: `modules/lead/QUYET_DINH.md` D-lead-148 tới D-lead-159.
- Chưa commit trong Project Control (lúc 14:56): `CLAUDE.md`, `chung/THOI_QUEN.md`, `modules/lead/QUYET_DINH.md`, `modules/lead/ra-soat/2026-12-17_sua-luat-3-0.md`, tệp này. Các tệp của m12, m34, m5 do phiên luồng ghi. Project Control là repo công khai: quét bí mật trước khi đẩy.
- Phiếu Word đã điền giữ bản gốc ở `modules/lead/ra-soat/2026-12-17-phieu/goc/`. Script điền phiếu nằm trong scratchpad của phiên cũ, sẽ mất. Phiên mới dùng `tools/phieu_ban_luu.py` (`to_do`, `danh_dau`, `bat_track`).
