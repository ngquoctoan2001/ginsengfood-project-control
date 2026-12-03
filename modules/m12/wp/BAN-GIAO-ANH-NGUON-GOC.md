# Bàn giao: ảnh/video nguồn gốc trên trang truy xuất công khai (dán vào phiên mới)

Soạn 03/12/2026 16:15 · phiên m12 fork 2. Dán nguyên khối dưới đây làm tin đầu của phiên mới.

---

Phiên này là luồng **m12**, mở tại `C:\Projects\Project Control`. Repo: `C:\Projects\ginsengfood-ops-core`. Theo luật repo đích (CLAUDE.md /
AGENTS.md của ops-core) về nhánh, commit, test. Trước khi đọc mã: `graphify query "<câu hỏi>" --graph C:\Projects\ginsengfood-ops-core\graphify-out\graph.json`.

## Việc
Trang truy xuất công khai (`https://trace.ginsengfood.vn/trace/<mã QR>`) phải hiện được **ảnh/video nguồn gốc** của vùng nguồn, như bộ trường đã chốt.
Hiện chưa hiện được vì thiếu hai thứ:
1. **Màn admin nhập bằng chứng công khai của vùng nguồn.** API đã có: `GET/POST /api/v1/admin/raw-material/source-zones/{sourceZoneId}/public-proofs`,
   `POST …/public-proofs/{proofId}/approve`, `…/withdraw`. Request gồm `proofType` (FIELD_PHOTO | FIELD_VIDEO | CERTIFICATE_DOC | LAB_REPORT | OTHER),
   `title`, `publicUrl`, `mimeType`. Màn hình: chưa có (chỉ thấy trong `apps/admin-web/src/lib/api/generated/types.ts`). Nên gắn vào chi tiết vùng
   nguồn ở `/admin/source-origin/zones` (thêm, duyệt, gỡ, xem trước).
2. **Chỗ chứa tệp ảnh/video dưới `https://trace.ginsengfood.vn`.** Theo D-m12-106, trang công khai chỉ nhận link thuộc host này
   (`NEXT_PUBLIC_TRACE_MEDIA_ORIGINS`, `apps/public-trace/src/lib/security/origin-proof-media.ts`). Nhưng `deploy/m12/Caddyfile` khối
   `http://trace.ginsengfood.vn` chỉ chuyển vào app `public-trace:3000`: chưa có đường phục vụ tệp. Người dùng cũng không tải tệp được, chỉ nhập link.
   Cần cách để admin **tải tệp lên** (ảnh, video ngắn) rồi hệ thống tự cấp link `https://trace.ginsengfood.vn/...` hợp lệ. Link phải qua đúng
   luật `SourceZonePublicProofUrl` (https, không query, host công khai).

## Đã chốt (không đổi)
- Bộ trường công khai: ops-core `docs/software-specs/data/csv/public_trace_policy.csv` (chủ sở hữu 27/04 và 11/06/2026). Gồm: tên sản phẩm, mã lô,
  trạng thái QR và xuất xưởng, NSX/HSD, mô tả, vùng nguồn (tên, tỉnh, xã, địa chỉ, nguyên liệu chính), **tối đa 3 bằng chứng nguồn gốc** (loại, tiêu đề,
  link, kiểu tệp).
- **Không công khai:** ảnh/video công đoạn sản xuất, KCS, nhà cung cấp, người thao tác, hao hụt, giá vốn, mã nội bộ.
- Cái gì có thể đổi về sau thì làm màn cấu hình trên giao diện, không cứng trong mã (D-m12-177).
- Đọc ghi chú trong `EfPublicTraceOriginReader.cs` và `EfPublicTraceProjectionWriter.cs`: chỉ bằng chứng **đã duyệt** của vùng nguồn chính mới vào
  trang. Đổi bằng chứng xong phải "Làm mới dữ liệu công khai" ở Sổ QR thì trang mới nhận.

## Hiện trạng dữ liệu `.99` (03/12)
- SKU A1 đã có nội dung công khai v2 đã duyệt. QR hai lô A1 đã bật công khai: `QR-20261203043429568-570f85acd6` (BATCH-03122026-000001),
  `QR-20261203052522205-d42914b8f7` (BATCH-04122026-000001). Xem trước: đủ tên, mã lô, NSX 02/12/2026, HSD 02/06/2028, mô tả, vùng nguồn; thiếu ảnh/video.
- **Cần Toàn xác nhận:** vùng nguồn sâm của lô A1 đang là "Biển Thạnh Phú, xã Thạnh Hải, Vĩnh Long", còn kế hoạch ghi vùng trồng Măng Đen (Kon Tum).
- 17 SKU còn lại đang nhập kho (phiên fork-3). SKU nào cũng cần một bản "Nội dung công khai" đã duyệt (`/admin/traceability/public-preview`, tab Nội dung
  công khai) thì QR mới bật công khai được.

## Luật giữ
- Đây là việc sửa mã ops-core: kiểm mức Thường (test lọc + đọc diff). Không push, deploy, đổi `.env` hay cờ trên `.99` nếu Toàn chưa nói rõ cho
  đúng việc đó (riêng push `main` cuối ngày làm việc là việc thường lệ: quét bí mật trước, D-lead-069).
- Đổi `deploy/m12/Caddyfile` hay build args thì ghi rõ trong tin trình Toàn khi xin lên `.99`.
- Ghi nhật ký `modules/m12/nhat-ky/<ngày>.md`; quyết định mới đánh số tiếp từ đuôi `modules/m12/QUYET_DINH.md`.

Bắt đầu: đọc mã các chỗ trên, trình Toàn phương án ngắn (chỗ chứa tệp + màn nhập, ước lượng) rồi làm luôn.
