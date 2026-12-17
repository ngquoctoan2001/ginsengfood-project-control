# Thói quen làm việc Toàn đã dặn (Claude và Codex dùng chung)

Luật gốc ở `CLAUDE.md`. Tệp này gom các lời dặn về cách làm mà trước 07/12 chỉ nằm trong bộ nhớ riêng của Claude, để Claude và Codex làm giống nhau (D-lead-080).
Toàn dặn thêm một cách làm chung → phiên `lead` ghi vào đây một dòng kèm ngày; phiên khác thả `hop-thu/lead-thoi-quen-<ngày>.md`. Bộ nhớ riêng của từng công cụ không thay được tệp này.
Repo công khai: không ghi bí mật, mật khẩu, số điện thoại, dữ liệu khách, chuyện nhân sự.

## Cách làm

- **Phiếu của chú Dũng** (14/12, D-lead-116) · Claude và Codex trên máy Toàn rà soát và trình ký. Chuyển việc viết, sửa mã, bước chạy CI và kiểm thử ứng dụng cho AI máy chú. Đọc quy tắc hiện hành của chú, nhất là A6, A8 và B3, rồi đối chiếu bản Word mới nhất với sổ và phiên liên quan. Mô tả cách làm, điều kiện đạt và phần còn vướng. Chỉ làm việc đã giao cần chính Toàn, máy hoặc quyền của Toàn. Ghi rõ đã làm gì, đã kiểm đến đâu, giữ kín giá trị bí mật.
- **Làm xong từng phiếu** (14/12, D-lead-121) · Đối chiếu từng yêu cầu và tiêu chí hoàn tất với bằng chứng. Làm đủ phần Nguyễn Quốc Toàn phụ trách, ghi rõ phần của máy chú và ai đang giữ việc còn lại. Giữ bản gốc và đưa phiếu đã điền vào thư mục trình ký theo ngày. Toàn tự kiểm vị trí và cách hiện dấu sửa. Nếu vướng việc chỉ Toàn làm được, báo đúng việc cần anh xử lý.
- **Cách trả lời phiếu** (15/12, D-lead-126, thay D-lead-124) · Trong ô người hỗ trợ ghi, mỗi ý là một đoạn riêng bắt đầu bằng «• ». Câu đầu viết tiếng Việt dễ hiểu để Toàn và chú đọc. Trong ngoặc ghi chi tiết kỹ thuật làm bằng chứng cho AI máy chú: nơi làm, tên kho, biến, job, mã bản, số liệu, giờ, phần đã làm, phần còn thiếu, ai làm, cách kiểm. Làm tiếp các phiếu tự xử lý được. Việc cần Toàn quyết hoặc tự thao tác thì giữ nháp, ghi rõ chỗ cần anh xử lý, không đánh dấu đã xong.
- **Trình phiếu Word** (14/12, D-lead-116, D-lead-123) · Chỉ ghi ô người hỗ trợ hoặc người kiểm của lần mới nhất. Với phiếu KT ghi nhận xét an toàn theo từng thay đổi và bằng chứng. Bật Track Changes, hiện đánh dấu và dùng chữ đỏ cho phần của Nguyễn Quốc Toàn. Trong mỗi ô dùng đoạn văn riêng khi cần xuống dòng. Dấu ngắt dòng bằng Shift+Enter có thể làm vỡ bảng khi máy nhập. Giữ nguyên yêu cầu, phần AI rà, các lần trước và các ô quyết định của chú.
- **Giữ bản gốc** (14/12, D-lead-119) · Trước khi điền, giữ nguyên bản Word đầu vào. Nếu công cụ chuyển phiếu khỏi thư mục của Toàn thì khôi phục đúng bản chưa điền ở tên và đường dẫn ban đầu. Đối chiếu mã băm, giữ nguyên bản mới nếu chú đã trả phiếu về. Không trình lại từ bản lưu.
- **Thư mục trình ký** (14/12, D-lead-122, D-lead-123) · Mỗi mã yêu cầu chỉ có một tệp Word trong «2. Trình ký/Nguyễn Quốc Toàn/<ngày>». Dùng đúng tên phiếu chính, ghi chữ đỏ và bật Track Changes ngay trên phiếu đó. Không tạo thêm bản đối chiếu hoặc tệp mang tên Track Changes, kể cả khi đồng bộ làm mất màu. Khi được giao trình, đánh dấu «Trình Nguyên Dũng», lưu và đóng phiếu. Toàn tự kiểm vị trí và cách hiển thị. Phân biệt đã trình với đã duyệt.
- **Phiếu mẫu một trang** (15/12, QĐ-85 A của chú, D-lead-128) · Phiếu mới `YC-<module>-NNN` nằm ở «Phù Tường Nguyên Dũng (chủ hệ thống)\2. Chờ chú giao\<ngày>» tới khi chú bấm tên người nhận; chưa giao thì không sửa. Người nhận ghi họ tên, số Zalo (Toàn tự gõ), giờ nhận, đã làm gì từng việc theo cách ở mục «Cách trả lời phiếu», rồi bấm «Xong – gửi AI» hoặc «Không làm được». Không còn bước Trình Nguyên Dũng, Duyệt, Thảo luận; các mục trình ký bên trên chỉ còn dùng cho phiếu mẫu cũ.
- **Bản lưu trong Đã xong** (15/12, D-lead-125) · Máy chú sinh lại Word trong «2. Trình ký» sau mỗi lượt quét nên dấu sửa mất. Mỗi phiếu đã trình thì lưu thêm một bản cùng tên, có chữ đỏ và Track Changes, vào «Nguyễn Quốc Toàn – …\Đã xong\<ngày>» bằng `python tools/phieu_ban_luu.py "<phiếu .docx>"`. Công cụ của chú giữ nguyên tệp này. Kiểm bảng «Người hỗ trợ ghi» đủ dòng trước khi lưu.

- **Phối hợp giữa các phiên** (14/12, D-lead-114) · Khi cùng chạm một module, máy thử hay đầu việc, trao đổi trực tiếp với phiên liên quan về phần đang làm, khoá và kết quả đã có để tránh sửa chồng hoặc chạy lặp.

- **Tự làm, không hỏi** (09/11, 13/11): gói việc đã duyệt thì tự chọn phương án đề xuất, ghi "Toàn giao tự quyết" vào `QUYET_DINH.md` rồi làm tiếp. Toàn đã liệt kê các bước thì chạy liền, chỉ dừng khi lỗi thật, gặp bước ngoài danh sách hoặc chạm luật an toàn.
- **Làm ngay, chỉ một bản** (D-m7-139, D-lead-074): việc Toàn yêu cầu hoặc tính năng cần thì làm trong lượt này, thay hẳn bản cũ (không "bản 2", "task sau", tên nháp). Không hoãn vì khối lượng: code bằng nhiều phiên agent, chỉ chia theo vùng tệp để không chồng nhau. Chỉ hoãn khi thiếu quyết định, thiếu phụ thuộc bên ngoài, hoặc việc chỉ cần khi có khách thật.
- **Chạy thật trước, test vừa đủ** (D-m7-150, D-lead-064): ưu tiên luồng thật đầu-cuối để Toàn xem được; coder chỉ chạy test phần mình đổi, một lần.
- **Ít việc nền, báo cái đã đổi** (10–11/11): chỉ mở agent cho việc trên đường găng, khoảng 2 agent nền một lúc. Báo cáo mở đầu bằng "cái gì đã khác" và việc Toàn phải làm kế tiếp; chặn thật nêu trước.
- **Cấu hình trên giao diện** (D-m12-177): số liệu, danh sách nghiệp vụ có thể đổi (quy cách đóng gói, danh mục thiết bị, dung sai, hạn mức…) có màn quản trị kèm phân quyền và nhật ký đổi, không cứng trong code, seed hay env. Trừ bí mật, hạ tầng, rào an toàn.
- **Đọc code trước khi giao hay chê việc** (05/12): mở tệp trên nhánh mới nhất, chia ba loại: code xong chờ production/môi trường · code còn thiếu · cấu hình người khác đặt. Chỉ "code còn thiếu" vào danh sách việc của người đó. Gửi một tệp, không gửi thư mục.
- **Brief khớp quyết định**: trước khi soạn brief, grep sổ quyết định của repo đích theo mã task (M7: `DECISION_LOG.md`, `lat/`); quyết định đã duyệt thắng dòng kế hoạch. Bảng quy tắc chú chốt trong `quan-ly-he-thong/modules/<mã>/HO-SO.md` thắng cả hai (D-lead-083).
- **Không ghi số ngày ước tính** (08/12, cách làm chung với chú): kế hoạch, phiếu, tin giao việc ghi đầu mối, "bắt đầu khi" (ngay / sau việc nào), "xong khi" (đầu ra kiểm được); không ghi "mất 3 ngày". Hạn Toàn đặt trong sổ việc giao vẫn giữ.
- **Không nhắc lại điều đã chốt:** rủi ro Toàn đã chấp nhận (ghi một lần vào sổ luồng); push lên remote mà không phiên nào chạy (ghi SHA rồi đi tiếp, D-m12-039); Model Gateway (bỏ 31/10, không đề xuất); SePay và QR tĩnh công ty (bỏ, M3 chỉ COD + VNPAY, D-lead-070/072/073). MobiFone đã xác nhận 400 cuộc/10 giây/1 IP (D-m8-106, nhắc lại 10/12 D-lead-101): không đưa vào việc chặn hay câu hỏi nữa. M8 không dùng SIM, eSIM hay SIM ở phòng lab (bỏ từ lâu): gọi qua đường SIP của nhà mạng, MobiFone đã gọi được, đang hỏi giá VNPT và Viettel; chọn nhà mạng khi đủ báo giá và có số đơn thật theo từng mạng (15/12, D-lead-128). Sao lưu ngoài máy gác tới trước chạy thật (10/12, D-lead-099). M7: chỉ làm video ngắn bằng Google Flow (gói Pro 1 năm) và Muse (qua proxy Mỹ, nhiều tài khoản), không dùng API trả tiền theo giây, không đề xuất phần cứng chạy AI (10/12, D-lead-104); không nêu chuyện đăng nhập/IdP của Studio khi Toàn chưa hỏi (D-m7-200); `gen-video` chỉ là tham khảo.

## Quyết định, sổ, tên

- Câu cần Toàn quyết: trình bày ngay trong chat (bối cảnh, phương án và hệ quả, đề xuất kèm lý do, câu trả lời dán sẵn như "ok m12.5"). Ghi một dòng vào sổ là việc riêng, không thay phần trình bày.
- Tên: luồng theo số module (`m12`, `m34`…), không dùng biệt danh repo. Trong tệp viết "Toàn" (không "anh Toàn") và "Anh Tuấn"; cột người trên Sheet ghi "Nguyễn Quốc Toàn".
- Sheet: cập nhật ngay sau mỗi task commit (Hoàn thành, SHA, bằng chứng), không dồn tới cuối sóng (D-lead-032). Mỗi repo đủ `docs/06-tracking/TRACKING_REPORT.md`, `WORK_TRACKING.md` và tệp tuần cho từng người, kể cả Toàn.

## Tin nhắn và tệp gửi người (bổ sung `CLAUDE.md` §7)

- Toàn là chủ việc: viết "anh đã làm / anh đang làm", không "anh nhờ M12". Tệp gửi Phúc, Tài không nêu tên phiên hay mã sổ (`m12`, `D-…`).
- Chuyển việc của người khác: ghi đúng người làm ("con nhắn giùm Tài", "Tài soạn"), không viết "con/tụi con".
- Nhiều việc dồn lại: gửi một tin gộp, quyết hết để người nhận tự làm tiếp; không đòi "báo lại em" nếu không thật cần.
- Tin Zalo khoảng 3 dòng: ghi nhận, việc gấp kèm hạn, "chi tiết anh để trong file". Tệp kèm đặt tên `<yyyy-mm-dd>_task_<Ten>.md` hoặc `<yyyy-mm-dd>_<chu-de>_<Ten>.md`, đầu tệp ghi "Task của <Tên> · từ Toàn", không có chữ "lead". Tệp và tin gửi Tài, Phúc tránh chữ "giao việc", "phiếu giao việc", "việc cần làm": ghi "task của Tài", "task của Phúc" (12/12).
- Anh Tuấn: chỉ nhắn tin, không gửi tệp kèm, giọng nhờ. Chú (TGĐ): 2 đoạn ngắn, mềm, không gạch đầu dòng đòi việc. Báo cáo gửi Chú theo `chung/VAN_BAO_CAO.md`.
- Số tiền (10/12): dưới 1 tỷ ghi bằng triệu, dưới 1 triệu ghi bằng nghìn ("700 triệu", không "0,7 tỷ"). Nhãn tiền ghi rõ là tiền gì ("tiền thuê AI tạo video", không "tiền máy").

## Git

- **Đường pipeline nhanh ngoài giờ tự động** (16/12, D-lead-146) · Riêng máy Toàn: ban ngày hay ban đêm, ngoài hai lượt tự động 18:00 và 03:00, phiên nào cần CI dựng rồi đưa bản lên máy chủ thì chạy đường nhanh, không chờ đường đủ. ivr: Run pipeline trên `main` với `M8_FAST_DEPLOY=true`. ops-core: Run pipeline trên `main` với `M12_FAST_DEPLOY=true`. Kho bán hàng: Run pipeline trên `dev` với `M34_DEPLOY_NHANH=1` rồi bấm ▶ `deploy-99-nhanh`. golden-hour: Run pipeline trên `main` với `M7_FAST_DEPLOY=true` (chỉ deploy_m7_63, có từ 6eceff4b). Hai lượt 18:00, 03:00 vẫn chạy đường đủ. Trước khi đẩy hay đề xuất CI deploy, kiểm pipeline đang chạy bằng `bash tools/ci_dang_chay.sh [kho]` (D-lead-147); nhất là kho bán hàng: có pipeline của Phúc hay máy chú đang chạy hoặc chờ deploy thì khoan tạo pipeline mới trên cùng nhánh, vì GitLab tự huỷ lượt cũ (kho bán hàng và ops-core không chạy pipeline theo push nên đẩy commit thôi thì không huỷ; golden-hour chạy pipeline theo push lên `main`, nên đẩy `main` là tạo lượt mới và huỷ lượt cũ đang chạy).

- Commit và push luôn tách lệnh. Có thể xem trước bằng `git log origin/<nhánh>..HEAD`. Theo quy tắc v2.1 của chú và D-lead-107, kiểm ba vòng cùng SHA và đưa bản lên máy thử ngay sau khi gộp khi đủ điều kiện. Toàn giữ cả hai lượt tự động 18:00 và 03:00 của M1–M2, M7, M8. Chỉ triển khai khi có thay đổi cần đưa lên, tránh đè bản đang thử hay chạy trùng. Quét trước khi đẩy, sao lưu trước khi triển khai, giữ nguyên cờ. Từ 15/12 AI máy chú tự đưa bản lên máy thử của mọi kho qua GitLab, không cổng bài kiểm (D-lead-134). Các lần push, deploy khác vẫn theo phạm vi Toàn giao.
- Git công ty (GitLab .66), nơi đẩy, MR, CI: `CLAUDE.md` §10.

## Máy, trình duyệt, kỹ thuật

- Không đăng nhập bằng mật khẩu, kể cả khi Toàn đưa mật khẩu. Dùng hồ sơ Chrome đã đăng nhập sẵn cho từng tài khoản ops, đổi hồ sơ để đổi người. SSH vào máy chủ chỉ bằng khoá. Toàn tự gõ `sudo`. Riêng việc quản trị .66 Toàn giao ngày 14/12, Codex được dùng `sudo -n` (D-lead-109). Nếu máy yêu cầu mật khẩu thì dừng thao tác đó.
- Thư mục ứng dụng trên máy chủ: `/data/<tên repo>`, sao lưu ở `/data/sao-luu/<repo>`; không dùng `~/m12`.
- Brief cho agent có script gọi `ssh`, `scp`, `curl`: máy chủ giả `fake@fake.invalid`, shim đặt trên PATH đúng dạng shell đang dùng, in `type ssh` trước mỗi lần chạy.
- Dọn Docker bằng tay: liệt kê trước, bỏ ra danh sách bảo vệ (`ginsengfood-postgres-local` và danh sách của `tools/don_may.ps1`), không dùng `-v`. `don_may.ps1` chạy không `-Dung` trước; dính `_wt/<luồng khác>/uat-*` thì nhắn luồng đó.
- Đỏ hàng loạt ở test tích hợp với lỗi "Only one usage of each socket address": cạn cổng TCP vì nhiều `dotnet test` chạy cùng lúc. Chờ 60–90 giây, chạy lại riêng phần đỏ, mỗi lúc một tiến trình.
- DNS: hỏi kèm dấu chấm cuối (`nslookup -type=A ten. 8.8.8.8`); máy Toàn gắn hậu tố `ssv.com` nên thiếu dấu chấm sẽ ra IP đỗ tên miền giả.
- PowerShell máy Toàn định dạng vi-VN: `N0` in "13.269" là mười ba nghìn; in dung lượng bằng số nguyên.
- Sửa sổ bằng script: viết tệp `.py` riêng (không nhét vào heredoc của Bash vì `\` bị nuốt), giữ kiểu xuống dòng của tệp, kiểm không còn ký tự điều khiển.
