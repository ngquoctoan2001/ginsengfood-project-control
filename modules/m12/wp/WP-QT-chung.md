# WP-QT — luật chung cho các coder sóng D-m12-202

Áp cho WP-QT-RAO, NHAP, GIAVON, QR, THIETBI, CAUHINH, NGUON (và vòng rà bổ sung). Phiếu từng WP chỉ ghi phạm vi riêng.
Nguồn việc: `C:\Projects\Project Control\modules\m12\ra-soat\2026-12-08-doi-chieu-quy-tac-chu-dung.md` mục 2 (K1–K13), mục 3b (CD-1…29, Toàn trả lời 08/12) và mục 6 (bằng chứng file:line).

## Repo và nền
- `C:\Projects\ginsengfood-ops-core`, checkout chính nhánh `main`, nền `3c543edeb` (08/12). Sửa thẳng trong checkout, **không commit, không worktree, không nhánh, không stash/reset/clean**.
- Đọc trước: `CLAUDE.md`, `AGENTS.md`, `.claude/rules/` của repo; `C:\Projects\Project Control\chung\LUAT_SUBAGENT.md` (luật chung mọi subagent).
- Câu hỏi về code: `graphify query "<câu hỏi>" --graph C:\Projects\ginsengfood-ops-core\graphify-out\graph.json` trước khi grep tràn (mỗi câu ~20–90 giây); trước khi sửa symbol dùng chung: `graphify affected "X" --graph …`.
- Việc chuyên sâu: đọc tệp vai trong repo làm hướng dẫn nghề (`.claude/agents/database-integrity.md` cho migration, `security-compliance.md` cho phân quyền, `operational-implementer.md`).

## Khoá tệp (bắt buộc, D-lead-063)
- Trước khi sửa **bất kỳ** tệp nào: `python "C:\Projects\Project Control\tools\khoa_tep.py" khai --repo ops-core --chu m12/<WP> --tep <đường dẫn tương đối…>` (khai được cả thư mục; khai thêm thì cộng dồn).
- Mã thoát 2 = tệp đang bị khoá bởi phiên/agent khác → **không sửa tệp đó**. Làm phần khác; cuối lượt ghi rõ "CHỜ KHOÁ: <tệp> (chủ khoá)" và phần việc còn treo.
  Hiện phiên `m12/goi-y-ly-do`, `m12/goi-y-A` đang khoá ~100 tệp admin-web/shopfloor-pwa (gợi ý lý do). Kiểm trước: `python …\khoa_tep.py kiem --repo ops-core --tep <tệp>`.
- **Tệp nóng dùng chung kiểu "thêm dòng"** (`ApiErrorCodes.cs`, `OperationalPermissionCatalog.cs`, `db/seeds/02_roles_permissions.sql`, `StateTransitionRegistry*`, `IdempotencyKeyTransformer*`): chỉ WP được giao trong phiếu mới sửa. WP khác cần thêm mã lỗi thì khai khoá ngắn với chủ riêng `--chu m12/<WP>-nong`, sửa đúng phần thêm, rồi giải ngay `giai --repo ops-core --chu m12/<WP>-nong`.
- **Migration:** mỗi sóng chỉ MỘT WP được tạo migration (ghi trong phiếu). WP khác không đổi model EF (entity được ánh xạ, `*Configuration.cs`, `AppDbContext*`); cần cột mới thì dừng phần đó, ghi `CẦN MIGRATION: <bảng.cột, lý do>`.
- **Tệp sinh** (`packages/api-contracts/openapi.json`, `apps/*/src/lib/api/generated/*`, `tests/contracts/*.fixture.json`, `deploy/seed/production-seed-manifest.sha256`, `db/validation/profiles/*.json`): không tự sinh lại hàng loạt. Cần kiểu cho route mới ở frontend: được chạy `pnpm run api:export` rồi `pnpm -r --if-present run gen:api` **chỉ khi** khai được khoá `packages/api-contracts/openapi.json` (chủ `m12/<WP>-sinh`), xong giải ngay. Phiên chính sinh lại và commit một lần cuối sóng.
- Tệp dở của người khác (`apps/public-trace/app/manifest.ts`, `pwa-icon.png/`, `docs/weekly-tracking/nguyen-quoc-toan.md`, các tệp UI gợi ý lý do): không đụng.

## Build và test (chỉ lệnh kiểm nhanh của WP)
- .NET: `dotnet build <csproj đổi> --artifacts-path .artifacts/dotnet/<WP> --disable-build-servers`; test lọc `dotnet test <proj> --artifacts-path .artifacts/dotnet/<WP> --disable-build-servers --filter <lọc theo lớp/ca của WP>`.
- Test có DB: Testcontainers riêng (`REQUIRE_DATABASE_BACKED_TESTS=1`, không đặt `TEST_PG_*`), không đụng DB dev 55432, không chạy lane script, không chạy bộ đủ.
- Frontend: vitest lọc đúng tệp test của WP; Next.js nếu cần build đặt `NEXT_DIST_DIR=.artifacts/next/<WP>`. Không đụng cổng 5100/3000 của Lead.
- Logic mới (nhánh, quyền, số liệu tồn) phải có test; Nguy hiểm: viết test đỏ trước. Không nới assertion, không skip.
- Giới hạn Governance: tệp < 800 dòng; tách tệp nếu vượt.

## Sản phẩm
- Giao diện tiếng Việt có dấu, nhãn theo thuật ngữ đang dùng; số có thể đổi → màn Cấu hình vận hành (có quyền + nhật ký), không cứng trong code/seed/env (D-m12-177).
- Comment trong code dẫn luật bằng tệp `docs/quy-tac/<tệp>.md` (phiên `WP-QT-HOI` đang viết các tệp luật; tên tệp ghi trong phiếu).
- Không đổi luật ngoài mục 3b; gặp mâu thuẫn ghi `CẦN QUYẾT`.

## Đầu ra (≤ 25 dòng)
`KẾT QUẢ: ĐẠT | CHƯA XONG | CHẶN` · danh sách tệp đã đổi (để phiên chính commit theo đường dẫn) · lệnh kiểm + số đạt/hỏng · CHỜ KHOÁ / CẦN MIGRATION / CẦN QUYẾT · việc để phiên chính (sinh tệp, seed manifest, migration DB dev) · "không để lại tiến trình".
Trước khi báo: giải khoá của mình `python …\khoa_tep.py giai --repo ops-core --chu m12/<WP>` **chỉ khi** phiếu bảo giải; mặc định để phiên chính giải sau khi commit.
