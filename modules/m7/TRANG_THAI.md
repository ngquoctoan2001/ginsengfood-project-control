# Trạng thái — m7

Mốc: 09/12/2026 14:3x · **origin/main M7 = `bcd38f20`; Windows main = `d1839bf7` (+16 commit chưa đẩy; verifier cổng lượt 1 xong, hai lỗi đã sửa ở `d1839bf7`, lượt 2 ĐẠT, bộ Integration đủ xong (13 đỏ: 8 lỗi nền Windows, 5 ca của WP54 đã sửa bằng `24468e34` và `cbcdcbf9`, chạy lọc xanh, bộ đủ chưa chạy lại): `32a47260` biên nhận m7.325; WP54: `63a69c7c` web T248–T250, `2d8c05e9` backend T251–T252, `e5d2937e` web bỏ nút Duyệt và Kích hoạt lại, `f6ad8d77` T256 nghề y tế, trẻ em, lớp học, `53043e66` T253 nhóm nhân vật + quốc tịch + bộ lọc, `a18b4da5` T254 địa điểm + khu vực + liên kết + lọc bộ ảnh, `4a7c7b5e` web tab/màn Nhóm nhân vật + bộ lọc nhân vật + tuổi 0–120 ở form, `bebbd9a1` web tab/màn Địa điểm, `6f60980b` T255 tạo hàng loạt có yêu cầu thêm, nhóm, quốc tịch, địa điểm kèm khu vực, `278fdce3` web form tạo hàng loạt, `e53fae7a` T261 video về nhóm + khu vực địa điểm làm nền, `b3937699` web chọn nhóm và khu vực khi làm video, `2f0a336b` T260 tài liệu và đăng ký FR-STU-022/023, SCR-76…78, DL-443…449)** (09/12 00:30, 26 commit từ `818ad0f8`: chỉ test, CI và ba chỗ sửa `src` nhỏ, không tính năng mới) · **.63 đang ở `818ad0f8`** theo sổ 07/12; mã biên nhận m7.325 đã lấy khỏi cây dở của .63 và commit trên Windows `32a47260` (09/12 15:04; Toàn cho chạm .63 một lần, D-m7-223); cây dở 10 tệp trên .63 vẫn nguyên, có sao lưu `~/m7-drive/luu/m7325-cay-do-20261209-1455.tgz` (WP53, chưa đẩy, chưa đồng bộ .63) · Windows dở 1 tệp `docs/weekly-tracking/nguyen-quoc-toan.md` (+55 dòng, nhật ký tuần của phiên Codex; dòng 2393 có dãy ≥ 10 chữ số, commit sẽ làm job `source` của CI đỏ) · CI GitLab .66 đầy đủ đã bật (D-m7-221, DL-440): **pipeline #21, #23, #24 xanh trọn 11/11, #24 ở `bcd38f20`**.
**Việc còn lại theo ưu tiên: [VIEC_CON_LAI.md](VIEC_CON_LAI.md)** (chấm lại 09/12). Ai làm gì: mã M7 sửa trên .63 (phiên `claude -p`, Codex) và bằng Codex trên Windows; `origin` lấy từ GitLab .66 và đẩy cả .66 lẫn GitHub; .63 kéo từ .66 qua bí danh `gitlab66-m7`, không push được; phiên m7 máy Lead mở lượt, giữ sổ.
Sẵn sàng **55,3%** theo [kế hoạch 09/12](SAN_SANG.md) (07/12: 59,7%; H4 chấm lại 75 → 50, H6 40 → 50). Hạn 30/11 đã qua, chưa chạy thật: chưa có máy riêng (WP48 chờ Anh Tuấn, chưa ngày), đang dùng bản nội bộ .63 (D-m7-181).

## Thay đổi từ 07/12

- 07/12 21:3x tới 09/12 03:20: Toàn giao bật CI đầy đủ trên .66 (D-m7-221, D-m7-222). Pipeline #1 đến #24; xanh trọn lần đầu #21 `76bd74b5`, rồi #23 `15362967`, #24 `bcd38f20`. Đã sửa gốc các ca test đỏ trên Linux, container fixture tự tắt sau 6 giờ (T005, health, T161, T175), bước `secrets` miễn đúng token Sheet lịch sử ở commit `f4fcdcc6` (DL-442, không xoay token).
- Luật đẩy của CI: trước mỗi lần đẩy chạy `python tools/ci/gitlab_steps.py <SHA nền đầy đủ> source`; đẩy khi còn mảnh Integration không ngắt được thì nhắn phiên lead huỷ tay.
- Từ 07/12 không có video mới, không có quyết định mới của Toàn về video; `QUYET_DINH.md` dừng ở D-m7-222.

## Video thật

- Chờ Toàn duyệt (IN_QA, theo sổ 04/12): SV-20261128-003, SV-20261130-001, SV-20261201-002, SV-20261201-004 (Muse); SV-20261203-002, SV-20261203-004 (Flow). Cả sáu có trước D-m7-217 và `95d7577f`: chưa cái nào qua luật mới. Còn xem được trên dev hay không: CHƯA KIỂM.
- SV-20261204-002 (M7-260) ARCHIVED 07/12; MP4 và bản 17 ảnh đã dọn khỏi kho M7 và .63; dựng lại trong M7 đạt ASR 0,916 và AUTO_CHECK 15/17, Toàn bỏ bản này. Mục cũ trong Thùng rác Windows chưa xác nhận xoá.
- Flow: tài khoản Pro công ty (D-m7-206); dev 360p, 720p chỉ bản sắp duyệt; `flow.ui_map` dev v22. Tài khoản Flow sau cảnh báo 04/12: CHƯA KIỂM; m7.324 chờ Toàn, không có tin mới.

## Kiểm, cổng, Sheet

- **Bộ đủ:** CI .66 xanh trọn trên `bcd38f20` (11/11 job: validate, 5 unit, 3 mảnh Integration, web, security). Chỉ là hồi quy lớp 1; không phủ Chrome thật, e2e web, Flow thật, M1/M2/M3 thật, thử tải. Số ca của #21–#24: KHÔNG KIỂM ĐƯỢC (không có token đọc log .66). Chưa có lịch đêm.
- Verifier cổng (D-m7-163) CHƯA CHẠY. `DANH_SACH_CONG.md` v1.70: ĐẠT 34, CẦN SỬA 6 (bản sửa S8–S11 đã có), CHỜ 58; **thiếu dòng cho gói 01–05/12** (WP43, WP42 guard, WP46/49, WP50, WP52, Flow adapter, ảnh bối cảnh D-m7-213, TO-11, T178).
- Sao lưu đêm trượt (`BACKUP_DUMP_PERMISSION_DENIED`): `m7_backup` chưa có quyền đọc sequence; CI không bắt vì fixture cấp tay.
- Sheet M7 09/12: 261 hàng · Hoàn thành 108 · Chưa bắt đầu 137 · Chờ review 9 · Đang làm 5 · Bị chặn 1 (M7-009) · Hủy 1; ≥ 93 task có mã trong git vẫn Chưa bắt đầu (WP47). M7-260 evidence cũ.
- Phiếu `wp/T190-chay-lai.md` vẫn ghi ĐANG LÀM từ 16/11 (T190 xong 17/11): cần đóng.

## Chờ Toàn

- ~~m7.327~~ đã trả lời (có, D-m7-223) · **m7.328** khoá SKU M3 ↔ ops-core (đề xuất sửa DL-065, M7 tự ánh xạ qua `GET /v1/skus`) · **m7.329** kênh M7 → M6 (đề xuất kéo qua EP-235) · **m7.326** chọn ứng viên hay lập ca mới · **m7.308** duyệt DL-397/398/400/401 và thêm DL-399 · m7.309 sao lưu thật · m7.310 S3 · m7.307, m7.311, m7.324. Chi tiết: [SAN_SANG.md](SAN_SANG.md) mục "Các việc Toàn cần chốt". ~~m7.330–m7.339~~ đã trả lời 09/12 (D-m7-224…227): WP54 thư viện nhóm, địa điểm, bỏ duyệt đang làm, xem [kế hoạch](wp/M7-THU-VIEN-NHOM-DIA-DIEM-phan-tich-ke-hoach.md). Câu mới tiếp theo từ m7.340.
- Duyệt sáu video IN_QA, ký Mốc 1, UAT đợt 2 (T163: 0/9 TC-UAT ký).
- Lệnh sudo một lần đưa Codex vào worker chính (C10); đổi mật khẩu ssv/VNC trên .63 (C16, quá hạn 05/12).

## Chờ người khác

- Máy chạy thật M7 (Anh Tuấn, chưa có ngày) · tên event M7 → M6 và bên nhận (Tài; DL-O21 phía M6) · tài khoản máy `SVC-M7` và danh mục claim M1 (m12), phiên Giờ Vàng thử và `sku_id` (Phúc) · xoay token Sheet 6 repo (phiên lead, D-m7-196, CHƯA LÀM) · phụ lục hợp đồng triển khai và hợp đồng M7 trong contracts (phiên lead) · chú Dũng duyệt `hinh-san-pham.md`, `boi-canh-video.md`, phân loại 19 SKU cháo sâm.

Ranh giới: cuối ngày push main là lệnh đứng (D-lead-069, quét bí mật trước), push khác chỉ khi Toàn bảo; dữ liệu MẪU, không phát; không chạy migration lên DB dùng chung; không chạy thử Muse (bị khoá, chỉ Google Flow); không chạy gì trên .63 khi Toàn chưa cho. Quyết định hiệu lực: `QUYET_DINH.md` tới D-m7-227.
