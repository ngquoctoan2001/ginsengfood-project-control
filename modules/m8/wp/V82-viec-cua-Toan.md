# V82 · Việc Toàn làm để chạy thật nhiều nhà mạng

Cập nhật 16/12. Phiên m8 đã làm phần code M8, bộ cài .64, màn M3 (phiên m34), push M8 lên .66 (`4b55fa43`) và deploy lên .99 (16/12 08:48, bước 0 xong). Tệp này chỉ còn những việc cần Toàn, chú hoặc người khác.
Công tắc chia tuyến `Ivr:Telephony:CarrierRouting:Enabled` vẫn tắt trên .99: M8 vẫn gọi qua trunk MobiFone cũ cho tới khi xong bước 6.

| # | Việc | Ai | Bắt đầu khi | Xong khi |
|---|---|---|---|---|
| 1 | Trình chú luật chọn nhà mạng (`docs/quy-tac/chon-nha-mang.md` trên main ivr) | Toàn gửi tin bên dưới | ngay | chú duyệt, tệp ghi "Chú duyệt dd/mm" |
| 0 | ~~Đăng nhập kho image .66 cho thư mục M8 trên .99~~ **Xong 16/12**: hôm 07/12 token `may-99-m8-pull` chỉ được đăng nhập vào thư mục nhà `ssv`, sót `/data/ginsengfood-ivr/.docker`. Phiên m8 đăng nhập bằng token đó (chuyển thẳng .66 → .99, không in), chạy lại job deploy của pipeline 135; .99 chạy `4b55fa43`, khoá nhà mạng đã tạo. Từ giờ máy Toàn, AI máy chú qua GitLab và lượt 18:00/03:00 đều deploy được | phiên m8 | xong | .99 chạy `4b55fa43`, lối xuất cho .64 trả 200 khi có mã |
| 2 | ~~Màn "Nhà mạng" M3 lên .99~~ **Xong 16/12 11:28**: M3 `d32811384` lên .99 (deploy tay theo lời Toàn ở phiên m34), có quyền `IVR.CARRIER.EDIT/APPROVE` (V521), `/admin/ivr/carriers` trả 200. 16/12 chiều m34 thử phần chỉ đọc bằng toan.it (đủ `IVR.CARRIER.EDIT/APPROVE`): 6 thẻ tải đủ, tra đầu số đúng (090 MobiFone, 091 VinaPhone, 099 Gmobile, 010 chưa rõ mạng), thử số giả đi đúng tuyến MobiFone nội/liên mạng, giá «Chưa có giá» và so phương án 0 đ vì chưa có bảng giá, 22 lời gọi `carrier*` đều 200, số thử không lọt log. Còn: thử thao tác ghi (tuyến, kết nối, giá, đề nghị, duyệt) sau khi chú duyệt luật chọn nhà mạng (bước 4, D-m34-187) | phiên m34 | xong | thấy màn trong Quản trị IVR trên .99 |
| 3 | Lưu khoá nhà mạng vào sổ khoá | Toàn chạy `lay-khoa.ps1` (phiên m8 đã thêm hai mục `du-lieu/api/nha-mang/khoa`, `token-xuat`, chạy thử `-ThuTen` thấy đủ) | ngay | tệp KHOA mới có hai mục nhà mạng của M8 |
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

## Gửi máy chú: bước deploy tự cập nhật compose

`compose.yml` và `trien-khai.sh` trên .99 là bản chép tay. Job `deploy_m8_99` chỉ chạy bản đang nằm trên .99, không lấy theo commit. Ngày 16/12, phiên m8 đã chép bằng tay bản `4b55fa43`, bản cũ lưu ở `*.bak-103d1e7`.
Đề xuất cho AI máy chú, vì đây là phần sửa CI và thuộc máy chú theo D-lead-116: trước bước kéo image, job deploy gửi `deploy/m8/compose.yml` và `trien-khai.sh` của đúng commit sang .99. Khoá deploy có `command=` nên cần thêm một lệnh nhận tệp, hoặc để `trien-khai.sh` tự lấy hai tệp đó từ .66 theo SHA. Xong khi: đổi compose trên main, deploy là .99 có bản mới, không cần chép tay.
