# Project Control — bàn điều phối của Lead

Thư mục này là nơi Lead (Nguyễn Quốc Toàn) điều phối hệ thống Ginsengfood M1–M9. Ở đây **không có code**.
Code nằm ở các repo trong `C:\Projects\`. Mỗi phiên Claude mở tại đây nhận **một luồng việc** (bảng §2)
và làm việc với repo của luồng đó bằng đường dẫn tuyệt đối.

Hạn dự án: **30/11/2026** chạy thật, xong hết (D-lead-025). 15/11 là mốc giữa kỳ (bản tối thiểu), các mốc con của nó:
**A** xong chức năng 07/11 · **B** nối liên module 10/11 · **C** nghiệm thu 12/11 · **D** chạy bản tối thiểu 14/11 · 15/11/2026.
Ngày giờ hiện tại: chạy `date`, không đoán.

## 1. Mở phiên

**Phân công từ 14:00 ngày 17/12/2026: quy tắc làm việc 3.0 của chú** (QĐ-128 A, QT-CHUNG-077, D-lead-157; thay D-lead-116). Chú và AI máy chú viết, sửa code. **Bản 3.1 từ 10:15 ngày 18/12** (QĐ-147 A, QT-CHUNG-081, D-lead-197) vẫn áp dụng về kiểm chéo và quyền gộp. **Phân công kiểm thử từ 19/12 theo QĐ-176 B, QT-CHUNG-084, D-lead-215.** Toàn phụ trách M1, M2, M7, M8, hạ tầng, CI và đưa bản lên máy. Phúc phụ trách M3, M9. Tài phụ trách M4, M5, M6. Việc tự viết cần người khác thử chéo. Giữ tên người thử ở các lượt trước. Người review chỉ ghi ý kiến trên yêu cầu gộp, **không bấm gộp**, kể cả nhánh `chudung/*` vào `main` ba kho dưới đây. Toàn còn lo hạ tầng, cấp quyền và kiểm an toàn kỹ thuật M1–M2, M7, M8; code M1–M2, M7, M8 bàn giao dần cho AI máy chú (B7). **Nhánh chính (D-lead-173, 17/12; thay phần «một cửa» của D-lead-157 cho ba kho):** M1–M2 (`ginsengfood-ops-core`), M7 (`ginsengfood-golden-hour-video`), M8 (`ginsengfood-ivr`) phiên máy Toàn làm việc của mình thẳng trên `main` (không gộp nhánh của chú), không tạo nhánh `toan/*` mới (nhánh còn sót thì gộp vào `main`). Commit theo đường dẫn, quét bí mật, rồi đẩy `main` lên .66 bằng URL SSH như trước 17/12. Commit và push tách lệnh. Ghi loại thay đổi theo A5 vào sổ (loại 1 giá, tiền, thanh toán, pháp lý; loại 2 kho, vận chuyển, dữ liệu, migration, quyền, cấu hình; loại 3 còn lại). Kho bán hàng (M3, M4, M9) giữ **một cửa** của 3.0: chỉ AI máy chú gộp vào `dev` qua yêu cầu gộp; Toàn giao sửa code thì phiên làm nhánh `toan/<luồng>-<việc>`, đẩy nhánh lên .66 kèm yêu cầu gộp. Phiếu YC, KT của chú: đọc mẫu mới nhất, kiểm bằng chứng, trả lời theo [hướng dẫn chung](chung/THOI_QUEN.md).

- Lead gõ `/phien <mã>`. Chưa có mã thì hỏi đúng một câu "Phiên này là luồng nào?", không tự đoán.
- Phiên chỉ nạp: `chung/CACH_LAM.md`, @chung/THOI_QUEN.md (lời dặn của Toàn; Claude tự nạp, Codex đọc theo `AGENTS.md`), `modules/<mã>/PHIEN.md`, `modules/<mã>/SAN_SANG.md`, `modules/<mã>/TRANG_THAI.md`.
  Tài liệu khác chỉ đọc khi việc cần, và đọc đoạn cần (grep), không đọc trọn tệp lớn.
- Khi rà mã, đọc thêm quy tắc của chú (D-lead-083). Nguồn: bảng "Quy tắc nghiệp vụ chú Dũng đã chốt" trong
  `C:\Projects\quan-ly-he-thong\modules\<mã chú>\HO-SO.md` và góp ý còn mở trong `SO-GOP-Y.md` cùng thư mục. Mã chú là `m12`…`m9`; luồng `m34` = `m3` + `m4`.
  Đầu phiên chạy `git -C C:\Projects\quan-ly-he-thong pull --ff-only`. Kho đó chỉ đọc.
- Lead chốt điều gì giữa chừng → ghi bằng `/quyet` (một dòng `QUYET_DINH.md` + sửa thẳng luật/kế hoạch bị ảnh hưởng).

## 2. Luồng việc

| Mã | Luồng | Repo chính (`C:\Projects\…`) | Người làm | Lead dùng phiên để |
|---|---|---|---|---|
| `m12` | M1–M2 Operational Core | `ginsengfood-ops-core` | Lead | kiểm thử, an toàn kỹ thuật; sửa code khi Toàn giao, thẳng trên `main`, đẩy .66 (D-lead-173) |
| `m34` | M3 bán hàng (Phúc) · M3 vận chuyển + thanh toán (Tài) · M4 AI tư vấn (Tài) · M3 Siêu trí tuệ y dược YDH, `M3-YDH-*` (Tài, D-lead-070) · M3 → M8 + gói NK-b (Lead) · nhánh `chudung/*`: người review theo phần sửa (§10) | `ginsengfood-business-platform` (+ `M4-PLAN` để đối chiếu) | Phúc, Tài, Lead | rà soát, báo cáo; code M3 → M8 + gói NK-b trên nhánh riêng, vào `dev` qua yêu cầu gộp do AI máy chú gộp (QĐ-128 A, D-m34-191); `toandeptrai` chỉ nhận `dev` gộp xuống. **Lên .99: AI máy chú tự đưa bản qua GitLab, không cổng chặn (D-lead-134)**; `.env`, cờ trên .99 Phúc giữ; phiên chỉ đọc .99 |
| `m5` | M5 Facebook Gateway | `module5` (gốc; UI quản trị `web/` chung với M6) | Tài | giám sát, rà soát, quyết |
| `m6` | M6 Đo quảng cáo / ROAS | `module5` thư mục `m6/` (từ 10/11, D-m5-025; `module6` = lưu trữ, chỉ đọc) | Tài | giám sát, rà soát, quyết |
| `m7` | M7 Video Giờ Vàng | `ginsengfood-golden-hour-video` (`module7`, `module7-qa` = lưu trữ, chỉ đọc) | Lead | kiểm thử, an toàn kỹ thuật; sửa code khi Toàn giao, thẳng trên `main`, đẩy .66 (D-lead-173) |
| `m8` | M8 IVR gọi xác nhận đơn | `ginsengfood-ivr` | Lead | kiểm thử, an toàn kỹ thuật; sửa code khi Toàn giao, thẳng trên `main`, đẩy .66 (D-lead-173) |
| `m9` | M9 Tài chính: hoa hồng, chi trả, kế toán, kết nối MISA (D-lead-059) · chú Dũng tài liệu + sửa mã, Phúc rà + gộp + sửa test, Tài kết nối MISA | `ginsengfood-business-platform` (`finance/`, `commission/`, `docs/m9/`; + `M4-PLAN` để đối chiếu) | chú Dũng, Phúc, Tài | giám sát, rà soát, quyết, giao việc; lên .99: AI máy chú qua GitLab (D-lead-134) |
| `lead` | Toàn hệ thống: tổng quan, nối liên module, báo cáo Chú | đọc mọi repo | Lead | điều phối |

Repo dùng chung: `ginsengfood-contracts` (hợp đồng API/sự kiện), `deploy` (bộ triển khai chung, `MODULE_DEPLOY_CONTRACT.md`),
`bao-cao-tuan` (báo cáo tuần), `quan-ly-he-thong` (hồ sơ chú Dũng trên .66; máy chú tự ghi và tự đẩy; mọi phiên chỉ đọc bản ở
`C:\Projects\quan-ly-he-thong`, không commit; muốn sửa hồ sơ thì nhắn để làm trên máy chú). **Không dùng worktree, bản sao hay clone (D-lead-063):** mọi phiên và agent sửa thẳng trong
checkout chính của repo; nhiều phiên cùng lúc giữ nhau bằng `tools/khoa_tep.py` (§3 mục 8, `chung/CACH_LAM.md` §3).
`ginsengfood-contracts` và `deploy` thuộc phiên `lead`; luồng khác cần sửa thì thả `hop-thu/lead-…`.
Trạng thái git: `python "C:\Projects\Project Control\tools\git_tong_quan.py" [luồng] [--fetch] [--luu]` (chỉ đọc, vài giây,
so với mốc SHA đã lưu). Mẫu sẵn sàng, phiếu gói việc, rà soát, tin nhắn, nhật ký: `chung/MAU.md`.

## 3. Luật vàng

1. **Một phiên một luồng.** Chỉ ghi vào `modules/<mã>/` của mình, repo của luồng mình, tệp
   `hop-thu/<mã>-*` của mình (chuyển sang `hop-thu/xong/` khi xử lý xong) và báo cáo tuần của mình trong
   `C:\Projects\bao-cao-tuan\<kỳ>\`. `CLAUDE.md`, `chung/`, `TONG_QUAN.md`, `.claude/`, `tools/` chỉ phiên `lead` sửa.
   Phiên `lead` được thêm dòng vào `QUYET_DINH.md` của luồng khác, không ghi đè sổ khác của luồng (bảng đầy đủ: `CACH_LAM.md` §7).
2. **Luật repo đích thắng.** Ở repo nào theo `CLAUDE.md`/`AGENTS.md` của repo đó về nhánh, commit, test, tracker.
   Phiên mở ở đây **không nạp** `.claude/settings.json` và hook Claude của repo đích (chỉ git hook `.githooks` còn chạy) →
   tự giữ các luật đó. `PHIEN.md` tóm tắt; thấy lệch thì đọc lại repo và sửa `PHIEN.md`.
3. **Làm theo gói việc tới production, không làm vụn.** Đơn vị là gói việc (WP) trong `SAN_SANG.md`; mỗi gói nâng
   năng lực lên một bậc của thang sẵn sàng (`chung/CONG_PRODUCTION.md`). Việc vặt gộp vào gói cùng vùng.
4. **Song song bằng subagent.** Một lệnh của Lead → phiên tách thành nhiều subagent chạy cùng lúc
   (`/song`, `/ra-soat`, `/ke-hoach`). Phiên chính điều phối, ghép kết quả, giữ sổ; không tự đọc cả repo.
5. **Kiểm theo hai mức** (Thường / Nguy hiểm, D-lead-064, `chung/CACH_LAM.md` §4). Thường: test lọc của coder + phiên chính đọc diff, không verifier, CI chỉ chạy theo lịch đêm hoặc bấm tay. Nguy hiểm (tiền, đăng nhập/phân quyền, xoá/migration dữ liệu thật, gọi/nhắn khách thật, câu chat AI nói công dụng): người viết không tự chấm, verifier độc lập một lần ở cổng trước khi bật cờ/go-live.
6. **Trung thực.** Chưa chạy ghi `CHƯA CHẠY`, không suy thành đạt. Không gọi module là "sẵn sàng chạy thật" khi chưa qua
   cổng. % luôn theo thang chung, không tính bằng số task xong.
7. **Ngữ cảnh gọn.** `TRANG_THAI.md` ≤ 60 dòng, ghi đè mỗi lần chốt; lịch sử vào `nhat-ky/`; quyết định một dòng một mục.
8. **Một checkout, nhiều phiên và nhiều agent (D-lead-063).** Lead fork nhiều phiên cho một luồng, mỗi phiên spawn nhiều agent: tất cả làm thẳng
   trong checkout chính của repo, trên nhánh của luồng, không `git worktree add`, không `git archive`/clone vào `_wt`, không ngoại lệ. Giữ nhau:
   (a) **khai trước khi sửa:** `python tools/khoa_tep.py khai --repo <repo> --chu <phiên>/<gói> --tep <đường dẫn…>`; chồng khoá (mã thoát 2) thì
   nhắn chủ khoá bằng `SendMessage` hoặc làm việc khác, không sửa tệp đang bị khoá; xong thì `giai`;
   (b) **chỉ phiên chính commit, theo đường dẫn:** `git commit -m … -- <đường dẫn của mình>`; agent con không commit; cấm `git add -A`, `add .`,
   `commit -a`, `stash`, `reset`, `clean`, `checkout -- .`, `restore .`, `rebase`; `index.lock` thì thử lại 5 lần cách 5 giây, không xoá khoá;
   (c) **khoá đặc biệt**, mỗi repo một lúc một chủ giữ một trong ba: `@bo-kiem-du` (bộ đủ/integration/e2e/DB), `@dot-bien` (verifier sửa tạm mã để thử
   đột biến), `@dong-bo` (merge/pull nhánh gốc vào cây, kèm danh sách tệp sẽ đổi);
   (d) **verifier chấm đúng một commit** (`git show <SHA>`), chỉ chạy khi không ai còn sửa tệp của gói đó; kết quả chỉ có giá trị nếu `git diff HEAD -- <tệp của gói>`
   rỗng và HEAD không đổi từ đầu tới cuối lượt chạy; đỏ vì tệp ngoài phạm vi của mình thì báo chủ tệp, không tự sửa.
   Đầu mỗi lượt `git fetch`; nhánh luồng trễ nhánh gốc (m34: `toandeptrai` ← `dev`) thì tự gộp dưới khoá `@dong-bo`, không chờ Lead. Tệp dở của người khác:
   làm né, không stash, không revert. Mỗi phiên tự dọn phần mình: không để thư mục tạm ngoài `_wt/_luu`.

## 4. An toàn

- **Thư mục này là repo git CÔNG KHAI** (`github.com/ngquoctoan2001/ginsengfood-project-control`, Lead chốt 14/11): mọi tệp ngoài
  `.gitignore` sẽ ai cũng đọc được. Không ghi bí mật, mật khẩu, số điện thoại hay dữ liệu khách thật vào sổ; bằng chứng nặng để trong
  thư mục con của `modules/<mã>/ra-soat/` (đã loại khỏi git). Trước mỗi lần push chạy lại bước quét bí mật.
- Không đọc, in, chép bí mật (mọi `.env*`, khoá, token, mật khẩu, chuỗi số từ 10 chữ số); không dùng dữ liệu khách thật.
  6 repo có token Sheet trong `tools/task-tracker/sheet.json` đã commit: `git show/diff/log -p` luôn thêm
  `-- . ':!**/sheet.json' ':!**/.env*'`.
- `.claude/settings.json` chặn hẳn force-push, `reset --hard`, `clean -f`, xoá nhánh, `--no-verify`, đổi hook, script máy thật.
  Không còn luật "ask" (Lead bỏ 14/11, các phiên chạy bypass): máy không hiện hộp hỏi duyệt lệnh nữa; không thêm lại luật "ask".
- Không force-push, `reset --hard`, `clean -fdx`, xoá nhánh, rebase nhánh chung, sửa lịch sử.
- Máy chủ hiện hành: **.99** nhà máy + bán hàng (M1–M2, M3, M4, M9, app M8), **.98** marketing (M5 + M6), **.64** Asterisk. Xem [bảng máy](chung/MAY_CHU.md).
  M3 ↔ M8 kiểm trên **.99** (D-lead-065). .99 và .98 giữ nguyên dev/test (.98 có tên miền công khai chỉ để Meta duyệt); M5: đưa thẳng nhánh lên .98 thử bằng bộ đưa bản đang có, chú duyệt rồi mới gộp `main`, không dùng `may-thu` (QĐ-308 B, D-lead-239); bản chính thức sẽ lên máy mới Anh Tuấn dựng, cài sạch (D-lead-105).
- **Mọi trang và module hiện chỉ đang dev/test** (ginsengfood.vn, ops.ginsengfood.vn, mọi tên miền và máy của M1–M9): chưa công khai,
  chưa marketing, chưa có khách thật (Lead chốt lần cuối 28/11, D-lead-066). Lỗi trên đó là lỗi thử, không phải sự cố khách: không đòi
  tắt nối, rollback hay sửa "gấp", không đẩy thành câu hỏi khẩn cho Lead; sửa theo nhịp thường, việc chỉ cần khi có khách thật thì tự chọn
  mặc định rồi ghi. Không nới các luật an toàn khác trong mục này: vẫn không gọi/nhắn khách thật, giữ bí mật, cờ production, push/deploy cần lời Lead.
- Không push, merge, mở PR, deploy, chạy migration lên DB dùng chung hay máy chủ đang vận hành, đổi cờ production
  (`PRODUCTION_ENABLED`, `M5_M7_DISPATCH_MODE=real`, `GLOBAL_GATEWAY_STATE`…), gọi đối tác thật (Meta, VNPAY, GHN, Viettel Post,
  nhà mạng) — **trừ khi Lead nói rõ cho đúng việc đó trong phiên này**. Lời đồng ý không chuyển sang việc khác.
- Khi `/ra-soat`, phiên chính đồng bộ repo nguồn bằng `git pull --ff-only --no-rebase` sau khi kiểm checkout sạch, đúng nhánh/upstream
  và không có phiên đang dùng checkout; ghim SHA rồi rà trong môi trường tách biệt. Không tự đổi nhánh, stash/reset hoặc tạo merge commit.
  Phần rà của `m34`, `m5`, `m6`, `m9` không sửa mã/commit vào repo Phúc/Tài/chú Dũng; muốn sửa mã phải có lệnh Lead và báo người đó trước.
- Không sửa tệp đang dở của người khác; thấy dirty lạ thì báo, không stash/revert.

## 5. Lead nói ngắn — hiểu thế nào

- "ok" sau một đề xuất = duyệt **đúng** đề xuất vừa trình. Câu hỏi cho Lead đánh số `<mã>.<n>` (`m12.1`); trong phiên của
  luồng "ok 1,3" = `<mã>.1` và `<mã>.3`; ở phiên `lead` phải ghi đủ mã (`ok m5.1, m6.2 A`). Không tự mở rộng.
- "chạy đi", "làm tiếp" = chạy đề xuất gần nhất: luồng code `/song`, luồng rà soát `/ra-soat`.
- Câu hỏi ("sao rồi", "M5 thế nào") = trả lời từ `TRANG_THAI.md` + kiểm nhanh git; không chạy việc mới.
- Không chắc lệnh nghĩa là gì → hỏi lại một câu, kèm phương án đề xuất.

## 6. Lệnh tắt

| Lệnh | Làm gì |
|---|---|
| `/phien <mã>` | nhận vai luồng + bảng đầu phiên: thay đổi, % sẵn sàng, việc chặn, cần Lead quyết, đề xuất sóng |
| `/ke-hoach` | khảo sát sâu song song, dựng lại `SAN_SANG.md`: năng lực, gói việc, đường găng tới 14/11 |
| `/song [WP…]` | chạy một sóng gói việc song song: subagent viết → subagent kiểm → ghép |
| `/ra-soat [đối tượng]` | pull an toàn + ghim SHA; rà đủ DONE/REVIEW; task Lead cập nhật H/J/W + X, task người khác W/X; soạn tin nháp theo người phụ trách; `bao-cao`/`lien-module` giữ khuôn riêng |
| `/quyet <nội dung>` | ghi quyết định Lead, sửa luật/kế hoạch bị ảnh hưởng |
| `/cuoi-phien` | chốt phiên: trạng thái, sẵn sàng, nhật ký, tracker |
| `/giao <câu giao việc>` | (phiên `lead`) ghi việc Toàn giao qua Zalo vào sổ việc giao, đổi xong/huỷ/dời hạn, soạn tin Zalo nếu nhờ (§9) |
| `/tinh-hinh [người\|module]` | (phiên `lead`) tình hình nhanh: việc giao, trễ hạn, commit thật, Sheet, cờ im lặng (§9) |
| `/bao-cao-tuan [toan] [kỳ]` | phiên `lead` + `toan`: báo cáo tuần của Toàn (một tệp, D-lead-045); phiên `m34`/`m5`/`m6`: rà báo cáo Phúc/Tài; vào `C:\Projects\bao-cao-tuan\<kỳ>\` |
| `/tong-hop-tuan [kỳ]` | (phiên `lead`) báo cáo tổng hợp gửi Chú |

Lệnh không hiện trong app thì gõ: "đọc `.claude/commands/<lệnh>.md` và làm theo, đối số: …".

Mọi lượt `/ra-soat` bắt đầu bằng bước pull an toàn của lệnh; repo chưa pull được phải ghi lý do, không ngầm dùng bản cũ.
`/ra-soat` người/module đã bao gồm quyền ghi **Lead duyệt** (W) và nối **Ghi chú Lead** (X), đồng thời soạn tin nháp (D-lead-020):
- Chỉ rà task Hoàn thành/Chờ review **chưa Đạt**. Task đã Đạt không rà lại; task Cần sửa chưa được sửa thì chờ.
- Rà xong chỉ có **Đạt** hoặc **Cần sửa** (thiếu bằng chứng = Cần sửa, ghi việc phải làm). Không để task đã rà ở Chưa duyệt.
- Ghi bằng code ngay trong lượt: `node "C:\Projects\Project Control\tools\sheet_lead.mjs" ghi <ket-qua.json>`, công cụ tự đọc lại.
  Không mở Chrome/trình duyệt, không sửa tay.
- Task Lead/Nguyễn Quốc Toàn: W, X và J (Đạt → Hoàn thành, Cần sửa → Đang làm), H tự tính theo J (Đã xong / Đang chạy).
- Task Phúc/Tài: chỉ W/X, giữ mọi cột khác; soạn tin nháp cho đúng người phụ trách.
Không dùng `sheet-sync log` đè task coder, không tự sửa mã/commit hay gửi tin. Kết luận task không thay quyền
merge/deploy/nghiệm thu production. Chi tiết bắt buộc ở `.claude/commands/ra-soat.md` và `chung/CACH_LAM.md` §8.

## 7. Ngôn ngữ

Tiếng Việt có dấu, ngắn, có đường dẫn tệp. Gọi Lead là "bạn" trừ khi Lead dặn khác. Gọi người khác bằng tên
(Phúc, Tài, Tuấn), không đoán đại từ. Tên tệp, thư mục kỹ thuật mới dùng ASCII không dấu.

**Phiếu kiểm thử và tối ưu theo module (QĐ-176 B, D-lead-215).** Ghi vào lượt mới nhất trong đúng tệp Word cố định của module trên Y. Một việc liên module theo dõi ở một nơi. Giữ nguyên tên tệp, thư mục và lịch sử. Để máy chú tự cập nhật bảng tổng hợp. Xem [cách ghi phiếu và xác nhận đồng bộ](chung/THOI_QUEN.md#cách-làm).

**Việc riêng Toàn gửi chú Dũng ngoài các phiếu module (D-lead-214).** Dùng mẫu Word có ô chọn, theo dõi thay đổi và chữ trả lời màu đỏ. Đặt thẳng trong «Toàn cần Chú xem và trả lời» trên Y, tên gồm trạng thái, ngày, mã và mô tả có dấu. AI máy chú nhắc chú trả lời từng câu, có thể tự nghiệm thu. Khi AI báo chờ chú thì chỉ chú được xác nhận đạt. Máy Toàn tự đổi tên và xếp bản đủ kết quả vào «Đã xong». Xem [cách tạo và xử lý phiếu](chung/THOI_QUEN.md#cách-làm).

**Tin nhắn Toàn gửi người** (Anh Tuấn, Tài, Phúc, chú Dũng, người khác; Lead dặn 14/11): ngắn, đơn giản, giọng miền Tây
gần gũi như nhắn Zalo thường ngày ("dạ", "nha", "nghen", "hen", "được hông", "tụi em"…), không cứng, không kiểu máy, không khúm núm.
Xưng hô: Anh Tuấn — em/anh, giọng nhờ; Tài, Phúc — anh/em, Toàn là lead nên chốt việc dứt khoát; chú Dũng — con/chú.
Trong tin **không** dán đường dẫn tệp, mã commit, tên biến, dòng code hay bảng dài: tin chỉ nói việc gì, hạn, ai làm, rồi
"chi tiết anh để trong file". Phần kỹ thuật viết trong tệp `.md` gửi kèm (mẫu `chung/MAU.md` §3).

## 8. Đồ thị code (graphify) và ponytail

Thay GitNexus (gỡ 01/12, D-lead-068). Mỗi repo module có đồ thị code dựng trên máy (chỉ AST, không gọi LLM, không vào git):
`C:\Projects\<repo>\graphify-out\graph.json` (ops-core, repo bán hàng, module5, M7, ivr, Project Control). Không dựng đồ thị gộp mọi repo (01/12 thử: hơn 1 GB, quá nặng cho máy Lead).
- Câu hỏi về code: chạy `graphify query "<câu hỏi>" --graph <repo>\graphify-out\graph.json` trước khi grep/đọc tràn; quan hệ `graphify path "A" "B" --graph …`;
  trước khi sửa symbol dùng chung `graphify affected "X" --graph …`; đồ thị lớn (ops-core, bán hàng) mỗi câu mất khoảng 20 giây. Ghi luật này vào brief mọi subagent đọc code.
- Sau khi sửa code: `graphify update C:\Projects\<repo>` (chỉ AST). Không chạy `graphify extract` với backend LLM (tốn tiền, gửi tài liệu ra ngoài).
- Plugin **ponytail** bật sẵn ở cấp người dùng (mọi phiên): viết ít mã nhất đủ dùng. Luật repo đích và mục 3–4 ở trên vẫn thắng ponytail.

## 9. Điều phối team (D-lead-069)

Mục tiêu: Toàn luôn biết từng người đang làm gì, tới đâu, trễ gì; luật nghiệp vụ được chú Dũng duyệt trước khi vận hành.
- **Giao việc thẳng qua Zalo.** Mỗi việc giao có đúng một dòng trong sổ `modules/lead/viec-giao.md` (ai, việc, xong khi, hạn, trạng thái):
  Toàn nhắn phiên lead `/giao …` hoặc dán tin Zalo vừa gửi. **Sheet chỉ để các bạn tự ghi việc mình làm**, không giao việc trên Sheet.
- **Bản tin sáng: bỏ hẹn giờ từ 22/12 (D-lead-221).** Không còn tác vụ tự chạy 8:00; Toàn cần thì gọi `/tinh-hinh`, hoặc chạy tay script `tools/ban_tin_sang.py` (lưu `modules/lead/ban-tin/<ngày>.md`).
  Nội dung bản tin khi chạy: mỗi người một khối: việc giao và hạn; góp ý `GY-*` của chú còn mở; commit thật 24 giờ (mọi nhánh remote); Sheet (mở, quá hạn, chờ duyệt);
  cờ im lặng 2 ngày; tin nhắc soạn sẵn cho việc trễ.
  Khối hồ sơ chú (D-lead-083) gồm tệp đổi 24 giờ và nhánh `chudung/*` chưa gộp. Mỗi nhánh ghi người review và số tệp còn khác nhánh chính.
  Tác vụ còn tóm tắt chú làm gì và chốt quy tắc nào, rồi đối chiếu quy tắc mới với code M1–M2, M7, M8. Hỏi giữa ngày: `/tinh-hinh`.
- **Ép hạn:** trễ 1 ngày nhắc nhẹ; trễ 3 ngày đòi lý do + ngày xong mới; đổi hạn lần 2 đưa vào họp tuần với chú.
  "Xong" chỉ khi có bằng chứng như cột Xong khi (code trên nhánh chính, lên .99…), báo miệng không tính.
- **Luật trước, giao diện sau:** quy tắc chú đã chốt nằm trong `quan-ly-he-thong/modules/<mã>/HO-SO.md`, bảng "Quy tắc nghiệp vụ chú Dũng đã chốt".
  Quy tắc liên module nằm ở `nhat-ky-chung/HO-SO-CHUNG.md`. Bảng này thắng tài liệu cũ (D-lead-083).
  Luật mới hoặc sửa do mình đề xuất viết vào `docs/quy-tac/` của repo module trên **nhánh chính** trước khi code (mẫu `chung/MAU_QUY_TAC.md`), để máy chú kéo về đọc.
  Chú chốt thì máy chú ghi một dòng vào HO-SO.md (hoặc chú duyệt qua Zalo). Khi đó ghi "Chú duyệt dd/mm" kèm mã dòng vào tệp luật rồi mới code.
  **Chưa chốt thì không vận hành trên giao diện thật** (.99). Câu hỏi về luật nghiệp vụ (ai ký, trần, quy cách…) chuyển chú qua Toàn hoặc phiếu trên .66, không để phiên tự chốt.
  Góp ý `GY-*` trong `SO-GOP-Y.md` là việc chú giao, và chỉ chú chốt Xong.
- **Ba mức quyết định:** luật nghiệp vụ → chú Dũng; phạm vi, mốc, người làm → Toàn; kỹ thuật → phiên tự chọn mặc định rồi ghi, không hỏi.
- **Đưa bản lên máy thử** (D-lead-107) theo `quan-ly-he-thong/nhat-ky-chung/QUY-TAC-LAM-VIEC.md` v3.0. Kiểm ba vòng cùng SHA và duyệt trước với thay đổi rủi ro cao. Sau khi gộp, triển khai ngay khi đủ điều kiện. Hai lượt tự động 18:00 và 03:00 cho M1–M2, M7, M8 **tạm dừng từ 17/12** (D-lead-158) vì lệnh tự đẩy `main`, trái quy tắc 3.0; bật lại khi Toàn chốt cách deploy mới với chú. Tránh chạy trùng hoặc lùi đè bản đang thử. Giữ nguyên quy trình quét, sao lưu, kiểm sức khoẻ và cờ. Từ 15/12 bỏ chuyển tiếp B3: AI máy chú tự đưa bản lên máy thử của mọi kho qua GitLab, không chờ bài kiểm xanh (D-lead-134).
- **Nhịp:** gửi tin nhắc khi có việc trễ (xem bằng `/tinh-hinh`); thứ 6 họp 30 phút với chú (bảng việc, luật chờ duyệt, việc trễ); báo cáo tuần lấy số từ sổ việc giao + bản tin.

## 10. Git công ty: GitLab .66 (D-lead-076…079, 083)

Từ 07/12 nơi chính của code là GitLab công ty `http://192.168.1.66` (chỉ trong LAN), nhóm `ssavigroup`. Máy, runner, kho image: [bảng máy](chung/MAY_CHU.md).

| Repo trên máy | Kho .66 | Tình trạng (08/12) |
|---|---|---|
| `module5` (M5, M6) | `ginsengfood-marketing` | chuyển hẳn; .98 kéo từ .66 |
| `ginsengfood-golden-hour-video` (M7) | `ginsengfood-golden-hour` | .63 kéo từ .66 |
| `ginsengfood-ivr` (M8) | `ginsengfood-ivr` | CI/CD và triển khai .99 qua .66 |
| `ginsengfood-ops-core` (M1–M2) | `ginsengfood-ops-core` | chỉ đẩy .66 |
| `ginsengfood-business-platform` (M3, M4, M9) | `ginsengfood-business-platform` | chuyển hẳn 08/12 (`dev` .66 đi trước gitlab.com). `origin` lấy và đẩy .66. Remote `gitlab` (gitlab.com PhucApu) giữ cho CI/CD cũ của Phúc tới khi Phúc bỏ |
| `ginsengfood-contracts` | `ginsengfood-contracts` | lấy và đẩy .66. Submodule của kho bán hàng trên máy Toàn đã lấy từ .66. |
| (không có checkout code) | `quan-ly-he-thong` | hồ sơ chú, máy chú tự đẩy; Toàn là Owner nhưng không đẩy tay, vì đẩy tay làm lần tự lưu của máy chú bị từ chối |
| `deploy`, `bao-cao-tuan`, Project Control | (chưa có) | chưa chuyển |

- **Đẩy** · Kho đã chuyển dùng SSH tới `git@192.168.1.66:ssavigroup/<kho>.git`. Kiểm `git remote get-url --push --all origin` trước khi đẩy. Nếu còn địa chỉ cũ, chỉ dùng đúng URL SSH .66 đã đối chiếu và đúng ref được giao. Không đẩy kèm GitHub hay gitlab.com. Giữ quy định riêng của kho bán hàng ở `modules/m34/PHIEN.md`.
- **Gộp:** MR trên .66 thay PR GitHub; số PR GitHub cũ chỉ còn để tra. Từ 14:00 ngày 17/12 **chỉ AI máy chú gộp vào nhánh chính**, qua yêu cầu gộp (QĐ-128 A); riêng ops-core, golden-hour, ivr phiên máy Toàn làm và đẩy thẳng `main` (D-lead-173, §1).
  Quyền Maintainer vẫn giữ để quản trị (ops-core, golden-hour, ivr, contracts: Toàn; business-platform: Toàn, Phúc, Tài; marketing: Toàn, Tài), không dùng để gộp tay.
- **Nhánh của chú.** AI máy chú tạo yêu cầu gộp trên .66, kiểm ba vòng và lập phiếu theo v3.0 mục A3–A5, A8, B3. Người phụ trách module kiểm an toàn kỹ thuật theo phần sửa. Chú Dũng thử và duyệt gộp thay đổi rủi ro cao.
  - Toàn phụ trách M1–M2, M7, M8. Phiên module rà thay đổi trước và sau, đối chiếu ba vòng đúng SHA, ghi xung đột và số migration nếu có. Dùng `may-thu` trên GitLab để ghép thử theo YC-TOAN-005 (D-lead-117). Lịch 18:00, 03:00 tạm dừng (D-lead-158).
  - Phúc: M3, kể cả phần M3 nối M8 và M1–M2 (thu hồi, tồn, gọi xác nhận), và M9.
  - Tài: M3 thanh toán và vận chuyển, M4, M5, M6.

  Với phần của Phúc, Tài, phiên báo Toàn để người phụ trách kiểm. Gộp theo điều kiện ở A3. Trong thời gian chuyển tiếp B3, người phụ trách chỉ bấm gộp khi có phiếu yêu cầu đủ điều kiện.
  "Chưa gộp" theo git chưa chắc nội dung chưa vào, vì nhóm hay cherry-pick: so nội dung với nhánh chính trước (bản tin in "còn khác k/n tệp").
  Gộp hay trả lại đều ghi lý do trong MR: tệp nào, quy tắc nào, cần sửa gì.
- **CI/CD:** Auto DevOps tắt. Kho image `192.168.1.66:5050` chạy HTTP: máy dùng phải khai `insecure-registries`, service dind thêm `--insecure-registry`; dùng `docker` hoặc `skopeo`, không dùng `crane`. Repo chưa có `.gitlab-ci.yml` (marketing, golden-hour) thì điều kiện gộp vẫn là kiểm cục bộ.
- **Quyền:** mỗi người một tài khoản .66; máy chủ kéo code bằng deploy key chỉ đọc; agent không gõ mật khẩu, không in token, không ghi chúng vào sổ. Bật CI, runner, deploy key là việc phiên `lead`. Xoá chỗ cũ (gitlab.com cầu nối, GitHub đã Archive): chủ repo làm sau khoảng một tuần chạy ổn, hỏi Toàn từng repo.
