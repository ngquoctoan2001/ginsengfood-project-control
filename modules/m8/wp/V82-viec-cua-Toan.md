# V82 · Việc Toàn làm để chạy thật nhiều nhà mạng

Cập nhật 15/12. Phiên m8 đã làm phần code M8, bộ cài .64, màn M3 (phiên m34), push M8 lên .66 (`4b55fa43`); deploy .99 chờ bước 0. Tệp này chỉ còn những việc cần Toàn, chú hoặc người khác.
Công tắc chia tuyến `Ivr:Telephony:CarrierRouting:Enabled` vẫn tắt trên .99: M8 vẫn gọi qua trunk MobiFone cũ cho tới khi xong bước 6.

| # | Việc | Ai | Bắt đầu khi | Xong khi |
|---|---|---|---|---|
| 1 | Trình chú luật chọn nhà mạng (`docs/quy-tac/chon-nha-mang.md` trên main ivr) | Toàn gửi tin bên dưới | ngay | chú duyệt, tệp ghi "Chú duyệt dd/mm" |
| 0 | Cấp lại deploy token chỉ đọc kho image cho .99, đăng nhập lại `docker --config /data/ginsengfood-ivr/.docker login 192.168.1.66:5050` | Toàn hoặc phiên lead | ngay | phiên m8 chạy lại deploy, .99 chạy `4b55fa43` |
| 2 | Màn "Nhà mạng" M3 lên .99 | AI máy chú qua GitLab (D-lead-134); phiên m34 nhắc | MR của m34 vào `dev` | thấy màn trong Quản trị IVR trên .99 |
| 3 | Lưu khoá nhà mạng vào sổ khoá | Toàn chạy `lay-khoa.ps1` | phiên m8 tạo khoá trên .99 xong | tệp KHOA mới có mục "M8 · khoá nhà mạng" |
| 4 | Áp bộ cài .64 mới (dạng nhiều nhà mạng), giữ MobiFone như cũ | Toàn gõ sudo trên .64 | ngay | `verify` đạt, gọi thử số nội bộ qua MobiFone đi qua |
| 5 | Nhập kết nối MobiFone lên màn, người thứ hai duyệt | Toàn nhập, Phúc duyệt (D-m8-186) | bước 2 xong | thẻ Kết nối MobiFone "Đang dùng (đã duyệt)" |
| 6 | Bật công tắc chia tuyến trên .99 | Toàn nói "bật chia tuyến", phiên m8 đổi | bước 1, 4, 5 xong | cuộc gọi thử ghi tuyến + cước trong Cước tháng |
| 7 | Viettel, VNPT: danh sách đầu số chính thức, báo giá, thông số SIP | Toàn hỏi nhà mạng | ngay | nhập đầu số, bản giá "chưa ký" lên màn, so phương án |
| 8 | Ký nhà mạng thứ hai, đấu nối | Toàn | sau khi so phương án với số đơn thật | tuyến mới qua TESTING rồi ACTIVE (README .64 mục 4) |

## Tin gửi chú (bước 1)

> Dạ chú, con viết xong luật chọn nhà mạng cho M8 rồi nha chú: khách mạng nào thì gọi bằng nhà mạng đó nếu mình có ký, chưa có thì gọi qua nhà mạng rẻ nhất chứ không bỏ cuộc gọi, bật nhà mạng mới phải hai người duyệt, mỗi cuộc lưu cước để cuối tháng so với hoá đơn.
> Chú xem duyệt giúp con hen, chú duyệt rồi con mới bật trên máy thử. Chi tiết con để trong file luật trên kho M8.

## Lệnh .64 (bước 4, Toàn gõ sudo)

Phiên m8 đã chép bộ cài bản `4b55fa43` lên `.64` vào `/opt/ivr/telephony-vm-src-4b55fa43` (thư mục của `ssv`, mã băm `vm_deploy.py` và `extensions.conf` khớp bản ghim). Rồi Toàn chạy, đọc kết quả từng lệnh trước khi chạy lệnh sau:

```
cd /opt/ivr/telephony-vm-src-4b55fa43
sudo python3 vm_deploy.py migrate-settings --settings /opt/ivr/input/settings.json
sudo python3 vm_deploy.py plan --settings /opt/ivr/input/settings.json
sudo python3 vm_deploy.py apply --settings /opt/ivr/input/settings.json
sudo python3 vm_deploy.py verify --settings /opt/ivr/input/settings.json
```

`migrate-settings` đổi khối `carrier` thành danh sách `carriers` (chỉ MobiFone, `legacy_default`), sao lưu tệp cũ cạnh tệp mới. `apply` chỉ thêm ngữ cảnh `wp06-mobifone` và đổi chú thích hai luật tường lửa; MobiFone gọi như cũ. Hỏng thì `rollback` (README bộ cài).

Kéo cấu hình từ M8 (sau bước 5): token xuất nằm ở `/data/ginsengfood-ivr/du-lieu/api/nha-mang/token-xuat` trên .99. Toàn chép sang `.64` thành `/opt/ivr/input/m8-carrier-token` mode 0600, không in ra màn hình, rồi chạy `keo-cau-hinh` như README bộ cài mục "Kéo cấu hình", đọc phần in ra, rồi `plan`, `apply`, `verify`.
