# WP-QT-TAILIEU — Chữ luật và tài liệu theo sóng 08/12

Trạng thái XONG · Mức Thường (chỉ tài liệu) · Sóng bổ sung · D-m12-207.

## Brief

1. Repo `C:\Projects\ginsengfood-ops-core`, checkout chính `main`. Luật chung: `C:\Projects\Project Control\modules\m12\wp\WP-QT-chung.md`. Chủ khoá `m12/WP-QT-TAILIEU`. **Chỉ sửa tài liệu** (`docs/**`, `tools/uat/function-catalog/catalog.json`), không sửa mã.
2. Mục tiêu: V11, V12 trong `C:\Projects\Project Control\modules\m12\ra-soat\2026-12-09-ra-lai-song-qt.md` (mục 2), theo những gì ĐÃ commit trên `main` (xem `git log --oneline -20`; các commit `feat(m12)` sóng QT 08–09/12):
   - **V12 chữ luật** `docs/quy-tac/*`: ba tệp thiếu "CHỜ DUYỆT" + README; `dot-mrp-dong.md` (đợt cũ đang mở giữ mốc tự hết đã tính; mục Ảnh hưởng đúng mã `2041f2abd`: lưu CANCELLED hiện "Đã đóng", khoá cấu hình `mrp.open_run_claim_days`, `mrp.open_run_expiry_warning_days`); `du-bao-theo-ky.md:29`; `phieu-thiet-bi.md:45`; `thu-hoi-cach-ly-khoa-sku.md` (trạng thái cách ly thay "vị trí"; quyền khoá SKU chỉ vai BGĐ, tài khoản chú gán quyền trên màn; gỡ khoá SKU đối xứng — ghi là đề xuất chờ chú duyệt); `tra-du-kiem-lai.md` (hàng "chờ QC" vào vị trí chờ QC riêng). Giữ nguyên mục Căn cứ (lời chú).
   - **V11 tài liệu vận hành**: hướng dẫn sử dụng bổ sung (`docs/runbooks/release/huong-dan-su-dung/*`) thêm mục cho thay đổi 08/12: KCS hai người (app gửi, người thứ hai ký; web, NL, phiếu QC thành phẩm), cách ly hàng thu hồi, khoá toàn SKU (quyền, số QĐ), quản trị đóng phiếu nhập kẹt, giá vốn tạm tính (ai xem, vai Quản lý kinh doanh), giữ hàng 24/48 giờ trên Cấu hình vận hành, trả dư (3 dấu kiểm, 3 kết luận, 8 giờ), đơn phát sinh đã xác nhận + Mục đích, NCC tạo nhanh không cần tài khoản cổng, phiếu thiết bị trên app + kiểm tra/bàn giao có người nhận, Đóng đợt MRP, tự bật QR + QR thùng; giáo án (mục giữ hàng; dòng "Ký KCS lô" → gửi, người thứ hai ký); SOP kho giữ hàng `25-11-sop-kho-giu-hang-m3.md`; runbook nối M3 (`12-11-14-30-noi-m3-…`, `docs/integration/module-3/*`: 24/48 giờ, khoá SKU bắt buộc số quyết định); sổ tay UAT `01-12-so-tay-…`; catalog UAT. Câu nào luật còn CHỜ DUYỆT thì ghi "(chờ chú duyệt, chưa dùng trên máy chạy thật)".
3. Phạm vi ghi: các tệp trên. Kiểm khoá trước khi sửa (phiên UX có thể giữ vài tệp HDSD).
4. Đọc: báo cáo rà lại (mục 1, 2), `docs/quy-tac/README.md`, các phiếu `C:\Projects\Project Control\modules\m12\wp\WP-QT-*.md` (Diễn biến = những gì đã làm thật).
5. Kiểm nhanh: liên kết tương đối trong tệp đã sửa còn đúng (`git grep` tên tệp đích); không còn "7 ngày"/"26 giờ"/"±5%" sai luật trong các tệp đã rà (`git grep -n`).
6. Bằng chứng: danh sách tệp, các câu đã đổi.
7. Luật: `chung/LUAT_SUBAGENT.md` + `WP-QT-chung.md`. Tiếng Việt có dấu, câu ngắn.
8. Đầu ra theo `WP-QT-chung.md`.

## Diễn biến
- 09/12 00:4x · Giao coder, nền `e0814031d`.
- 09/12 01:1x · V11 + V12 xong: 9 tệp luật (CHỜ DUYỆT, Ảnh hưởng tách đã có/chưa có kèm SHA), HDSD bổ sung Phần C (BS-53…63), giáo án KCS hai người, HDSD chính ±2%, SOP giữ hàng + runbook M3 24/48 giờ, tài liệu M3 khoá SKU (quyền + số QĐ), sổ tay UAT + catalog (O07-F06-T99…T101, H05). Link 25/25, JSON hợp lệ, diff --check sạch. Commit `0744cadf6` (18 tệp), giải khoá. Cuối sóng: sinh lại sổ tay xlsx + `verify_outputs.py`; sửa ca T100 khi NHAP vòng 3 xong; mô tả `MrpRunClaimOperationalConfigKeys.cs` ("đợt cũ giữ mốc") ngược luật → BS2; `tools/integration/m3-acceptance/README.md:223` còn 26 giờ → BS2; `ky-kcs-hai-nguoi.md` mục Ảnh hưởng cũ → sửa cuối sóng.
