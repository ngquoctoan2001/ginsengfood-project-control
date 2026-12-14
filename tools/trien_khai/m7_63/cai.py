"""Cài riêng lệnh GitLab M7 đã rà soát. Không chạy tệp nhận qua stdin."""
import argparse
import hashlib
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile


DICH = Path("/usr/local/libexec/m7-deploy-63")
# Kho M7, main cb8ec0da, deploy/tu-dong/deploy_63.sh (LF).
SHA256 = "623e030967adbe685ca5bef3e9dc5198fa2bbeb13c4a13ac9435e11ce44dded2"


def kiem_may():
    addresses = subprocess.check_output(
        ["/usr/sbin/ip", "-o", "-4", "addr", "show", "up"],
        timeout=5, text=True, stderr=subprocess.DEVNULL,
    )
    if not any(" inet 192.168.1.63/" in line for line in addresses.splitlines()):
        raise ValueError("Máy chưa có địa chỉ .63.")


def kiem_quyen(info, thu_muc=False):
    mode = info.st_mode
    if info.st_uid or info.st_gid or mode & 0o022:
        raise ValueError("Cần root:root và chỉ root được phép ghi.")
    if thu_muc:
        if not stat.S_ISDIR(mode) or not mode & 0o001:
            raise ValueError("Đường dẫn cài không phải thư mục thật cho phép ssv đi qua.")
    elif not stat.S_ISREG(mode) or stat.S_IMODE(mode) != 0o555 or info.st_nlink != 1:
        raise ValueError("Cần tệp thường 0555, không qua liên kết.")


def kiem_ban(nguon):
    data = nguon.read(65536)
    if len(data) == 65536 or hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("Tệp khác bản đã rà soát. Giữ nguyên và đối chiếu lại.")
    return data


def xu_ly(buoc, nguon):
    kiem_may()
    if buoc == "cai" and os.geteuid() != 0:
        raise PermissionError("Toàn cần chạy bước cài bằng sudo trên .63.")
    if buoc != "kiem":
        if nguon.isatty():
            raise ValueError("Chuyển deploy_63.sh vào stdin.")
        data = kiem_ban(nguon)
    for folder in reversed(DICH.parents):
        try:
            info = folder.lstat()
        except FileNotFoundError:
            if folder != DICH.parent or buoc == "kiem":
                raise
            if buoc == "xem":
                return "Sẽ tạo thư mục libexec và cài lệnh."
            folder.mkdir(mode=0o755)
            info = folder.lstat()
        kiem_quyen(info, thu_muc=True)

    try:
        info = DICH.lstat()
    except FileNotFoundError:
        if buoc == "kiem":
            raise
        if buoc == "xem":
            return "Sẽ cài lệnh M7."
        # Chỉ công bố khi đã ghi đủ. link từ chối đè khi có phiên khác vừa cài.
        fd, ten = tempfile.mkstemp(dir=DICH.parent, prefix=".m7-deploy-")
        try:
            with os.fdopen(fd, "wb") as file:
                file.write(data)
                file.flush()
                os.fchmod(file.fileno(), 0o555)
                os.fsync(file.fileno())
            os.link(ten, DICH)
        finally:
            os.unlink(ten)
        info = DICH.lstat()
    kiem_quyen(info)
    with DICH.open("rb") as file:
        kiem_ban(file)
    return "Đã đối chiếu đúng lệnh M7 và quyền tệp trên .63."


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("buoc", choices=["xem", "cai", "kiem"], nargs="?", default="xem")
    try:
        print(xu_ly(parser.parse_args().buoc, sys.stdin.buffer))
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        sys.exit(f"Dừng. {exc}")
