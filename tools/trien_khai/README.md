# Kiểm tra và đưa bản lên máy thử

## Đọc bản đang chạy

Người xem mở `KẾT QUẢ KIỂM TRA HỆ THỐNG/BẢN ĐANG CHẠY/phien-ban.json` trên ổ chung. Xem `observed_at` trước khi đối chiếu. Dòng `revision` là thẻ ảnh đọc ở từng dịch vụ. `consistent` nghĩa là đủ thành phần, cùng thẻ và đang chạy. Thẻ ngắn cần đối chiếu lại với Git trước khi kết luận. Kết quả này không xác nhận nghiệp vụ.

Trên máy Toàn, chạy `python -IB tools/trien_khai/phien_ban.py --o-chung` để đọc lại. Bỏ `--o-chung` nếu chỉ cần xem. Lịch 18 giờ và 3 giờ dùng thêm `--luot 18` hoặc `--luot 03` và từng dòng `--ket-qua` của lệnh triển khai. Mỗi lượt ghi một tệp riêng. Kết quả thiếu để trống. Không suy ra lượt thành công từ việc ứng dụng cũ đang chạy.

## Bản chưa gộp

Đây là thiết kế cho giai đoạn thử. Hiện chưa mở nhánh tích hợp, chưa cấp quyền lên máy thử từ nhánh đề nghị.

1. Người phụ trách chọn yêu cầu gộp, lưu mã kho, nhánh đích, SHA đích, số MR và SHA nguồn của từng MR theo thứ tự. Kiểm xung đột, trùng migration, hợp đồng giữa các kho và thay đổi dữ liệu. Chỉ dùng các MR đã duyệt phạm vi thử. Nếu nguồn hoặc đích đổi thì tạo lại bản thử.
2. Đầu mối tích hợp của từng kho tạo bản ghép tạm ở GitLab trên nhánh được bảo vệ `may-thu`. Ghi SHA của bản ghép và các SHA cha. Chạy bộ kiểm đủ trên đúng bản ghép, không truyền khoá triển khai vào mã từ MR. Lưu mã băm ảnh sau khi dựng. Nhánh thử không tự gộp về nhánh chính.
3. Tác vụ triển khai dùng cấu hình từ nhánh chính đã duyệt. Xác thực người yêu cầu và thông tin MR từ máy chủ. Đối chiếu lại bản ghép, nguồn ảnh, kết quả kiểm, người duyệt và máy đích. Từ chối đầu vào tự khai có thể ghi đè định danh, SHA hoặc nơi triển khai. Đổi mã trong MR không được đổi lệnh chạy trên máy chủ.
4. M1–M2 và M8 thử ở .99. M3/M4/M9 do Phúc đưa lên .99. M7 dùng .63. M5/M6 do Tài phụ trách. Khoá từng ứng dụng cho cả lượt thử, lượt sau gộp và hai lịch. Nếu đang có người thử bản khác, trả lý do bỏ qua cho lịch. Trước khi thay bản, ghi lại thẻ hiện hành, kiểm bản sao và khả năng quay về. Không đặt lại dữ liệu thử hay tự đổi cờ. Migration không thể quay về cần phương án khôi phục riêng.
5. Kiểm từng dịch vụ, đối chiếu thẻ chạy, thử nghiệp vụ bằng dữ liệu nội bộ và lưu kết quả theo SHA. Ghi cả mốc quay về nếu lỗi. Hết lượt thử thì trả máy về bản được duyệt hoặc bàn giao rõ bản đang giữ. Sau khi gộp vẫn kiểm SHA mới của nhánh chính.

## Sau khi gộp

`sau_gop.py` dành cho tài khoản Windows quản lý có kết nối SSH đã xác minh tới `gf66`. Công cụ không gộp, đẩy mã, đổi cờ hay lưu mã truy cập. Mặc định kiểm người duyệt theo diện rủi ro cao. Chỉ dùng `--thuong` cho thay đổi đã phân loại thường. Khi thay tài khoản tự động phải đối chiếu lại ID trong công cụ với máy chủ.

```powershell
python -IB tools/trien_khai/sau_gop.py m12 $mr $shaNguonDaKiem $shaSauGop
python -IB tools/trien_khai/sau_gop.py m8 $mr $shaNguonDaKiem $shaSauGop --tiep $pipeline
```

Cả hai lệnh trên chỉ đọc. Yêu cầu SHA đầy đủ. Tham số `--thuc-hien` tạo pipeline hoặc tiếp tục lượt đã chọn, kiểm các bước bắt buộc rồi mới bấm triển khai. Khi mất kết nối, đọc lại pipeline cùng SHA để tránh tạo hai lượt. Đối chiếu lại ảnh thực tế sau khi job thành công.

**Điều kiện còn thiếu ngày 14/12** · Chưa mở chế độ tự chạy. Cần xác nhận hai lớp chặn đẩy trực tiếp ở máy quản lý, xác thực bằng dữ liệu phía máy chủ thay vì tin biến CI do bên gọi đặt, và thử một lượt thật có biên nhận. M7 cần bộ chạy riêng trên .63 với lệnh giới hạn. Lịch cũ vẫn giữ trong giai đoạn chuyển tiếp.

## Kiểm cục bộ

```powershell
python -IB -m unittest discover -s tools/trien_khai
python -IB -m unittest discover -s tools/trien_khai/bao_tri_66
```
