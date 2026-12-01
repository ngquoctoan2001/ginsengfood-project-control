# Gửi Phúc 30/11 — sửa CI repo bán hàng (kèm tin, D-m34-143)

## Tin (Toàn ĐÃ GỬI 30/11 10:5x)

Phúc ơi, từ giờ tụi anh không chạy CI trên GitLab nữa nha, chỉ mình em chạy thôi. Em sửa file CI giùm anh: ai đẩy code lên dev hay toandeptrai thì không tự chạy pipeline nữa, chỉ chạy khi em bấm tay. Em tự chạy kiểm, dựng ảnh rồi đẩy lên kho như em vẫn làm khi lên .99.

Sáng nay anh đẩy một lần mà nó chạy hai pipeline, mỗi cái hơn 1 tiếng trên máy .63, còn GitLab báo hết phút máy nên khâu dựng ảnh đỏ luôn. Em cho khâu dựng ảnh chạy trên máy mình nghen. Nhớ sửa luôn bài test kiểm file CI cho khớp. Chi tiết anh để trong file.

## Cập nhật 30/11 14:5x (D-m34-144)

Phúc mới tắt tự chạy ở `toandeptrai` (`342adc7dc`), đẩy `dev` vẫn chạy ⇒ Toàn "tắt đi": m34 huỷ pipeline #3130660225 + #3130715790 và sửa `workflow.rules` chỉ còn `web` + `schedule` (`b26bbcc16`, test khuôn 35/35). Việc 1, 2 bên dưới coi như xong ở mức workflow; Phúc còn: dọn rule push/MR thừa trong nhóm luật job (tuỳ), 3 ca đỏ.

Tin nháp gửi Phúc (chưa gửi):

> Phúc ơi, anh tắt luôn CI tự chạy khi đẩy dev với khi có MR rồi nha, giờ pipeline chỉ chạy khi em bấm tay thôi. Lên .99 thì em bấm chạy tay dựng ảnh như cũ nghen. Mấy luật đẩy dev còn sót trong file CI giờ không còn tác dụng, em rảnh thì dọn, với sửa 3 ca test đỏ hồi sáng giùm anh. Chi tiết anh để trong file.

## Chi tiết kỹ thuật (gửi kèm)

**Quyết định:** D-m34-143 (Toàn 30/11): CI repo `ginsengfood-business-platform` chỉ Phúc chạy (bấm tay), dựng ảnh và đẩy lên kho. Toàn/m34 vẫn đẩy GitLab `dev` và `toandeptrai` như cũ (D-m34-117), nhưng lần đẩy đó không được tự chạy pipeline.

**Hiện trạng `.gitlab-ci.yml` (dev `34c192fb7`):**
- `workflow.rules` (≈ dòng 34–38) cho chạy khi: merge request vào `dev`/`master`; **đẩy lên `dev` hoặc `toandeptrai`**; bấm tay (`web`); lịch (`schedule`).
- Các nhóm luật job (`m34_rules_khuon`, `m34_rules_cong`, `m34_rules_dung_anh`, ≈ dòng 60–106) cũng có nhánh `push` cho `dev|toandeptrai`.
- `build-images` (≈ dòng 163) chạy `docker:27` + `docker:27-dind` trên máy chạy chung của GitLab (không có `tags`) ⇒ 30/11 đỏ "No more compute minutes available" (job #18472699556).
- Một lần đẩy 09:21 ⇒ 2 pipeline (#3130118345 nhánh `dev`, #3130118484 nhánh `toandeptrai`), mỗi cái ~1 giờ 15 trên runner `m34-lan-ci` (máy .63). Ngày 28/11 m34 đẩy ~10 lần ⇒ ~20 pipeline.

**Nguồn gốc (lịch sử git):** `.gitlab-ci.yml` do Phúc tạo và sửa (7 commit 19–21/11, M3-203, M3-206). Luật "đẩy `toandeptrai` thì chạy" có từ workflow GitHub cũ `m34-images.yml` do Toàn/m34 lập 05/11 (`fcb3bcd9e`, D-m34-035/m34.54 A: nhánh Toàn có ảnh trước khi gộp dev qua PR); Phúc giữ lại khi chuyển sang GitLab. Từ 26/11 Toàn gộp thẳng `dev` (D-m34-116/117) nên luật này không cần nữa. Cổng kiểm nặng (~1 giờ 15 trên .63) là Phúc thêm 20–21/11 (M3-206).

**Việc Phúc sửa:**
1. `workflow.rules`: bỏ nhánh `push` cho `dev|toandeptrai` (và bỏ `merge_request_event` nếu Phúc không dùng MR); giữ `web` để Phúc bấm tay. `schedule`: chỉ giữ nếu Phúc muốn chạy đêm (D-lead-064 cho phép), không thì bỏ.
2. Các nhóm luật job: bỏ nhánh `push`, để job chỉ chạy khi `web` (và `schedule` nếu giữ).
3. `build-images`, `quet-images`: chạy trên runner riêng của mình (gắn `tags` của máy .63 hoặc máy Phúc chọn) thay máy chạy chung GitLab đã hết phút; hoặc dựng ảnh trên .63 bằng lệnh tay rồi đẩy lên kho (cách M8 đang làm, D-m8-150).
4. `deploy-99`: giữ bấm tay như hiện nay.
5. Sửa `deploy/m34/tests/test_khuon.py` (lớp `PipelineTest` giữ các bất biến của tệp CI) cho khớp luật mới; chạy `python -m unittest discover -s deploy/m34/tests -p "test_khuon.py"` trước khi đẩy.

**Đỏ hiện có khi Phúc chạy `backend-fast [platform]` (20.547 ca, 4 đỏ, pipeline #3130118345):**
- `ModuleBoundaryArchitectureTest` — test `OrderIvrDispatchRuleOpenApiContractTest` (M3-023) dùng cấu hình module IVR: **của Toàn/m34**, m34 sửa.
- `StagingDataNoProductionLeakBootTesterTest` ×2 — câu báo khởi động đổi ("seed.sample.enabled … đang bật nhưng profile prod …"), test còn chờ chữ "chỉ được bật trên máy thử": Phúc/Tài.
- `AdminProgram247RecordOpenApiContractTest.snapshotEqualsTheRuntimeSlice` — ảnh chụp API chương trình 24/7 lệch bản chạy: Phúc.
