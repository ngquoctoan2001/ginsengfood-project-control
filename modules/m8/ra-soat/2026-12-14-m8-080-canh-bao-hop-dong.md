# M8-080 · Đối chiếu bốn cảnh báo draft.53 với M3

**Kết luận phần tương thích M3:** các lối M3 đang dùng xử lý được `IVR_NOTICE_DELIVERED` trong luồng báo quà đã rà. Cả bốn cảnh báo vẫn tồn tại ở đặc tả với ngưỡng `--fail-on WARN`. Kết quả này áp dụng cho bên đọc M3 và phạm vi luồng đã kiểm.

## Phạm vi và mốc

- IVR `ff0b2a4f67490bfb3a0290810120018f9a00e5d8`, M3 `2ad6fa7ab659ad2bd0da212bc0d827e6aa1d704a`. Fetch GitLab .66, HEAD khớp remote. Hai checkout có tệp tuần đang sửa nên giữ checkout. Đối chiếu thêm mã M3 `.99` ghi trong sổ `7a4125c1e`. Lượt này kiểm mã và lab cục bộ.
- `oasdiff v1.26.1` chạy bằng image ghim của CI. `.50 → .53` và `.52 → .53` đều có cùng bốn fingerprint `response-property-enum-value-added`, phản hồi 200, mã thoát 1. Callback `1.1 → 1.2-draft` có 0 cảnh báo, mã thoát 0. Đã kiểm HEAD và diff đặc tả trước/sau. [Manifest và băm](C:/Projects/_wt/_luu/m8-080-20261214/oasdiff-manifest.json) · [So .50](C:/Projects/_wt/_luu/m8-080-20261214/oasdiff-draft50.json) · [So .52](C:/Projects/_wt/_luu/m8-080-20261214/oasdiff-draft52.json).

## Bốn cảnh báo

| Fingerprint · thao tác | Phản hồi M8 | Kết quả đối chiếu bên M3 |
| --- | --- | --- |
| `47a78482214f` · `GET /call-jobs/{ivrCallJobId}/result` | Trả `result_type=IVR_NOTICE_DELIVERED` khi nhiệm vụ báo quà đã phát tới hết câu. | `IvrTaskStatusQueryAdapter` đọc `result_type` như chuỗi và kiểm khóa job, task và phiên bản khi được cung cấp. `IvrDialEvidenceQueryAdapter` cũng có đường đọc theo job và đối chiếu định danh. [Bộ đọc job](../../../../ginsengfood-business-platform/back-end/src/main/java/com/ginsengfood/project/ivr/adapter/out/IvrTaskStatusQueryAdapter.java#L71) |
| `50a2e0e411a1` · `GET /tasks/{taskId}/result` | Cùng hình chiếu kết quả với GET theo job. | `IvrDialEvidenceQueryAdapter` đọc chứng cứ quay số, không phân nhánh theo enum này. Bộ đọc kiểm task, đơn, phiên bản và job khi đã có job. [Bộ đọc task](../../../../ginsengfood-business-platform/back-end/src/main/java/com/ginsengfood/project/ivr/adapter/out/IvrDialEvidenceQueryAdapter.java#L30) |
| `b402fa0dd17f` · `POST /call-results` | Lối nội bộ trả lại kết quả đã lưu, dùng cùng enum. Ca HTTP kiểm đúng job nhận 200 và sai job nhận 409. | Không thấy nơi gọi tuyến này trong Java/TS/TSX của M3. Callback nhận kết quả của M3 nằm ở tuyến riêng. [Lối nội bộ M8](../../../../ginsengfood-ivr/src/Ivr.Api/Internal/InternalLifecycleEndpoints.cs#L84) · [Test HTTP](../../../../ginsengfood-ivr/tests/Ivr.IntegrationTests/Intake/GiftNoticeCallTests.cs#L120) |
| `c0a3676e8d61` · `POST /call-rule-sets/{ruleSetId}:simulate` | Đặc tả dùng enum chung ở `final.result_type`. Bộ mô phỏng luật xác nhận đơn chỉ chạy các kết quả kết thúc của luật gọi, nên không sinh giá trị báo quà. | BFF M3 chiếu trường thành chuỗi có giới hạn độ dài. UI có nhãn dự phòng cho giá trị chưa biết. [Test mô phỏng](../../../../ginsengfood-ivr/tests/Ivr.IntegrationTests/CallRuleAdminApiTests.cs#L1003) · [Màn Luật gọi](../../../../ginsengfood-business-platform/front-end/src/features/ivr/admin/components/IvrCallRuleEditor.tsx#L439) |

## Biên của kết luận

- Kiểm lại trên checkout chính, SHA và vùng mã giữ nguyên trong lượt kiểm. M3 Maven offline **112/112** ca gồm ghim hợp đồng, adapter, callback, PostgreSQL báo quà và admin IVR. M8 **2/2** ca `IT-GIFT-CALL-01` và `IT-CALLRULE-ADMIN-20`, gồm hai GET, POST với job đúng/sai và mô phỏng. PostgreSQL kiểm thử cô lập. [Log M3](C:/Projects/_wt/_luu/m8-080-20261214/m8-080-m3.log) · [TRX M8](C:/Projects/_wt/_luu/m8-080-20261214/m8-080-m8.trx).
- Mã bộ đọc GET và parser/handler báo quà ở bản M3 `.99` ghi trong sổ khớp các tệp đã đối chiếu ở SHA mới. Bản M8 `.99` ghi gần nhất vẫn `103d1e75`. Việc so mã không xác nhận đã chạy báo quà trên `.99`.
- Callback riêng yêu cầu `GIFT_RECIPIENT_NOTICE` và `CORE_RECORD_NOTICE_RESULT`. Handler cập nhật dấu báo quà theo order/task và nhận trùng qua inbox. Phần test kiểm giữ nguyên đơn và không tạo sự kiện xác nhận, hủy, hoàn tiền hoặc nhả hàng. Handler này chưa so riêng `order_version_seen_by_ivr`; callback không có job ID. Kết luận không mở rộng sang kết quả enum lạ được đưa vào luồng đối soát **đơn thường**, nơi M3 xử lý `M8_RESULT_UNRECOGNIZED`. [Handler M3](../../../../ginsengfood-business-platform/back-end/src/main/java/com/ginsengfood/project/order/service/impl/OrderGiftRecipientNoticeCallback.java#L28) · [Đối soát đơn thường](../../../../ginsengfood-business-platform/back-end/src/main/java/com/ginsengfood/project/order/service/impl/OrderIvrLifecycleService.java#L284).
- Giữ nguyên draft.50 và draft.52 theo Toàn. Cổng tổng quát vẫn báo đúng nguy cơ với bên đọc enum đóng. Riêng cảnh báo mô phỏng có thể xử lý bằng một kiểu kết quả hẹp hơn trong lượt sửa đặc tả nếu được giao. M8-080 còn cổng hợp đồng và bằng chứng chạy trên cặp bản `.99`.
