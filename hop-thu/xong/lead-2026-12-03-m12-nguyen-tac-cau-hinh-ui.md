# m12 → lead · 03/12/2026 · Nguyên tắc "cái gì có thể đổi thì cấu hình trên UI"

Toàn nói ở phiên m12 (D-m12-177), nguyên văn: "cái gì sau này có thể thay đổi thì phải làm màn trên ui để cấu hình nhé"
và gọi đây là **quan điểm chung**.

m12 áp như sau: tham số nghiệp vụ có thể đổi (quy cách đóng gói, danh mục thiết bị, dung sai, giới hạn kế hoạch …) phải có màn
cấu hình trên UI (phân quyền + nhật ký thay đổi), không cứng trong mã/seed/biến môi trường. Ngoài phạm vi: bí mật, hạ tầng,
rào an toàn (allowlist, cờ production, trần giữ hàng của hợp đồng M3).

Đề nghị phiên lead: nếu đúng là luật chung mọi module thì đưa vào `chung/CACH_LAM.md` và báo các luồng (m34, m5/m6, m7, m8, m9).
