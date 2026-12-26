#!/usr/bin/python3
"""Dọn đồ build cũ trong khu kiểm của máy chú trên .66 (D-lead-234). Không có --apply thì chỉ liệt kê.

Chỉ xoá thứ dựng lại được: node_modules, .next và classes/test-classes/generated-*/maven-status trong target của Maven.
Giữ nguyên mã nguồn, .git, surefire-reports, mọi tệp số đo trong target, .m2, tệp gói và nhật ký.
Bỏ qua: chỗ có tiến trình hay container đang dùng, chỗ mới ghi hoặc mới đọc, thư mục có tệp GIU-LAI ở nó hoặc ở cấp trên."""
import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

GOC = "/data/kiem-thu-chudung"
SO = GOC + "/don-dinh-ky.log"
IT_CHO = 80 * 2**30  # ổ chứa khu kiểm (/data2 từ 25/12) trống dưới mức này thì rút ngắn thời gian để yên
GIO = 3600
MAVEN = ("classes", "test-classes", "generated-sources", "generated-test-sources", "maven-status")
KHONG_VAO = {".git", "src", "docs", "contracts", "tests", "public", "database", ".m2", ".cache", ".nuget", ".npm", ".pnpm-store"}


def ung_vien(goc):
    """Trả [(thư mục dự án, [thư mục xoá được])]. Không đi theo symlink, không vào mã nguồn."""
    ra = []
    for cha, ds, fs in os.walk(goc):
        if "GIU-LAI" in fs:
            ds[:] = []
            continue
        xoa = [f"{cha}/{d}" for d in ("node_modules", ".next") if d in ds and "package.json" in fs]
        if "target" in ds and "pom.xml" in fs and not os.path.islink(f"{cha}/target"):
            xoa += [f"{cha}/target/{d}" for d in MAVEN]
        xoa = [p for p in xoa if os.path.isdir(p) and not os.path.islink(p) and os.listdir(p)]  # thư mục rỗng là chỗ gắn của container
        if xoa:
            ra.append((cha, xoa))
        ds[:] = [d for d in ds if d not in KHONG_VAO and d not in ("node_modules", ".next", "target")]
    return ra


def lan_cuoi(p):
    """(lần ghi, lần đọc) gần nhất. cp -a giữ mtime cũ nên phải xét cả ctime."""
    ghi = doc = 0.0
    if p.endswith("/node_modules"):
        tep = [f"{p}/{x}" for x in os.listdir(p)]
        tep += [f"{x}/package.json" for x in tep] + [p]
    else:
        tep = [p]
        for cha, ds, fs in os.walk(p):
            tep += [f"{cha}/{x}" for x in ds + fs]
            if len(tep) > 4000:
                break
    for t in tep:
        try:
            s = os.stat(t)
        except OSError:
            continue
        ghi = max(ghi, s.st_mtime, s.st_ctime)
        if not os.path.isdir(t):  # chính lượt quét làm đổi atime của thư mục
            doc = max(doc, s.st_atime)
    return ghi, doc


def dang_dung(goc):
    """Đường dẫn trong khu kiểm mà container đang gắn hoặc tiến trình đang đứng, đang nhắc tới trong lệnh."""
    ra = set()
    ids = subprocess.run(["docker", "ps", "-q"], capture_output=True, text=True, check=True, timeout=60).stdout.split()
    if ids:
        # Container có thể tắt giữa hai lệnh nên không đòi mã thoát 0.
        ra.update(subprocess.run(["docker", "inspect", "-f", "{{range .Mounts}}{{println .Source}}{{end}}", *ids],
                                 capture_output=True, text=True, timeout=60).stdout.splitlines())
    for pid in filter(str.isdigit, os.listdir("/proc")):
        if int(pid) == os.getpid():
            continue
        try:
            ra.add(os.readlink(f"/proc/{pid}/cwd"))
            with open(f"/proc/{pid}/cmdline", encoding="utf-8", errors="replace") as f:
                ra.update(re.findall(re.escape(goc) + r"/[^\s:;,'\"\0()]+", f.read()))
        except OSError:
            continue
    return {os.path.normpath(p) for p in ra if p.startswith(goc + "/")}


def vuong(du_an, dung):
    return any(du_an == p or du_an.startswith(p + "/") or p.startswith(du_an + "/") for p in dung)


def chon(goc, dung, nghi, luc):
    """Ổ gắn relatime nên lần đọc có thể ghi trễ; bài đang chạy đã được dang_dung() giữ lại."""
    ra = []

    def xet(muc):
        du_an, xoa = muc
        if vuong(du_an, dung):
            return []
        moc = [lan_cuoi(p) for p in xoa]
        yen = all(luc - g >= nghi and luc - d >= nghi for g, d in moc)
        return [(du_an, p) for p in xoa] if yen else []

    with ThreadPoolExecutor(6) as ex:
        for r in ex.map(xet, ung_vien(goc)):
            ra += r
    return ra


def main():
    that = "--apply" in sys.argv[1:]
    trong = shutil.disk_usage(GOC).free
    nghi = (12 if trong < IT_CHO else 24) * GIO
    viec = chon(GOC, dang_dung(GOC), nghi, time.time())
    dong = []
    dung, moc = dang_dung(GOC), time.time()
    for du_an, p in viec:
        if that:
            if time.time() - moc > 30:
                dung, moc = dang_dung(GOC), time.time()
            if vuong(du_an, dung) or os.path.realpath(p) != p or not p.startswith(GOC + "/"):
                continue
            shutil.rmtree(p, ignore_errors=True)
        dong.append(p)
    sau = shutil.disk_usage(GOC).free
    tom = (f"{time.strftime('%d/%m/%Y %H:%M', time.gmtime(time.time() + 7 * GIO))} | {'ĐÃ XOÁ' if that else 'CHẠY THỬ'} "
           f"{len(dong)} thư mục build để yên từ {nghi // GIO} giờ | ổ khu kiểm trống {trong >> 30} → {sau >> 30} GB")
    print(tom)
    if that and dong:
        with open(SO, "a", encoding="utf-8") as f:
            f.write(tom + "\n" + "".join(f"    {p}\n" for p in dong))
    elif not that:
        print("\n".join(dong))


if __name__ == "__main__":
    main()
