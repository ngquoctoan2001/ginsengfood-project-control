# Rà nhánh chú Dũng · M7 · trần sản phẩm mỗi phiên Giờ Vàng · 10/12/2026

Người review: Toàn. Rà bằng đọc diff và biên bản kiểm của chú, thử gộp bằng `git merge-tree` (không đụng cây làm việc). Không gộp, không đẩy, không sửa nhánh.

| Mục | Nội dung |
|---|---|
| Nhánh | `origin/chudung/m7-09122026-tran-san-pham-moi-phien-gio-vang` @ `6fc34a25` (1 commit, 22 tệp, +575/−20) |
| Nền | `bcd38f20`; `main` nay là `cbcdcbf9`, đi trước nhánh 18 commit (WP54) |
| Luật | QT-CHUNG-032 và M3-QT-048, chú chốt 09/12 14:44 (QĐ-2 A): trần 4 sản phẩm mỗi phiên, chỉnh được trên màn |
| Biên bản của chú | `quan-ly-he-thong/nhat-ky-chung/kiem-thu-66/2026-12-09-m7-09122026-tran-san-pham-moi-phien-gio-vang.md` |

## Việc nhánh làm

- Khoá cấu hình mới `golden_hour.max_products` (số nguyên 1…50, mặc định 4, không nhạy cảm), nạp bằng migration dữ liệu `20261209150000_L3_GoldenHourProductCap` (một dòng, chạy lại không nhân đôi, không ghi đè dòng người vận hành đã sửa, Down chỉ xoá dòng còn nguyên hạt giống).
- `BRIEF_GENERATE` dừng `GH_SESSION_PRODUCT_CAP_EXCEEDED` khi bảng có nhiều sản phẩm hơn trần: không cắt bớt, không dựng ô, không gọi AI. Bằng hay dưới trần thì không đổi. Giá trị lưu sai luật thì dừng `BRIEF_SETTING_INVALID`.
- Chỗ chờ `SessionMaxProducts` trong `BoardBriefSourceData` (số M3 gửi kèm phiên thắng khoá của M7; hợp đồng IR-M3-01 chưa có trường này nên luôn rỗng).
- Câu tiếng Việt cho mã lỗi mới ở màn brief, `env-reference.md` lên 2.77, tài liệu khoảng hợp lệ 61 → 62 khoá, 51 bài Domain mới, bài tích hợp (migration, EP-177, brief), một ca web.

## Đối chiếu

| Điều | Kết quả |
|---|---|
| Khớp luật chú chốt (4, chỉnh được trên màn, không tự cắt) | Khớp |
| MC không đọc con số (M7-QT-002, QĐ-4 A), độ dài video, bộ chặn câu | Không đụng, đúng |
| Cấu hình trên giao diện (D-m12-177) | Đạt: khoá nằm ở Cấu hình › Cài đặt, qua EP-177 |
| Migration an toàn | Đạt: có chặn `m7_migrator`, idempotent, Down hẹp, không đổi bảng; khớp mẫu `_L2_BoardClosedStatuses` |
| Mã `BriefGenerator.ProductCapStop` | Đọc kỹ, đúng: số M3 hợp lệ thắng, không có dòng thì mặc định 4, dòng sai luật thì chặn, vượt thì dừng |
| Kiểm của chú trên .66 (build, format, Domain 8774, Contract, GuardCorpus, tài liệu, web) | Đạt; lỗi còn lại (1 Architecture, 7 StudioWorker, 33 Integration, 1 web) lỗi y hệt trên nền `bcd38f20` theo biên bản |
| Chạy lại ở máy Toàn | **CHƯA CHẠY.** Số liệu lấy từ biên bản chú |

## Thử gộp vào `main` hiện tại

`git merge-tree` báo đúng 2 xung đột nội dung, cả hai là danh sách ghim trong test, cùng một lý do: mã migration `20261209150000` xếp TRƯỚC các migration WP54 (`20261209170000` trở đi).

1. `tests/Ginsengfood.M7.Integration.Tests/BaselineMigrationTests.cs`: danh sách thứ tự migration. `_L3_GoldenHourProductCap` phải chen vào vị trí 60, ngay sau `_L11_ProductVisual`; các mục WP54 dời từ 60–65 thành 61–66; sửa câu chú thích đếm số migration.
2. `tests/Ginsengfood.M7.Architecture.Tests/SourceFileRulesTests.cs`: danh sách tên lớp migration, thêm `L3GoldenHourProductCap` vào dòng của main.

Không có xung đột nào khác về chữ. Về hành vi: `GoldenHourProductCapMigrationTests` dùng PostgreSQL riêng của nhóm `T118MigrationGroup`, nên khi nó cho migration về `_L11_ProductVisual` thì `Down` của các migration WP54 chạy trên DB trống, không dính rào `CHARACTER_GROUPS_HAVE_DATA`. Chưa chạy để xác nhận.

Trên DB đã áp tới `…240000` (như .63), migration mới cũ hơn nên EF vẫn áp như migration chờ; không lỗi, chỉ là thứ tự áp khác thứ tự mã.

## Điểm cần Toàn biết (không chặn gộp)

1. **Trần chỉ chặn ở bước lập brief.** Chiến lược bảng mặc định (`BOARD_STRATEGY` bản 1, theo `docs/04-sdlc/lat/L2-thiet-ke.md`; chưa đọc lại giá trị hạt giống trong mã) là `max_included_skus = 13`, nên nếu M3 gửi phiên có hơn 4 sản phẩm thì bảng tự chọn hơn 4 và chỉ tới lúc sinh brief mới biết (câu hướng dẫn "bỏ bớt sản phẩm trên bảng"). Nếu M3 giữ đúng luật M3-QT-048 (phiên vượt trần không được mở) thì không xảy ra. Đây là việc của Phúc bên M3; M7 có thể thêm chặn sớm ở bước gửi duyệt bảng nếu Toàn muốn.
2. **`SessionMaxProducts` chưa dùng:** luôn rỗng tới khi hợp đồng có trường. Để chỗ chờ hợp lý, nhưng đây là mã chưa chạy; bỏ đi cũng được nếu Toàn thích gọn.
3. **Chưa có DL và tệp luật trong repo:** nhánh dẫn QT-CHUNG-032 của hồ sơ chú, không có dòng `DECISION_LOG.md` (DL cuối là DL-449) và không có `docs/quy-tac/…`. Luật đã được chú chốt nên chỉ cần ghi "Chú duyệt 09/12" khi gộp.
4. **Cảnh báo cũ trên dữ liệu dev:** bảng đã có hơn 4 sản phẩm sẽ không sinh brief lại được cho tới khi bỏ bớt.

## Kết luận

**Đạt, nên gộp.** Không có lỗi chặn, luật khớp chú chốt, kiểm của chú đầy đủ. Điều kiện kèm theo: sửa 2 xung đột nêu trên khi gộp, rồi chạy bộ lọc: `BaselineMigrationTests`, `BaselineSeedTests`, `GoldenHourProductCap*`, `BriefProductCapTests`, `BriefGenerateApiTests`, `MigrationTests`, `Independent.*` (T013, T014), Architecture `SourceFileRulesTests`, và `program-brief-screen.test.tsx`.
