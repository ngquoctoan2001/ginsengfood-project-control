#!/usr/bin/env bash
# Liệt kê pipeline đang chạy hoặc đang chờ trên GitLab .66 (24 giờ qua), rồi đo .63 và .66 có rảnh không, để kiểm trước khi
# đẩy, dựng hay deploy (D-lead-147, D-lead-152). Chỉ đọc. Cần khoá SSH ssv@192.168.1.66 (sudo -n) và Prometheus .66:9095.
# Dùng: bash tools/ci_dang_chay.sh [tên kho, ví dụ ginsengfood-business-platform]
loc="${1:-}"
echo "== Pipeline đang chạy/chờ"
ssh -o BatchMode=yes -o ConnectTimeout=10 ssv@192.168.1.66 "sudo -n gitlab-psql -At -F ' | ' -c \"
select pr.path, '#'||p.id, p.ref, left(p.sha,9), p.status, p.source, coalesce(u.username,'-'),
       to_char((p.created_at at time zone 'UTC') at time zone 'Asia/Ho_Chi_Minh','HH24:MI')
from p_ci_pipelines p join projects pr on pr.id=p.project_id left join users u on u.id=p.user_id
where p.status in ('created','waiting_for_resource','preparing','pending','running','manual','scheduled')
  and p.created_at > now() - interval '1 day' and pr.path like '%${loc}%'
order by pr.path, p.id;\""

# Job đang chạy theo runner (6 may-66-docker trên .66; 7 may-63-docker, 8 bp-ci-66 trên .63) và job đang chờ máy.
jobs=$(ssh -o BatchMode=yes -o ConnectTimeout=10 ssv@192.168.1.66 "sudo -n gitlab-psql -At -c \"
select coalesce(sum((runner_id=6 and status='running')::int),0)||' '||coalesce(sum((runner_id=7 and status='running')::int),0)||' '||
       coalesce(sum((runner_id=8 and status='running')::int),0)||' '||coalesce(sum((status='pending')::int),0)
from p_ci_builds where status in ('running','pending') and created_at > now() - interval '1 day';\"")
read -r r66 r63 rbp cho <<<"${jobs:-? ? ? ?}"

do_may() { # $1 máy, $2 job đang chạy, $3 chỗ tối đa của runner nặng
  python - "$1" "$2" "$3" <<'EOF'
import json, sys, urllib.parse, urllib.request
sys.stdout.reconfigure(encoding="utf-8")
may, chay, cho_toi_da = sys.argv[1], sys.argv[2], int(sys.argv[3])
def q(expr):
    u = "http://192.168.1.66:9095/api/v1/query?query=" + urllib.parse.quote(expr)
    r = json.load(urllib.request.urlopen(u, timeout=10))["data"]["result"]
    return float(r[0]["value"][1]) if r else float("nan")
nhan = q(f'count(node_cpu_seconds_total{{mode="idle",may="{may}"}})')
tai = q(f'node_load5{{may="{may}"}}')
tai30 = q(f'max_over_time(node_load5{{may="{may}"}}[30m])')
ram = q(f'node_memory_MemAvailable_bytes{{may="{may}"}}') / 2**30
dinh24 = q(f'max_over_time(node_load5{{may="{may}"}}[24h])')
ban = []
if tai >= 1.2 * nhan or tai30 >= 1.8 * nhan: ban.append("tải cao")
if ram < 8: ban.append("RAM còn dưới 8 GB")
if chay.isdigit() and int(chay) >= cho_toi_da: ban.append(f"runner đủ {cho_toi_da} job")
print(f"{may}: {'BẬN (' + ', '.join(ban) + ')' if ban else 'RẢNH'} · tải 5 phút {tai:.1f}, cao nhất 30 phút {tai30:.1f} "
      f"({nhan:.0f} nhân, đỏ khi > {2.4*nhan:.0f}) · RAM còn {ram:.0f} GB · job nặng đang chạy {chay}/{cho_toi_da} · "
      f"đỉnh 24 giờ {dinh24:.1f}{' (máy chú đang báo ĐỎ)' if dinh24 > 2.4*nhan else ''}")
EOF
}
echo "== Máy CI (job đang chờ máy: ${cho})"
do_may .63 "$r63" 4; echo "     (.63 còn bp-ci-66 đang chạy ${rbp}/2)"
do_may .66 "$r66" 4
