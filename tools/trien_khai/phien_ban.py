"""Đọc thẻ ảnh đang chạy. Không cần quyền quản trị, không đọc cấu hình container."""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

# Mỗi thành phần phải có đúng tên và đúng nguồn ảnh. Không lấy SHA từ checkout máy chủ.
REG = "192.168.1.66:5050/ssavigroup/"
APPS = {
    "m12": (99, {f"m12-{n}-1": REG + "ginsengfood-ops-core/" + n + ":"
                 for n in ("ops-core-api", "shopfloor-pwa", "public-trace", "admin-web")}),
    "m34-m9": (99, {"m34-be-1": REG + "ginsengfood-business-platform/bp-backend:",
                   "m34-fe-1": REG + "ginsengfood-business-platform/bp-frontend:"}),
    "m8": (99, {f"m8-{n}-1": REG + "ginsengfood-ivr/ivr-" + img + ":"
                for n, img in (("api", "api"), ("worker", "worker"), ("ops-agent", "ops-agent"),
                               ("ops-metrics", "ops-agent"))}),
    "m7": (63, {"m7-m7-api-1": "m7-api:dev-", "m7-m7-worker-1": "m7-worker-dev:dev-",
                "m7-m7-web-1": "m7-web:dev-"}),
    "m5": (98, {"m5-gateway-app-1": "module5-gateway:"}),
    "m6": (98, {"m6-m6-api-1": "m6-app:", "m6-m6-worker-1": "m6-app:"}),
}
TZ = dt.timezone(dt.timedelta(hours=7))
SNAPSHOT = "phien-ban.json"
SHARE = Path("Y:/NGHIÊN CỨU SẢN PHẨM MỚI/9. DEV COST/MÔ TẢ KỸ THUẬT VÂN HÀNH VÀ TÀI LIỆU GINSENGFOOD/"
             "KẾT QUẢ KIỂM TRA HỆ THỐNG/BẢN ĐANG CHẠY")


def ssh_read(host):
    if host not in {h for h, _ in APPS.values()}:
        raise ValueError("Máy ngoài phạm vi")
    target = f"ssv@192.168.1.{host}"
    cmd = ["ssh", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
           "-o", "ConnectTimeout=6", target,
           "docker ps --format '{{.Names}}|{{.Image}}|{{.Status}}'"]
    try:
        r = subprocess.run(cmd, stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8",
                           errors="replace", timeout=18)
    except (OSError, subprocess.TimeoutExpired):
        return None
    return r.stdout if r.returncode == 0 else None


def inspect_app(module, source):
    host, required = APPS[module]
    result = {"host": host, "status": "unreachable", "revision": None, "containers": {}}
    if source is None:
        return result
    components = result["containers"]
    for line in source.splitlines():
        parts = line.split("|")
        if len(parts) != 3 or parts[0] not in required:
            continue
        name, image, status = parts
        prefix = required[name]
        tag = image[len(prefix):] if image.startswith(prefix) else ""
        if name in components or not re.fullmatch(r"(?:[0-9a-f]{8}|[0-9a-f]{12}|[0-9a-f]{40})", tag):
            result["status"] = "unrecognized"
            return result
        up = status.startswith("Up ") and "(" not in status.replace("(healthy)", "")
        components[name] = {"revision": tag, "state": "healthy" if up and "(healthy)" in status
                            else "running" if up else "not-ready"}
    tags = {item["revision"] for item in components.values()}
    if components.keys() != required.keys():
        result["status"] = "missing"
    elif len(tags) != 1:
        result["status"] = "mixed"
    elif any(item["state"] == "not-ready" for item in components.values()):
        result["status"] = "not-ready"
    else:
        result.update(status="consistent", revision=tags.pop())
    return result


def collect(reader=ssh_read):
    hosts = sorted({host for host, _ in APPS.values()})
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(hosts)) as pool:
        raw = dict(zip(hosts, pool.map(reader, hosts)))
    return {"schema": 1, "observed_at": dt.datetime.now(TZ).isoformat(timespec="seconds"),
            "apps": {m: inspect_app(m, raw[h]) for m, (h, _) in APPS.items()}}


def results(lines):
    """Nhận các dòng kết quả của lịch. Không sao chép phần văn bản tự do trong log."""
    parsed = {}
    for line in lines:
        match = re.fullmatch(r"KET-QUA (m12|m8|m7) day=(co|khong|loi) deploy=(co|bo-qua|loi) "
                             r"sha=([0-9a-f]{7}) ly-do=(\S+)", line)
        if not match or match[1] in parsed:
            raise ValueError("Dòng KET-QUA không hợp lệ hoặc trùng module")
        module, pushed, deployed, sha, reason = match.groups()
        if reason.startswith("chi-kiem"):
            raise ValueError("Không ghi lượt mô phỏng như một lượt chạy thật")
        # Danh sách đóng, kể cả khi lệnh của module thay đổi hoặc nhận dữ liệu ngoài ý muốn.
        known = {"xong", "da-deploy", "da-deploy-kiem-xong", "da-o-ban-moi", "chi-doi-tai-lieu",
                 "chi-tai-lieu", "cung-cay", "trung-sha", "da-chay", "khong-co-commit-moi", "ci-red",
                 "ci-pending", "ci-unknown", "gitlab-da-co-job-deploy", "khoa-dac-biet", "quet-loi",
                 "day-loi", "tao-pipeline-loi", "deploy-loi", "lech-hai-chieu", "ban-99-da-doi",
                 "khong-khoe", "het-gio", "dung-anh-loi", "khong-doc-duoc-sha-99"}
        reason = reason if reason in known else "xem-nhat-ky"
        parsed[module] = f"KET-QUA {module} day={pushed} deploy={deployed} sha={sha} ly-do={reason}"
    return {m: parsed.get(m) for m in ("m12", "m8", "m7")}


def publish(folder, data, filename=SNAPSHOT):
    if not folder.is_dir():
        raise ValueError("Thư mục kết quả không tồn tại")
    # Dù mất kết nối vẫn thay ảnh chụp cũ bằng kết quả có trạng thái unreachable.
    with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", dir=folder, delete=False) as f:
        tmp = Path(f.name)
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
        f.flush()
        os.fsync(f.fileno())
    try:
        os.replace(tmp, folder / filename)
    finally:
        tmp.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--ghi-vao", type=Path, help="Thư mục nhận phien-ban.json, mặc định chỉ in.")
    parser.add_argument("--o-chung", action="store_true", help="Ghi vào thư mục BẢN ĐANG CHẠY trên Y.")
    parser.add_argument("--luot", choices=["03", "18"])
    parser.add_argument("--ket-qua", action="append", default=[])
    args = parser.parse_args()
    if args.o_chung and args.ghi_vao or args.ket_qua and not args.luot:
        parser.error("Chọn một nơi ghi và cung cấp --luot khi có kết quả.")
    dest = SHARE if args.o_chung else args.ghi_vao
    data = collect()
    if args.luot:
        data["slot"] = args.luot
        data["results"] = results(args.ket_qua)
    if dest:
        if args.luot:
            now = dt.datetime.now(TZ)
            publish(dest, data, f"luot-{now:%Y%m%d-%H%M%S-%f}-{args.luot}.json")
        publish(dest, data)
        if json.loads((dest / SNAPSHOT).read_text(encoding="utf-8")) != data:
            raise ValueError("Kết quả đọc lại không khớp")
    print(json.dumps(data, ensure_ascii=False))
    return 0 if all(app["status"] == "consistent" for app in data["apps"].values()) else 1


if __name__ == "__main__":
    sys.exit(main())
