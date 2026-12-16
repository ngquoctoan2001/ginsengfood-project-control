# Tăng tốc job dựng image kho bán hàng · Thông tin cho Phúc · từ Toàn (16/12/2026)

## Vì sao làm

Lượt deploy nhanh sáng 16/12 mất khoảng 40 phút từ lúc bấm tới khi có image:

| Bước | Thời gian |
|---|---|
| Chờ chỗ trên .63 | khoảng 2 phút (có lúc 1–3 giờ khi đứng sau backend-integration) |
| kiem-tra-khuon | khoảng 8 phút |
| BE: tải thư viện Maven | 5–10 phút |
| BE: đóng gói | khoảng 6 phút |
| FE: cài gói | khoảng 3 phút |
| FE: build | khoảng 5 phút |
| Đẩy image | khoảng 1,5 phút |

Hai việc kiem-tra-khuon và build-images chạy nối nhau, trong build-images thì BE dựng xong mới tới FE. Dind mỗi job là một máy trắng, nên cache mount trong Dockerfile luôn rỗng: lần nào cũng tải lại thư viện Maven và cài lại gói FE.

## Đã đổi gì (`.gitlab-ci.yml`, `back-end/Dockerfile`, test khuôn)

- `build-images` không chờ `kiem-tra-khuon` nữa, hai job chạy song song. `deploy-99` và `deploy-99-nhanh` vẫn phải chờ cả `kiem-tra-khuon`, nên cổng deploy không đổi.
- `build-images` dựng bằng `docker buildx`, driver `docker-container`, cấu hình buildkit khai registry .66 là HTTP.
  - Cache nằm trên registry của project ở đường `cache/bp-backend:buildcache` và `cache/bp-frontend:buildcache`, chế độ `mode=max`.
  - Ghi cache hỏng thì job vẫn chạy tiếp (`ignore-error=true`).
- Image vẫn được nạp vào dind (`--load`) rồi `docker push` đúng nhãn commit 40 hex như cũ, nên digest và tệp `m34-images.json` không đổi.
- BE và FE dựng song song; log của từng image in ra sau khi cả hai xong.
- `docker login` chuyển lên trước bước dựng, vì buildx cần đăng nhập để đọc và ghi cache.
- `back-end/Dockerfile` bỏ cache mount `/root/.m2`. Thư viện Maven nằm luôn trong tầng `dependency:go-offline` để cache trên registry giữ được. Tầng này chỉ đổi khi `pom.xml`, `.mvn/` hoặc `mvnw` đổi. Image chạy không đổi, vì stage build không vào image cuối.
- Không đổi khoá CD, biến bí mật, đường biến GitLab xuống .99 hay `trien-khai.sh`.

Test khuôn đạt 42/42 và có thêm các ca giữ bất biến mới:
- `build-images` không có `needs`;
- deploy vẫn `needs` kiem-tra-khuon;
- cache chỉ dùng nhãn `buildcache`;
- đăng nhập nằm trước bước dựng;
- Dockerfile BE không có cache mount `.m2`.

## Kỳ vọng

| Trường hợp | Thời gian |
|---|---|
| Lần đầu (cache còn trống) | gần như cũ, cộng thêm thời gian ghi cache |
| Các lần sau, khi `pom.xml` và lockfile không đổi | build-images khoảng 8–10 phút (BE và FE song song, không tải lại thư viện) |
| Cả đường nhanh (kiem-tra-khuon song song) | khoảng 12–15 phút tới lúc có image |

## Cần để ý

- **RAM.** BE (Maven) và FE (Next.js, heap 4 GB) giờ dựng cùng lúc trong một job (trần 8 GB trên bp-ci-66). Nếu thấy OOM hoặc job bị kill, cách lùi nhanh là trả hai dòng `m34_build … &` về chạy lần lượt.
- **Dung lượng registry.** Cache mode=max có giữ tầng thư viện. Mỗi image chỉ có một nhãn cache, bị ghi đè mỗi lần dựng.
- **Lùi hẳn.** Revert commit thay đổi này trên dev.
