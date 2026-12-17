#!/usr/bin/env bash
# Liệt kê pipeline đang chạy hoặc đang chờ trên GitLab .66 (24 giờ qua), để kiểm trước khi đẩy hay chạy CI deploy (D-lead-147).
# Chỉ đọc. Cần khoá SSH ssv@192.168.1.66 (sudo -n). Dùng: bash tools/ci_dang_chay.sh [tên kho, ví dụ ginsengfood-business-platform]
loc="${1:-}"
ssh -o BatchMode=yes -o ConnectTimeout=10 ssv@192.168.1.66 "sudo -n gitlab-psql -At -F ' | ' -c \"
select pr.path, '#'||p.id, p.ref, left(p.sha,9), p.status, p.source, coalesce(u.username,'-'),
       to_char((p.created_at at time zone 'UTC') at time zone 'Asia/Ho_Chi_Minh','HH24:MI')
from p_ci_pipelines p join projects pr on pr.id=p.project_id left join users u on u.id=p.user_id
where p.status in ('created','waiting_for_resource','preparing','pending','running','manual','scheduled')
  and p.created_at > now() - interval '1 day' and pr.path like '%${loc}%'
order by pr.path, p.id;\""
