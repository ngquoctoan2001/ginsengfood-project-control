"""Thử riêng giao diện M12 hoặc API M8 từ một commit trên main nội bộ."""
import argparse
import io
import json
from pathlib import Path
import re
import secrets
import shlex
import subprocess
import sys
import tarfile
import time

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))  # python -I bỏ thư mục chứa script
from nguon_thu import chon_nguon

ROOT = HERE.parents[2]
REPOS = {"m12": ROOT / "ginsengfood-ops-core", "m8": ROOT / "ginsengfood-ivr"}
DOCKER = ["docker", "--context", "desktop-linux"]
RECIPES = {"m12": "apps/admin-web/Dockerfile", "m8": "deploy/docker/Dockerfile.api"}
INPUTS = {
    "m12": ["pnpm-lock.yaml", "pnpm-workspace.yaml", "package.json", "patches",
            "apps/public-trace/package.json", "apps/shopfloor-pwa/package.json",
            "apps/admin-web", "packages/ui", "packages/design-tokens"],
    "m8": ["global.json", "Directory.Build.props", "deploy/docker/build-runtime-root.sh",
           "deploy/docker/runtime-packages.lock", "deploy/docker/Dockerfile.api", "src"],
}
LABEL = "org.opencontainers.image.revision"
IMAGE = re.compile(r"sha256:[0-9a-f]{64}")
SSH = ["ssh", "-T", "-o", "BatchMode=yes", "-o", "StrictHostKeyChecking=yes",
       "-o", "ConnectTimeout=6", "-o", "ServerAliveInterval=10", "-o", "ServerAliveCountMax=3",
       "ssv@192.168.1.99"]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def run(args, data=None, timeout=40):
    # Không phát lại stderr hoặc nội dung từ tiến trình con ra biên nhận.
    result = subprocess.run(args, input=data or b"", capture_output=True, timeout=timeout)
    if result.returncode:
        raise ValueError(f"Lỗi {args[0]} ({result.returncode}).")
    return result.stdout


def git(module, *args, data=None):
    return run(["git", "--no-optional-locks", "--no-lazy-fetch", "--no-replace-objects",
                "-C", str(REPOS[module]), *args], data)


def pin(module, base, sha):
    source = chon_nguon(REPOS[module], module, base, sha)
    # Không sử dụng ref MR chưa xác nhận với GitLab trong đường chạy này.
    git(module, "merge-base", "--is-ancestor", sha, "refs/heads/main")
    remote = git(module, "ls-remote", "--exit-code", "origin", "refs/heads/main")
    require(remote.strip() == (base + "\trefs/heads/main").encode(), "main trên .66 đã đổi.")
    return source


def context(source):
    """Đưa đúng blob Git vào stdin của Docker, không đọc checkout, không tạo bản sao trên đĩa."""
    m, sha, base = (source[key] for key in ("module", "sha", "base"))
    paths = INPUTS[m]
    changes = git(m, "diff", "--no-renames", "--name-only", "-z", base, sha, "--", *paths)
    # Chỉ nhận thay đổi mã ứng dụng. Bản có thay đổi công thức, gói hay script cần rà riêng.
    accepted = (r"apps/admin-web/src/.+\.(?:tsx?|css)" if m == "m12"
                else r"src/Ivr\.(?:Api|Contracts|Domain|Infrastructure)/.+\.cs")
    require(changes and b"/migrations/" not in changes.lower() and all(
                re.fullmatch(accepted, s.decode()) for s in changes.rstrip(b"\0").split(b"\0")),
            "Cần thay đổi đúng thành phần và giữ nguyên công thức dựng, phụ thuộc và cấu hình.")
    rows = git(m, "ls-tree", "-rlz", sha, "--", *paths)
    entries, total = [], 0
    for row in rows.rstrip(b"\0").split(b"\0"):
        fields, name = row.decode().split("\t", 1)
        mode, kind, oid, size = fields.split()
        parts = name.lower().split("/")
        require(mode in ("100644", "100755") and kind == "blob" and
                re.fullmatch(r"[a-zA-Z0-9_.+@()/\[\] -]+", name) and
                not any(p in ("", ".", "..", "sheet.json", ".git", ".npmrc") or
                        p.startswith(".env") or p.endswith((".key", ".pem", ".pfx")) for p in parts),
                "Tệp ngoài phạm vi an toàn của bản thử.")
        total += int(size)
        require(total <= 64 * 1024 * 1024 and len(entries) < 10000, "Nguồn dựng vượt hạn mức.")
        entries.append((oid, name, int(mode, 8) & 0o777, int(size)))
    require(any(n == RECIPES[m] for _, n, _, _ in entries), "Thiếu công thức dựng.")
    request = "".join(oid + "\n" for oid, *_ in entries).encode()
    stream = io.BytesIO(git(m, "cat-file", "--batch", data=request))
    out = io.BytesIO()
    with tarfile.open(mode="w", fileobj=out) as tar:
        for oid, name, mode, size in entries:
            require(stream.readline() == f"{oid} blob {size}\n".encode(), "Blob không khớp cây Git.")
            info = tarfile.TarInfo(name)
            info.mode, info.size = mode, size
            tar.addfile(info, stream)
            require(stream.read(1) == b"\n", "Thiếu dữ liệu từ Git.")
    return out.getvalue()


def build(source):
    m = source["module"]
    args = [*DOCKER, "build", "-q", "-f", RECIPES[m], "--label", f"{LABEL}={source['sha']}",
            "--label", f"vn.ginsengfood.preview={m}", "--label", f"vn.ginsengfood.tree={source['tree']}"]
    if m == "m12":
        args += ["--build-arg", "NEXT_PUBLIC_OPERATIONAL_API_URL=https://api.invalid"]
    image = run([*args, "-"], context(source), timeout=1200).decode().strip()
    require(IMAGE.fullmatch(image), "Không xác nhận được ID ảnh cục bộ.")
    return image


def remote(*cmd):
    return [*SSH, shlex.join(["docker", *cmd])]


def transfer(image):
    """Truyền theo ID, không truyền tên ảnh hay ghi đè thẻ triển khai."""
    require(IMAGE.fullmatch(image), "ID ảnh không hợp lệ.")
    with subprocess.Popen([*DOCKER, "image", "save", image], stdin=subprocess.DEVNULL,
                          stdout=subprocess.PIPE, stderr=subprocess.DEVNULL) as writer:
        try:
            loaded = subprocess.run(remote("image", "load", "--quiet"), stdin=writer.stdout,
                                    capture_output=True, timeout=300)
            require(loaded.returncode == 0 and writer.wait(timeout=15) == 0, "Không chuyển được ảnh.")
        finally:
            if writer.poll() is None:
                writer.kill()


def check_image(source, image, docker):
    fmt = ('{{.Id}} {{index .Config.Labels "' + LABEL + '"}} '
           '{{index .Config.Labels "vn.ginsengfood.preview"}} '
           '{{index .Config.Labels "vn.ginsengfood.tree"}} {{json (index .Config "Volumes")}}')
    result = docker("image", "inspect", "--format", fmt, image)
    require(result == " ".join([image, source["sha"], source["module"], source["tree"], "null"]),
            "Ảnh khác nguồn đã duyệt hoặc có khai báo ổ đĩa.")


def local_docker(*cmd):
    return run([*DOCKER, *cmd]).decode().strip()


def server_docker(*cmd):
    return run(remote(*cmd)).decode().strip()


def stop_own(docker, cid, label, image):
    """Nhận dạng lại sau lỗi kết nối, kể cả khi lệnh run chưa trả được ID."""
    try:
        candidates = docker("ps", "-aq", "--no-trunc", "--filter", "label=" + label,
                            "--filter", "ancestor=" + image).splitlines()
        if not candidates:
            return
        require(len(candidates) == 1 and re.fullmatch("[0-9a-f]{64}", candidates[0])
                and (not cid or candidates[0] == cid), "Không xác nhận được chủ container.")
        owned = candidates[0]
        fmt = '{{.Image}} {{index .Config.Labels "vn.ginsengfood.yc005"}}'
        require(docker("inspect", "--format", fmt, owned) == image + " " + label.split("=")[1],
                "Nhãn lượt hoặc ảnh không khớp.")
        docker("stop", "--time", "5", owned)
    except (ValueError, OSError, subprocess.TimeoutExpired):
        raise ValueError(f"Kiểm lại container theo {label}, ảnh {image}. Có giới hạn 120 giây.") from None


def remove_own_image(source, image):
    """Giữ lại khi đã có người gắn thẻ, tham chiếu, sử dụng hoặc không xác định được."""
    if image not in server_docker("image", "ls", "--no-trunc", "-aq").splitlines():
        return
    check_image(source, image, server_docker)
    fmt = "{{json .RepoTags}} {{json .RepoDigests}}"
    refs = server_docker("image", "inspect", "--format", fmt, image)
    if (refs in ("[] []", "[] null", "null []", "null null")
            and not server_docker("ps", "-aq", "--no-trunc", "--filter", "ancestor=" + image)):
        server_docker("image", "rm", "--no-prune", image)
    else:
        print(f"Giữ ảnh {image} đang có tham chiếu. Kiểm lại với phiên dùng chung.", file=sys.stderr)


def probe(source, image, docker):
    """Kiểm một thành phần, không dùng dịch vụ phụ thuộc hoặc dữ liệu có sẵn."""
    m = source["module"]
    require(IMAGE.fullmatch(image), "ID ảnh không hợp lệ.")
    check_image(source, image, docker)
    if m == "m12":
        check = ["node", "-e", "fetch('http://127.0.0.1:3000/login',{redirect:'manual',"
                 "signal:AbortSignal.timeout(3000)}).then(r=>console.log(r.status)).catch(()=>console.log(0))"]
    else:
        check = ["/probe/busybox", "wget", "-q", "-T", "3", "-O", "/dev/null", "http://127.0.0.1:8080/health/live"]
    args = ["run", "-d", "--rm", "--pull=never", "--name", "yc005-" + m,
            "--network", "none", "--read-only", "--cap-drop", "ALL",
            "--security-opt", "no-new-privileges", "--memory", "512m", "--cpus", "1",
            "--pids-limit", "96", "--tmpfs", "/tmp:rw,noexec,nosuid,nodev,size=32m",
            "--user", "1001:1001" if m == "m12" else "1654:1654"]
    if m == "m8":
        # Giá trị giả chỉ có hiệu lực trong tiến trình thử không có mạng, không lấy từ máy chủ.
        args += ["-e", "IVR_EXECUTION_MODE=MOCK", "-e", "REAL_CUSTOMER_CALL_ALLOWED=NO",
                 "-e", "ORDER_CORE_SERVICE_TOKEN=" + secrets.token_hex(32),
                 "-e", "IVR_INTERNAL_SERVICE_TOKEN=" + secrets.token_hex(32)]
    # Nếu máy điều phối mất kết nối, BusyBox vẫn kết thúc tiến trình trong container.
    label = "vn.ginsengfood.yc005=" + secrets.token_hex(16)
    busybox = "/bin/busybox" if m == "m12" else "/probe/busybox"
    command = ["node", "apps/admin-web/server.js"] if m == "m12" else ["dotnet", "Ivr.Api.dll"]
    cid = None
    try:
        candidate = docker(*args, "--label", label, "--entrypoint", busybox, image,
                           "timeout", "-s", "KILL", "120", *command)
        require(re.fullmatch("[0-9a-f]{64}", candidate), "Không xác định được container vừa tạo.")
        cid = candidate
        deadline = time.monotonic() + 45
        while time.monotonic() < deadline:
            status = docker("inspect", "--format", "{{.Image}} {{.State.Running}} {{.HostConfig.NetworkMode}}", cid)
            require(status == image + " true none", "Bản thử đã dừng hoặc cấu hình sai.")
            try:
                http = docker("exec", cid, *check)
            except ValueError:
                http = None
            if m == "m12" and http == "200":
                return "GET /login " + http
            if m == "m8" and http == "":
                return "GET /health/live OK"
            time.sleep(2)
        raise ValueError("Bản thử chưa đáp ứng trong thời hạn.")
    finally:
        stop_own(docker, cid, label, image)


def preview(source, image):
    # Chỉ truyền ảnh đã kiểm cục bộ trong chính lượt dựng này.
    m, base, sha = (source[key] for key in ("module", "base", "sha"))
    require(source == pin(m, base, sha), "Nguồn đã đổi sau khi kiểm.")
    before = server_docker("image", "ls", "--no-trunc", "-aq").splitlines()
    created = image not in before
    try:
        if created:
            transfer(image)
        require(source == pin(m, base, sha), "Nguồn đã đổi trong lúc chuyển.")
        return probe(source, image, server_docker)
    finally:
        failed = sys.exc_info()[0] is not None
        if created:
            try:
                remove_own_image(source, image)
            except (ValueError, OSError, subprocess.TimeoutExpired):
                print(f"Chưa xác nhận dọn ảnh {image} trên .99.", file=sys.stderr)
                if not failed:
                    raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module", choices=REPOS)
    parser.add_argument("base")
    parser.add_argument("sha")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dung", action="store_true", help="Dựng và kiểm trên Docker Desktop của Toàn.")
    mode.add_argument("--thu-99", action="store_true", help="Sau khi được duyệt, kiểm cục bộ rồi chạy riêng trên .99.")
    args = parser.parse_args()
    source = pin(args.module, args.base, args.sha)
    if args.dung or args.thu_99:
        image = build(source)
        result = dict(source, image=image, local=probe(source, image, local_docker))
        if args.thu_99:
            result["test_99"] = preview(source, image)
    else:
        result = dict(source, context_bytes=len(context(source)))
    print(json.dumps(result))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit(str(error) if isinstance(error, ValueError) else "Lệnh bị lỗi hoặc quá hạn.")
