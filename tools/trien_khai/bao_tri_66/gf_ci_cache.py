#!/usr/bin/python3
"""Kiểm cache CI của Runner trên .66. Chỉ --apply mới yêu cầu Docker xóa.

YC-HT-002 (15/12/2026): chạy mỗi giờ; --apply chỉ dọn khi /data trống dưới MIN_FREE. Dọn: cache Runner cũ hơn 7 ngày,
ảnh Runner treo, và volume vô danh không container nào tham chiếu, cũ hơn 1 ngày. Không đụng thư mục /data/kiem-thu-*."""
from __future__ import annotations

import json
import os
import re
import stat
import subprocess
import sys
import time
from contextlib import contextmanager
from dataclasses import dataclass
from datetime import datetime

ROOT = "/data/docker"
DATA = "/data"
MIN_FREE = 60 * 2**30  # YC-HT-002: chỉ dọn khi /data trống dưới 60 GiB
MIN_AGE_NS = 7 * 86400 * 10**9
ANON_AGE_NS = 86400 * 10**9  # volume vô danh bỏ không quá 1 ngày
LIMIT = 200  # chặn an toàn mỗi lượt, thay mức 5 mục mỗi ngày
ANON = "com.docker.volume.anonymous"
ANON_NAME = re.compile(r"[0-9a-f]{64}")
VOLUME = re.compile(r"runner-[0-9a-f]{32}-cache-[0-9a-f]{32}(?:-protected)?")
IMAGE = re.compile(r"sha256:[0-9a-f]{64}")
LABEL = "com.gitlab.gitlab-runner."
MANAGED = LABEL + "managed"
# Chỉ yêu cầu các trường cần dùng, không lấy toàn bộ inspect, nhãn tùy ý, biến môi trường hay nội dung tệp.
CONTAINERS = '[{{json .Names}},{{json .State}},{{json (.Label "' + MANAGED + '")}}]'


def label(key: str, prefix: str = ".Labels") -> str:
    return '{{if ' + prefix + '}}{{json (index ' + prefix + ' "' + LABEL + key + '")}}{{else}}""{{end}}'


VOLUME_META = (
    '[{{json .Name}},{{json .Driver}},{{json .Scope}},{{json .Mountpoint}},'
    '{{json .CreatedAt}},{{if .Options}}true{{else}}false{{end}},'
    + ",".join(label(key) for key in ("managed", "type", "reusable", "destination")) + "]"
)
ANON_META = (
    '[{{json .Name}},{{json .Driver}},{{json .Scope}},{{json .Mountpoint}},'
    '{{json .CreatedAt}},{{if .Options}}true{{else}}false{{end}},'
    '{{if .Labels}}{{json (index .Labels "' + ANON + '")}}{{else}}null{{end}}]'
)
IMAGE_META = (
    '[{{json .Id}},{{json .Created}},{{if .RepoTags}}true{{else}}false{{end}},'
    '{{if .RepoDigests}}true{{else}}false{{end}},' + label("managed", ".Config.Labels") + "]"
)


class Unverified(Exception):
    """Dừng lượt nếu kết quả Docker không xác minh được."""


class Busy(Exception):
    """Runner có thể đang chạy."""


def docker(*args: str) -> list[str]:
    proc = subprocess.run(
        ["/usr/bin/docker", "-H", "unix:///var/run/docker.sock", *args],
        stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        env={"PATH": "/usr/bin:/bin", "HOME": "/nonexistent", "LANG": "C", "TZ": "UTC"},
        timeout=45, check=False, encoding="utf-8",
    )
    if proc.returncode:
        raise Unverified
    return proc.stdout.splitlines()


def fields(line: str, size: int) -> list:
    values = json.loads(line)
    if not isinstance(values, list) or len(values) != size:
        raise Unverified
    return values


def ensure_idle() -> None:
    if docker("info", "--format", "{{.DockerRootDir}}") != [ROOT]:
        raise Unverified
    for line in docker("container", "ls", "--all", "--no-trunc", "--format", CONTAINERS):
        name, state, managed = fields(line, 3)
        if not name or not state or not all(isinstance(v, str) for v in (name, state, managed)):
            raise Unverified
        if state not in ("exited", "dead") and (managed == "true" or "runner" in name.lower()):
            raise Busy


def created_ns(value: str) -> int:
    # Docker trả RFC3339 với 0–9 chữ số thập phân. Python 3.10 chưa nhận đuôi Z.
    match = re.fullmatch(r"(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d{1,9}))?(Z|[+-]\d\d:\d\d)", value)
    if not match:
        raise Unverified
    base, fraction, zone = match.groups()
    seconds = int(datetime.fromisoformat(base + ("+00:00" if zone == "Z" else zone)).timestamp())
    if seconds <= 0:
        raise Unverified
    return seconds * 10**9 + int((fraction or "").ljust(9, "0"))


@contextmanager
def directory(name: str, parent: int | None = None):
    # Mở từng thư mục qua fd cha để đổi tên hoặc tráo symlink không làm lệch đường dẫn.
    fd = os.open(name, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW | os.O_CLOEXEC, dir_fd=parent)
    try:
        yield fd
    finally:
        os.close(fd)


def fingerprint(info) -> tuple:
    return info.st_dev, info.st_ino, info.st_mtime_ns


def tree_old(fd: int, device: int, cutoff: int, depth: int = 0) -> bool:
    before = os.fstat(fd)
    if depth > 96 or before.st_dev != device or before.st_mtime_ns > cutoff:
        return False
    with os.scandir(fd) as entries:
        for item in entries:
            info = os.stat(item.name, dir_fd=fd, follow_symlinks=False)
            if info.st_dev != device or info.st_mtime_ns > cutoff:
                return False
            if stat.S_ISDIR(info.st_mode):
                with directory(item.name, fd) as child:
                    if fingerprint(os.fstat(child)) != fingerprint(info) or not tree_old(child, device, cutoff, depth + 1):
                        return False
            elif not (stat.S_ISREG(info.st_mode) or stat.S_ISLNK(info.st_mode)):
                return False
    return fingerprint(os.fstat(fd)) == fingerprint(before)


def volume_tree(name: str, cutoff: int) -> tuple | None:
    with directory(ROOT) as root, directory("volumes", root) as store, directory(name, store) as obj, directory("_data", obj) as data:
        device = os.fstat(root).st_dev
        if any(os.fstat(fd).st_dev != device for fd in (store, obj, data)):
            return None
        start = fingerprint(os.fstat(data))
        if not tree_old(data, device, cutoff):
            return None
        if fingerprint(os.stat("_data", dir_fd=obj, follow_symlinks=False)) != start:
            return None
        return start


def list_ids(kind: str) -> list[str]:
    managed = "label=" + MANAGED + "=true"
    if kind == "anon":
        names = docker("volume", "ls", "--filter", "dangling=true", "--filter", "label=" + ANON, "--format", "{{.Name}}")
        return [name for name in names if ANON_NAME.fullmatch(name)]
    if kind == "volume":
        names = docker(kind, "ls", "--filter", managed, "--format", "{{.Name}}")
        return [name for name in names if VOLUME.fullmatch(name)]
    ids = docker(kind, "ls", "--all", "--no-trunc", "--filter", "dangling=true", "--filter", managed, "--format", "{{.ID}}")
    return [key for key in ids if IMAGE.fullmatch(key)]


def metadata(kind: str, key: str, cutoff: int) -> tuple | None:
    if kind == "anon":
        rows = docker("volume", "inspect", "--format", ANON_META, key)
        if len(rows) != 1:
            raise Unverified
        name, driver, scope, path, created, options, label_value = fields(rows[0], 7)
        if (name != key or driver != "local" or scope != "local" or options is not False
                or path != f"{ROOT}/volumes/{key}/_data" or label_value is None):
            return None
        return None if created_ns(created) > cutoff else (name, created)
    volume = kind == "volume"
    rows = docker(kind, "inspect", "--format", VOLUME_META if volume else IMAGE_META, key)
    if len(rows) != 1:
        raise Unverified
    values = fields(rows[0], 10 if volume else 5)
    if volume:
        name, driver, scope, path, created, options, managed, role, reusable, destination = values
        if (name != key or driver != "local" or scope != "local" or options is not False
                or path != f"{ROOT}/volumes/{key}/_data" or managed != "true" or role != "cache"
                or reusable != "true" or destination not in ("/cache", "/builds")):
            return None
    else:
        image_id, created, tags, digests, managed = values
        if image_id != key or tags is not False or digests is not False or managed != "true":
            return None
    if created_ns(created) > cutoff:
        return None
    return tuple(values)


def in_use(kind: str, key: str) -> bool:
    # Kể cả container đã dừng và những container tham chiếu ảnh con.
    ref = ("ancestor=" if kind == "image" else "volume=") + key
    return bool(docker("container", "ls", "--all", "--no-trunc", "--filter", ref, "--format", "{{.ID}}"))


def snapshot(kind: str, key: str, cutoff: int) -> tuple | None:
    meta = metadata(kind, key, cutoff)
    if meta is None or in_use(kind, key):
        return None
    if kind in ("image", "anon"):  # volume vô danh: không quét cây (cây Docker lồng rất lớn), dựa vào dangling + tuổi
        return meta
    tree = volume_tree(key, cutoff)
    return (meta, tree) if tree is not None else None


@dataclass
class Totals:
    checked: int = 0
    eligible: int = 0
    removed: int = 0


def clean(apply: bool, totals: Totals) -> None:
    for kind in ("volume", "anon", "image"):
        cutoff = time.time_ns() - (ANON_AGE_NS if kind == "anon" else MIN_AGE_NS)
        ensure_idle()
        for key in list_ids(kind):
            ensure_idle()
            totals.checked += 1
            earlier = snapshot(kind, key, cutoff)
            if earlier is None:
                continue
            totals.eligible += 1
            if not apply:
                continue
            ensure_idle()
            if kind == "image" and key not in list_ids(kind):
                continue
            if snapshot(kind, key, cutoff) != earlier:
                continue
            # Quét cây có thể lâu. Đối chiếu nhãn, thời điểm tạo, tham chiếu và runner ngay trước lệnh xóa.
            if kind == "volume" and metadata(kind, key, cutoff) != earlier[0]:
                continue
            if in_use(kind, key):
                continue
            ensure_idle()
            if kind in ("volume", "anon"):
                docker("volume", "rm", key)
            else:
                # Docker mặc định xóa cả ảnh cha không có tag. Chỉ cho xóa đúng ID đã kiểm.
                docker("image", "rm", "--no-prune", key)
            totals.removed += 1
            if totals.removed >= LIMIT:
                return


def main(argv: list[str]) -> int:
    if argv not in ([], ["--apply"]):
        print("Usage: gf-ci-cache [--apply]")
        return 2
    apply = bool(argv)
    totals = Totals()
    status, code = "ok", 0
    try:
        st = os.statvfs(DATA)
        free = st.f_bavail * st.f_frsize
    except OSError:
        free = 0
    if apply and free >= MIN_FREE:
        print(f"mode=apply status=enough free_gb={free // 2**30} checked=0 eligible=0 removed=0")
        return 0
    try:
        clean(apply, totals)
    except Busy:
        status = "runner-active"
    except (Unverified, OSError, ValueError, TypeError, subprocess.SubprocessError, OverflowError, RecursionError):
        status, code = "unverified", 1
    print(f"mode={'apply' if apply else 'report'} status={status} free_gb={free // 2**30} "
          f"checked={totals.checked} eligible={totals.eligible} removed={totals.removed}")
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
