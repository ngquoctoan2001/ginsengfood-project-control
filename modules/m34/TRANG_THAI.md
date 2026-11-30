# Trạng thái — m34

Mốc: 28/11/2026 13:1x (+07) · **D-m34-108 (D-lead-060): chỉ Phúc ghi .99 cho repo bán hàng; phiên m34 CHỈ ĐỌC .99**
· BP: `gitlab/dev` = `gitlab/toandeptrai` = local `toandeptrai` = `34c192fb7` (30/11 09:2x: gộp dev `14534bf14` của Tài, ghim draft.52 `bcf862b5b`, test quyền IVR `c557596c1`; `96322590c` 28/11 19:0x chặn an toàn Page; `da44d94b1` 28/11 17:3x: SO-THU, EMAIL-STAFF, nhãn chính sách M8, 6 vòng chặn an toàn Page; `083a0475f` 14:2x; `ae2f8edc0` 13:1x: `07f9a9903` khai `AI_CHANNEL_ADAPTER_MODE` cho M4 trên Page, D-m34-137; `003e4216a` 11:3x: T2 M3-223, Tỉnh–Vùng + nhãn M3-224; 27/11 `74b8b5664` nút huỷ đơn M3-222; trước đó `12cae1799` 18:2x, cây sạch; 4 commit giao diện IVR + `6ef071e09` runbook M3/IVR trên .99 của phiên khác + `12cae1799` nhật ký tuần, `.gitignore` `/assets/`; dev trước đó `662642874` của Phúc; migration cao nhất V416, 0 lỗi; build FE xanh) · `gitlab/PhucApu` `662642874`
· Đẩy CHỈ lên GitLab, GitHub nhận qua gương (D-m34-117); cách "đồng bộ dev": `PHIEN.md` mục "Git của repo bán hàng". Lần sau viết migration lấy từ V417.
Sẵn sàng: **47%** (chấm lại 27/11 19:4x bằng /ke-hoach, [SAN_SANG.md](SAN_SANG.md)) · 30/11: mở hết (D-m34-136), lỗi gặp thì sửa.

## Đang làm (27/11): giao diện quản trị IVR — phiếu [wp/ivr-menu-kit-2711.md](wp/ivr-menu-kit-2711.md)
- Toàn 27/11 16:2x: "Quản trị IVR" ra menu cấp 0 cùng cấp Vận hành bán hàng, các tab thành mục menu, mọi màn IVR theo ui-kit-v2 (phân trang chưa đúng mẫu).
- XONG phần mã, đã vào GitLab `dev`: `425192fec` menu (nhóm "Quản trị IVR" 12 mục, bỏ thanh điều hướng con, 12 đường dẫn cần `IVR.VIEW`) · `d996fdd70` 12 màn theo kit (phân trang kit,
  bố cục Trang danh sách, bỏ markup tự chế, API con trỏ dùng `IvrCursorPager`) · `ef296ce59` bảng Cụm tên địa bàn/Giọng đọc vừa thẻ · `4e5d26aee` Luật gọi, Giọng đọc mở trình soạn thay chỗ danh sách (D-m34-119). vitest 672/672 + order-ivr, Playwright API giả xanh. Sheet M3-221 Chờ review.
- Ảnh trước/sau: `ra-soat/ivr-kit-2711/` (5 ảnh), đủ bộ `C:\Projects\_wt\_luu\m34\ivr-kit-2711\`. D-m34-118/119 đã làm. ĐÃ LÊN .99 19:15 (D-m34-120, ngoại lệ một lần: m34 tự chạy `trien-khai.sh`): .99 chạy `4e5d26aee` (bản `12cae1799` chỉ đổi tài liệu nên không có ảnh; mã giống hệt), bản trước `662642874`, dump `truoc-trien-khai-20261127T121501Z-4e5d26ae.dump`; be/fe/nginx healthy, lớp `compose.cong-khai.yml` giữ, `/admin/ivr*` 200 qua LAN và ginsengfood.vn, be 0 lỗi 10 phút. Còn: Toàn đăng nhập xem trên dữ liệu thật.

## Luật gọi cấu hình được + hàng chờ nhân viên (phần M3; theo dõi chung `modules/lead/wp/theo-doi-luat-goi.md`)
- Mã M3-02…07 đã trên `dev` từ 21/11 (D-lead-063); cờ `app.ivr-rules.mode` mặc định `LEGACY_V4`. D-lead-064: M3-04/M3-05 vùng Nguy hiểm → cổng trước khi bật `M8_RULES`; lỗi nhẹ trong Nợ (`wp/luat-goi-m3.md` §6).
- 27/11 Codex (`nhat-ky/2026-11-27-codex-dong-bo-gitlab.md`): V414–V416 + hạn mức/chứng cứ M8 vào dev qua `2a255c521`; chính sách tắt, MOCK. CHƯA CHẠY: bộ đủ, trình duyệt, M8 thật.
- D-m34-110/111: chế độ mới đảo QT-CHUNG-011/015, giữ 016.

## Giọng đọc + trần cuộc/ngày (G-08/G-09/T-02, D-m34-114/115)
- Mã XONG trên `dev` (26 tuyến M8 draft.50, FE voices/phrases/thẻ trần, V411 bốn quyền không gán sẵn). CHƯA CHẠY: trình duyệt thật + M8 thật, cổng Nguy hiểm.
- Lên .99 chỉ Phúc, SAU khi M8 lên bản có 26 tuyến (gói `ra-soat/2026-11-26-ban-giao-phuc-giong-doc-tran-ngay.md`). Chờ hợp đồng draft.51 của M8.

## Trang bán hàng ra Internet (https://ginsengfood.vn từ 17/11)
- OTP giả + nối M3 → M8 TẮT trên .99 bằng `compose.cong-khai.yml` (D-m34-105, 18/11 08:32); 27/11 12:47 Phúc thêm lớp `compose.ivr-thu.yml` BẬT lại nối M3 → M8 cho M8 thử một đơn (`truong-cong-phuc.md:16432`), còn bật sau lượt 19:15: CHƯA KIỂM (m34.143). Watchdog IVR tắt theo cờ; quản trị IVR giữ.
- Khung E (`wp/khung-e-1811.md`) DỪNG, làm lại với Phúc chạy `lui`/`tat`. Đồng hồ M3: gọi cuối ≤ +15 phút, kết quả ≤ +17 phút (D-m34-106).

## M4 / Tài (chưa rà lại từ 20/11)
- 20/11: khoá Claude trên .99 bị 401 (42/42) → chat ra câu mẫu; tin nháp Tài + tin đồng bộ GitLab↔GitHub trong [rà 20/11](ra-soat/2026-11-20-m4-dev-tai.md), CHƯA GỬI.
- 28/11 D-m34-136/137/138: chat AI web HIỆN + M4 trên Page qua M5. Chặn an toàn đường Page: S2/S4/S7 đóng; S5 hộp hỏng qua 7 vòng verifier, vòng 7 CẦN SỬA (chặn thừa câu mua ↔ lọt câu hỏng) → D-m34-141 ưu tiên an toàn `c05d969aa`, verifier vòng 8 chốt đang chạy. Chế độ trả lời Page trên .99 để trống (BLOCKED). Phía .98 chờ biến bật AI của Tài.
- 27/11: `dev015` có M4-026 + M3-168 (MR !183), M3-SHIP-SPX-NOBOOK-001; M4-PLAN mới (diễn tập M5 16:00, M6 P0). Chưa đọc chi tiết.

## Nối M12 ↔ M3 trên .99
- XONG 17/11 (D-m34-100–102). Quan sát: theo m12 đọc log API M12 trên .99 (29/11 21:1x, m34 chưa tự kiểm), 48 giờ có 13.661 lượt M3 hỏi tồn, tất cả 200, đều "chưa có tồn"; giữ/nhả hàng + webhook tắt (D-m12-145) ⇒ m34.124 coi như đã chạy chế độ quan sát.
- M2 KHÔNG đổi DB (m12 trả 27/11 19:4x; DB sạch từ 20/11) → D-m34-095 hết việc. Lượt M12 P6 sáng 28/11 đổi khoá JWT: M3 tự xin token lại khi 401.

## NK-b (phiếu `wp/SUA-SAU-RA-SOAT-NKB.md`, tạm dừng tới khi Toàn lệnh)
- Gói 10 `sec22` (M3-164) · gói 2 `kien-truc` · gói 11 `chay-99`. Bộ ngắt mạch theo ngăn `75663cf47` đã vào dev.

## M3 → M8 (IVR)
- Nghiệm thu 15/11: E01, E02, E03, E05, E06-A/B, E10 ĐẠT; E07/E02/E03/E08 dời; lần tới đọc lại id đơn (`_wt/m34/_tools/doc-id-don-99.sh`).
- Tab "Cước gọi" M3 + M8 đã trên .99 (20/11). Chưa thử đầu-cuối: Toàn mở IVR → Báo cáo → Cước gọi, kỳ vọng bảng rỗng, không lỗi.

## Phúc / Tài
- Báo cáo tuần kỳ 14/11–29/11 (rà 29/11, `C:\Projectsao-cao-tuan6-11-14_2026-11-29\…-ra-soat.md`): Phúc M3 VÀNG (14/22 khớp, 5 lệch; 404/423 đăng nhập trái D-m34-098, mật khẩu 4 ký tự, xoá 183 tệp E2E, V412 xoá dữ liệu chưa cổng); Tài M3 16/24 khớp (VNPAY thật/đối soát 0 commit, bật hãng lỗi ⇒ không đặt được đơn); Tài M4 17/21 khớp ("Claude chạy" chưa có bằng chứng). Không ai nộp bản 22–29/11. Rà 17/11: Phúc 3 Đạt, 36 Cần sửa; Sheet can-ra M3 81, M4 4.
- Tài: tự gộp MR vào `dev` trên GitLab; contracts PR #2 chưa ai review.
- Chưa kiểm Sheet M3/M4 từ 18/11.

## Máy

## Quyết định đã áp (chi tiết `QUYET_DINH.md`)
- 27/11 19:4x Toàn "Ok hết đề xuất" → D-m34-121…127: m34 ssh đọc .99 · không bật luật gọi mới trước 30/11 · gỡ lớp `ivr-thu` sau khi M8 thử · bộ đủ BE/FE trước lượt .99 cuối · huỷ đơn dời · 30/11 chỉ COD, Giờ Vàng không bán · M4 dừng pilot nội bộ, khung chat công khai ẩn/chặn (thay hướng m34.129).
- 28/11 11:3x "cứ mở hết đi … cái nào sai/lỗi thì sửa" → D-m34-136 (thay 126/127/130): 30/11 mở hết — VNPAY sandbox, Giờ Vàng, chat AI hiện, GHN/VTP/SPX bật; giữ huỷ tay, tồn thử, gỡ dữ liệu mẫu, nối M3 → M8 cách A.
- 28/11 12:3x "Mở luôn" → D-m34-137: M4 trả lời khách trên Page (bỏ "không bật advise"); sửa chặn `07f9a9903` (`AI_CHANNEL_ADAPTER_MODE` chưa khai trong `be`). Tin Phúc/Tài 28/11 (`ra-soat/2026-11-28-tin-nhap-phuc-tai.md`) ĐÃ GỬI 13:40.
- 28/11 13:4x "A: m34 vá ngay" → D-m34-138: m34 vá mã M4 đường Page; 14:0x m8: M8 .99 đủ cho D-m34-135 (2 bộ luật ACTIVE, trần ngày) ; 14:24 Phúc BẬT nối + `M8_RULES` trên ảnh cũ `4e5d26aee`, 14:26 m8 bật lịch MOCK → T2 không kích được khi MOCK không nghe, giữ nối; Phúc cần lên `083a0475f`. 14:4x nối bật làm khách mới COD (OTP email) bị 409 → 15:52 D-m34-139: không tắt nối (dev/test, D-lead-066), m34 làm EMAIL-STAFF nhịp thường. 17:3x SO-THU `b92d17034` + EMAIL-STAFF `19e984c6a` ĐẠT cổng, trên dev `da44d94b1`, chờ Phúc lên .99 (băm số thử ở `ra-soat/so-thu-rieng/`, gitignored).
- 27/11 20:4x–20:5x → D-m34-132…135: áp luật gọi mới + bật nối M3 → M8 trước 30/11 (thay 122/123) theo cách A (M8 giả lập "không nghe máy" → hàng chờ nhân viên); sửa Tỉnh–Vùng 502 (khuôn `OFF`). Chờ: m8 đổi kịch bản + luật ACTIVE, cổng Nguy hiểm M3, Toàn duyệt.
- 27/11 19:5x "Ok, sửa đi" → D-m34-131: nút huỷ đơn bằng tay gửi lý do XONG `ab106e2d9` (M3-222) → GitLab `dev` = `toandeptrai` = `74b8b5664` (20:2x); lên .99 trong LUOT-99.
- D-m34-001…119 như sổ cũ. 27/11 19:5x "Ok theo đề xuất" → D-m34-128…130: giữ tồn thử 19 SKU (nhân viên kiểm kho khi gọi) · gỡ dữ liệu/SKU/tài khoản mẫu · tắt GHN/VTP/SPX tối 29/11 sau khi Tài thử.

## Câu hỏi mở
- m34.135 (LEGACY_V4, chưa gấp): huỷ đơn giữ vì lỗi kỹ thuật ở chế độ cũ vẫn tính vào khách; đề xuất giữ LEGACY, sửa sau khi chạy luật mới; hạn: trước khi bật `M8_RULES` thật.
