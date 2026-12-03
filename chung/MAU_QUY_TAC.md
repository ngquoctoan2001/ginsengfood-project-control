# Mẫu tệp luật nghiệp vụ — `docs/quy-tac/<chu-de>.md` trong repo module (D-lead-069)

Viết bằng lời thường cho chú Dũng đọc (máy chú tự kéo nhánh chính về). Một chủ đề một tệp, 1–2 trang. Viết **trước khi code**.

```markdown
# <Tên luật, ví dụ: Giữ hàng cho đơn chờ xác nhận>

Trạng thái: CHỜ DUYỆT | Chú duyệt dd/mm/yyyy | Thay bằng <tệp khác>
Module: M.. · Người viết: .. · Ngày: dd/mm/yyyy

## Luật (backend)
1. Khi … thì … (điều kiện, con số, ai được làm). Mỗi dòng một luật, có con số cụ thể.

## Luồng trên giao diện
Màn nào → ai bấm gì → hệ thống làm gì → kết quả hiện ở đâu. (Sơ đồ chữ: A → B → C.)

## Ví dụ
- Ca bình thường: …
- Ca biên / ca lỗi: …

## Ảnh hưởng
Module khác, dữ liệu cũ, việc phải làm thêm (hợp đồng, giao diện, hướng dẫn sử dụng).
```

Quy tắc: chưa có dòng "Chú duyệt …" thì chưa vận hành trên `.99`. Sửa luật đã duyệt = tệp mới hoặc mục "Lần sửa" kèm ngày, chờ duyệt lại.
