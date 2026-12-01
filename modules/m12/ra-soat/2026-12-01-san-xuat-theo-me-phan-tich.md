# Sản xuất theo mẻ — phân tích bộ phiếu chú Dũng và M12 (01/12/2026)

Nguồn: tệp chú gửi chiều 30/11 (~17h, sau commit nhánh lần 5) "Bộ phiếu mẫu vận hành M1–M2 - Theo mẻ sản xuất.xlsx" (48 sheet: 32 phiếu FRM +
8 mẫu bổ sung + danh mục thiết bị/SKU/NL/bao bì + CHỐT PILOT + BOM NGUỒN + TÍNH NGUYÊN LIỆU/BAO BÌ); mã M12 `origin/main` = `dc670ab5f`.
Chỉ phân tích, CHƯA sửa mã. Lệnh Toàn 01/12: "phân tích, giải thích và đánh giá trước khi sửa code".

## 1. Câu hỏi của Toàn: sản xuất theo mẻ thì kiểm soát số hộp nhập kho thế nào?

Không cần biết trước số hộp mới kiểm soát được. Số hộp nhập kho là **số đếm thật ở cuối**, nhưng bị **khoá bởi một chuỗi cân đối** từ đầu vào tới đầu ra
của chính mẻ đó — muốn nhập sai (thừa hay thiếu) thì phải làm lệch đồng thời nhiều số độc lập, nên lộ ra ngay:

| Bước | Số biết chắc | Kiểm cái gì |
|---|---|---|
| 1. Cấp nguyên liệu (FRM-12/13/14) | kg gạo + từng nguyên liệu theo định mức × kg gạo/mẻ, có cân | đầu vào của mẻ |
| 2. Công đoạn (sơ chế, chế biến, cấp đông, sấy — FRM-16/28/29) | khối lượng vào/ra từng công đoạn, hao hụt | thất thoát giữa chừng; khối lượng sau sấy |
| 3. Đóng gói cấp 1 (FRM-18) | gói vào / đạt / loại; mỗi gói có khối lượng chuẩn | gói đạt × g/gói ≈ khối lượng sau sấy |
| 4. Đóng hộp cấp 2 (FRM-19) | hộp nguyên đạt; gói lẻ còn dư → khu lưu mẫu | **gói đạt = hộp × gói/hộp + gói lẻ lưu mẫu + gói mẫu QC + gói huỷ** |
| 5. In QR/tem hộp | số tem in = hộp + in lỗi (hệ thống in đếm độc lập) | hộp không có tem thì không có hộp |
| 6. Đóng thùng cấp 3 (FRM-30) | thùng đạt, hộp dư | thùng × hộp/thùng + hộp dư = hộp |
| 7. Bao bì (QTM) | màng/hộp/thùng thực cấp − hoàn trả = tiêu hao | tiêu hao phải khớp số gói/hộp/thùng làm ra (kiểm chéo mạnh nhất) |
| 8. QC + phát hành (FRM-20/21) | số hộp đủ điều kiện | chỉ hộp được phát hành mới được nhập |
| 9. Nhập kho (FRM-22) | thủ kho đếm thực nhận | lệch với số phát hành → giải trình; thiếu vượt ngưỡng ⇒ chặn (M12 đã có) |
| 10. So sản lượng chuẩn (sau pilot) | hộp/kg gạo chuẩn ± dung sai | mẻ ra quá ít/quá nhiều ⇒ cảnh báo, điều tra |

**Trước khi chốt công thức** chưa có bước 10, nhưng bước 1–9 vẫn khoá được số trong nội bộ mẻ. Mỗi mẻ pilot cho ra một số đo "gói đạt / hộp đạt trên 1 kg gạo";
sau vài mẻ (ví dụ 3–5) lấy trung bình và khoảng dao động ⇒ ghi vào **CHỐT PILOT** (kg gạo chuẩn/tối thiểu/tối đa, gói đạt, hộp đạt, gói/hộp, hộp/thùng,
số hồ sơ duyệt). Từ đó mỗi mẻ sản xuất thật có con số kỳ vọng để so.

Tóm lại: kế hoạch đi theo **mẻ** (đầu vào), kho đi theo **hộp** (đầu ra thật); cầu nối giữa hai bên là **sản lượng chuẩn sau pilot** + **quyết toán mẻ**.

## 2. Thiết kế của chú trong tệp (theo mẻ)

- KHSX (FRM-01): SKU, **loại mẻ** (Pilot/…), **số mẻ**, **kg gạo/mẻ**, tổng kg gạo; "nhu cầu giao hàng đưa vào tài liệu tham chiếu".
- BNCSX (FRM-02): xếp lịch từng mẻ (STT mẻ, kg gạo, ngày, ca, mã lệnh/mẻ) — "tách lệnh theo mẻ".
- CTSX (FRM-03): chốt phiên bản công thức + kg gạo/mẻ; định mức = kg gạo × định mức trên 1 kg gạo (TÍNH NGUYÊN LIỆU).
- MRP (FRM-04): cần theo mẻ × số mẻ, so tồn khả dụng/hàng về/tồn an toàn/đã phân bổ.
- LSX (FRM-11): **một lệnh một mẻ**, chụp bản tính lúc phát lệnh.
- TÍNH BAO BÌ: bao bì phụ thuộc **sản lượng chuẩn đã duyệt ở CHỐT PILOT**; mẻ pilot cấp vật tư thử theo đề nghị; mẻ sản xuất chỉ tính khi kg gạo nằm trong khoảng duyệt.
- DG1/DG2/DG3, QCTP, PHLO, NKTP: đếm theo từng cấp như bảng mục 1; NKTP "chỉ ghi số hộp nguyên được phát hành và thực nhận".
- QTM (mẫu bổ sung): quyết toán mẻ — thực cấp / hoàn trả / tiêu hao / phế phẩm, sản lượng đạt từng cấp, chênh định mức + giải trình, xác nhận SX/kho/kế toán, gói lẻ lưu mẫu, đối chiếu số hộp nhập kho.
- CHỐT PILOT: 19 SKU đều "CHỜ PILOT".

## 3. M12 hiện tại — khớp và lệch

| Chỗ | M12 (`dc670ab5f`) | So với chú | Đánh giá |
|---|---|---|---|
| Lệnh sản xuất | mỗi lệnh = 1 mẻ (`planned_batches = 1`, DATA-ASSUMP-007) | khớp "một lệnh một mẻ" | ổn |
| Công thức | G1 19 SKU dạng `PILOT_PERCENT_BASED`: nguyên liệu neo (gạo) nhập kg, còn lại theo % (`OpProductionOrder` anchor; `OpFormulaResolution.AnchorRiceQuantity`) | khớp "kg gạo/mẻ × định mức" | ổn |
| Định mức cố định cũ | `quantity_per_batch_400` — "1 batch = 400 đơn vị" là giả định tạm (CONFLICT-10, 27/04) | chú bỏ hẳn ý "theo hộp" | **lệch tài liệu**: phải ghi rõ công thức chốt sau pilot dùng "định mức trên 1 kg gạo", bỏ ý 400 |
| Kế hoạch/nhu cầu (FRM-01/02) | `OpProductionDemand`: `RequiredQuantity`, tồn, thiếu **theo đơn vị SKU (hộp)**; nhu cầu tự sinh từ đơn M3 (`ProcessOrderEventInboxService`) và cảnh báo tồn thành phẩm (`FinishedGoodsStockAlertDemandBridge`, tồn tối thiểu B3) | chú lập theo **loại mẻ + số mẻ + kg gạo/mẻ**, hộp chỉ tham chiếu | **LỆCH CHÍNH** |
| MRP (FRM-04) | một nhu cầu → một resolution → một đợt MRP theo kg gạo neo | chú: cần/mẻ × **số mẻ** | thiếu hệ số số mẻ (hoặc phải tạo N nhu cầu) |
| Bao bì cần | lệnh tạo nhu cầu bao bì riêng (`CreatePackagingRequirement`), chưa thấy suy từ sản lượng chuẩn | chú: theo gói/hộp đạt chuẩn của CHỐT PILOT, làm tròn thùng | **thiếu** (cần đối chiếu lại khi làm) |
| Sản lượng chuẩn sau pilot | **không có**; bộ "yield policy" Y-01 đã xoá 19/08 vì "mỗi lần sản xuất là 1 mẻ" (bảng chưa từng có dòng) | chú cần CHỐT PILOT | **THIẾU — đây là chỗ để kiểm soát số hộp** |
| Hồ sơ cỡ mẻ | `RefSkuManufacturingProfile`: cỡ mẻ chuẩn/min/max | có kg gạo chuẩn/min/max | dùng lại được làm nền cho CHỐT PILOT (thêm gói/hộp đạt chuẩn, dung sai, hồ sơ duyệt) |
| Gói lẻ lưu mẫu | **không có** (0 chỗ backend) | DG2 + QTM theo dõi theo mẻ | thiếu |
| Quyết toán mẻ (QTM) | chưa thấy khối thực cấp/hoàn trả/tiêu hao + đầu ra từng cấp + giải trình chênh | có mẫu QTM | thiếu |
| Nhập kho TP (FRM-22) | so số phát hành; thiếu vượt ngưỡng ⇒ `REVIEW_REQUIRED`, chặn ghi đủ (OD-FRM22-VARIANCE QĐ-B) | khớp | ổn |
| Đếm theo cấp đóng gói | có lệnh đóng gói theo cấp (`OpPackagingJob` planned/completed) | cần thêm quan hệ gói→hộp→thùng + gói lẻ | cần đối chiếu chi tiết khi làm |
| Phiếu thiết bị (KTTB, VE-SINH, BD-SC) | nhánh chú lần 5 (rà VÀNG, [bản rà](2026-12-01-chudung-m12-lan5.md)) | Toàn: BD-SC "có lẽ oke" | gộp sau khi sửa 4 chỗ đỏ |

## 4. Đề xuất (brainstorm) — theo thứ tự đáng làm

1. **CHỐT PILOT / sản lượng chuẩn** (nền cho mọi thứ khác): theo SKU × phiên bản công thức — kg gạo chuẩn/tối thiểu/tối đa, gói đạt chuẩn, hộp đạt chuẩn
   (suy ra gói/kg, hộp/kg), gói/hộp, hộp/thùng, dung sai % (vd ±5), số hồ sơ duyệt, người duyệt, trạng thái (CHỜ PILOT / ĐÃ DUYỆT). Mở rộng từ
   `RefSkuManufacturingProfile` + trade item (gói/hộp, hộp/thùng đã có ở trade item). Chỉ R&D/QA + chú duyệt. Mức: Thường (không tiền/không quyền mới… trừ quyền duyệt) — 1–1,5 ngày.
2. **Kế hoạch theo mẻ (FRM-01/02)**: phiếu nhập SKU, loại mẻ (Pilot/Sản xuất), số mẻ, kg gạo/mẻ (mẻ sản xuất phải nằm trong khoảng CHỐT PILOT), ngày/ca từng mẻ;
   nhu cầu hộp (đơn M3, tồn tối thiểu) hiện thành **gợi ý**: "thiếu X hộp ≈ Y mẻ" (khi đã có sản lượng chuẩn) — không còn là số chính. Bảng `OpProductionDemand`
   giữ được, thêm phần kế hoạch mẻ; FRM-02 sinh N lệnh (một lệnh một mẻ). Mức: Thường — 1–2 ngày (đụng phiếu FRM-01/02, MRP, catalog UAT).
3. **MRP nhân số mẻ** (FRM-04): nhu cầu NL = định mức theo kg gạo × kg gạo/mẻ × số mẻ; bao bì = gói/hộp/thùng đạt chuẩn × số mẻ (mẻ pilot: theo đề nghị, không tự tính). Mức: Thường — 0,5–1 ngày.
4. **Quyết toán mẻ (QTM) + gói lẻ lưu mẫu**: khối cuối mẻ ghi thực cấp/hoàn trả/tiêu hao NL + bao bì, đầu ra từng cấp, công thức cân đối gói = hộp × gói/hộp + gói lẻ
   lưu mẫu + mẫu QC + huỷ; so sản lượng chuẩn ± dung sai ⇒ lệch phải giải trình (chặn đóng mẻ / chặn phát hành cho tới khi có giải trình — chọn ở câu hỏi).
   Gói lẻ lưu mẫu: số gói, vị trí, người nhận, theo mã mẻ. Mức: Thường (có thể chạm phát hành ⇒ cẩn thận) — 1,5–2 ngày.
5. **Tài liệu**: thay CONFLICT-10/DATA-ASSUMP-007 bằng luật chú "kế hoạch theo mẻ, kho theo hộp, cầu nối = sản lượng chuẩn sau pilot"; hồ sơ quyết định mới; HDSD + catalog UAT các phiếu FRM-01/02/04/19/22 + QTM.
6. Phiếu công đoạn: kiểm M12 có ghi khối lượng vào/ra mỗi công đoạn (sơ chế → sấy) để cân đối bước 2–3 chưa; thiếu thì thêm trường khối lượng ra.

## 5. Câu cần Toàn/chú quyết (đề xuất kèm)

- **m12.267** Kế hoạch FRM-01/02 chuyển sang theo mẻ (loại mẻ, số mẻ, kg gạo/mẻ), nhu cầu hộp chỉ là gợi ý? A có (đề xuất, đúng ý chú) · B giữ nhu cầu hộp, thêm trường mẻ.
- **m12.268** Thêm CHỐT PILOT/sản lượng chuẩn (mục 4.1) làm chuẩn so mỗi mẻ? A có (đề xuất) · B chưa, chỉ ghi số thực.
- **m12.269** Mẻ lệch sản lượng chuẩn quá dung sai thì: A chặn phát hành tới khi có giải trình được duyệt (đề xuất) · B chỉ cảnh báo · dung sai mặc định bao nhiêu % (đề xuất ±5%, chú chốt).
- **m12.270** Thứ tự làm: A gộp nhánh chú lần 5 (phiếu thiết bị) trước rồi làm 4.1 → 4.2 → 4.3 → 4.4 (đề xuất) · B làm theo mẻ trước, nhánh thiết bị sau.

## 6. Chưa kiểm
- Cách MRP hiện tính bao bì chi tiết; phiếu công đoạn đã có khối lượng vào/ra chưa; quan hệ gói→hộp→thùng trong lệnh đóng gói (đọc khi làm 4.3/4.4/4.6).
- Các phiếu còn lại trong tệp (NKNL, NKBB, YCMNL, YCTH, YCMBB, KSMUA, NHANSU, YCHUY, GHIGIAM, MISA, BCHUNG, SMOKE, NKTĐ, M2-MB, TX-2C, THU-HOI, CLY) chưa đối chiếu từng ô — không liên quan trực tiếp câu "theo mẻ".
