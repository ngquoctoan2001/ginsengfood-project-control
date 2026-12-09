# WP-QT-CONG — Cổng Nguy hiểm sóng QT: verifier độc lập

Trạng thái ĐANG LÀM · HEAD chấm `bfe21aeb8` · Mức Nguy hiểm (D-lead-064: verifier một lần ở cổng, người viết không tự chấm) · Chạy sau WP-QT-CHOT phần B (tệp sinh đã sinh lại, HEAD đứng yên) · D-m12-203/207.

## Phạm vi chấm

| Verifier | Gói | Commit (ops-core `main`) | Vì sao Nguy hiểm |
|---|---|---|---|
| V1 | WP-QT-RAO + WP-QT-BS1 | `16969cfd9`, `63a3f5473`, `0d5ac1a7b` (+ phần khoá bán/KCS trong `e64e4d4e0`) | phân quyền ký KCS hai người, khoá/gỡ khoá bán toàn SKU, cách ly hàng thu hồi |
| V2 | WP-QT-GIAVON + WP-QT-PHIENBAN | `248fe7e7d`, `ff0175ff3`, `5723d9302` (+ allowlist trong `fcb8c8d2a`) | ai xem giá vốn; ai duyệt số vận hành (người duyệt khác người trình), migration bảng phiên bản |
| V3 | WP-QT-NHAP + WP-QT-QR | `475f9c25d`, `c8de4f916`, `3a789be6e`, `e0814031d`, `708d4954e`, `ffe184a7a` | ghi tồn kho (hàng trả, điều chỉnh, túi combo), giữ hàng 48 giờ, QR công khai tự bật |

## Brief chung (mỗi verifier)

1. Repo `C:\Projects\ginsengfood-ops-core`, `main`, chấm ở HEAD ghi trong lệnh giao (không ai còn sửa tệp của các commit trên: kiểm `khoa_tep.py xem`, `git diff HEAD -- <tệp của gói>` rỗng đầu và cuối lượt, HEAD không đổi).
2. Đọc tiêu chí: Brief + Diễn biến của phiếu từng gói (`modules/m12/wp/WP-QT-<gói>.md`), luật nghiệp vụ `docs/quy-tac/<tệp>.md` tương ứng, `D-m12-202`/`D-m12-207` trong `modules/m12/QUYET_DINH.md`.
3. Làm: đọc diff từng commit (`git show <SHA> -- . ':!**/sheet.json' ':!**/.env*'`); đối chiếu từng tiêu chí; chạy lại test lọc của gói (unit + integration Testcontainers dưới khoá `@bo-kiem-du`, mỗi lúc một `dotnet test`); thử đột biến dưới khoá `@dot-bien` **và** `@bo-kiem-du` cùng lúc (các verifier chạy song song, nên mọi lượt build/test và mọi đột biến đều phải giữ `@bo-kiem-du`; chồng khoá thì đọc diff/đối chiếu tiêu chí trong lúc chờ rồi khai lại; ít nhất 3 đột biến mỗi gói vào đúng chỗ chặn quyền/người khác người/giới hạn, mỗi đột biến phải làm đỏ ít nhất một test; trả mã về nguyên trạng, kiểm `git diff` rỗng); soát lỗ hổng: gọi API thẳng bỏ qua UI, tự duyệt chính mình, ADMIN_FULL hàm ý quyền đặc biệt, thiếu nhật ký, migration Down mất dữ liệu.
4. Không sửa mã sản phẩm, không commit, không push, không sheet-sync, không đụng DB dev 55432 / cổng 5100, 3000. Build `--artifacts-path .artifacts/dotnet/CONG-V<n> --disable-build-servers`. Luật đồ thị mã: `graphify query "<câu hỏi>" --graph C:\Projects\ginsengfood-ops-core\graphify-out\graph.json` trước khi grep rộng.
5. Đầu ra ≤ 25 dòng: ĐẠT / CẦN SỬA / CHẶN cho từng gói; mỗi lỗi: tệp:dòng, tình huống tái hiện, mức (chặn cổng / nên sửa); số test chạy; đột biến (chỗ, kết quả).

## Diễn biến
- 09/12 06:3x · Giao V1 (RAO + BS1) và V3 (NHAP + QR) chạy song song, V2 (GIAVON + PHIENBAN) sau.
- 09/12 07:xx · **V3 (HEAD `bfe21aeb8`): NHAP CẦN SỬA · QR CẦN SỬA** (mức trung bình, không lỗi nặng). Tiêu chí tồn/giữ hàng/chữ ký đứng vững; unit lọc 751/752 (1 có sẵn `4a64cfe4b`), integration 30/30, api-contract 9/9; đột biến 6, 5 đỏ, **M6 sống** (túi luôn đủ điều kiện tự bật QR → không test bắt). Lỗi: (1) Down của `20261208220000` và `20261209020000` không có rào RAISE như các migration cùng sóng → mất kết luận/ba dấu/mục đích, mất trạng thái ký túi trong khi bút toán túi còn; (2) `PackagingComboSlipSign.cs:155-159` điều kiện tự bật QR túi không có test. Nợ nhẹ: `FG-HOLD-01` trong mặc định vị trí chờ KCS hàng trả; bộ đọc hạn chế bỏ qua túi combo; trang QR túi không kiểm nội dung công khai đã duyệt; bật tay QR túi chưa test handler; phiếu combo nháp không huỷ được (chiếm số gói); câu cũ trong manifest QR; mốc 48 giờ theo cặp (loại nguồn, mã nguồn).
- 09/12 07:xx · **V1 (HEAD `bfe21aeb8`): RAO CẦN SỬA · BS1 ĐẠT.** Unit lọc 870/870, integration 182/182, vitest admin 69/69 + PWA 25/25; đột biến 6/6 đỏ (SignLotQc cùng người, ADMIN_FULL lọt khoá SKU, bỏ cách ly hàng trả, gỡ khoá đi quyền chung, bỏ chặn người lập nháp, bản ký lấy số người ký). ADMIN_FULL không có quyền khoá SKU; seed chỉ R-BOD; quản trị không cấp được mã này. Lỗi (trung bình): `FinalizeQcInspectionHandler.cs:80` người hoàn tất KCS thành phẩm tự chọn kết quả, không so với kết quả người gửi (A gửi REJECT, B hoàn tất PASS → mẻ đạt) — lệch với KCS nguyên liệu và FRM-20. Nợ: người gửi không thấy lý do + số cũ khi bị trả lại (`RawMaterialMappings.cs:207-221`); `OpQcInspection.Sign` chết; `DecisionNo` chưa giới hạn độ dài; app báo "Đã ký" khi chính người gửi bấm ký; web cho gửi thêm phiếu khi đang có phiếu chờ; thiếu test thiếu lý do khoá/gỡ SKU; quản trị gán được vai R-BOD (thiết kế D-m12-099, giữ).
