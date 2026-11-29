# Tin gửi Phúc — giữ hàng tới khi đơn có kết quả (28/11, task M3-141 + bỏ mốc 48 giờ)

Toàn tự gửi. Soạn lại 28/11/2026 16:5x theo lời Toàn: không đặt thời gian giữ hàng (D-m8-175), và Phúc tự làm phần giữ hàng tới khi có kết quả (D-m8-176).
Đối chiếu mã M3 `toandeptrai` `286b9310f` và bản đang chạy trên .99 `4e5d26aee`. Phần (c) là tệp gửi kèm.

## (a) Tin Zalo (gửi một lần, gộp cả hai việc)

```text
Phúc ơi, anh chốt vụ giữ hàng đơn COD Giờ Vàng nha.
Không cần cài thời gian giữ hàng đâu em. Đơn đi IVR thì giữ hàng tới khi có kết quả: khách bấm 1 hoặc nhân viên xác nhận thì chốt đơn, khách bấm 0 hoặc nhân viên không xác nhận thì huỷ và thả hàng. Không có chuyện hết giờ tự huỷ.
Khách không nghe máy đủ số lần thì IVR báo về M3, đơn vào hàng chờ nhân viên giống đơn 24/7. Nhân viên có sẵn 3 nút: gọi lại bằng IVR, xác nhận, không xác nhận.
Thêm một việc em làm luôn nha. Giờ M3 chỉ giữ hàng bên kho tối đa 48 tiếng tính từ lần giữ đầu, quá là kho nhả hàng, đơn đang chờ bị khoá nút xác nhận. Em bỏ mốc 48 tiếng đó cho đơn đang chờ xác nhận, cứ gia hạn giữ hàng tới khi đơn có kết quả, áp cho cả 24/7 lẫn Giờ Vàng.
Phần thanh toán online em làm vậy là ổn, bên IVR không ảnh hưởng.
Chi tiết với mấy ca test anh để trong file, xong nhắn anh nghen.
```

## (b) Nếu đã gửi tin cũ rồi thì gửi thêm đoạn này

```text
Phúc ơi, thêm một việc nữa nha. Giờ M3 chỉ giữ hàng bên kho tối đa 48 tiếng tính từ lần giữ đầu, quá là kho nhả hàng, đơn đang chờ bị khoá nút xác nhận. Em bỏ mốc 48 tiếng đó cho đơn đang chờ xác nhận, cứ gia hạn giữ hàng tới khi đơn có kết quả, áp cho cả 24/7 lẫn Giờ Vàng. Chi tiết anh để trong file, xong nhắn anh nghen.
```

## (c) Tệp kèm

```markdown
Gửi Phúc · 28/11/2026 · từ Toàn
Việc: giữ hàng tới khi đơn có kết quả, cho đơn đi tuyến IVR (task M3-141 + bỏ mốc 48 giờ).

1. Đơn COD Giờ Vàng không có thời gian giữ hàng
- Bỏ phần "admin cài thời gian giữ (mặc định 30 phút, tối đa 7 ngày)" cho đơn COD.
- Giữ hàng tới khi đơn có kết quả:
  + khách bấm 1, hoặc nhân viên bấm "Xác nhận" → đơn chốt;
  + khách bấm 0, hoặc nhân viên bấm "Không xác nhận" → huỷ đơn, thả hàng.
- Không có job hết giờ tự huỷ.

2. Khách không nghe máy → IVR CÓ báo M3
- Luật Giờ Vàng đang áp dụng trên M8 (bản 1): 2 cuộc, phút 0 và phút 2,5. Gọi đủ mà không có 1/0 thì M8 gửi kết quả cuối về M3.
- M3 (chế độ M8_RULES) đưa đơn vào "Chờ nhân viên", không tự huỷ, chỉ cảnh báo khi chờ quá
  IVR_RULES_WAITING_WARN_AFTER (mặc định 24 giờ).
- Dòng chờ nhân viên có sẵn 3 nút (IvrRecallHoldSection.tsx, M3-04/M3-05, có trong bản .99), không phụ thuộc công tắc Giờ Vàng:
  + "Gọi lại bằng IVR": M8 gọi lại từ đầu theo luật đang áp dụng; vẫn không 1/0 thì đơn quay về hàng chờ.
  + "Xác nhận" (bắt buộc lý do): chốt đơn.
  + "Không xác nhận" (bắt buộc lý do, hỏi hai bước): huỷ, hoàn tiền nếu đã trả, thả hàng.
- Kết quả M8 tới sau khi nhân viên đã quyết thì M3 bỏ qua (D-m8-144).
- Huỷ đơn đi qua OrderStateMachine như huỷ thường: OrderStateMachineImpl dòng 506 gọi invalidateAfterTransition,
  hàm này (OrderIvrLifecycleService dòng 432-443) tự thu hồi việc gọi bên M8.
  KHÔNG đổi trạng thái thẳng bằng repository/SQL, vì bỏ qua state machine thì M8 vẫn gọi tiếp.

3. Bỏ mốc 48 giờ cho đơn đang chờ xác nhận (việc mới)
- Hiện trạng:
  + OrderIvrRecallService.keepStock (≈ dòng 1266-1300), nhánh hold.m8Rules(): M3 gia hạn giữ hàng ở kho M2,
    nhưng chỉ tới stockHoldCeiling = lần giữ đầu + 48 giờ (QT-CHUNG-016, OpsCoreReservationPort.MAX_HOLD_SINCE_FIRST_HOLD).
  + Quá mốc đó thì stockLapsed → WAITING_STOCK_LOST (cảnh báo CRITICAL), nút "Xác nhận" bị khoá vì hết hàng giữ.
  + Phía kho M2 KHÔNG có trần tổng. Mỗi lượt gia hạn tối đa bằng cửa sổ của kho (mặc định 26 giờ),
    gia hạn bằng khoá mới thì không giới hạn số lần (D-m34-087). Mốc 48 giờ chỉ do M3 tự đặt.
- Cần làm: với đơn chế độ M8_RULES còn mở xác nhận (đang gọi, đang chờ nhân viên, đang gọi lại bằng IVR):
  + bỏ mốc 48 giờ;
  + gia hạn định kỳ tới now + cửa sổ giữ (allocation.max-hold) qua keepHeldUntil/extend, trước khi lượt giữ cũ hết hạn;
  + dừng gia hạn khi đơn đã chốt hoặc đã huỷ.
- Giữ nguyên:
  + Kho báo hết hàng hoặc chạm hạn mức (OUT_OF_STOCK, LIMIT_REACHED) thì xử lý như hiện nay (cảnh báo, không tự huỷ).
  + Đường cũ LEGACY_V4 và đơn không đi IVR không đổi.
- Sửa luôn chú thích QT-CHUNG-016 trong mã và tài liệu: mốc 48 giờ không áp cho đơn đang chờ xác nhận IVR/nhân viên
  (Toàn chốt 28/11, D-m8-176).
- Mức: Thường (không đụng tiền hay đăng nhập). Test lọc của em là đủ.

4. Ca em test giúp anh (trên .99 chạy giả lập được, giả lập đang mặc định "không nghe máy")
- (1) COD Giờ Vàng, khách bấm 1 → đơn chốt, hàng không bị thả.
- (2) Khách bấm 0 → huỷ, thả hàng.
- (3) Không nghe máy → "Chờ nhân viên" → không tự huỷ, hàng vẫn giữ.
- (4) Từ hàng chờ bấm "Gọi lại bằng IVR" → M8 gọi lại, không nghe → đơn quay về hàng chờ.
- (5) Từ hàng chờ bấm "Xác nhận" → chốt; bấm "Không xác nhận" → huỷ, thả hàng, M8 không gọi thêm.
- (6) Test đơn vị: đơn chờ quá 48 giờ (giả lập đồng hồ) vẫn được gia hạn, nút "Xác nhận" không bị khoá;
  đơn đã chốt hoặc đã huỷ thì không gia hạn nữa; kho báo hết hàng thì vẫn ra cảnh báo như cũ.

5. Thanh toán online
- Kiểm tồn lúc bấm Đặt hàng, đủ hàng mới nhận tiền: ổn, bên IVR không ảnh hưởng.
- Đơn online chưa trả tiền thì M3 tự dừng gọi (OrderIvrLifecycleService dòng 437).

Hạn: cùng đợt M3-141 · Lên .99: em tự lên như thường lệ · Báo lại: nhắn anh khi xong 6 ca trên.
```
