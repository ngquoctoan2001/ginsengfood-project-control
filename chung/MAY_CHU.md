# Máy chủ chính thức Ginsengfood (từ 13/11/2026)

Chỉ phiên `lead` sửa. Nguồn: D-lead-034, D-lead-035, D-lead-036, D-lead-037 (`modules/lead/QUYET_DINH.md`); chi tiết máy `modules/lead/may-chu/KIEM_KE_MAY_CHU.md`;
cổng vào, cổng LAN, ai gọi ai, lịch cắt: `modules/lead/may-chu/2026-11-11-ten-mien-may-chu-chinh-thuc.md`.

## Máy nào chạy gì

| Máy | Vai | Module | Ghi chú |
|---|---|---|---|
| **192.168.1.99** (`ginsengfood`, 6 nhân, 28 GB, `/data` 280 GB) | **nhà máy + bán hàng** | M1–M2 (`/data/ginsengfood-ops-core`), M3 + M4 + M9 (`/data/ginsengfood-business-platform`), app M8 (`/data/ginsengfood-ivr`) | dữ liệu dưới `/data`; `ssv` vào bằng khoá; sudo cần mật khẩu → phần root do Toàn/Anh Tuấn |
| **192.168.1.98** (mkt) | **marketing** + **cổng vào HTTPS** | M5 + M6 (`/data/ginsengfood-marketing`), giao diện chung `mkt.`; proxy Caddy `edge` (`/data/deploy/edge-98`, cổng 80/443, D-lead-057) | Tài dựng nền + app; proxy do phiên `lead` giữ (chạy thật từ 17/11 16:3x, chứng chỉ Sectigo wildcard, xem mục Cổng vào; kiểm 24/11: Caddy 2.11.9 khoẻ, HSTS còn 300 giây, thư mục `deploy/edge-98` chưa commit); RAM vẫn ~4 GB (xin trên 8 GB từ 17/11, Anh Tuấn chưa nâng) |
| 192.168.1.64 | Asterisk M8 | tổng đài tách khỏi ứng dụng M8 | ARI của ứng dụng M8 đi từ .99 |
| 192.168.1.66 | **GitLab CE 19.6.2 của công ty** (chú bảo, Anh Tuấn dựng 07/12) | `http://192.168.1.66`, chỉ HTTP, chỉ trong LAN; nhóm `SSAVIGROUP`: 6 kho Private `ginsengfood-ops-core`, `-business-platform` (Phúc Maintainer), `-marketing` (M5+M6, Tài Maintainer), `-golden-hour` (M7), `-ivr`, `-contracts`; dự án `GINSENG` rỗng để nguyên; Ubuntu 22.04, 20 nhân, 33 GB RAM, `/` 147 GB (GitLab ở `/var/opt/gitlab`), `/data` 275 GB trống; ra Internet được; `gitlab-runner` 19.6.2 đã cài, chưa đăng ký runner; chưa Docker, chưa container registry; đăng ký tài khoản đã tắt; tài khoản: `root` (email tech@ssavigroup.com, Toàn giữ trong hồ sơ Chrome "gitlab tech"), nhóm SSAVIGROUP: `toan.it` Owner, `phuc.it`, `tai.it`, `dungptn` Developer; ssh `ssv` bằng khoá máy Toàn, `sudo` không cần mật khẩu cho `ssv` (NOPASSWD, kiểm 09/12 11:1x; `ssh ssv@192.168.1.66`, bí danh `ssv` không còn trong cấu hình ssh); mật khẩu không ghi | chỗ chính của code, CI, image (D-lead-076), xong bước 4/7 + thử bước 5, bước 6 xong marketing, golden-hour; ops-core, ivr đã chuyển code, CI còn qua gitlab.com (07/12: code đã chép, tự sao sang tech@ chạy; runner Docker `may-66-docker` cho mọi kho, tag `may-66`/`docker`, 4 việc cùng lúc, đã chạy thử 1 pipeline ở kho thử `thu-ci`; CI 6 kho thật tắt tới bước 6, Auto DevOps tắt toàn máy; khoá chỉ đọc `mkt98-module5-readonly` của .98 gắn vào kho marketing, repo trên .98 kéo từ .66 qua bí danh `gitlab66-marketing` từ 16:5x; kho image HTTP `192.168.1.66:5050` (dữ liệu `/data/gitlab-registry`, đã thử đẩy bằng job token); runner dự án trên .63 (chạy trong container, không cài trên máy): `may-63-docker` (ops-core + ivr, trong `gitlab-runner-63`), `bp-ci-66` + `bp-deploy-66` (kho bán hàng, trong `gitlab-runner-bp-ci`/`-bp-deploy`), đều online 07/12; .99 và .63 tin kho image (`insecure-registries`, reload không dừng container); .63 kéo M7 từ .66 (bí danh `gitlab66-m7`, khoá chỉ đọc); chưa HTTPS); dự phòng: nhóm `ssavigroup-group1` của tech@ (tài khoản `Ssavigroup`) trên gitlab.com, 6 kho cùng tên, .66 tự đẩy sang bằng khoá SSH riêng từng kho, khoá máy chủ gitlab.com đã ghim |
| 192.168.1.63 | **máy dev** (D-lead-039) — **chỉ chạy CI + M7** (D-lead-061); staging cũ, `stg_*` và CI tự dựng cũ đã xoá hẳn 08/12 (D-lead-086); bản chính thức sẽ lên máy mới Anh Tuấn dựng, cài sạch; .99 giữ làm chỗ thử (D-lead-105) | container `gitlab-runner-63`: runner `may-63-docker` cho .66 (job nặng M7, ops-core, ivr; 3 chỗ, mỗi job 5 nhân 12 GB, privileged; D-lead-062, D-m12-078) + runner gitlab.com `may-63` giữ tới khi deploy .99 chạy từ .66 (WP-CI66); 2 container runner của Phúc (`gitlab-runner-bp-ci`: `bp-ci-66` + `bp-ci-63` gitlab.com; `gitlab-runner-bp-deploy`: `bp-deploy-66` + `bp-deploy-63` gitlab.com, không nhận job 7 ngày tới 08/12; D-lead-060); stack M7 `m7-m7-*` và máy dựng M7 (dịch vụ `m7-studio-worker`, xvfb, vnc; `~/m7-drive`, `~/VieNeu`) | không tăng số chỗ runner; dọn Docker xoá đích danh, cấm `prune`; đêm 3:00 `~/dev/gitlab-runner/don-rac-63.sh` tự xoá container job đã thoát và ảnh treo; ổ phụ 20 GB gắn ở `~/staging/khong-sao-luu` đang trống; snap microk8s, keepalived, prometheus, lxd không thuộc dự án (Anh Tuấn gỡ nếu không ai dùng) |

Máy video (M7) và máy chính thức mới: Anh Tuấn chưa giao.

## Môi trường kiểm M3 ↔ M8

M3 và ứng dụng M8 đã chuyển sang .99 theo D-lead-035–038. Cặp kiểm đầu-cuối hiện chạy trực tiếp trên .99 trong lúc chờ máy thử. Asterisk nằm ở .64. Cổng M8 là 8443 và cầu callback M3 là 8445. Khi kiểm, dùng đơn nội bộ và phối hợp với Phúc trước thao tác ảnh hưởng checkout. [Quyết định](../modules/lead/QUYET_DINH.md).

## Địa chỉ nội bộ mới (áp từ giờ cắt của bên được gọi)

| Gọi tới | Địa chỉ | Bên gọi phải đổi |
|---|---|---|
| API M1–M2 | `http://192.168.1.99:5000` (M3 trên chính .99 từ mạng Docker `m34_app` 172.24.2.0/24 gọi được — đo 17/11 200, tường lửa không chặn đường cầu Docker) | M3 `OPS_CORE_BASE_URL`, M6 `M6_OPSCORE_BASE_URL`, M7 `M7_OPSCORE__BASEURL` |
| `ops.`, `pwa.`, `trace.` (Caddy M1–M2) | `http://192.168.1.99:8012` | proxy cổng vào trên .98 (D-lead-057) |
| M3 + M4 (nginx gói `ginsengfood-business-platform`) | `http://192.168.1.99:80` | M5 `M4_ADVISOR_BASE_URL`, `M3_ORDER_STATE_*`; M6 `M6_M3_BASE_URL`; M7 `M7_M3__BASEURL` |
| M8 | `https://192.168.1.99:8443` (chứng thư mới theo IP .99) | M3 `M8_ORIGIN` + ghim CA mới |
| M5 + M6 | máy .98, proxy cổng vào trên .98 chia đường thẳng (D-lead-057; luật chia đường D-lead-050 giữ, thay nginx :80 của Tài trong D-lead-041): M5 `.98:3000` (`/admin/`, `/api/admin/`, `/api/channel/meta/`), M6 `.98:6600` (`/api/admin/ads/`); đường nội bộ M5 chỉ qua LAN | M7, M3 (sự kiện M6) |

## Cổng vào Internet (D-lead-057, thay D-lead-036)

IP ngoài của công ty: `14.224.139.101`; DNS mọi tên đã trỏ về IP này (Mắt Bão, Toàn có quyền).
**Cổng vào do bên mình giữ, đặt trên .98** (góp ý Anh Tuấn 16/11 tối, Toàn chốt 17/11): router (Anh Tuấn) chuyển 443 (xin cả 80) của IP công ty về .98;
proxy trên .98 (Caddy, dịch vụ riêng ngoài compose M5/M6 để cập nhật app nào cũng không tắt proxy; phiên `lead` dựng) giữ chứng chỉ wildcard `*.ginsengfood.vn` kèm tên gốc mua ở Mắt Bão (Toàn mua, D-lead-058; cấp lại mỗi ≤ 200 ngày), chặng LAN chạy http,
80 → 301 HTTPS, chia theo tên về IP LAN cố định: `ginsengfood.vn`, `www.`, `/admin` → `.99:80`; `ops.`, `pwa.`, `trace.` → `.99:8012`;
`mkt.`: `/api/admin/ads/` → `.98:6600`; `/admin/`, `/api/admin/`, `/api/channel/meta/` → `.98:3000`; `/` → 301 `/admin/`; còn lại 404 (D-lead-050); `video.` → máy video M7 khi có; `staging.` **gỡ 18/11** (rơi về 404, D-lead-061).
**Danh sách tên giữ như cũ, mọi tên public ra Internet** (app nào cũng có đăng nhập, nhân viên ở nhà phải vào được); không đổi sang thư mục con, không giới hạn LAN/VPN.
App sau proxy chỉ tin `X-Forwarded-For` từ `.98/32`. **Kế hoạch + checklist + tin chốt Anh Tuấn:** `modules/lead/may-chu/2026-11-17-ke-hoach-ten-mien-public.md` (pha 0–4, việc từng luồng, tiêu chí đạt, đường lui).
**Chạy thật từ 17/11 ~16:3x:** 443 công khai → proxy .98, chứng chỉ Sectigo wildcard (hết hạn 03/06/2027, cấp lại trước ~04/05/2027), kiểm từ ngoài đạt; trong LAN gõ tên miền vào được. Cổng 80 công khai Anh Tuấn cố ý chuyển vào 443 của .98 (Toàn 15/12): từ ngoài http ra 400, https chạy (check-host 15/12); Toàn chốt giữ nguyên (D-lead-129). Nếu sau này muốn http tự qua https thì router chuyển 80 → .98:80 (proxy chỉ trả 308 sang https). (14/11 13:00 các lần "302" là trang quản trị router DrayTek giữ 443.) Từ LAN không vào được IP ngoài (router không quay vòng): kiểm từ ngoài (check-host.net, 4G).
Go/No-go M4/M5/M6 tính theo HTTPS `mkt.` trên .98, chậm nhất 20/11; HTTPS nay là việc bên mình (chứng chỉ + proxy .98), chỉ cần Anh Tuấn chuyển cổng router.

## Luật

- Triển khai, cấu hình và kiểm ứng dụng trên máy hiện hành của từng module. M3 ↔ M8 dùng **.99** (D-lead-065).
- **.99 giữ nguyên dev/test (D-lead-105):** không đổi vai, không tắt đường ra ngoài (Facebook, giao hàng… cần); sao lưu Anh Tuấn chạy 2:00 mỗi ngày. Bản chính thức lên máy mới Anh Tuấn dựng, cài sạch.
- Thư mục trên máy chủ **theo tên repo** (D-lead-037): `/data/ginsengfood-ops-core`, `/data/ginsengfood-business-platform`, `/data/ginsengfood-ivr`, `/data/ginsengfood-marketing`, `/data/ginsengfood-golden-hour-video`; sao lưu `/data/sao-luu/<repo>`; thư mục thật, không liên kết trong nhà `ssv`; không đặt `m12`, `m34`, `m56`….
- **Ai đưa bản lên máy (D-lead-060, 18/11):** repo `ginsengfood-business-platform` (M3, M4, M9) trên .99 — **chỉ Phúc** (bản mới, `.env`, compose, cờ,
  khởi động lại container), qua image CI (runner trên .63 do Phúc dựng) + `trien-khai.sh`, báo trước, giữ lớp `compose.cong-khai.yml`, gửi lại mã commit + kết quả;
  Toàn, phiên `m34`/`m9`, Tài, chú Dũng chỉ đọc .99 và nhắn Phúc khi cần. M1–M2 (.99): phiên `m12` · M8 (.99, .64): phiên `m8` · M5 + M6 (.98): Tài ·
  proxy `edge` (.98): phiên `lead` — mọi lượt vẫn theo lời Toàn.
- Mật khẩu máy (Anh Tuấn gửi qua Zalo) không ghi, không in, không dùng; phiên vào bằng khoá. `ssh`/`scp` không còn hộp hỏi duyệt (14/11); deploy M1–M2, M8 (.99) và M7 (.63) chạy tự động 18:00 và 03:00 bằng tác vụ `deploy-tu-dong` (D-lead-106); deploy khác, cắt máy, migration vẫn theo lời Toàn trong phiên.
