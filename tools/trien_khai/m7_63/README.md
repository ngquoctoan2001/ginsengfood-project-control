# Cài lệnh giới hạn của M7 trên .63

Nguyễn Quốc Toàn thực hiện trên .63. Bộ cài chỉ đặt bản đã kiểm của `deploy_63.sh` vào `/usr/local/libexec/m7-deploy-63`. Nó giữ nguyên kho, dịch vụ, khoá SSH, runner, lịch 18 giờ và 3 giờ. Bước này chưa đủ để bật triển khai.

## Chuẩn bị

1. Kiểm tra không có lượt triển khai M7 đang chạy. Dùng hai tệp đã rà soát trong thư mục riêng của người quản trị. Lấy `cai.py` từ thư mục này và `deploy/tu-dong/deploy_63.sh` từ kho M7, `main` tại `cb8ec0da`, giữ xuống dòng LF. Chỉ chuyển hai tệp qua kênh nội bộ tin cậy. Không đưa khoá vào thư mục này.
2. Đối chiếu `Get-FileHash -Algorithm SHA256 .\cai.py` ở máy nguồn đã kiểm với `sha256sum cai.py` trên .63 trước khi dùng sudo. Bộ cài tự kiểm SHA-256 của `deploy_63.sh`. Nếu tập lệnh M7 đổi, rà lại cùng phiên M7 trước khi cập nhật mã băm.

## Trên .63

Dùng tài khoản `ssv` trong thư mục chứa hai tệp. Chạy từng dòng và dừng nếu có lỗi. Chỉ dòng thứ hai ghi tệp và cần Toàn tự nhập sudo.

```bash
/usr/bin/python3 -IBS cai.py xem < deploy_63.sh
sudo /usr/bin/python3 -IBS cai.py cai < deploy_63.sh
/usr/bin/python3 -IBS cai.py kiem
```

Nếu tệp đích đã đúng từ bước xem, bỏ qua dòng thứ hai. Lệnh kiểm đọc lại mã băm, chủ sở hữu `root:root`, quyền `0555`, đường dẫn và liên kết. Bộ cài dừng khi gặp bản khác hoặc thư mục cho người khác ghi. Không tự thay bản cũ hoặc đổi quyền thư mục có sẵn.

Kiểm riêng việc từ chối yêu cầu sai, chạy bằng `ssv` sau khi đã đối chiếu thành công.

```bash
/usr/bin/env -i HOME=/home/ssv PATH=/usr/bin:/bin SSH_ORIGINAL_COMMAND=kiem \
  /bin/bash --noprofile --norc /usr/local/libexec/m7-deploy-63 --ci
```

Mong đợi mã thoát `1` và dòng cuối `REMOTE_END exit=1 ly-do=lenh-ci-khong-hop-le`. Nếu khác, giữ nguyên cấu hình CI và báo cho phiên M7.

## Bàn giao

- Người quản trị gắn khoá công khai riêng của job cho `ssv`, với tiền tố bắt buộc dưới đây trên **cùng một dòng** của `authorized_keys`. Không dùng lại khoá đăng nhập hoặc thêm bản không giới hạn. Giữ nguyên các dòng khác.

```text
restrict,command="/bin/bash --noprofile --norc /usr/local/libexec/m7-deploy-63 --ci"
```

- Bên .66 làm tiếp theo `deploy/tu-dong/README.md` trong kho M7. Dùng runner Docker riêng cho dự án 5, tag `m7-deploy-63`, chỉ nhánh được bảo vệ, không nhận job thiếu tag. Hai biến File được bảo vệ `M7_63_SSH_KEY` và `M7_63_KNOWN_HOSTS` chỉ cấp cho môi trường `m7-63`. Đối chiếu khoá máy qua kênh đã biết.
- Chỉ bật `M7_CD_FROM_MAIN` khi đã được duyệt và đủ điều kiện. Job chạy từ lượt đẩy lên `main` sau các bước kiểm. Đối chiếu biên nhận `.artifacts/deploy/m7-63.json` với ứng dụng thực tế và hai lịch. Khi cần ngưng đường CI, tắt biến theo phê duyệt, rà job đang chạy, thu hồi riêng khoá CI. Không phục hồi đè dữ liệu hoặc tự lùi dịch vụ.

Kiểm mô phỏng tại Project Control bằng `python -IB -m unittest discover -s tools/trien_khai/m7_63`. Các ca này không truy cập .63.
