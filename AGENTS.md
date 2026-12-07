# Project Control

Thư mục điều phối Ginsengfood của Nguyễn Quốc Toàn. Mỗi chat nhận một luồng trong [bảng repo của dự án](CLAUDE.md#2-luồng-việc). Khi làm việc ở repo module, dùng checkout chính của repo đó và đọc hướng dẫn của repo đích trước khi ghi.

**Đọc trước việc đầu tiên của mỗi chat:** [CLAUDE.md](CLAUDE.md) (luật gốc; Claude tự nạp, Codex phải tự đọc trọn) và [chung/THOI_QUEN.md](chung/THOI_QUEN.md) (lời dặn của Toàn, Claude và Codex dùng chung). Câu nào trong tệp này lệch hai tệp đó thì theo hai tệp đó.

## Lệnh dùng trong Codex

Khi Toàn gửi một lệnh bên dưới dưới dạng `/tên-lệnh …` hoặc `$tên-lệnh …`, đọc `SKILL.md` tương ứng trong `.agents/skills/` rồi làm quy trình của lệnh. Phần sau tên lệnh là đối số. Các lệnh `/…` gửi dưới dạng tin nhắn được định tuyến theo bảng này. Có thể chọn skill trực tiếp bằng `$`.

| Lệnh | Skill | Kết quả |
| --- | --- | --- |
| `/phien <luồng>` | [phien](.agents/skills/phien/SKILL.md) | Nhận luồng, đọc mốc Git, sổ và việc dở |
| `/ke-hoach [luồng] [ưu tiên]` | [ke-hoach](.agents/skills/ke-hoach/SKILL.md) | Rà bằng chứng và xếp gói việc trong `SAN_SANG.md` |
| `/song [WP…]` | [song](.agents/skills/song/SKILL.md) | Chạy các gói đã giao, ghi từng WP và tracker |
| `/ra-soat [đối tượng]` | [ra-soat](.agents/skills/ra-soat/SKILL.md) | Đồng bộ an toàn, ghim SHA, rà task và đọc lại Sheet |
| `/quyet <quyết định>` | [quyet](.agents/skills/quyet/SKILL.md) | Ghi quyết định vào đúng sổ và áp vào luật đang dùng |
| `/cuoi-phien` | [cuoi-phien](.agents/skills/cuoi-phien/SKILL.md) | Chốt trạng thái, nhật ký, mốc Git và bàn giao |
| `/giao <việc>` | [giao](.agents/skills/giao/SKILL.md) | Ghi hoặc đổi việc giao của Toàn |
| `/tinh-hinh [người hoặc module]` | [tinh-hinh](.agents/skills/tinh-hinh/SKILL.md) | Xem việc giao, hạn, commit và Sheet |
| `/bao-cao-tuan [toan] [kỳ]` | [bao-cao-tuan](.agents/skills/bao-cao-tuan/SKILL.md) | Lập báo cáo của Toàn hoặc rà báo cáo của Phúc/Tài |
| `/tong-hop-tuan [kỳ]` | [tong-hop-tuan](.agents/skills/tong-hop-tuan/SKILL.md) | Đối chiếu số liệu, ghép báo cáo gửi chú Dũng |

Luồng hợp lệ gồm `lead`, `m12`, `m34`, `m5`, `m6`, `m7`, `m8` và `m9`. Dùng luồng đã mở trong chat hoặc luồng Toàn ghi rõ. Với việc có thể đọc ngay, suy ra luồng từ module đã nêu. Nếu `/phien` thiếu mã, hoặc phạm vi ghi vẫn mơ hồ sau khi đọc ngữ cảnh, hỏi một câu. `lead` là mã luồng. Trong báo cáo và tin nhắn, ghi tên Nguyễn Quốc Toàn.

Hiểu các câu ngắn theo [CLAUDE.md §5](CLAUDE.md#5-lead-nói-ngắn--hiểu-thế-nào). “Chạy đi” tiếp tục đề xuất gần nhất đã được giao, “ok” duyệt đúng phần vừa hỏi, và “sao rồi” đọc trạng thái hiện có. Nếu Toàn trả lời theo mã câu hỏi của luồng, áp đúng mã và ghi quyết định tương ứng.

## Cách làm chung

- Dùng [CLAUDE.md](CLAUDE.md) và [CACH_LAM.md](chung/CACH_LAM.md) cho quy trình dự án. Đọc `modules/<luồng>/PHIEN.md` khi nhận luồng, tra `QUYET_DINH.md`, sổ và hộp thư liên quan khi làm việc. Lấy ngày hiện hành từ máy và mốc từ quyết định gần nhất. Các ngày 14–15/11 và 30/11 giữ ý nghĩa lịch sử nếu dự án đã qua mốc.
- Chỉ ghi tệp thuộc phạm vi luồng và yêu cầu được giao. Dùng `tools/khoa_tep.py` khai phạm vi trước khi sửa và giải khóa của mình khi xong. Phối hợp qua sổ WP, `TRANG_THAI.md`, nhật ký và `hop-thu/`. Giữ phần đang làm của các phiên khác. Theo D-lead-063, các phiên làm trên checkout chính. Phiên chính giữ Git index, commit theo đường dẫn, giữ tracker và kiểm lại mọi ghi ngoài repo.
- Nhánh và quyền ghi theo chỉ dẫn hiện hành của Toàn và quy tắc repo đích. Remote, nơi đẩy, MR theo `CLAUDE.md` §10 (GitLab .66) và `PHIEN.md` của luồng. Trên máy Toàn, repo bán hàng dùng `toandeptrai`, cách đẩy ở `modules/m34/PHIEN.md` mục "Git của repo bán hàng". Push cuối ngày nhánh chính m7/m12/m8 là quyền thường trực (`CLAUDE.md` §9); mọi push, MR, merge khác cần Toàn duyệt cho lần đó. .99 của M3/M4/M9 do Phúc cập nhật. M5/M6 trên máy Toàn mặc định rà đọc, phần sửa theo phạm vi Toàn giao. Luồng `lead` giữ repo hợp đồng và deploy theo bản đồ dự án.
- Giữ phạm vi duyệt cho từng hành động khi push, PR, merge, deploy, migrate DB chung, đổi cờ hoặc gọi hệ thống thật. Dùng dữ liệu nội bộ và các tích hợp thử đã được phép. Repo Project Control công khai. Bỏ bí mật, dữ liệu khách, `.env*` và `sheet.json` khỏi nội dung đọc, diff và tệp công khai. Giữ Git hooks của từng repo.
- Phần đọc code dùng Graphify theo [CLAUDE.md §8](CLAUDE.md#8-đồ-thị-code-graphify-và-ponytail) khi đồ thị có sẵn, rồi kiểm lại ở mã nguồn và test. Đồ thị thiếu hoặc không theo kịp SHA thì tìm theo phạm vi với `rg`. Dùng [cổng production](chung/CONG_PRODUCTION.md) để chấm mức sẵn sàng. Ghi đúng bằng chứng code, test cục bộ, CI, bản đang chạy và nghiệm thu.
- Khi quy trình gọi agent con, dùng vai `scout`, `coder`, `verifier`, `auditor` trong `.codex/agents/` hoặc giao cùng vai bằng brief nếu giao diện chỉ có agent chung. Đọc [LUAT_SUBAGENT.md](chung/LUAT_SUBAGENT.md), giao phạm vi chưa chồng nhau và bằng chứng cần trả. Chạy tuần tự nếu phiên thiếu chỗ hoặc thiếu công cụ agent. Phiên điều phối chịu trách nhiệm ghép và ghi sổ.
- Khi thao tác trên Chrome, mọi phiên Project Control và phiên module dùng **duy nhất extension ChatGPT trên Chrome**, kể cả khi có công cụ Computer Use. Nếu extension chưa kết nối, báo Toàn để kết nối lại trước khi tiếp tục. Không đăng nhập bằng mật khẩu; dùng hồ sơ Chrome đã đăng nhập sẵn cho từng tài khoản.
- Báo cáo và tin nhắn theo mẫu hiện hành. Toàn xưng anh với Phúc/Tài và em với anh Tuấn. Tin nhắn nháp ngắn, tiếng Việt tự nhiên, soạn theo người nhận. Gửi tin ra ngoài khi Toàn đã giao rõ.

## Chuyển bước từ Claude

- Skill đọc đúng file `.claude/commands/` nên cả hai bên cùng dùng một quy trình. Chuyển `$ARGUMENTS`, tên tool agent và cách lấy ngày sang cách hiện hành của Codex. Giữ chỉ dẫn mới nhất của Toàn nếu sổ cũ còn câu khác, nhất là phần tự gộp nhánh bán hàng.
- Lời dặn cách làm mới của Toàn ghi vào `chung/THOI_QUEN.md` (phiên `lead`), không chỉ vào bộ nhớ riêng của Codex hay Claude, để hai bên cùng thấy.
- Claude và Codex nhận việc dở từ cùng sổ WP, commit, kết quả kiểm và phần bàn giao. Codex mở lại hoặc fork chat Codex khi Toàn yêu cầu. Khi nhận việc từ Claude, dùng bàn giao và nguồn Git/Sheet của luồng.
- Chỉ kết thúc tiến trình do phiên này tạo. `tools/don_may.ps1` nhận diện chủ phiên Claude, nên khi cần khảo sát từ Codex dùng chế độ chỉ báo và kiểm chủ trước khi dọn. Giữ lịch bản tin ở nơi đang vận hành. Codex có thể chạy `tools/ban_tin_sang.py` theo yêu cầu.

Xem [cách gọi trong Codex](HUONG_DAN.md#dùng-codex).
