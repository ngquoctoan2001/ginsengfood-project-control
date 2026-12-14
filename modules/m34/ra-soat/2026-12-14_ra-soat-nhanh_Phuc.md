# Task của Phúc · 14/12/2026 · từ Toàn

## Cập nhật M3 trước

- [ ] Anh đã gộp phần Luật gọi vào `dev` ở bản `2ad6fa7ab`. Em bỏ qua bước gộp nhánh anh trong mail trước. Lấy lại `dev`, kiểm bản rồi deploy cả web và backend M3 lên .99. Lúc anh kiểm, cả hai vẫn ở `7a4125c1e`.
- [ ] Giữ tắt gọi báo quà. Mở **Luật gọi**, coi có nút **Tạo từ mẫu** chưa. Nhắn anh mã bản đang chạy của web và backend để anh thử tiếp với M8.

## Rà các nhánh của chú Dũng

Em review phần M3, M9. Nhánh nào đủ ba vòng kiểm trên cùng bản, đã kiểm an toàn kỹ thuật và được chú duyệt gộp thì em mới merge. Nếu còn vướng, ghi rõ chỗ cần sửa trong yêu cầu gộp.

| Thứ tự | Nhánh | Phần cần coi |
|---|---|---|
| 1 | [!41](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/41) · Thông báo Zalo | Kiểm đúng người được nhận thông báo và quyền xem việc chờ duyệt. V511. |
| 2 | [!42](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/42) · Chương trình sự kiện | Kiểm tạo đề xuất, duyệt, phát hành và dữ liệu cho M5, M7. V512. |
| 3 | [!44](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/44) · Lời mời thành viên | Phần M4 của Tài. Chờ Tài gộp V513 rồi mới tới !45. |
| 4 | [!45](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/45) · Website theo dịp | Kiểm giao diện theo ngày và bài sự kiện từ M5. V514. |

**Hai nhánh rà riêng**

- [ ] [!23](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/23) · Ngày kỷ niệm 06/09. Đang xung đột ở `SpecialDayPackPostgresTest.java`. Đối chiếu với `dev` và kiểm lại sau khi xử lý.
- [ ] [!7](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/7) · Quy tắc M9. Chú còn để nháp, chưa gộp. Báo lại hai chỗ xung đột ở `LoyaltyAccrualServiceImplTest.java` và `AdminMembershipPage.tsx`. Cần chờ bản xử lý lại V472 và kiểm phần chi trả.

Phần địa chỉ vận chuyển [!37](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/37) và [!38](http://192.168.1.66/ssavigroup/ginsengfood-business-platform/-/merge_requests/38) em phối hợp với Tài, theo thứ tự !37 trước !38. Chú đang sửa mẫu nên tạm thời chưa ghi vào phiếu.
