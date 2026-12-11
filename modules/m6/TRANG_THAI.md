# Trạng thái — m6

Mốc 10/12/2026 13:17 · module5 `main 2e36e817` (10/12 00:55) = origin/main, checkout sạch, không khoá tệp; hồ sơ chú `quan-ly-he-thong ca0611c`; BP `origin/dev 4a1424c0f`. Sổ Tài `M4-PLAN`: chưa đọc lượt này.
Sheet đọc 13:15: 17 task cần rà + 5 chờ Tài sửa. Hạn chạy thật 30/11 (D-lead-025) đã qua, chưa có mốc Go/No-go mới. % sẵn sàng chưa chấm lại (bản 27/11: 13 Đạt, 10 Cần sửa / 23 task). Chưa chạy test, chưa xem .98 lượt này.

## Thay đổi từ 07/12 (`c5f798aa` → `2e36e817`: 76 commit, 40 chạm `m6/`, 39 của Tài, 1 của chú)

- 09/12 Tài làm theo phiếu 5B, mỗi việc một nhánh `m6/M6-*` gộp bằng MR trên .66:
  M6-166 DQ job điền `DQContext`, PASS kiểm lại khi có hoàn/consent mới (DL-123 ĐỀ XUẤT) · M6-107 khôi phục DB vào DB mới + switch/switch-back, RUNBOOK 10.2 (dry-run đạt cục bộ, `.98` NOT_RUN) · M6-091 probe vận hành `scripts/ops_probe.py` (`/health/ready` API + worker) · M6-154 E2E Playwright 5 luồng với backend thật, 401 của M6 xử lý như M5, smoke S3 · M6-171 rà nhãn FR + chụp lại `07-hien-trang` ở `573ee322`.
- 09–10/12 M6-172 (TA-06): hồ sơ thu hồi mở trên đường counted mở cảnh báo RECALL thật (`0058d8c9`), merge 10/12 00:55 (`2e36e817`); **DL-125 ĐỀ XUẤT, chờ Toàn xác nhận**. Khớp QT-CHUNG-029 + QĐ-10 A (chú 04/12: M6 nhận cảnh báo thật).
- 09/12 13:10 gộp nhánh chú `chudung/m6-09122026-…bang-do-luong-quang-cao-chon-ky` (`aeca892b`, MR !11), Tài gộp.
- DECISION_LOG 1.44 (DL-123), 1.45 (DL-125). Cờ BLOCKED/OFF/OFF chưa thấy đổi (chưa mở `config.py` lượt này).
- Phiên lead 10/12 (D-lead-103): việc hỏi chú 8 câu luật đo chuyển Tài → Phúc (G-077, hạn đề xuất 11/12), G-043 huỷ; ghi D-m6-030.

## Sheet và việc dở

- Cần rà (17): cũ 5 Cần sửa đã được Tài cập nhật (M6-042, 082, 100, 120, 131) + 7 mới từ 05–07/12 (161, 164, 165, 167, 168, 169, 170) + 5 mới 09–10/12 (154, 166, 171, 172, 175). **M6-175**: Sheet ghi Hoàn thành 09/12 20:12 nhưng `git log --all --grep M6-175` trống, chưa thấy commit/nhánh mang mã này.
- Chờ Tài sửa, chưa cập nhật từ 27/11: M6-052, 057, 058, 122, 125 (052/057/058 DL đã ký 05/12, Sheet chưa đổi; 122 token Sheet + giới hạn truy cập; 125 pack Go/No-go).
- Không có phiếu `wp/` của m6, không có thư mới `hop-thu/m6-*`.

## Việc chặn

| Việc | Người gỡ | Mốc |
|---|---|---|
| Doanh thu M3 → M6 (M6-054/057/058 phía M3, G-049): trên `origin/dev` có bảng `marketing_measurement_outbox` (V39, từ tháng 5) nhưng grep nhanh chưa thấy bộ gửi sang M6; hợp đồng doanh thu chờ Toàn gộp (G-050, G-064) | Phúc, Toàn | quá hạn 06–07/12 (CHƯA kiểm sâu) |
| Registry tĩnh (G-051), consent + phiên Giờ Vàng (G-052), CRM/Diamond (G-054), token M9 ↔ M6 (G-055) | Phúc | quá hạn |
| Luật đo quảng cáo 8 câu (doanh thu ROAS, trừ hoàn, ngưỡng, món chủ lực, thu hồi ngoài giờ…) → KPI ròng (5.20) và M6-058 kẹt | chú Dũng qua Phúc (G-077) | 11/12 họp thứ 6 |
| Client ops-core (5.4) tài khoản máy M6 + allowlist .98; smoke S4 trên .98; Go/No-go | Toàn (m12), Tài, Toàn | chưa có mốc |

## Cần quyết

- ~~m6.21~~ (DL-112) đã trả lời 07/12 (D-m6-029): lead đang ghi mở là lệch sổ.
- **m6.22** (mở từ 07/12): PR #212 phần M6 (câu hỏi luật) không còn là đường gửi chú, G-077 thay (D-m6-030). Docs `quy-tac` chưa lên `main` (nhánh `m5/docs-quy-tac-0512` chưa gộp). Đề xuất A: đóng m6.22; phần luật M5 để m5.66.
- **m6.23** (mới): xác nhận DL-125 (cảnh báo RECALL thật trên đường counted, chặn bán + duyệt scale theo lô). Đề xuất A: xác nhận, vì khớp QT-CHUNG-029/QĐ-10 A chú đã chốt 04/12 và chỉ làm chặt thêm; câu "ai bật lại, tắt khi thu hồi ngoài giờ" vẫn nằm trong 8 câu G-077.
- **m6.24** (mới): đặt mốc Go/No-go mới cho M6 chưa? Đề xuất A: chưa; chờ họp 11/12 (câu trả lời chú), Phúc báo G-049, Tài chạy smoke S4 trên .98, rồi Toàn đặt mốc.

## Tiếp theo

- `/ra-soat tai` lượt 6 trên `2e36e817`: 17 task; 5 task chờ sửa không rà lại. Soạn tin nháp cho Tài (M6-175 thiếu commit; cập nhật Sheet 052/057/058/122/125).
- Nhắc Phúc G-049…G-055 qua phiên lead/m34. Sau rà: `/ke-hoach` chấm lại % sẵn sàng (`SAN_SANG.md` còn bản 27/11).

Không sửa/commit mã repo Tài, không push/deploy/đổi cờ. BLOCKED/OFF/OFF giữ nguyên.
