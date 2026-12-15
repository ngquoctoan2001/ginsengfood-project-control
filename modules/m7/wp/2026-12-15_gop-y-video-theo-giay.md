# Duyệt video theo giây (GY-M7-003) · từ Toàn gửi chú Dũng

Ngày 15/12/2026. Trả lời góp ý GY-M7-003 (M7-QT-004, QĐ-14 đợt 1; mở rộng QĐ-89, QT-CHUNG-054, SK-16c).

## 1. Chú muốn gì

Khi duyệt video, người duyệt bấm vào đúng giây chưa ưng, ghi chú tại đó, rồi AI dựng lại đúng đoạn đó. Áp cho video Giờ Vàng và video chương trình sự kiện.

## 2. Video của mình được làm ra thế nào

Mỗi video là nhiều **cảnh** ghép lại. Mỗi cảnh là **một clip AI tạo nguyên khối** (Google Flow hoặc Muse), sau đó máy ghép các cảnh, lồng lời đọc, nhạc, chữ thành video.

Số đo thật của video thử gần nhất (SV-20261203-004, 2 phút 7 giây, 10 cảnh):

| Cảnh | Dài (giây) | Cách tạo |
|---|---|---|
| 1 | 22,0 | Flow, 1 đoạn 10 giây + kéo dài 2 lần |
| 2 | 21,4 | Flow, có kéo dài |
| 3 | 18,1 | Flow, có kéo dài |
| 4 | 2,5 | ảnh tĩnh làm chuyển động nhẹ |
| 5 | 18,5 | Flow, có kéo dài |
| 6 | 14,9 | Flow, có kéo dài |
| 7 | 9,9 | Flow, 1 đoạn |
| 8 | 2,9 | ảnh tĩnh làm chuyển động nhẹ |
| 9 | 6,1 | ảnh tĩnh làm chuyển động nhẹ |
| 10 | 11,4 | Flow, từ ảnh sản phẩm |

Cảnh ngắn nhất 2,5 giây, dài nhất 22 giây.

## 3. Vì sao không sửa đúng một giây được

- **AI tạo cả clip một lần.** Flow và Muse nhận mô tả + ảnh khung đầu rồi tạo ra nguyên clip. Không có cách bảo AI "giữ nguyên giây 1–14, chỉ vẽ lại giây 15".
- **Cảnh dài là nhiều đoạn nối nhau.** Flow tạo mỗi lần tối đa khoảng 10 giây. Cảnh dài hơn được kéo dài: đoạn sau sinh từ giây cuối của đoạn trước. Sửa một chỗ ở giữa thì mọi đoạn sau trong cảnh đó cũng phải tạo lại.
- **Công cụ sửa của Flow không sửa theo giây.** Flow có Chèn vật thể, Xoá vật thể, đổi góc máy, nhưng các công cụ này áp cho **cả clip**, Google ghi là còn thử nghiệm, chạy tốt khi vật ít chuyển động, và **không dùng được cho clip đã kéo dài** (phần lớn cảnh của mình là clip kéo dài). Máy mình cũng chưa tự động bấm các công cụ này.
- **Tạo lại thì cả cảnh khác đi.** Người, động tác, ánh sáng trong cảnh đó đều đổi, không giữ được phần đang đúng. Mỗi lần tạo lại là một lần "bốc thăm", có khi phải làm 2–3 lần mới ưng.

Kết luận: **sửa hình thì đơn vị nhỏ nhất là một cảnh** (2,5–22 giây), không phải một giây.

## 4. Cái gì sửa đúng chỗ được

Những lớp máy tự ghép lên hình thì sửa đúng chỗ được, không phải tạo lại clip:

- **Lời đọc:** đọc lại đúng câu sai (đọc sai chữ, nhấn sai).
- **Chữ trên video, câu bắt buộc, nhãn AI:** sửa đúng dòng.
- **Nhạc nền:** đổi bài hoặc chỉnh to nhỏ.
- **Cắt bớt:** cắt bớt đầu hoặc cuối cảnh khi thừa, miễn khớp với lời đọc.

## 5. Đề xuất cách làm

Giữ thao tác chú muốn, chỉ đổi cách máy hiểu:

1. Người duyệt **bấm vào giây** chưa ưng và **ghi chú**, như chú nói.
2. Máy **tự quy về cảnh chứa giây đó**, tô cả vùng cảnh trên thanh thời gian và ghi rõ, ví dụ "Cảnh 3 · 0:43–1:01", kèm câu lời đọc đang nói ở giây đó.
3. Người duyệt chọn **loại sửa**:
   - **Hình** (người, đồ vật, bối cảnh, động tác): làm lại **cả cảnh**, ghi chú thành lời dặn cho AI.
   - **Lời đọc, chữ, nhạc:** sửa **đúng câu, đúng dòng** đó, không đụng hình.
4. Nhiều ghi chú rơi vào cùng một cảnh thì gộp lại, làm lại cảnh đó **một lần**.
5. Làm lại xong, máy dựng lại video, chạy tự kiểm, đưa lại duyệt. Màn duyệt cho xem **trước/sau của đúng cảnh đã sửa**.

Video chương trình sự kiện có cảnh quay thật (từ Drive) thì sửa = thay đoạn quay khác hoặc cắt bớt, cũng tính theo cảnh.

## 6. Chi phí mỗi lần sửa (số đo thật)

| Việc | Tốn |
|---|---|
| Làm lại một cảnh Flow | 12–23 tín dụng Flow tùy độ dài (cảnh ảnh động: 0), khoảng 3–5 phút |
| Dựng lại cả video sau khi sửa | khoảng 3 phút |
| Kiểm tiếng + tự kiểm | khoảng 7 phút |
| Sửa lời đọc, chữ, nhạc | không tốn tín dụng Flow, chỉ dựng lại + kiểm |

## 7. Phần kỹ thuật cho AI máy chú

Đối chiếu nhánh `main` M7 trên .66 (commit `2e1aca9`, 14/12):

- **Đã có:** làm lại một bước của lượt kèm lời dặn (EP-246: bước `VISUAL`, `KEYFRAME`, `IMAGE_PROMPT`, lời dặn tối đa 2.000 ký tự, qua guard; hiện chỉ cho lượt đang tạm dừng) và làm lại lượt từ một bước (EP-083). Hai đường này đã dùng khi chạy thử để làm lại riêng một cảnh.
- **Chưa có:**
  - Màn duyệt video chỉ lưu người duyệt đã xem tới đâu (`viewed_ranges` trong `src/Ginsengfood.M7.Api/Review/ReviewDtos.cs`), chưa lưu ghi chú gắn mốc thời gian.
  - Bảng tra giây → cảnh và giây → câu lời đọc. Lấy từ timeline của bước `RENDER` (mỗi cảnh có điểm bắt đầu, độ dài; mỗi câu có mốc thời gian).
  - Nút "làm lại cảnh theo ghi chú" cho video đang chờ duyệt: tạo lượt làm lại từ bước `VISUAL` của đúng cảnh đó, ghi chú thành lời dặn, các cảnh khác giữ nguyên, rồi dựng lại và tự kiểm.
  - Sửa lời đọc, chữ theo câu: chạy lại bước lời đọc của đúng câu, rồi dựng lại.

Xong khi: người duyệt bấm một giây, thấy đúng cảnh và câu tương ứng; gửi ghi chú loại "hình" thì chỉ cảnh đó được tạo lại, các cảnh khác giữ nguyên mã băm clip; video mới qua tự kiểm và quay lại hàng duyệt.

Nguồn về công cụ Flow: [Edit videos & build scenes in Flow](https://support.google.com/flow/answer/16935718), [Introducing Veo 3.1 and advanced capabilities in Flow](https://blog.google/technology/ai/veo-updates-flow/).
