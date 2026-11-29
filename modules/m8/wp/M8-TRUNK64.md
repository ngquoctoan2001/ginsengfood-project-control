# TRUNK64 — Trunk MobiFone thường trực trên .64 cho worker M8 (đi kèm 01D)

Trạng thái: ĐẠT (mã, `d50a19f2`), chưa áp .64 · Mức: **Nguy hiểm** (cấu hình tổng đài nối nhà mạng) · Mốc: gọi thật (01D)
Duyệt: thuộc m8.162 "oke" (D-m8-172): 01D cần trunk. **Áp lên .64 và gọi thật cần Toàn nói rõ từng lượt.**
Chỗ làm: checkout chính `C:\Projects\ginsengfood-ivr`, nhánh `main` · Base SHA: `386cd917` · Khoá tệp: `--chu m8/TRUNK64` (đã giải) · Kiểm: `d50a19f2`

## Vì sao (truy vết 28/11, m8.163)
- **23/10 15:52:** cuộc gọi thật PASS qua cửa sổ L35. Có ANSWER, bấm phím 1 ra CONFIRMED, máy nhận hiện đúng hotline (`docs/evidence/l35-single-call-20261022/public-from-20261023/README.md:31-47`). Người nghe là anh kỹ thuật MobiFone; cuộc gọi chỉ đi trong mạng MobiFone.
- **L35 là cửa sổ tự đóng:**
  - `carrier_window.py:335,351` nối trunk vào bản sao cấu hình tạm.
  - `:440-444` dựng lại Asterisk từ release gốc và đòi 0 endpoint.
  - `:420-423` gỡ các luật ufw đã thêm.
  
  Vì thế trunk mất khoảng 1 phút sau cuộc gọi. Release chính cố ý không có trunk (`vm_deploy.py:313`, verify `:566-567,751,784`). Bản nâng 22.11.0 ngày 20/11 không phải nguyên nhân.
- **Tham số đều có trong repo.** Cấu hình soạn sẵn: `deploy/telephony-vm/l35/carrier.pjsip.prepared.txt`. Phản hồi của MobiFone: `docs/evidence/l35-single-call-20261022/mobifone-20261022/provider-reply.md:11,22-24`. MobiFone nhận theo IP, không có mật khẩu.

## Brief
1. Repo `C:\Projects\ginsengfood-ivr`, chỉ `main`, cấm tạo nhánh và worktree.
2. **Mục tiêu:** `vm_deploy.py` có tuỳ chọn trunk MobiFone thường trực, **mặc định tắt**.
   - **Khi bật** (khoá trong settings trên .64, ví dụ `carrier.enabled=true` + tham số):
     - `pjsip.conf` có đúng một endpoint carrier theo bản soạn L35: tên endpoint, AOR, identify theo IP /32, alaw, rfc4733. Lấy cả `from_domain`/IP public đã sửa ở lượt 4 (`l35/PUBLIC-FROM.md`).
     - ARI vẫn bật.
     - ufw thêm SIP từ SBC (đã có) và RTP `10000:10999/udp` chỉ từ IP RTP của MobiFone (m8.124 = A).
     - `verify` kiểm đúng các thứ trên, in `carrier_configured=true` và `REAL_CUSTOMER_CALL_ALLOWED=NO`.
   - **Khi tắt:** y như hiện nay, có 0 endpoint và từ chối nếu thấy endpoint. Chạy `apply` với carrier tắt là đường lùi: gỡ endpoint và gỡ luật.
3. **Tiêu chí đạt:**
   - Test đơn vị cho cả hai trạng thái: sinh `pjsip.conf`, sinh luật ufw, `verify` nhận/từ chối, đường lùi.
   - Settings thiếu tham số thì `apply` dừng trước khi đổi gì.
   - Không có số điện thoại nào trong cấu hình hay test.
4. **Ghi được:** `deploy/telephony-vm/vm_deploy.py`, `settings.example.json`, `tests/**`, `README.md`.
   **Cấm:**
   - `deploy/m8/**`, `src/**`: thuộc 01D. Chỉ ghi vào README giá trị `SipTrunk` M8 cần (`TrunkEndpoint` = tên endpoint, `CarrierSipHost`/`Port`).
   - `docs/release/work-register.md` và tệp sinh lại: phiên chính đăng ký W sau.
   - `l35/**`: giữ làm bằng chứng.
   - `.env*`, khoá.
5. **Kiểm nhanh:** `python deploy/telephony-vm/tests/run_unit.py` có lọc, hoặc `python -m pytest` cho test đổi.
   **Không chạy:** `vm_deploy.py` lên máy, ssh, `carrier_window.py`, lab Docker. Không commit, không push.
6. Tuân thủ `C:\Projects\Project Control\chung\LUAT_SUBAGENT.md`. Đầu ra ≤ 25 dòng.

## Ngoài mã (trước khi áp)
- **Anh Tuấn:** kiểm NAT router. Router đổi ngày 17/11; DNAT từ IP công ty tới .64:5060 và dải RTP chưa kiểm lại. MobiFone chỉ cho IP công ty.
- **Toàn:** gõ sudo trên .64 (D-m8-122), trong khung H64 hoặc khung riêng. Mỗi lượt gọi thật cần Toàn nói rõ.
- **Số Viettel:** MobiFone hiện chỉ cho gọi nội mạng (`owner-followup.json`), nên cuộc tới số Viettel dự kiến thất bại cho tới khi có tên định danh.

## Diễn biến
- 28/11 16:2x giao coder v1.
- 28/11 16:3x coder v1: ĐẠT mức mã. Đổi `vm_deploy.py`, `settings.example.json`, `README.md`, thêm `tests/test_carrier_trunk.py` (37 ca). Lọc 8 bộ: 125 đạt, 12 bỏ qua (chỉ chạy Linux). `run_unit` có 27 lỗi `test_wp02d_independent` do đường dẫn Windows, HEAD cũ cũng 27 lỗi y vậy. Tắt = `pjsip.conf` giống từng byte bản cũ. Giữ tên endpoint `l35-mobifone-test`; phía M8 cần `TrunkEndpoint=l35-mobifone-test`, `CarrierSipHost`/`Port` lấy theo bản L35.
- 28/11 16:39 ghép: commit `d50a19f2` (W-0598, đã push D-m8-173), kèm pin `components.lock.json`; đăng ký W-0598 vào work-register sau, khi 01D giải khoá. Giao verifier chấm `d50a19f2`.
- 28/11 16:4x verifier: **ĐẠT** `d50a19f2`.
  - Tắt: giống từng byte bản cũ, thử 16 tổ hợp.
  - Bật: khớp bản L35.
  - Test: 113 đạt, 12 bỏ qua (coder đếm nhầm thành 125). PII PASS, pin khớp. Đột biến bắt được 5/5.
  - Nợ nhẹ:
    - (1) chưa có test cho preflight ufw trong `host_preflight` (`vm_deploy.py:891`), cho rollback có gỡ luật (:1180) và cho restart có carrier (:1244);
    - (2) `ufw_source` (:705) coi nguồn LAN là không lộ, chỉ đúng nếu router giữ IP gốc khi DNAT → đưa vào lượt Anh Tuấn kiểm NAT;
    - (3) bật trunk xong thì Asterisk không giới hạn số được gọi; chốt chặn chỉ còn cờ M8 (01D) và việc MobiFone chỉ cho gọi nội mạng;
    - (4) chưa đăng ký W-0598;
    - (6) muốn quay về bản công cụ cũ thì bỏ hẳn khối `carrier`, đừng để `enabled=false`.

## Bước kế tiếp chính xác
Đăng ký W-0598 khi 01D giải khoá work-register. Toàn chốt khung áp (tối nay 22:30 hay khung khác) → soạn kịch bản áp .64 cho Toàn gõ sudo + tin nhờ Anh Tuấn kiểm NAT trước.
