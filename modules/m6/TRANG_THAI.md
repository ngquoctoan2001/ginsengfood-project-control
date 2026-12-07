# Trạng thái — m6

Mốc 07/12/2026 09:57 · module5 `main c5f798aa` (07/12 07:48) = origin/main, checkout sạch, không khoá tệp; M4-PLAN `main ebe9da56` = origin (đứng từ 27/11).
Sheet đọc 09:58: 12 task cần rà, 5 Cần sửa chưa cập nhật. Hạn chạy thật 30/11 (D-lead-025) đã qua; lô việc Tài hạn 07/12 (D-lead-072). Chưa chấm lại % sẵn sàng.

## Thay đổi từ lượt rà 5 (27/11, `f9318df5`)

- 05–07/12 Tài gộp 10 PR M6: #214/#220 lịch sử chi phí (M6-169/170), #216 chính sách gửi conversion (M6-082), #217 chặn NUL ở path id (M6-164),
  #218 bộ dựng registry tĩnh (M6-165), #219 vệ sinh nhỏ (M6-167), #222 ký DL (M6-131), #223 bản khai Caddy/JWT (M6-042/100), #224 smoke nhóm chốt (M6-120), #230 tài liệu khớp code (M6-168).
- 05/12 10:18 Tài ký DL-110/111/113/114/115/117/118/119/120 → HIỆU LỰC; DL-112 Tài ký, chờ Toàn cùng chốt; DL-228 (sổ M5) cùng lượt.
- 05/12 14:41 `22570ce1` (Toàn, "save") trên main chạm m6: đọc rủi ro ops-core có đếm (TA06), alerts, spend, m9.
- D-m6-028 (05/12): thêm 4 phần làm luôn, giao Tài G-044…G-047 hạn 07/12 (ROAS/CPA phiên Giờ Vàng, tín hiệu M5 → M6, CRM/Diamond, KPI ròng).
- Phía M3 (Phúc G-049…G-055, hạn 06–07/12): `origin/dev` không có commit M6 nào từ 04/12.

## Theo phiếu giao việc 05/12 (`modules/lead/ra-soat/2026-12-04-tai/2026-12-05_phieu-giao-viec_Tai.md` mục 5)

- 5A (G-005, hạn 06/12, trễ 1 ngày): đã có PR cho 042, 082, 100, 120, 131; chưa cập nhật 052, 057 (DL đã ký, Sheet chưa đổi), 058 (ghi SHA `f4fb8f84` + test), 122 (`closed-3000`, SECURITY_REVIEW), 125 (sau cùng).
- 5B (hạn 07/12): có PR cho 5.1 (phần M6, chờ danh sách Phúc), 5.3 (một phần, path id), 5.13, 5.14. Chưa thấy PR: 5.2 DQ, 5.4 client ops-core, 5.5 cảnh báo,
  5.6 diễn tập mục 38, 5.7 nhận doanh thu M3, 5.8 consent, 5.9 E2E, 5.10 khôi phục, 5.11 giám sát, 5.12 M9, 5.15 smoke .98/UAT, 5.17–5.20.
- 5.16 (G-043, hạn 05/12): PR #212 (`docs/quy-tac/` luật M5 + câu hỏi luật M6) mở từ 05/12 10:42, chờ "anh Toàn duyệt", chưa vào main → chú chưa đọc được.

## Việc chặn

| Việc | Người gỡ | Mốc |
|---|---|---|
| Doanh thu M3 → M6 (5.7): M3 chưa có bên phát outbox (G-049); hợp đồng doanh thu chờ Toàn gộp (G-050, G-064) | Phúc, Toàn | 06–07/12, đã trễ |
| Registry tĩnh (5.1): bộ dựng có, thiếu danh sách `event_registry` .99 + migration 7 event web (G-051) | Phúc | 06/12, trễ |
| API consent + phiên Giờ Vàng (G-052), sự kiện CRM/Diamond (G-054), token M9 ↔ M6 (G-055) | Phúc | 06–07/12 |
| Tên CRM/Diamond, tường lửa 8446, token .98 ↔ .99 (G-064) | Toàn | 06/12, trễ |
| Client ops-core (5.4): tài khoản máy M6 + allowlist .98 phía ops-core | Toàn (m12) | trước bật |
| Luật M6 chưa tới chú (PR #212) → KPI ròng 5.20 kẹt | Tài gộp, chú trả lời | — |

## Cần quyết

- m6.21 (= lead.126): DL-112 Tài đã ký 05/12, chờ Toàn cùng chốt. Đề xuất A cùng chốt nguyên văn.
- m6.22: PR #212 phần M6 là câu hỏi luật nghiệp vụ → chú Dũng trả lời (§9). Đề xuất A: Tài gộp (chỉ docs) vào main ngay rồi gửi chú; phần M5 để phiên m5. Từ 07/12 16:50 GitHub khoá (D-lead-078): gộp nhánh `m5/docs-quy-tac-0512` qua MR trên .66.
- m6.20 (mốc họp 19–20/11) đã qua, chưa có biên bản; Go/No-go theo M6-125 sau 5B.

## Tiếp theo

- `/ra-soat tai` lượt 6 trên `c5f798aa`: 12 task (M6-042, 082, 100, 120, 131 sửa lại; 161, 164, 165, 167, 168, 169, 170 mới).
- Nhắc Tài cập nhật Sheet 052/057/058 + làm 122; nhắc Phúc G-049…G-055 qua phiên m34/lead. Sau rà: `/ke-hoach` chấm lại % sẵn sàng.

Không sửa/commit mã repo Tài, không push/deploy/đổi cờ. BLOCKED/OFF/OFF giữ nguyên.
