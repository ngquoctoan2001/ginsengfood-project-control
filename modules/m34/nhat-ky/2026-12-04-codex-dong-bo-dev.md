# M34 · Đồng bộ dev GitLab và GitHub · 04/12/2026

Đã xác nhận `dev` trên GitLab và gương GitHub cùng chạy tới commit `c5d1f495688a5abbe110037aabb77fdb0e792e8d` lúc 08:08 giờ Việt Nam. Phạm vi M3-023.

- Nhánh làm việc `toandeptrai` bắt đầu ở `e3c3db53a`. Gộp 27 commit từ `gitlab/dev` ở `68696beab`, tạo `c5d1f4956` và giữ bản sửa callback IVR.
- Đẩy fast-forward bằng `git push gitlab toandeptrai:dev`. Xác minh bằng `git ls-remote --heads` trực tiếp trên hai remote. Không triển khai `.99` trong lượt này.
- Tệp nhật ký tuần đang sửa giữ nguyên SHA-256.

| Kiểm tra | Kết quả |
| --- | --- |
| Callback HTTP, Postgres và Tomcat | 56 đạt, 0 lỗi, 0 bỏ qua |
| Chi tiết job IVR | 18 đạt |
| Sinh kiểu route Next.js và TypeScript | Đạt |
| Flyway | 406 migration đến V450, không phát sinh migration trong diff đưa lên dev |
| Danh mục Docker test | Đủ 574 lớp |
| Diff và Gitleaks | Kiểm khoảng trắng đạt, 0 phát hiện trên commit nội dung mới |

Kiểm thử theo phạm vi đồng bộ. Nghiệm thu M3–M8 trên `.99` theo kế hoạch M8 hiện hành.
