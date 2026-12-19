"""Theo dõi thay đổi trong đúng một thư mục trên máy của Toàn, kể cả khi Word giữ khoá."""
import argparse
import ctypes
import json
import os
from collections import Counter
from ctypes import wintypes
from datetime import datetime
from pathlib import Path
import sys
import time
from uuid import uuid4

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from xep_phieu import DONE, busy, digest, read_form, save_json, scan


def publish(root, name, data, prior=None):
    """Chỉ thay bản trắng đã sao lưu và kiểm mã. Không tạo lại bản đã đổi tên."""
    if Path(name).name != name or not name.endswith(".docx") or ":" in name:
        raise ValueError("Tên phiếu không hợp lệ")
    src = root / name
    if src.is_symlink() or src.resolve() != src:
        raise ValueError("Nằm ngoài thư mục")
    if prior is None:
        if src.exists():
            return "Đã cập nhật" if src.read_bytes() == data else "Trùng tên"
    else:
        if not src.is_file():
            return "Cần đối chiếu tên"
        if busy(src):
            return "Đang mở"
        current = src.read_bytes()
        if current == data:
            return "Đã cập nhật"
        if digest(current) != prior:
            return "Đã thay đổi, cần đối chiếu"
    stage = root / ("~pc-" + uuid4().hex + ".tmp")
    with stage.open("xb") as stream:
        stream.write(data)
    try:
        if stage.read_bytes() != data:
            raise IOError("Không đúng bản đã kiểm")
        if prior is None:
            stage.rename(src)
        else:
            if busy(src) or digest(src.read_bytes()) != prior or busy(src):
                return "Đang sửa"
            stage.replace(src)
        if src.read_bytes() != data:
            raise IOError("Cần kiểm tra lại")
        return "Đã cập nhật"
    finally:
        if stage.exists() and stage.parent == root and stage.read_bytes() == data:
            stage.unlink()


def catch_up(root, home):
    """Hàng đợi một lần, chỉ đọc từ máy Toàn. Bản có ý kiến mới phải so lại thủ công."""
    result = {}
    for job in (home / "pending").glob("*.json"):
        try:
            specs = json.loads(job.read_text(encoding="utf-8"))
            source = job.with_suffix(".docx")
            data = source.read_bytes()
            if digest(data) != specs["new"] or not read_form(data):
                raise ValueError("Sai bản")
            backup = home / "backup" / specs["name"]
            if backup.parent != home / "backup" or digest(backup.read_bytes()) != specs["old"]:
                raise ValueError("Cần bản lưu")
            status = publish(root, specs["name"], data, specs["old"])
            if status == "Đã cập nhật":
                job.rename(job.with_suffix(".ok"))
            result[job.stem] = status
        except Exception as e:
            result[job.stem] = type(e).__name__
    return result


def network_path(root):
    # Ổ Y có đường dẫn mạng dài hơn tên ổ. Giữ nguyên toàn bộ tên tiếng Việt.
    name = str(root)
    if os.name == "nt" and name.startswith("\\\\") and not name.startswith("\\\\?\\"):
        return Path("\\\\?\\UNC\\" + name[2:])
    return root


def once(root, home):
    base = network_path(root.resolve(strict=True))
    if base.name != "Toàn cần Chú xem và trả lời" or (base / DONE).resolve(strict=True) != base / DONE:
        raise ValueError("Sai thư mục")
    jobs = catch_up(base, home)
    checked = scan(base, home / "states")
    return {"jobs": jobs, "files": dict(Counter(checked.values()))}


def wait_for_change(folder, timeout=45):
    # Máy chủ có thể không phát sự kiện lúc Word chỉ nhả khoá. Luôn kiểm lại sau thời hạn.
    kernel = ctypes.WinDLL("kernel32", use_last_error=True)
    change = kernel.FindFirstChangeNotificationW
    change.restype = wintypes.HANDLE
    change.argtypes = (wintypes.LPCWSTR, wintypes.BOOL, wintypes.DWORD)
    h = change(str(folder), False, 1 | 8 | 16)
    if h == ctypes.c_void_p(-1).value:
        time.sleep(timeout)
        return
    try:
        res = kernel.WaitForSingleObject(wintypes.HANDLE(h), timeout * 1000)
        if res != 258:
            time.sleep(2 if res == 0 else timeout)
    finally:
        kernel.FindCloseChangeNotification(wintypes.HANDLE(h))


def main():
    import msvcrt
    ap = argparse.ArgumentParser()
    ap.add_argument("--watch", action="store_true")
    options = ap.parse_args()
    root = network_path(Path((HERE / "folder.txt").read_text(encoding="utf-8-sig").strip()))
    if not root.is_absolute():
        raise ValueError("Cần đường dẫn tuyệt đối")
    with (HERE / "running.lock").open("a+b") as lock:
        lock.seek(0)
        msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        while True:
            try:
                report = once(root, HERE)
            except Exception as exc:
                report = {"error": type(exc).__name__}
            report["time"] = datetime.now().isoformat(timespec="seconds")
            save_json(HERE / "last.json", report)
            if not options.watch:
                print(json.dumps(report, ensure_ascii=False))
                return int("error" in report)
            wait_for_change(root)


if __name__ == "__main__":
    sys.exit(main())
