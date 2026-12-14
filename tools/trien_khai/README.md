# Kiểm tra và đưa bản lên máy thử

## Đọc bản đang chạy từ ổ chung

Người xem mở `KẾT QUẢ KIỂM TRA HỆ THỐNG/BẢN ĐANG CHẠY/phien-ban.json` trên ổ chung và xem giờ đo `observed_at`. Tên tệp giữ nguyên. Cách đọc bằng Python trên máy quản lý có ổ Y

```powershell
python -IB tools/trien_khai/phien_ban.py --doc-tu
```

Nếu tên ổ khác, truyền đường dẫn đến tệp JSON sau `--doc-tu`. Lệnh đọc chỉ dùng tệp, không gọi SSH hoặc Git. Mặc định từ chối mốc quá 15 phút hoặc ở tương lai. Dùng `--toi-da-phut` khi muốn đối chiếu một lần đo cũ hơn. Khi ổ chung lỗi hoặc dữ liệu quá hạn, cần đo lại trước khi xác nhận phiên bản hiện tại.

`revision` là thẻ ảnh ở từng dịch vụ. Trường `commit` của M7 là mã đầy đủ khi thẻ ngắn khớp duy nhất một commit trong Git cục bộ. `consistent` nghĩa là đủ thành phần, cùng thẻ và đang chạy. Người kiểm vẫn cần thử nghiệp vụ. Nguồn thông tin là thẻ ảnh, chưa có chứng thực nội dung ảnh do bên khác phát hành.

Máy Toàn đo lại qua SSH bằng `python -IB tools/trien_khai/phien_ban.py --o-chung`. Bỏ `--o-chung` nếu chỉ muốn đo và in ra. Lịch 18 giờ và 3 giờ dùng thêm `--luot 18` hoặc `--luot 03` và từng dòng `--ket-qua` của lệnh triển khai. Mỗi lượt ghi một tệp riêng. Kết quả thiếu để trống. Không suy ra lượt thành công từ việc ứng dụng cũ đang chạy.

## Kiểm một bản chưa đẩy lên main

Theo D-lead-113 và D-lead-114, M1–M2, M8 và M7 giữ một nhánh `main` trên máy Toàn. Không tạo nhánh tích hợp. Trao đổi trước với phiên module về người đang dùng máy, SHA đã kiểm và phạm vi còn thiếu. Phúc giữ M3/M4/M9 trên .99. M7 dùng [lệnh riêng trên .63](m7_63/README.md). Giữ hai lịch 18:00 và 03:00.

`ban_thu.py` nhận hai mã Git đầy đủ cho một thành phần. SHA nền phải đúng `origin/main` và đầu `main` trên .66. SHA thử phải chứa nền và nằm trên lịch sử `main` nội bộ, chưa có trên `main` của .66. Dùng SHA đã được duyệt phạm vi thử. Dừng khi mốc thay đổi. Không lấy thay đổi chưa commit, không tự ghép MR hoặc chạy mã tải từ nhánh của người gửi. Mỗi lần chỉ thử một bản đã tích hợp sẵn. Đề nghị từ MR chưa ở lịch sử đó vẫn cần người phụ trách rà và thống nhất đường tiếp nhận.

```powershell
# Chạy từ Project Control. Thay $nen và $ban bằng hai mã 40 ký tự đã đối chiếu.
python -IB tools/trien_khai/ban_thu.py m12 $nen $ban
python -IB tools/trien_khai/ban_thu.py m12 $nen $ban --dung
python -IB tools/trien_khai/ban_thu.py m8 $nenM8 $banM8 --dung
```

1. Mặc định chỉ đối chiếu Git, đọc các blob cần cho Docker và tính kích thước trong bộ nhớ. Công cụ giới hạn M12 ở mã giao diện quản trị và M8 ở mã C# của API cùng thư viện liên quan. Nếu đổi công thức dựng ảnh, cấu hình, gói hoặc có migration thì rà riêng trước khi thử. Không dùng bước này để thay CI của cả kho.
2. `--dung` dùng Docker Desktop trên máy Toàn. Bước dựng có thể tải phụ thuộc. Khi chạy thử, container không có mạng ngoài, cổng công bố, ổ gắn từ máy chủ hay thông tin đăng nhập thật. M12 kiểm `GET /login` với API trỏ miền .invalid. M8 chạy MOCK, chặn gọi thật, dùng hai giá trị giả dùng một lần và kiểm `GET /health/live`. Giữ ảnh cục bộ để đối chiếu. Kết quả chỉ xác nhận khởi động.
3. **Chỉ khi Toàn đồng ý deploy riêng đúng bản** và đã qua kiểm độc lập, dùng `--thu-99` thay `--dung`. Giữ khoá điều phối module khi chạy. Lệnh dựng, kiểm cục bộ, đối chiếu lại .66 rồi truyền ảnh theo ID qua SSH tới .99. Máy đích kiểm ID, nhãn SHA và cây Git. Tên `yc005-m12` và `yc005-m8` tách khỏi dịch vụ chung. Không mở cổng, không chạy migration, không đổi cờ hay dùng DB chung. Chỉ dừng đúng ID do lệnh vừa tạo. Nếu ảnh đã tồn tại trước lượt thử thì giữ nguyên.
4. Đo lại bản chung trước và sau bằng `phien_ban.py --o-chung`. Ghi kết quả kiểm, SHA nền, SHA thử, cây, ID ảnh và giờ đo vào biên nhận. Nếu đứt kết nối, đối chiếu ID trước khi dọn và kiểm tra lại với phiên đang dùng máy. Không xoá theo tên hoặc dọn toàn máy.
5. Để người duyệt dùng giao diện, còn cần nơi xem cách ly cùng dữ liệu mẫu và quyền truy cập được duyệt. Kiểm HTTP trong container chưa đủ để nghiệm thu bước xem trước của A3. Không đánh dấu xong phiếu chỉ vì lệnh chạy thành công.

## Sau khi gộp

`sau_gop.py` dành cho tài khoản Windows quản lý có kết nối SSH đã xác minh tới `gf66`. Công cụ không gộp, đẩy mã, đổi cờ hay lưu mã truy cập. Mặc định kiểm người duyệt theo diện rủi ro cao. Chỉ dùng `--thuong` cho thay đổi đã phân loại thường. Khi thay tài khoản tự động phải đối chiếu lại ID trong công cụ với máy chủ.

```powershell
python -IB tools/trien_khai/sau_gop.py m12 $mr $shaNguonDaKiem $shaSauGop
python -IB tools/trien_khai/sau_gop.py m8 $mr $shaNguonDaKiem $shaSauGop --tiep $pipeline
```

Cả hai lệnh trên chỉ đọc. Yêu cầu SHA đầy đủ. Tham số `--thuc-hien` tạo pipeline hoặc tiếp tục lượt đã chọn, kiểm các bước bắt buộc rồi mới bấm triển khai. Khi mất kết nối, đọc lại pipeline cùng SHA để tránh tạo hai lượt. Đối chiếu lại ảnh thực tế sau khi job thành công.

**Điều kiện còn thiếu ngày 14/12** · Chưa mở chế độ tự chạy. Cần xác nhận hai lớp chặn đẩy trực tiếp ở máy quản lý, xác thực bằng dữ liệu phía máy chủ thay vì tin biến CI do bên gọi đặt, và thử một lượt thật có biên nhận. M7 cần runner riêng trên .66 và lệnh giới hạn trên .63 với lệnh giới hạn. Lịch cũ vẫn giữ trong giai đoạn chuyển tiếp.

## Kiểm cục bộ

```powershell
python -IB -m unittest discover -s tools/trien_khai
python -IB -m unittest discover -s tools/trien_khai/m7_63
python -IB -m unittest discover -s tools/trien_khai/bao_tri_66
```
