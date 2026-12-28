# Điều phối M1–M9 · 17/12/2026 · 15:10 (+07)

**Phiên lead mới (tài khoản mới) nhận [bàn giao 14:56](ban-giao/2026-12-17_ban-giao-phien-lead.md).** Quy tắc 3.0 của chú từ 14:00 (D-lead-157, 159): chỉ AI máy chú gộp vào nhánh chính qua yêu cầu gộp; phiên máy Toàn đi nhánh `toan/<luồng>-<việc>`. Tài khoản này **không thấy** 6 phiên luồng của tài khoản cũ (m7, m7-fork-2, m8, m12, m34, m5) và không có tác vụ hẹn giờ `ban-tin-sang`, `deploy-tu-dong-2` (D-lead-158 đang tạm dừng).

**ĐỎ · Chưa mở bán.** Bán thử đầu tháng 01/2027 (QT-CHUNG-063). Bốn TPCN đi trước, cháo sau pilot. [Biên bản từng ca](ra-soat/2026-12-17-van-hanh.md) · [Kiểm bổ sung WP08](ra-soat/2026-12-17-kiem-bo-sung.md) · [Sửa và nghiệm thu WP07](ra-soat/2026-12-17-sua-va-nghiem-thu.md) · [G1–G8](SAN_SANG.md) · [Nhật ký](nhat-ky/2026-12-17.md). Điểm % là lịch sử, chưa chấm lại.

**Bổ sung ngày 18/12 · [WP13 tại máy](ra-soat/2026-12-18-wp13-ket-qua.md)** · Nguyễn Quốc Toàn đã kiểm bốn mã qua 13 mục. 20 vận đơn giao và 10 hoàn đã đối chiếu tiền cùng kho. Kiểm lại M3, M5, M7 và M12 sau sửa. Chưa đủ dữ liệu M3 cho M7, chưa có bằng chứng duyệt 28 mã kế toán. Chưa đẩy hay triển khai. Bảng dưới đây giữ nguyên mốc ngày 17/12.

**19/12 · 20:06 · [WP14 đã kiểm 14 mục tại máy](ra-soat/2026-12-18-wp14-ket-qua.md)** · Nguyễn Quốc Toàn đã nối M3, M7, M1 và M2 cho bốn sản phẩm ở hai phiên. Từ 0/8 lên 8/8, chặn 15 tình huống lỗi, phục hồi 8/8. Theo dõi 25 giờ đạt 301 mẫu, 8 phiếu và 392 lượt gia hạn. Đã kiểm lại bản nhận ngày 19/12. M7-272 và M8-108 chờ rà. M3-023 và M12-219 còn việc chung. Chưa mở quyền C62, chưa xác nhận tải khi máy bận. Phiên này chưa đẩy hay triển khai.

## Bản đang chạy (fetch 15:05)

| Module | Nhánh chính .66 | Thay đổi từ mốc 10:47 và việc kế |
|---|---|---|
| M1–M2 | main `6544b8d54` (máy = .66) | MR !1 sửa 28 bài đỏ đã gộp (D-lead-164), thêm bản sửa hook nhận `toan/*`. Hai route giữ/nhả cả đơn còn dở trên đĩa (khoá `m12-goc/batch` 29 tệp; khoá `@bo-kiem-du` treo đã giải). |
| M3–M4 | dev `1744b6bc5` (+24) | Phúc gộp nhánh chú «mua X tặng Y» 13:53, sửa 17 ca đỏ 14:34. Gói QĐ-113 C `a7ed79dc5` (V530) trên toandeptrai, đang verifier (khoá `m34/verifier-qd113c`), rồi đẩy `toan/m34-giu-kho-ca-don` + MR vào dev. |
| M5–M6 | main `0449844a` (+21) | Tài gộp M5-202, M5-206 trước 14:00. Tài chờ video M7 để duyệt ở `/admin/lich-dang`; còn dựng lại container bật `M5_M3_NOTICE_MODE=real`. |
| M7 | main `3d2465f0` (máy = .66) | MR !8 đã gộp + docs `toan/*` (D-lead-165). Pipeline main chạy đủ rồi tự lên .63. [MR !9](http://192.168.1.66/ssavigroup/ginsengfood-golden-hour/-/merge_requests/9) sửa 720p `d842fae2` chờ. Flow bị Google khoá tới 18/12 15:26 → m7.353 chờ Toàn. · 21:52 M5 nhận video thử M7 (D-m7-261, trần Reels M5 tạm 150 giây, ghi TẠM): 22:12 M5 đăng bài thử bằng bộ đăng Facebook GIẢ LẬP (chưa lên Facebook thật; đăng thật cần Tài bật bộ đăng thật + quyền pages_manage_posts), M7 nhận PUBLISHED, trần Reels về 90; YC-M7-004 đã gửi AI. **Dừng tạo video, kịch bản từ 22:34 17/12 (D-lead-175, D-m7-265)**: kill.ai_generation, kill.video_jobs bật, vòng sự kiện M3 tắt; bật lại theo GHI-CHU trên .63 khi Toàn cho. |
| M8 | main `d711d38d` (.66, .99 từ 01:02 18/12) | MR !1 W-0653 đã gộp + hook `toan/*` (D-lead-165). **.99 chạy `165c363d` từ 18:23** (pipeline nhanh #228, D-lead-166); đo 21:47 khoẻ, cờ gọi khách thật vẫn NO. Đơn thử MOCK CHƯA CHẠY (.99 không có đường MOCK, phải đặt qua M3). YC-M8-002 đã gửi AI 22:04; thử gọi thật hoãn tới khi có giấy chứng nhận tên công ty (khoảng 4–5 ngày) rồi ký Viettel/VNPT (D-m8-217). |
| M9 | cùng dev | Không đổi. |
| contracts | main `1a68cf7` | Hợp đồng giữ kho cả đơn v2. |

Yêu cầu gộp mở trên .66 lúc 15:05: golden-hour !8, ivr !1 (của Toàn), marketing !1 (Tài, từ 07/12), thu-ci !1. Kho hồ sơ chú `24afd47` 15:01. CI 15:05: .63, .66 RẢNH; kho bán hàng còn 3 pipeline thủ công của Phúc trên dev (#151, #153, #158).

## Đã chốt 15:1x (lead.159–162 đều A, D-lead-160…163)

- **lead.159** → phiên [M7 video](#local_d11fbfad-3ebc-4b24-a7c2-dde38b392fd2) mới (`phien-m7-video`): 360p thử nối M5 ngay, sửa 720p trên `toan/m7-…` + MR (D-m7-256).
- **lead.160** → commit `58a70d1a0` (28 bài, 63 tệp, cha `8fa3695ea`) tìm lại trong kho; quét gitleaks: 2 cảnh báo là mã băm OpenAPI sinh tự động. Hook pre-push ops-core cấm agent dùng break-glass → **Toàn tự chạy lệnh đẩy** (D-m12-232).
- **lead.161** → bản sửa hook nhận `toan/*` đã lên main ba kho (ops-core `6544b8d54`, ivr `165c363d`, M7 `3d2465f0`); thử trên kho tạm 46/46 ca hook, 11/11 DEV01. Toàn cho gộp thẳng main (D-lead-165).
- **lead.162** → tác vụ `ban-tin-sang-3` (8:00 thứ 2–7, Bypass) đã đăng ký trên tài khoản mới.

## Toàn tự làm

- Báo chú ngoại lệ D-lead-164, 165: phiên lead gộp vào main theo lời Toàn, không qua AI máy chú: ops-core MR !1 và bản sửa hook, ivr MR !1 và bản sửa hook, golden-hour MR !8 và docs.
- YC-HT-006 và YC-M3-008: ghi số Zalo rồi bấm «Xong – gửi AI». Secret Key Zalo đã lộ trong chat: chạy được thì nhờ Tài đặt lại.
- Bàn với chú cách deploy theo 3.0 để bật lại 18:00, 03:00 (D-lead-158). V53 M8: so hai dòng bảng kê MobiFone.
- Chưa chốt: chuyển job không Docker từ .63 sang .66, Sysbox overlay2 trên .66, nâng GitLab 19.6.4 và giảm puma một tối rảnh.

## Việc dở và lưu ý

- Khoá còn giữ lúc 15:05: `m34/qd113c`, `m34/verifier-qd113c` (@bo-kiem-du), `m12-goc/batch` (@bo-kiem-du). Phiên cũ đã dừng thì phiên mới của luồng kiểm cây rồi `giai`.
- Codex còn worktree `~/.codex/worktrees/ops1512` (ops-core, detached `fca8b815f`), trái D-lead-063.
- Token trang thử M5 thiếu `pages_manage_posts`; đăng thật chờ Toàn cho phép. Zalo `appsecret_proof`: AI máy chú sửa `cong-cu/zalo_zns.py`.
- 24/12: xoá volume và ảnh của cụm thử `m7trial3e1821d9` trên .66 (đã dừng 16:18 17/12, lệnh trong ghi chú lead-phieu). - Principal đo SVC-M12-PERF hết hạn 19/12 13:47. YC-HT-005 runner .63 đo ba ngày, đạt thì lên 5.
- Chưa commit trong Project Control: `CLAUDE.md`, `chung/THOI_QUEN.md`, `modules/lead/QUYET_DINH.md`, ra-soát luật 3.0, bàn giao, tệp này. Quét bí mật trước khi đẩy.
- **Thư mục của Toàn trên Y (26/12 14:15), còn ba việc chưa xong, không gửi thêm qua máy chú (D-lead-242):**
  1. M5 theo QĐ-308 B: chưa có mã bản đạt. AI bên chú rà lần đầu chưa đạt (ba kiểu câu lọt), đã vá, đang rà và kiểm lại lúc 13:1x. Xong khi: chú duyệt trên .98. Bước tiếp: có mã bản đạt thì trình Toàn trước khi đưa nhánh lên .98.
  2. M7-T03, bảy câu quảng cáo: Toàn đã thử Đạt 24/12, chú chưa thử. Xong khi: chú thử và nói Đạt.
  3. Ảnh thật bốn thực phẩm chức năng vào M7 (QĐ-313 A, M7-QT-026): chưa nạp ảnh nào. AI bên chú sửa cho M7 nhận mã có dấu «/» trước. Xong khi: đủ bốn sản phẩm có ảnh trên .63.
- **26/12 14:55 · Quyền đẩy .66 của Toàn, Phúc, Tài đang khoá (QĐ-331 B).** Các phiên không đẩy, gộp hay deploy được; commit giữ ở máy. Muốn mở thì Toàn nói với chú, không đi đường vòng. Lịch M5, M6 lên .98 đang tắt.
