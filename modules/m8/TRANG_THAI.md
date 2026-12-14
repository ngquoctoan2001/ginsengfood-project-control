# Trạng thái — m8

Mốc **14/12/2026 13:35** (+07) · IVR `main` và `origin/main` ở `ff0b2a4f`. M3 `dev` và `toandeptrai` cùng `2ad6fa7ab`. Kho hợp đồng `2a5826f` theo sổ lead, hồ sơ quy tắc `b041679`. [Việc còn lại](VIEC_CON_LAI.md) · [Nhật ký 14/12](nhat-ky/2026-12-14.md).

**Sẵn sàng 70,25%** theo mốc chấm 07/12. Hồ sơ phát hành ở nấc 0, 46/54 prompt kế hoạch đã xong. Gọi khách thật còn đỏ. [Bảng sẵn sàng](SAN_SANG.md).

## Mốc máy thử

- .99 theo lượt đọc 14/12 của lead/m34. M8 `103d1e75`, API khỏe, chậm 32 commit so với GitLab. Web và backend M3 `7a4125c1e`, Phúc phụ trách cập nhật lên bản đã gộp. Luật V62 và cờ báo quà giữ theo bản đang thử. [Trạng thái lead](../lead/TRANG_THAI.md) · [Trạng thái m34](../m34/TRANG_THAI.md).
- .64 ghi gần nhất `8060f491`. V55 hoàn tất 08/12 21:32 theo D-m8-189. Cặp CA ARI mới đã chạy, hai lá tới 08/03/2027. [Phiếu V55](wp/V55-chuan-bi-chung-thu-ari.md).
- Lịch D-lead-106 là 18:00 và 03:00. Lượt mở phiên đọc mốc đã ghi và tình trạng source. Kết quả CI hoặc triển khai đúng SHA `ff0b2a4f` còn chờ bằng chứng.

## Đổi từ mốc 12/12 14:43

- IVR thêm 17 commit. W-0633 sửa tạo pipeline, khóa gói và image, sinh lại tài liệu hợp đồng, bổ sung kiểm bốn phản hồi báo quà. M8-080 đọc lại trên Sheet ở **Bị chặn**, mã `ff0b2a4f`.
- Nhật ký 14/12 ghi lượt quét trước đẩy trên `ff0b2a4f` đạt, Trivy đạt 8/8 ảnh cần quét, Gitleaks và PII đạt. 73 ca lịch và 138 ca báo quà có bằng chứng kiểm lọc. .NET và ma trận đầy đủ trên SHA mới còn chờ CI. [Bằng chứng W-0633](nhat-ky/2026-12-14.md).
- M3 đã gộp nút **Tạo từ mẫu** và ghim draft.53 vào `2ad6fa7ab`, 231/231 ca backend lọc và 72/72 ca giao diện Luật gọi theo nhật ký m34. M8 OpenAPI draft.53 băm `edda337f…582d` khớp ghim WPD. So mốc .50/.52 với .53 còn 4 cảnh báo liên quan `IVR_NOTICE_DELIVERED`. So callback 1.2.0-draft đạt. Phiên bản M3 đọc được kết quả báo quà, giữ riêng với xác nhận/hủy đơn.
- V79 đã có bộ sinh tự tính nấc từ bằng chứng và trạng thái, vẫn ở nấc 0. X-01 MobiFone đã đóng. V36 sao lưu ngoài máy gác tới trước chạy thật.

## Đang dở và đường găng

- **V62/V59/V73** · Hai phiên Giờ Vàng chuẩn chỉ xếp được cuộc đầu. Hết hạn thiếu lượt thì M3 chuyển chờ nhân viên, còn D-m8-194 ghi tự hủy. Cần kiểm căn cứ hủy khi cuộc cuối đổ chuông hết, ba cuộc trước có người nghe. Tái hiện trên M3 trường hợp cùng dữ liệu số tự khai cho hai kết quả miễn gọi khác nhau. [Rà quy tắc từ 12/12](ra-soat/2026-12-14-quy-tac-tu-12-12.md).
- **M8-080/W-0633** · Rà xong 4/4 cảnh báo phía M3 trên cặp `2ad6fa7ab` / `ff0b2a4f`. Kiểm lọc 112/112 M3 và 2/2 M8. D-m8-198 giữ mốc .50/.52. Cổng `--fail-on WARN` vẫn có 4 cảnh báo; còn bằng chứng CI và chạy cặp `.99`. [Biên bản M8-080](ra-soat/2026-12-14-m8-080-canh-bao-hop-dong.md). W kế là W-0634.
- **K99/E99 · V57/V13/V59** · Phiếu còn mở. Chờ đúng cặp M3–M8 trên .99 và tồn thử đúng SKU/kho. M3 `7a4125c1e` đã chứa mã V13. Ngoại lệ lần 0 đầu của IVR-17 được đặt sau công tắc mặc định tắt theo D-m34-182. Kiểm 4/4 ngày 07/12 thuộc cặp local cũ. Còn E01–E10 và đối chiếu đầu mối hoàn tiền KB-22 trên cặp nghiệm thu.
- **V62/V81** · M8 đã cấu hình tham số qua bộ luật, M3 đã gộp nút tạo từ mẫu. Chờ đúng cặp .99 để kiểm đọc mẫu và lưu nháp, rồi mới đến verifier V77 và lượt Phúc duyệt, Toàn áp dụng. 24/7 bản 2 và Giờ Vàng bản 1 là mốc ACTIVE đã ghi gần nhất.
- **Báo quà V78 → V76 → V77** · Còn dựng lại ba đoạn cố định mỗi giọng theo câu đã chốt, nghe/duyệt kịch bản và kiểm lab ca ARI cúp giữa câu. M3 và M8 giữ cờ báo quà tắt.
- **Release** · V54 cần ứng viên và diễn tập lùi giữ lớp giờ bấm. Trình luật và quyền VieNeu, PIA/DF-03, cảnh báo V27 và các việc ngoài theo bảng sẵn sàng.

## Cần Toàn

- **m8.176 ý 2 đã chốt** theo D-m8-197. Toàn đồng ý trình chú bốn tệp luật, quan hệ miễn gọi theo hạng và mẫu báo hủy theo lý do. Chờ chú duyệt. Các ý của D-m8-194 tiếp tục theo sổ.
- **m8.179 đã chốt** theo D-m8-198. Giữ .50/.52 làm mốc so của M8-080.
