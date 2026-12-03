# Trạng thái — M5

Cập nhật 27/11/2026 13:10 (Asia/Bangkok), phiên Codex rà Tài.
Code `module5/main` = `origin/main` = `f9318df5c1efd8abff980d7837eaf232656e90b6`, đã pull ff-only, checkout sạch.
PLAN ghim `a1245e55`; checkout được đồng bộ trong lúc phiên M34 đang dùng, phiên này chỉ đọc git object.
Quyết định mới nhất đã đọc: D-m5-070 (25/11). Mốc chạy thật 30/11; chưa có kết luận Go cho khách thật trong lượt rà này.

## Kết quả rà

- 32/32 task cần rà: **10 Đạt, 22 Cần sửa**; 6 task chờ Tài cập nhật sau lần trả lại trước.
- Đã ghi cột W/X bằng `sheet_lead.mjs`, `ok:true`, **verified32/32**; giữ trạng thái của người làm và ghi chú cũ.
- Đạt: 007,133,134,139,143,146,152,163,164,167.
- Chờ sửa từ lượt cũ: 036,042,051,053,104,135; không rà hoặc ghi lại các dòng này.
- Sheet toàn tab: 122 task; 57 Hoàn thành,35 Chờ review,15 Đang làm,14 Chưa bắt đầu,1 Hủy. Không tính readiness theo số task.
- Báo cáo: [rà 27/11](ra-soat/2026-11-27-tai.md); [đủ 32 dòng](ra-soat/evidence/2026-11-27-tai/bang-tung-task.md); [tin nháp](ra-soat/2026-11-27-tai-tin-nhan-nhap.md), chưa gửi.

## Thay đổi và bằng chứng

- Từ lượt rà16/11: thêm69 PR trong repo chung M5/M6. M5 có đăng nhập mail, quản lý người dùng/quyền, refresh cookie, AppShell/nhãn Việt;
  nền dữ liệu/OAuth YouTube, sink mail, policy, sửa masking/webhook/JWT, backup15phút, runbook pilot và công cụ SMK/load.
- Kiểm tại đúng SHA: typecheck source/test, Prisma validate, docs links/trace PASS; root **217 PASS /34 SKIP /0 FAIL**;
  web typecheck/lint PASS, **525/525 PASS**.34 probe DB/Redis không chạy. Không truy cập server/Meta/Google thật.
- Repro mới P2:165 audit sai vai cũ khi sửa đồng thời;168 refresh đến muộn phục hồi state/token UI sau logout.
  Hai ca dùng source thật và dữ liệu giả; chưa kết luận lỗi phân quyền backend từ repro UI.

## Cần bạn quyết (01/12)

- 12:36 Toàn chốt m5.57 (= lead.116) = **B** → **D-m5-071** (thay D-m5-069): làm Tech Provider + Advanced Access `pages_messaging` từ 01/12 (không CSKH nên bỏ A);
  bước bấm đăng ký sau khi Tài gửi nguyên văn lỗi #10 trong ngày (tài liệu Meta: Page của mình không cần xét duyệt). Tin `ra-soat/2026-12-01-tin-tai-meta-messenger.md` **đã gửi 12:51**.
- 13:1x Tài báo: lỗi #10 không do khung giờ/cấu hình; đã đăng ký Tech Provider (không ô khai sai); hồ sơ App Review nháp. 13:18 Toàn duyệt **m5.58–63 → D-m5-072**: bên xử lý (khai Anthropic, sửa
  trang chính sách mục 2) · nhà nước (a) Không (b) "Không phương án nào" · quyền (5 quyền đã gọi thử, bỏ business_management) · Tài quay video · tài khoản Facebook mới đứng tên
  người thật, vai Người dùng thử, chỉ Page pilot, mật khẩu chỉ nhập form.
  13:20 **D-m5-073**: cảnh báo chỉ qua mail, không Telegram (đã sửa tin). Tin `ra-soat/2026-12-01-tin-tai-app-review.md` **đã gửi 13:22**. Sau đó: Toàn đọc câu khai AI mới trên trang chính sách trước khi Tài đăng.

- 13:39 Toàn "ok 64" → **D-m5-074**: câu khai AI trang chính sách 1.1 (Tài gửi 01/12): duyệt kèm 2 sửa — "câu mẫu đã duyệt" ghi rõ trên Trang Facebook (YouTube sẽ có câu AI, D-m5-055); dòng Anthropic mục 6 thêm "việc che có thể bỏ sót". Tin `ra-soat/2026-12-01-tin-tai-chinh-sach-ai.md` **đã gửi 13:43**; sau đó Tài đăng trang + nộp App Review.
- **m5.65** (Tài hỏi 02/12): khách hỏi mua mà không có người trực → A AI tư vấn món + chỉ đặt qua hotline công ty (không giá, không link, không nhận đơn trong chat), thay phần "chuyển người trực" của D-m5-015/039/060 · B giữ chuyển người. Đề xuất A, câu chỉ hotline Toàn duyệt nguyên văn, hotline phải có người nghe.
## Việc chặn và bước tiếp

- Tài sửa165/168, thêm test race; hoàn tất luật cảnh báo081, diễn tập cờ dừng083, backup ngoài máy/cảnh báo092.
- M5-110: Sheet còn SMK.98 ngày24/11 =1 PASS/14 FAIL/1 NOT_RUN; cần bộ nghiệm thu đúng ứng viên.
- M5-114 Go/No-go còn DRAFT, mốc20/11/HTTPS/sink lỗi thời; điều kiện dừng phải áp D-m5-067.
- Meta: áp D-m5-070/071. Tài làm Tech Provider + App Review `pages_messaging` từ 01/12, tự xử lý từng bước; khai đúng sự thật.
  Tới30/11 chưa được Meta duyệt thì chỉ phạm vi nội bộ theo quyết định đã có; task102 chưa có receipt mới trong nguồn đã kiểm.
- Policy101/169: nhãn code mới và policy lệch; DL-257/cách trả lời người hay máy cần chốt trung thực. Pháp chế103 chưa có receipt gửi/kết luận.
- YouTube 154–161 vẫn Chưa bắt đầu trên Sheet; phần152/153 chưa chứng minh đủ luồng bình luận. Nhập D-m5-059/060/061 đã chốt vào sổ.
- Còn các xác nhận/receipt trên từng task, gồm duyệt diff162, DL-251/gate153; không đồng nhất22 Cần sửa với22 lỗi code.
- M5-004 còn ghi máy .60, phải cập nhật theo hạ tầng.98 đã giao. Không dùng lại giả định chưa deploy ngày22/10.

Sẵn sàng chưa chấm lại theo thang chung; không dùng % lịch sử25% làm mức hiện tại. [SAN_SANG](SAN_SANG.md) cập nhật theo bằng chứng lượt này.
