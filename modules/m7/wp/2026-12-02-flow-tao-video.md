# M7 — Tạo clip bằng Google Flow (phân tích + kế hoạch triển khai)

Ngày: 02/12/2026 · Phiên M7 máy Lead [649e6e] · Theo lời Toàn 02/12 (D-m7-204). Bản phân tích chung các hướng: [2026-12-02-mo-hinh-video-moi.md](2026-12-02-mo-hinh-video-moi.md).
Khảo sát Flow trực tiếp trên tài khoản Pro công ty lúc 10:3x–10:5x, **chỉ mở và xem, không tạo clip, không tốn tín dụng**.

## 1. Toàn đã chốt (D-m7-204)

1. **Giữ nguyên luồng Muse** trong mã; chọn nhà cung cấp clip bằng cấu hình: chọn Muse thì dùng Muse (khi Muse mở chính thức cho VN), chọn Flow thì dùng Flow.
2. **Chuyển sang Flow để tạo clip ngay bây giờ**, tự động trình duyệt như Muse (Flow không có API).
3. Mô hình **Omni 1.2 Flash**; mô hình phải chọn được trên giao diện M7 (sau này có mô hình tốt hơn).
4. Trong Flow **chỉ dùng chức năng tạo video** để tiết kiệm tín dụng (gói Pro: 1.000 tín dụng/tháng); ảnh nhân vật, cảnh, khung hình vẫn tạo bằng **Codex** như luồng hiện tại.
5. Tỉ lệ Flow chỉ có **9:16 và 16:9**; chất lượng **360p / 720p** chỉnh được trên giao diện M7 (sau này sẽ có mức cao hơn).
6. Độ dài mỗi clip **3–15 giây**, đặt theo từng cảnh để đủ hành động và khớp lời đọc; **lời đọc vẫn dùng giọng của mình (VieNeu)**.
7. Hai kiểu đầu vào **"Khung hình" (bắt đầu + kết thúc)** và **"Thành phần" (chèn ảnh của mình)** đều cấu hình được trên M7, để thử xem kiểu nào tốt hơn.
8. Số bản tạo cùng lúc (x1–x4): **mặc định x1**.
9. Chức năng "clip sau bắt đầu từ khung hình cuối của clip trước" phải xem kỹ (mục 2.4).
10. **Để làm sau (nhắc Toàn):** cấu hình tạo ảnh bằng Nano Banana ngay trong Flow, ngoài Codex. Hiện cứ dùng Codex.

## 2. Flow tạo video thế nào (khảo sát 02/12)

### 2.1 Bố cục
- Trang chủ: danh sách **dự án** (tài khoản đang có ~20 dự án cũ từ tháng 9) và nút "Dự án mới".
- Trong một dự án: cột trái *Tất cả nội dung · Video · Nhân vật · Cảnh · Thư viện · Công cụ · Tạo công cụ · Thùng rác*; giữa là lưới ảnh/video đã tạo; dưới là **ô câu lệnh** "Bạn muốn tạo những gì?" với nút **+ (Thêm thành phần)**, ô tóm tắt cài đặt (vd "Video · 720p · 8 giây · x2"), nút **Tác nhân Flow**, nút **Bắt đầu tạo** (mũi tên).
- Giao diện theo ngôn ngữ tài khoản (đang là tiếng Việt) → bản đồ giao diện của adapter phải bám theo nhãn tiếng Việt hay `aria-label`.

### 2.2 Bảng cài đặt (bấm ô tóm tắt cài đặt)
- Hai thẻ **Hình ảnh / Video**.
- Thẻ **Video**:
  - Kiểu đầu vào: **Khung hình** hoặc **Thành phần** (chỉ chọn một).
  - Tỉ lệ: **16:9 · 9:16**.
  - Mô hình: **Omni 1.2 Flash** · Omni 1.1 Flash · Veo 3.1 Lite · Veo 3.1 Fast · Veo 3.1 Quality. Omni 1.1, Veo 3.1 Fast, Veo 3.1 Quality ghi "Sẽ ngừng hoạt động vào ngày 5 thg 12".
  - Chất lượng: **360p · 720p**.
  - Độ dài: thanh kéo **3–15 giây**, bước 1 giây.
  - Số bản: **x1 · x2 · x3 · x4** (tài khoản đang để x2: adapter phải tự đặt x1 mỗi lần).
  - Dòng **"Quá trình tạo sẽ tốn N tín dụng"** đổi theo cài đặt: adapter dùng dòng này để chặn tạo nhầm.
- Thẻ **Hình ảnh** (để biết, chưa dùng): tỉ lệ 16:9, 4:3, 1:1, 3:4, 9:16; mô hình Nano Banana 2.1; "Cấp độ tư duy" Thấp/Trung bình/Cao; x1–x4; **x2 báo tốn 0 tín dụng** → tạo ảnh Banana hiện không tốn tín dụng (lý do tốt cho việc để sau ở mục 1.10).

### 2.3 Giá đo được (Omni 1.2 Flash, x1, đọc từ dòng tín dụng)

| Độ dài | 360p | 720p |
|---|---|---|
| 3 giây | 3 | ~9 |
| 8 giây | 8 | 24 |
| 10 giây | ~10 | 30 |
| 15 giây | 20 | 60 |

→ 360p ≈ 1 tín dụng/giây (15 giây đắt hơn: 20); 720p ≈ 3 tín dụng/giây tới 10 giây, 15 giây = 60. **Đoạn ≤ 10 giây là rẻ nhất mỗi giây.**

### 2.4 Hai kiểu đầu vào
- **Khung hình:** ô câu lệnh hiện 2 ô **"Bắt đầu"** và **"Kết thúc"** (có nút đổi chỗ). Bấm ô → hộp "Chọn một hình ảnh khung": lấy ảnh trong dự án (thẻ Hình ảnh) hay **tải ảnh lên** (thẻ Tệp tải lên). → Đặt **khung hình chính M7 đã duyệt** làm "Bắt đầu"; "Kết thúc" để trống, hoặc thử khung hình chính của cảnh sau để nối cảnh mượt.
- **Thành phần:** nút + mở hộp chọn thành phần gồm *Tất cả · Hình ảnh · Video · Giọng nói · Nhân vật · Hình đại diện · Tệp tải lên*, chọn rồi "Thêm vào câu lệnh". → Đưa **bộ ảnh tham chiếu M7** (bảng nhân vật, bảng sản phẩm, bối cảnh) làm thành phần. Số thành phần tối đa chưa đo (thử tay ở P1).

### 2.5 Nối clip: "Kéo dài" (đúng chức năng Toàn nhớ)
- Mở một video → **trình chỉnh sửa có dòng thời gian**. Nút **+** cuối clip có 2 lựa chọn: **"Thêm đoạn video"** (ghép video có sẵn) và **"Kéo dài"**.
- "Kéo dài" thêm một đoạn nối tiếp **từ khung hình cuối của clip trước**: ô câu lệnh đổi thành **"Tiếp theo là gì?"**, có chip độ dài (thanh **3–10 giây**; 4 giây báo **12 tín dụng** ở 720p), chip mô hình (Omni 1.2 Flash), chip "Kéo dài ×" để bỏ.
- Ô dưới trình chỉnh sửa "Mô tả cách chỉnh sửa video này…" sửa clip bằng câu lệnh (có tốn tín dụng, chưa đo; M7 không dùng).
- Nút **tải xuống** của video: *270p GIF · 720p kích thước gốc · 1080p tăng độ phân giải · 4K tăng độ phân giải* (tốn tín dụng hay không khi tăng độ phân giải: chưa đo). Có nút "Đã chỉnh sửa xong cảnh".
- **Ứng dụng cho M7:** cảnh 18–25 giây (D-m7-188) = một đoạn đầu (Khung hình hay Thành phần, ≤ 10 giây) + 1–2 đoạn "Kéo dài" (≤ 10 giây), mỗi đoạn một phần lời nhắc theo shot storyboard (khớp lời nhắc chia phần ~8 giây của DL-405). Cảnh giữ liền mạch vì đoạn sau bắt đầu đúng khung hình cuối đoạn trước.

### 2.6 Những điều phải biết
- **Watermark:** video Pro ở VN có dấu nhìn thấy (thấy ký hiệu ✦ góc phải dưới ở video cũ của tài khoản); chỉ Ultra tắt được. Dev/test chấp nhận được.
- **Âm thanh:** clip Flow có thể kèm tiếng; M7 bỏ tiếng clip, dùng lời đọc VieNeu + nhạc như hiện nay.
- **Tài khoản đang đăng nhập là tài khoản Gmail chính của công ty.** Flow có báo cáo khoá "hoạt động bất thường" khi dùng nhanh hay tự động, và Google có thể khoá cả tài khoản. Nên dùng tài khoản Google riêng cho worker (m7.316).
- Giới hạn: 5 lượt tạo cùng lúc; có trần theo ngày và giờ cao điểm; mô hình thay đổi nhanh (3 mô hình gỡ 05/12).

## 3. Tín dụng: 1.000 tín dụng/tháng làm được bao nhiêu video

Một video 2 phút ≈ 110 giây clip Flow (shot chỉ có sản phẩm vẫn dựng từ ảnh thật, không tốn), cộng ~30% làm lại:

| Chất lượng | Tín dụng / video 2 phút | Video / 1.000 tín dụng | Mua thêm (25 USD = 2.500) |
|---|---|---|---|
| 360p | ~110–145 | ~7 | ~0,6 USD/video |
| 720p | ~330–430 | ~2–3 | ~1,1–1,7 USD tín dụng/video (≈ 3–4 USD theo giá mua thêm 0,01 USD/tín dụng) |

→ Đề xuất: **thử nghiệm và chạy lượt dev ở 360p**, chỉ bật 720p cho video sắp duyệt (m7.317).

## 4. Hiện trạng M7 dùng lại được

| Phần | Hiện có | Dùng cho Flow |
|---|---|---|
| Chọn nhà cung cấp clip | `VisualPlacement.ForAdapter`: `muse-browser` → máy dựng (DESKTOP) + năng lực `VISUAL_MUSE_BROWSER`; sổ adapter `ProviderAdapterService`, tài khoản `ProviderAccountService`; loại adapter khai ở `ProviderRegistryRules`, `AdapterPosture` | Thêm loại `flow-browser` (trả trước như Muse), năng lực `VISUAL_FLOW_BROWSER`; chọn adapter đang dùng bằng cấu hình |
| Cài đặt có phiên bản | `ConfigSettingCatalog` (nhóm `muse.*`, `video.*`), trang Cấu hình › Cài đặt (`cau-hinh/cai-dat`), `muse.ui_map` | Thêm nhóm `flow.*` + `flow.ui_map` |
| Bước VISUAL ở worker | `MuseVisualStepExecutor`: đầu vào `image_prompts` (lời nhắc, loại cảnh, **thời lượng**, khổ hình, chữ loại trừ), `visual_prompt` (đã guard lại), `keyframe` (khung hình chính), `identity_kit` (ảnh tham chiếu); shot chỉ sản phẩm dựng `still_motion` không gửi Muse; kiểm độ dài clip, đo lặp | Bản `FlowVisualStepExecutor` dùng cùng đầu vào; giữ `still_motion` |
| Tự động trình duyệt | `MuseBrowserVideoTool`, hồ sơ Chrome theo tài khoản, khoá tài khoản, kiểm đăng nhập lại (`WAITING_LOGIN`), log trạng thái trang + bằng chứng khi hỏng (C01, DL-415), lệnh dò giao diện (`MuseProbeCommand`) | Dựng lại theo khuôn cho Flow |
| Cài worker | Gói ký + lệnh hẹp `m7-worker-update` (không cần Toàn gõ sudo), noVNC xem màn worker | Như cũ; Toàn đăng nhập tài khoản Flow trong Chrome của worker một lần |

## 5. Thiết kế

### 5.1 Cấu hình (sửa trên giao diện M7, có phiên bản, có audit)

| Khoá | Giá trị | Mặc định |
|---|---|---|
| `video.adapter_kind` | `flow-browser` · `muse-browser` · `mock` (sau này `seedance-api`…) | `flow-browser` |
| `flow.model` | chữ hiển thị trong Flow, chọn từ danh sách `flow.models_known` | `Omni 1.2 Flash` |
| `flow.quality` | `360p` · `720p` (danh sách mở rộng được) | `360p` khi thử, đổi `720p` khi Toàn chốt (m7.317) |
| `flow.input_mode` | `FRAMES` (khung hình) · `INGREDIENTS` (thành phần) | `FRAMES` |
| `flow.end_frame` | `NONE` · `NEXT_SCENE_KEYFRAME` (chỉ với FRAMES) | `NONE` |
| `flow.output_count` | 1–4 | **1** |
| `flow.segment_max_s` | 3–15 (đoạn đầu) | 10 |
| `flow.extend_max_s` | 3–10 (đoạn kéo dài) | 10 |
| `flow.cost_guard` | chặn bấm tạo nếu dòng tín dụng khác số dự tính | bật |
| `flow.download_quality` | ORIGINAL (bản gốc theo chất lượng tạo) · UPSCALE_720P (tải 720p tăng độ phân giải, +2 tín dụng/clip — P1) | UPSCALE_720P khi tạo 360p |
| `flow.max_concurrent` · `flow.min_gap_s` | số lượt tạo song song · khoảng nghỉ giữa hai lần bấm | 1 · 20 |
| `flow.ui_map` | bản đồ nhãn/nút (như `muse.ui_map`) | theo khảo sát 02/12 |

Tỉ lệ lấy từ hồ sơ đầu ra của video (WP51): 9:16 → 9:16, 16:9 → 16:9; hồ sơ khác (1:1, 4:5, 3:4) khi chọn Flow thì tạo 9:16 rồi cắt/đặt trên nền mờ như cách dựng hiện có, hay chặn ngay lúc chốt (chọn ở P2).

### 5.2 Kế hoạch clip của một cảnh
- Thời lượng cảnh = thời lượng lời đọc của cảnh (đã có trong `image_prompts`), cộng đệm nhỏ.
- Chia: đoạn đầu ≤ `segment_max_s`, các đoạn sau "Kéo dài" ≤ `extend_max_s`, đoạn nào cũng ≥ 3 giây; lời nhắc mỗi đoạn là phần storyboard tương ứng (DL-405).
- Shot chỉ có sản phẩm: `still_motion` từ ảnh thật như hiện nay, không gọi Flow.
- Trước khi "Chốt và sản xuất", M7 hiện **ước tính tín dụng** của cả lượt (theo bảng giá mục 2.3, cấu hình được) để người bấm biết.

### 5.3 Một lần tạo (worker, `flow-browser`)
1. Mở hồ sơ Chrome của tài khoản Flow; kiểm đã đăng nhập + có huy hiệu PRO; không thì `WAITING_LOGIN`, dừng hàng như Muse.
2. Mở (hay tạo) **dự án Flow của lượt** (đặt tên theo mã lượt), để kết quả không lẫn.
3. Bảng cài đặt: thẻ Video → kiểu đầu vào → tỉ lệ → mô hình → chất lượng → độ dài → **x1**; đọc dòng "tốn N tín dụng", **khác số dự tính thì dừng** (không bấm).
4. FRAMES: tải khung hình chính vào "Bắt đầu" (và "Kết thúc" nếu cấu hình). INGREDIENTS: tải bộ ảnh tham chiếu làm thành phần.
5. Gõ lời nhắc (đã guard), bấm tạo; chờ, log trạng thái trang mỗi phút (tiến độ, thông báo, hộp thoại).
6. Đoạn kéo dài: mở video vừa tạo → + → "Kéo dài" → độ dài → lời nhắc phần sau → tạo; lặp.
7. Tải **720p (kích thước gốc)** hay bản gốc 360p của cả cảnh; kiểm độ dài bằng ffprobe; bỏ tiếng; cắt theo lời đọc; trả tệp như bước VISUAL hiện nay.
8. Hỏng: chụp màn + chữ trang làm bằng chứng; phân loại lỗi (hết tín dụng, khoá "hoạt động bất thường", từ chối nội dung, hết hạn, giao diện đổi) → mã lỗi riêng; hết tín dụng / bị khoá thì dừng hàng Flow, không thử lại dồn dập.

## 6. Kế hoạch triển khai (checklist)

Ký hiệu: **[T]** Toàn làm · **[L]** phiên m7 máy Lead · **[63]** phiên Claude trên .63 · ước giờ cho một phiên.

### P0 — Quyết định, chuẩn bị (trước khi viết mã) — Toàn duyệt theo đề xuất 02/12 11:0x (D-m7-205)
- [x] ~~Tạo tài khoản Google riêng~~ → D-m7-206: dùng tài khoản Pro công ty đang có, chạy chậm (x1, 1 lượt mỗi lúc, nghỉ ≥ 20 giây), dừng khi gặp reCAPTCHA/bất thường
- [x] **[T]** m7.316 — tài khoản Google cho worker Flow (đề xuất: tài khoản riêng + gói Pro riêng; không dùng Gmail chính công ty).
- [x] **[T]** m7.317 — chất lượng mặc định khi thử (đề xuất 360p).
- [x] **[T]** m7.318 — chấp nhận rủi ro điều khoản khi tự động hoá Flow + watermark nhìn thấy ở giai đoạn dev/test (như DL-035 với Muse).
- [ ] **[L]** Ghi DL cho adapter `flow-browser` và nhóm cài đặt `flow.*` (phiên .63 ghi vào DECISION_LOG khi làm P2).

### P1 — Thử tay trên Flow, không viết mã — XONG 02/12 11:21, tốn 20 tín dụng (mục 8)
- [x] **[L]** Tải khung hình chính cảnh 1 và cảnh 6 (SV-20261201-007) + bảng nhân vật Mỹ Xuyến, Thanh Bình về máy Lead.
- [x] **[L]** Thử FRAMES 9:16 360p 8 giây cảnh 6 (khung hình làm "Bắt đầu") → ghi thời gian chờ, chất lượng, giữ mặt, watermark.
- [x] **[L]** Thử INGREDIENTS cùng cảnh (bảng nhân vật + bối cảnh làm thành phần) → so với FRAMES; ghi số thành phần tối đa.
- [x] **[L]** Thử "Kéo dài" 4–6 giây từ clip vừa tạo → xem nối liền không; tải cả cảnh (một tệp hay nhiều tệp?), tên tệp, định dạng.
- [ ] **[L]** Thử "Kết thúc" = khung hình cảnh sau (nếu còn tín dụng).
- [ ] **[T]** Xem các clip thử, chốt kiểu đầu vào mặc định.
- [ ] **[L]** Ghi kết quả vào mục 8 tệp này, cập nhật `flow.ui_map` bản đầu.

### P2 — Máy chủ + cấu hình (một phiên .63, ~6–8 giờ)
- [ ] **[63]** Loại adapter `flow-browser` (`VideoAdapterKinds`, `ProviderRegistryRules` trả trước, `AdapterPosture`), năng lực worker `VISUAL_FLOW_BROWSER`, `VisualPlacement.ForAdapter` → DESKTOP.
- [ ] **[63]** Cài đặt `video.adapter_kind` + nhóm `flow.*` (mục 5.1) trong `ConfigSettingCatalog` + migration; `flow.ui_map` như `muse.ui_map` (kiểm lược đồ).
- [ ] **[63]** Lúc tạo lượt: chọn adapter theo `video.adapter_kind`; Muse giữ nguyên, chọn lại được.
- [ ] **[63]** Kế hoạch đoạn của cảnh (mục 5.2): chia đoạn theo thời lượng lời đọc, lời nhắc theo phần storyboard, ghi vào đầu vào bước VISUAL; ước tính tín dụng của lượt (EP chi tiết video + hộp "Chốt và sản xuất").
- [ ] **[63]** Hồ sơ đầu ra không phải 9:16/16:9 khi chọn Flow: chặn lúc chốt hay tạo 9:16 rồi đặt nền mờ (chọn một, ghi DL).
- [ ] **[63]** Test lọc: domain (chia đoạn, ước tín dụng, cài đặt), integration (chọn adapter, lease bước VISUAL Flow).

### P3 — Worker `flow-browser` (một phiên .63, ~12–16 giờ, chạy song song P2 khác vùng tệp)
- [ ] **[63]** `FlowBrowserVideoTool` + `FlowVisualStepExecutor` theo khuôn Muse: hồ sơ Chrome, khoá tài khoản, kiểm đăng nhập/PRO, dự án theo lượt.
- [ ] **[63]** Đặt cài đặt trong bảng (thẻ Video, kiểu đầu vào, tỉ lệ, mô hình, chất lượng, độ dài, x1) + **chặn theo dòng tín dụng**.
- [ ] **[63]** FRAMES: tải khung hình Bắt đầu/Kết thúc. INGREDIENTS: tải ảnh tham chiếu làm thành phần.
- [ ] **[63]** Chờ kết quả + log trạng thái trang; "Kéo dài" cho các đoạn sau; tải bản gốc; ffprobe; bỏ tiếng; cắt theo lời đọc.
- [ ] **[63]** Lỗi + bằng chứng (chụp màn, chữ trang), mã lỗi riêng: hết tín dụng, bị khoá/hoạt động bất thường, từ chối nội dung, giao diện đổi; dừng hàng khi hết tín dụng/bị khoá.
- [ ] **[63]** Lệnh dò giao diện Flow (như `MuseProbeCommand`) để chụp khung giao diện khi Flow đổi.
- [ ] **[63]** Test đơn vị trên trang Flow giả lập (như test Muse dùng Chrome thật trên trang giả), không gọi Flow thật trong test.

### P4 — Giao diện M7 (một phiên .63, ~4–6 giờ)
- [ ] **[63]** Cấu hình › **Nhà cung cấp clip**: chọn Muse / Flow; khối cài đặt Flow (mô hình, chất lượng, kiểu đầu vào, khung kết thúc, số bản = 1, độ dài đoạn tối đa, khoảng nghỉ), bảng giá tín dụng dùng để ước tính; Muse giữ khối cài đặt cũ.
- [ ] **[63]** Hộp "Chốt và sản xuất": dòng ước tính tín dụng Flow của lượt.
- [ ] **[63]** Trang lượt: mỗi clip ghi nhà cung cấp, mô hình, chất lượng, số đoạn, tín dụng ước, bằng chứng khi hỏng.
- [ ] **[63]** Phiên nhà cung cấp: trạng thái tài khoản Flow (đăng nhập, PRO, lỗi gần nhất).

### P5 — Lên .63 (phiên m7 máy Lead + Toàn)
- [ ] **[L]** Dựng lại stack từ HEAD (migrate) dưới `@dung-stack`, sao lưu DB trước.
- [ ] **[63]** Dựng gói worker ký; **[L]** cài bằng `m7-worker-update`.
- [ ] **[T]** Đăng nhập tài khoản Pro công ty (D-m7-206) trong Chrome của worker qua noVNC một lần.
- [ ] **[L]** Đặt cấu hình: `video.adapter_kind = flow-browser`, `flow.quality = 360p`, `flow.output_count = 1`.

### P6 — Chạy thật + so sánh (phiên m7 máy Lead)
- [ ] **[L]** Làm lại SV-20261201-007 (đối thoại) từ VISUAL với FRAMES 360p → tới AUTO_CHECK; ghi tín dụng đã dùng.
- [ ] **[L]** Cùng video với INGREDIENTS → so sánh, **[T]** chọn kiểu mặc định.
- [ ] **[L]** SV-20261201-006 (người kể) với kiểu đã chọn; rồi một lượt 720p khi Toàn muốn bản đẹp.
- [ ] **[L]** Ghi kết quả vào `VIEC_CON_LAI.md`, `TRANG_THAI.md`, chấm lại `SAN_SANG.md`.

### P7 — Tài liệu
- [ ] **[63]** DECISION_LOG (adapter `flow-browser`, cài đặt `flow.*`, kế hoạch đoạn), RUNBOOK (đăng nhập Flow, hết tín dụng, Flow đổi giao diện, chuyển về Muse), env-reference, api-schemas nếu đổi DTO.

### Để sau (nhắc Toàn)
- [ ] Tạo ảnh bằng **Nano Banana trong Flow** làm nhà cung cấp ảnh thứ hai cạnh Codex (khung hình chính, ảnh nhân vật); khảo sát 02/12 thấy tạo ảnh Banana báo **0 tín dụng**.
- [ ] Chức năng "Nhân vật" của Flow để giữ nhân vật (thay hay bổ sung bộ ảnh Codex).
- [ ] Gói Ultra nếu cần video không watermark để phát thật; hoặc chuyển API (Kling/Veo) theo phân tích chung.
- [ ] Khi Muse mở cho VN: chọn lại `video.adapter_kind = muse-browser`.

## 7. Thứ tự và thời gian

P0 (Toàn trả lời) → P1 thử tay (1 giờ) → P2 + P3 song song hai phiên .63 (khác vùng tệp: máy chủ/cấu hình vs worker) → P4 (sau P2) → P5 → P6. Ước **2–3 ngày làm việc** nếu P2/P3 chạy song song. Hạn mức tuần tài khoản Claude .63 đang ~57%: tối đa 2–3 phiên cùng lúc.

## 8. Kết quả thử tay P1 (02/12 11:06–11:21, phiên m7, tài khoản Pro công ty, làm tay)

Dự án Flow thử: "Tháng 12 02 - 11:06". Không đưa được tệp từ máy vào Flow bằng trình duyệt của app (không có công cụ chọn tệp) → ảnh đầu vào tạo ngay trong Flow bằng Nano Banana (0 tín dụng); worker thật dùng Playwright `setInputFiles` nên không vướng.

| Thử | Cài đặt | Thời gian | Tín dụng | Kết quả |
|---|---|---|---|---|
| Ảnh khung bắt đầu (Banana 2.1, 9:16, x1) | 0 tín dụng | ~30 giây | 0 | Ảnh 2 người ở quầy pantry, đẹp |
| **Clip Khung hình** (ảnh trên làm "Bắt đầu") | Omni 1.2 Flash, 9:16, 360p, 8 giây, x1 | **< 50 giây** | 8 | Chuyển động tự nhiên, giữ đúng 2 người như ảnh đầu, có watermark ✦ góc phải dưới |
| **Kéo dài** từ clip trên | 4 giây, Omni 1.2 Flash | ~80 giây | 4 | Nối liền từ khung cuối; dòng thời gian thành 12 giây; có nút "Kéo dài lại" để làm lại riêng đoạn kéo dài |
| 2 ảnh nhân vật (Banana, 3:4) | 0 tín dụng | ~30 giây/ảnh | 0 | Chân dung nữ blazer xanh, nam áo trắng tạp dề |
| **Clip Thành phần** (2 ảnh nhân vật) | Omni 1.2 Flash, 9:16, 360p, 8 giây, x1 | **< 50 giây** | 8 | 360×640, 8,04 giây; giữ đúng trang phục, gương mặt 2 nhân vật theo ảnh tham chiếu; bố cục tự do hơn kiểu Khung hình |

Số dư sau thử: **1.038 → còn ~1.030 tín dụng** (bảng tài khoản: "1.038 tín dụng Google Flow · Đặt lại lúc 08:54 vào 10 thg 12" trước clip Thành phần).

**Điều mới học được (đưa vào thiết kế):**
1. **Tải xuống của clip 360p:** "270p GIF · 360p kích thước gốc (miễn phí) · **720p tăng độ phân giải · 2 tín dụng**". → Tạo ở 360p rồi tải 720p tăng độ phân giải chỉ tốn +2 tín dụng/clip, thay vì tạo thẳng 720p (3 tín dụng/giây). Thêm cài đặt `flow.download_quality` (ORIGINAL | UPSCALE_720P) và bảng giá có mục tăng độ phân giải.
2. Sau khi bấm tạo, **ô "Bắt đầu"/thành phần tự trống lại** → mỗi lần tạo adapter phải đặt lại ảnh.
3. **Thành phần chọn từng ảnh một**: mỗi lần mở hộp, bấm một ảnh là ảnh vào thẳng câu lệnh; muốn 2–3 ảnh thì mở hộp 2–3 lần. Chưa đo số tối đa.
4. Thẻ đang tạo hiện **phần trăm tiến độ**; xong thì thẻ có biểu tượng phát + nhãn "360P"; clip đã kéo dài có biểu tượng chồng lớp. Flow tự đặt tên mục (vd "Man and woman eating porridge").
5. Trang chỉnh sửa có dòng thời gian, đoạn kéo dài nằm sau clip gốc; nguồn video là URL `https://flow-content.google/…` (có thể tải thẳng bằng phiên đăng nhập, hay qua menu tải xuống).
6. Bảng tài khoản đọc được **số tín dụng còn lại + ngày đặt lại** → hiện ở trang Phiên nhà cung cấp của M7, và cảnh báo khi thấp.
7. Trang có **reCAPTCHA**: nếu Flow hiện thử thách, worker KHÔNG tự giải — dừng hàng, báo `WAITING_HUMAN` cho Toàn xử lý qua noVNC.
8. Khu vực VN: "Khu vực của bạn yêu cầu phải có hình mờ có thể nhìn thấy" (gói Pro không tắt được).

**Chưa thử:** khung "Kết thúc"; tải tệp thật về máy (một tệp cho cả cảnh đã kéo dài hay không — worker P3 kiểm trên .63); số thành phần tối đa; tăng độ phân giải 1080p/4K; đoạn kéo dài thứ hai liên tiếp.

**Kết luận P1:** cả hai kiểu đầu vào đều chạy, nhanh (< 1 phút mỗi clip 8 giây ở 360p, kéo dài ~80 giây), giữ nhân vật tốt. Giữ mặc định `FRAMES` (khung hình chính M7 đã qua kiểm, bố cục bám kịch bản); `INGREDIENTS` để so sánh trên lượt thật ở P6. Giá thực tế 2 phút video ở 360p (+720p tăng độ phân giải 2 tín dụng/cảnh): ~130–160 tín dụng → 1.000 tín dụng ≈ 6–7 video.
