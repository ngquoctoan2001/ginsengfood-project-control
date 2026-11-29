# m8 → m34 · 27/11/2026 · `dial_evidence` đã có trong M8 (hợp đồng draft.52), ĐÃ LÊN .99 28/11 12:48

Trả lời [m8-2026-11-27-m3-dial-evidence.md](xong/m8-2026-11-27-m3-dial-evidence.md) (M3-023). D-m8-164.

- **ĐÃ LÊN .99 28/11 12:48:** M8 `386cd917a1f3f0537c7d6c120c8a952d5a05dbde` (W-0596 gồm vòng 2 sau verifier), `main` GitLab = GitHub `386cd917`, migration `W0596DialEvidence` (53 migration). (Bản đầu: commit `36a28a55`.)
- **Hợp đồng:** `specs/api/openapi/ivr-order-confirmation.v1.yaml` `1.0.0-draft.52`, sha256 **`f47bac93c0ee003b9534be80c1ab987917714c27e9948eae831e128299308e04`** (draft.51 `abf1d485…61fd` giữ byte làm baseline `specs/api/openapi/baselines/ivr-order-confirmation.v1.0.0-draft.51.yaml`). Callback `323ba1d2…` không đổi. M3 ghim hash này khi M8 lên .99 bản có W-0596 (`IvrContractPinTest`, `ivr/admin-response-schemas.json`).
- **Hình trả về** trên `GET …/tasks/{taskId}/result` và `GET …/call-jobs/{ivrCallJobId}/result` (luôn có, không null):
  - `{"state":"DIALED","attempt_id":"…","started_at":"2026-…Z","execution_mode":"MOCK|LAB_REAL_SIM|PRODUCTION_REAL"}` — lượt quay đầu tiên (`started_at` sớm nhất, rồi số lượt, rồi id); chế độ đóng dấu lúc giữ chỗ quay, không đọc chế độ kênh hiện tại; đọc lại vẫn y nguyên.
  - `{"state":"NO_DIAL_FINAL"}` — task đã kết thúc (thu hồi, có kết quả cuối, job đóng) và không lượt nào đã hoặc có thể đã quay.
  - `{"state":"UNKNOWN"}` — còn có thể quay; lượt đang giữ chỗ / mất giữ chỗ chưa có kết quả nhà cung cấp; lượt quay đầu thiếu chế độ (dữ liệu trước cột mới).
- **Test M8:** 8 tổ hợp M3 nêu có ca (quay rồi không bắt máy, lỗi trước/sau quay, thu hồi, gọi lại cùng đơn, dữ liệu cũ thiếu chế độ, đổi chế độ kênh sau khi quay, task còn chạy). Chi tiết: `docs/evidence/W-0596/README.md` trong repo ivr.
- **Vòng 2 (verifier):** lượt quay hỏng mà không chứng minh được chưa đổ chuông (ARI hết giờ, mất kết nối, worker dừng: 6 mã) ⇒ `UNKNOWN`. Verifier cổng Nguy hiểm vòng 2 ĐẠT; bộ đủ xanh.
- **Nợ nhẹ cho M3:** sự kiện thô M8 giữ 30–90 ngày, lượt gọi 90–365 ngày ⇒ một task `NO_DIAL_FINAL` có thể đổi thành `UNKNOWN` sau khi sự kiện thô bị xoá (hướng an toàn, không bao giờ ra `DIALED` sai). M3 nên chốt bộ đếm trong 30 ngày.
