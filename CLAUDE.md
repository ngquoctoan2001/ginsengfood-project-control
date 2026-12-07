# Project Control — bàn điều phối của Lead

Thư mục này là nơi Lead (Nguyễn Quốc Toàn) điều phối hệ thống Ginsengfood M1–M9. Ở đây **không có code**.
Code nằm ở các repo trong `C:\Projects\`. Mỗi phiên Claude mở tại đây nhận **một luồng việc** (bảng §2)
và làm việc với repo của luồng đó bằng đường dẫn tuyệt đối.

Hạn dự án: **30/11/2026** chạy thật, xong hết (D-lead-025). 15/11 là mốc giữa kỳ (bản tối thiểu), các mốc con của nó:
**A** xong chức năng 07/11 · **B** nối liên module 10/11 · **C** nghiệm thu 12/11 · **D** chạy bản tối thiểu 14/11 · 15/11/2026.
Ngày giờ hiện tại: chạy `date`, không đoán.

## 1. Mở phiên

- Lead gõ `/phien <mã>`. Chưa có mã thì hỏi đúng một câu "Phiên này là luồng nào?", không tự đoán.
- Phiên chỉ nạp: `chung/CACH_LAM.md`, @chung/THOI_QUEN.md (lời dặn của Toàn; Claude tự nạp, Codex đọc theo `AGENTS.md`), `modules/<mã>/PHIEN.md`, `modules/<mã>/SAN_SANG.md`, `modules/<mã>/TRANG_THAI.md`.
  Tài liệu khác chỉ đọc khi việc cần, và đọc đoạn cần (grep), không đọc trọn tệp lớn.
- Lead chốt điều gì giữa chừng → ghi bằng `/quyet` (một dòng `QUYET_DINH.md` + sửa thẳng luật/kế hoạch bị ảnh hưởng).

## 2. Luồng việc

| Mã | Luồng | Repo chính (`C:\Projects\…`) | Người làm | Lead dùng phiên để |
|---|---|---|---|---|
| `m12` | M1–M2 Operational Core | `ginsengfood-ops-core` | Lead | code |
| `m34` | M3 bán hàng (Phúc) · M3 vận chuyển + thanh toán (Tài) · M4 AI tư vấn (Tài) · M3 Siêu trí tuệ y dược YDH, `M3-YDH-*` (Tài, D-lead-070) · M3 → M8 + gói NK-b (Lead) · nhánh chú Dũng: Phúc rà + gộp vào `dev` (D-lead-054) | `ginsengfood-business-platform` (+ `M4-PLAN` để đối chiếu) | Phúc, Tài, Lead | rà soát, báo cáo; code M3 → M8 + gói NK-b trên `toandeptrai`, tự gộp vào `dev`; giữ `dev` GitHub có code mới nhất của Lead và `toandeptrai` có code mới nhất của `dev` (D-m34-003, D-lead-054). **Lên .99 (bản mới, `.env`, compose, cờ) chỉ Phúc làm (D-lead-060)**: phiên chỉ đọc .99, cần gì thì nhắn Phúc |
| `m5` | M5 Facebook Gateway | `module5` (gốc; UI quản trị `web/` chung với M6) | Tài | giám sát, rà soát, quyết |
| `m6` | M6 Đo quảng cáo / ROAS | `module5` thư mục `m6/` (từ 10/11, D-m5-025; `module6` = lưu trữ, chỉ đọc) | Tài | giám sát, rà soát, quyết |
| `m7` | M7 Video Giờ Vàng | `ginsengfood-golden-hour-video` (`module7`, `module7-qa` = lưu trữ, chỉ đọc) | Lead | code |
| `m8` | M8 IVR gọi xác nhận đơn | `ginsengfood-ivr` | Lead | code |
| `m9` | M9 Tài chính: hoa hồng, chi trả, kế toán, kết nối MISA (D-lead-059) · chú Dũng tài liệu + sửa mã, Phúc rà + gộp + sửa test, Tài kết nối MISA | `ginsengfood-business-platform` (`finance/`, `commission/`, `docs/m9/`; + `M4-PLAN` để đối chiếu) | chú Dũng, Phúc, Tài | giám sát, rà soát, quyết, giao việc; lên .99 chỉ Phúc (D-lead-060) |
| `lead` | Toàn hệ thống: tổng quan, nối liên module, báo cáo Chú | đọc mọi repo | Lead | điều phối |

Repo dùng chung: `ginsengfood-contracts` (hợp đồng API/sự kiện), `deploy` (bộ triển khai chung, `MODULE_DEPLOY_CONTRACT.md`),
`bao-cao-tuan` (báo cáo tuần). **Không dùng worktree, bản sao hay clone (D-lead-063):** mọi phiên và agent sửa thẳng trong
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
  M3 ↔ M8 kiểm trên **.99** trong lúc chờ máy thử do Anh Tuấn bàn giao (D-lead-065).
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
(Phúc, Tài, Tuấn), không đoán đại từ. Tên tệp, thư mục mới: ASCII không dấu.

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
- **Bản tin sáng** 8:00 thứ 2–7 (tác vụ hẹn giờ `ban-tin-sang-team`, script `tools/ban_tin_sang.py`, lưu `modules/lead/ban-tin/<ngày>.md`):
  mỗi người một khối — việc giao và hạn, commit thật 24 giờ (mọi nhánh remote), Sheet (mở/quá hạn/chờ duyệt), cờ im lặng 2 ngày, tin nhắc
  soạn sẵn cho việc trễ. Hỏi giữa ngày: `/tinh-hinh`.
- **Ép hạn:** trễ 1 ngày nhắc nhẹ; trễ 3 ngày đòi lý do + ngày xong mới; đổi hạn lần 2 đưa vào họp tuần với chú.
  "Xong" chỉ khi có bằng chứng như cột Xong khi (code trên nhánh chính, lên .99…), báo miệng không tính.
- **Luật trước, giao diện sau:** luật nghiệp vụ mới/sửa viết vào `docs/quy-tac/` của repo module trên **nhánh chính** trước khi code
  (mẫu `chung/MAU_QUY_TAC.md`), để máy chú Dũng tự kéo về đọc. Chú duyệt (Zalo) → ghi "Chú duyệt dd/mm" vào tệp luật → mới code.
  **Chưa duyệt thì không vận hành trên giao diện thật** (.99). Câu hỏi về luật nghiệp vụ (ai ký, trần, quy cách…) chuyển chú, không để phiên tự chốt.
- **Ba mức quyết định:** luật nghiệp vụ → chú Dũng; phạm vi, mốc, người làm → Toàn; kỹ thuật → phiên tự chọn mặc định rồi ghi, không hỏi.
- **Chú thấy đúng thực tế:** module Toàn code push lên nhánh chính cuối mỗi ngày làm việc (commit trên máy chú không thấy); push vẫn theo
  quét bí mật và luật repo đích.
- **Nhịp:** sáng đọc bản tin + gửi tin nhắc (~10 phút); thứ 6 họp 30 phút với chú (bảng việc, luật chờ duyệt, việc trễ); báo cáo tuần lấy số từ sổ việc giao + bản tin.

## 10. Git công ty: GitLab .66 (D-lead-076…079)

Từ 07/12 nơi chính của code là GitLab công ty `http://192.168.1.66` (chỉ trong LAN), nhóm `ssavigroup`. Máy, runner, kho image: [bảng máy](chung/MAY_CHU.md).

| Repo trên máy | Kho .66 | Tình trạng (07/12 tối) |
|---|---|---|
| `module5` (M5, M6) | `ginsengfood-marketing` | chuyển hẳn; .98 kéo từ .66 |
| `ginsengfood-golden-hour-video` (M7) | `ginsengfood-golden-hour` | chuyển hẳn; .63 kéo từ .66 |
| `ginsengfood-ivr` (M8) | `ginsengfood-ivr` | chuyển hẳn; CI/CD và deploy .99 chạy từ .66 |
| `ginsengfood-ops-core` (M1–M2) | `ginsengfood-ops-core` | code ở .66; push còn kèm gitlab.com tới khi deploy .99 từ .66 đạt (WP-CI66) |
| `ginsengfood-business-platform` (M3, M4, M9) | `ginsengfood-business-platform` | Phúc chuyển, hạn 08/12; tới lúc đó theo `modules/m34/PHIEN.md` |
| `ginsengfood-contracts` | `ginsengfood-contracts` | chưa chuyển (submodule của nhiều repo); GitHub vẫn là nguồn, phiên `lead` chép sang .66 |
| `deploy`, `bao-cao-tuan`, Project Control | (chưa có) | chưa chuyển |

- **Đẩy:** `origin` = `git@192.168.1.66:ssavigroup/<kho>.git`, chỉ qua SSH bằng khoá. Repo đã chuyển thì không đẩy GitHub hay gitlab.com cũ (Toàn khoá Archive). Bản dự phòng sang gitlab.com nhóm `ssavigroup-group1` là gương tự chạy: không đẩy tay vào đó.
- **Gộp:** MR trên .66 thay PR GitHub; số PR GitHub cũ chỉ còn để tra. Nhánh máy chú Dũng `chudung/...` đẩy lên .66, người gộp như cũ.
- **CI/CD:** Auto DevOps tắt. Kho image `192.168.1.66:5050` chạy HTTP: máy dùng phải khai `insecure-registries`, service dind thêm `--insecure-registry`; dùng `docker` hoặc `skopeo`, không dùng `crane`. Repo chưa có `.gitlab-ci.yml` (marketing, golden-hour) thì điều kiện gộp vẫn là kiểm cục bộ.
- **Quyền:** mỗi người một tài khoản .66; máy chủ kéo code bằng deploy key chỉ đọc; agent không gõ mật khẩu, không in token, không ghi chúng vào sổ. Bật CI, runner, deploy key là việc phiên `lead`. Xoá chỗ cũ (GitHub, gitlab.com): chủ repo làm sau khoảng một tuần chạy ổn, hỏi Toàn từng repo.
