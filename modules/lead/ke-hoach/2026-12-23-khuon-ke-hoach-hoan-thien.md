# Khuôn kế hoạch hoàn thiện M1–M2, M7, M8 tới khi đưa chú nghiệm thu (23/12/2026)

Toàn giao lúc 23/12, phiên lead lập khuôn. Phạm vi gồm phần của mình và phần nối liên module mình chịu trách nhiệm với các module khác.

**Đích của kế hoạch.** Làm xong kế hoạch thì phải đạt đủ bốn điều sau. Đạt đủ rồi mới đưa chú thử và nghiệm thu.

- **Code 100% ở mức 1:** code nằm trên `main` và có bài kiểm tự động.
- **Chạy thật trên máy thử (.99, .63):** không chạy giả lập. Cờ nào phải bật thì đã bật. Cờ nào giữ tắt theo luật chú thì ghi rõ lý do.
- **Thao tác vận hành thử trên giao diện:** mọi màn hình và luồng đều đã chạy bằng dữ liệu thử, có bằng chứng.
- **Toàn thử Đạt** trên phiếu kiểm thử của module.

Thước KPI của máy chú tính mỗi mục: xây dựng 50, máy thử 20, thử Đạt 15, nghiệm thu 15. Kế hoạch này kéo đủ hai phần đầu (70 điểm) và chuẩn bị sẵn phần thử.

Từ 23/12 chú chọn QĐ-184 A (QT-CHUNG-091). Phần thử Đạt chia theo loại mục:
- Mục ghi `can_chu: false` trong `tieu-chi.json` được 15 điểm khi người kiểm thử module, tức Toàn với M1, M2, M7, M8, ghi Đạt đủ mọi tình huống của mục trên phiếu kiểm thử module, có bằng chứng.
- Mục `can_chu: true` (giá, tiền, pháp lý, luật nội dung, mục nhiều phần) vẫn phải chờ chú thử.

Vì vậy bảng A thêm cột **Loại thử** (Toàn hoặc chú), và mục G tách thành hai phần: Toàn thử và chú thử.

## Nguồn phải đối chiếu (mỗi dòng việc ghi rõ nguồn)

1. **Bản mô tả M1–M9:**
   - phần của module và mục 5.1 trong `quan-ly-he-thong/work/doi-chieu-mo-ta-m1-m9-2026-12-09/ban-goc-M1-M9.md`;
   - bản rà của máy chú `ra-m1-m2-m7-m8.md` (mục c, d);
   - các dòng CHT của module trong `PHAN-3.md`;
   - `PHAN-4.md`.
2. **Luật chú đã chốt:**
   - bảng «Quy tắc nghiệp vụ chú Dũng đã chốt» trong `quan-ly-he-thong/modules/<m12|m7|m8>/HO-SO.md`;
   - góp ý còn mở trong `SO-GOP-Y.md`;
   - quy tắc liên module trong `nhat-ky-chung/HO-SO-CHUNG.md`.
3. **KPI:**
   - các mục của module và các mục liên module (E2E) liên quan trong `nhat-ky-chung/kpi/tieu-chi.json`;
   - phiếu giao việc ngày trong `trao-doi/chu-dung/giao-viec/`.
4. **Phiếu:**
   - phiếu YC, PR, KT, CHT của module còn mở trong `trao-doi/chu-dung/`;
   - phiếu kiểm thử module trên Y, lượt mới nhất: các dòng Chưa đạt và Chưa thử được.
5. **Kho code của module:**
   - luật trong `docs/quy-tac/`, kể cả luật còn CHỜ DUYỆT;
   - sổ theo dõi và sổ quyết định;
   - danh sách route giao diện, bài kiểm, cờ cấu hình;
   - hợp đồng mình phát hoặc nhận trong `ginsengfood-contracts`.
6. **Sổ phiên:** `modules/<mã>/SAN_SANG.md`, `TRANG_THAI.md`, `QUYET_DINH.md`; riêng M8 có thêm `VIEC_CON_LAI.md`.
7. **Máy thật:** bản đang chạy và cờ đang bật hay tắt. Chỉ đọc, không in bí mật.

Khi khảo sát, giao scout chạy song song. Câu hỏi về code thì chạy `graphify query` trước khi grep.

## Khung kế hoạch (ghi đè `modules/<mã>/SAN_SANG.md`, chỉ giữ một bản)

**A. Bảng năng lực.** Mỗi dòng một năng lực, luật hoặc tiêu chí, chia nhỏ tới mức kiểm được. Các cột:

| Cột | Ghi gì |
|---|---|
| Mã | |
| Năng lực | Viết bằng lời nghiệp vụ |
| Nguồn | Dòng trong bản mô tả, mã luật của chú, GY, mã KPI, CHT |
| Code | Đủ, có bài kiểm · Thiếu bài kiểm · Một phần · Chưa có. Kèm tệp hoặc SHA |
| Bài kiểm tự động | Tên bài; còn thiếu gì |
| Máy thử | Bản nào; chạy thật, giả lập hay cờ tắt |
| Thao tác trên giao diện | Màn hình và link; ai làm, lúc nào, mã chứng từ. Chưa làm thì ghi **CHƯA THAO TÁC** |
| Toàn thử trên phiếu | Lượt nào, kết quả gì |
| Còn phải làm | |
| Chặn bởi | Ai |

**B. Màn hình và luồng giao diện.**
- Liệt kê mọi trang của module từ route.
- Ghi đã vận hành thử trên máy thử chưa. Chưa thì ghi **CHƯA CHẠY**.
- Ghi dữ liệu thử cần có và vai tài khoản để thao tác.

**C. Kết nối liên module mình chịu.** Mỗi hợp đồng hoặc sự kiện mình phát hay nhận một dòng:
- bên kia là module nào, ai giữ;
- đang chạy thật, giả lập hay cờ tắt;
- bài kiểm hợp đồng;
- đã thử đầu cuối trên máy thử chưa;
- việc còn lại, ghi rõ của bên mình hay bên kia.

**D. Vận hành.**
- Cờ cần bật và điều kiện để bật.
- Cấu hình làm trên giao diện.
- Tài khoản theo vai thật.
- Dữ liệu nền: danh mục, SKU, công thức.
- Giám sát.
- Sao lưu trước khi triển khai và cách quay lui.

**E. Chờ người khác.** Mỗi dòng ghi: ai, việc gì, chặn mục nào ở A. Gồm:
- luật chờ chú chốt (tên tệp và câu hỏi một dòng);
- dữ liệu xưởng, Pilot;
- tài khoản bên ngoài;
- việc của Phúc, Tài.

**F. Gói việc theo thứ tự làm.** Mỗi gói ghi:
- các mã ở A thuộc gói;
- bắt đầu khi nào (ngay, hoặc sau việc nào);
- xong khi nào, bằng đầu ra kiểm được;
- có cần đưa bản lên máy thử không.

Không ghi số ngày ước tính.

**G. Bộ nghiệm thu cho chú.** Mỗi mục ghi mục đích, link bấm được, dữ liệu, các bước và kết quả cần thấy. Bộ này đưa vào phiếu kiểm thử module sau khi Toàn thử Đạt.

**H. Tổng.**
- Số dòng ở A theo từng trạng thái.
- Điểm KPI dự kiến sau mỗi gói.

## Giữ đúng

- Chưa chạy thì ghi CHƯA CHẠY, không suy ra là đạt.
- M8: không đề xuất gọi số thật hay thêm số thử.
- Không nhắc chuyện sao lưu ngoài máy.
- M7 chỉ dùng Flow và Muse.
- Không sửa `quan-ly-he-thong`.
- Repo công khai: không ghi bí mật, số điện thoại, email.
