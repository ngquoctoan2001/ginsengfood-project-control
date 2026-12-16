"""Giả lập Docker và metadata Linux. Không dùng Docker, đĩa hay kết nối thật."""
import importlib.util
import io
import json
import stat
import subprocess
import sys
import unittest
from contextlib import nullcontext, redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("gf_ci_cache", HERE / "gf_ci_cache.py")
gc = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = gc
spec.loader.exec_module(gc)

NOW = 1_800_000_000 * 10**9
OLD = "2020-01-01T02:03:04.987654321Z"
NEW = "2030-01-01T01:01:01+00:00"
VOL = "runner-" + "a" * 32 + "-cache-" + "b" * 32
IMG = "sha256:" + "f" * 64
ROOT = "/data/docker"


def volume(name=VOL):
    return [name, "local", "local", f"{ROOT}/volumes/{name}/_data", OLD, False, "true", "cache", "true", "/cache"]


class Linux:
    """Các fd 1–5 đại diện root, volumes, cache, _data và thư mục con."""
    O_RDONLY, O_DIRECTORY, O_NOFOLLOW, O_CLOEXEC = 0, 1, 2, 4

    def __init__(self):
        self.nodes = {
            1: {"volumes": 2}, 2: {VOL: 3}, 3: {"_data": 4},
            4: {"sub": 5, "link": 7}, 5: {"file": 6}
        }
        self.opened = []
        self.times = {}
        self.devices = {}
        self.inodes = {}
        self.scans = 0
        self.free = 0  # mặc định thiếu chỗ: các bài cũ vẫn dọn

    def statvfs(self, path):
        assert path == "/data"
        return SimpleNamespace(f_bavail=self.free, f_frsize=1)

    def open(self, name, flags, *, dir_fd=None):
        assert flags & self.O_NOFOLLOW and flags & self.O_DIRECTORY
        if dir_fd is None:
            assert name == ROOT
            return 1
        index = self.nodes[dir_fd][name]
        assert index in self.nodes, "Không được mở liên kết hoặc nội dung tệp"
        self.opened.append(index)
        return index

    def close(self, fd):
        pass

    def fstat(self, fd):
        mode = stat.S_IFDIR if fd in self.nodes else stat.S_IFLNK if fd == 7 else stat.S_IFREG
        return SimpleNamespace(st_mode=mode, st_dev=self.devices.get(fd, 1), st_ino=self.inodes.get(fd, fd),
                               st_mtime_ns=self.times.get(fd, 1))

    def stat(self, name, *, dir_fd, follow_symlinks):
        assert not follow_symlinks
        return self.fstat(self.nodes[dir_fd][name])

    def scandir(self, fd):
        if fd == 4:
            self.scans += 1
        return nullcontext([SimpleNamespace(name=k) for k in self.nodes[fd]])


class Docker:
    def __init__(self):
        self.root = ROOT
        self.containers = []
        self.volumes = {VOL: volume()}
        self.images = {IMG: [IMG, OLD, False, False, "true"]}
        self.anon = {}
        self.used = set()
        self.calls = []
        self.removed = []

    def __call__(self, *args):
        self.calls.append(args)
        if args[0] == "info":
            return [self.root]
        kind, command = args[:2]
        if command == "rm":
            self.removed.append(args)
            return [args[-1]]
        assert "--format" in args
        if kind == "container":
            assert "--all" in args
            if "--filter" in args:
                key = args[args.index("--filter") + 1].split("=", 1)[1]
                return ["stopped-container"] if key in self.used else []
            return [json.dumps(c) for c in self.containers]
        items = self.volumes if kind == "volume" else self.images
        if command == "ls":
            if kind == "image":
                assert "dangling=true" in args and "--no-trunc" in args
            if "label=" + gc.ANON in args:
                assert "dangling=true" in args
                return list(self.anon)
            return list(items)
        assert command == "inspect"
        key = args[-1]
        return [json.dumps(self.anon[key] if key in self.anon else items[key])]


class CacheTests(unittest.TestCase):
    def setUp(self):
        self.fs = Linux()
        self.docker = Docker()

    def invoke(self, *args, docker=None, code=0):
        out = io.StringIO()
        with patch.object(gc, "docker", docker or self.docker), patch.object(gc, "os", self.fs), \
             patch.object(gc.time, "time_ns", return_value=NOW), redirect_stdout(out):
            self.assertEqual(gc.main(list(args)), code)
        for value in (VOL, IMG, "private-value", "stopped-container"):
            self.assertNotIn(value, out.getvalue())
        return out.getvalue()

    def test_dry_run(self):
        out = self.invoke()
        self.assertIn("eligible=2", out)
        self.assertNotIn(7, self.fs.opened)
        self.assertFalse(self.docker.removed)

    def test_apply_rechecks_before_each_delete(self):
        self.invoke("--apply")
        self.assertGreaterEqual(self.fs.scans, 2)
        self.assertEqual(self.docker.removed, [("volume", "rm", VOL), ("image", "rm", "--no-prune", IMG)])
        self.assertGreaterEqual(sum(a[:2] == ("image", "ls") for a in self.docker.calls), 2)

    def test_bad_root_and_flag_fail_closed(self):
        self.docker.root = "/other"
        self.invoke("--apply", code=1)
        self.invoke("--apply", "--force", code=2)
        self.assertFalse(self.docker.removed)

    def test_active_runner(self):
        for value in (["runner-job", "running", ""], ["other", "created", "true"],
                      ["gitlab-runner", "paused", ""]):
            self.docker.containers = [value]
            self.assertIn("runner-active", self.invoke("--apply"))
            self.assertFalse(self.docker.removed)

    def test_stopped_references(self):
        self.docker.containers = [["runner-job", "exited", "true"]]
        self.docker.used.update([VOL, IMG])
        self.invoke("--apply")
        self.assertFalse(self.docker.removed)

    def test_all_volume_fields_and_name(self):
        self.docker.images.clear()
        for pos, wrong in enumerate(("bad", "nfs", "global", "/tmp", NEW, True, "false", "build", "false", "/data")):
            with self.subTest(pos=pos):
                self.docker.volumes[VOL] = volume()
                self.docker.volumes[VOL][pos] = wrong
                self.invoke("--apply")
                self.assertFalse(self.docker.removed)
        for wrong in ("runner-old", VOL + "-extra", VOL + "/bad", VOL.upper(), VOL + "-protected-other"):
            self.docker.volumes = {wrong: volume(wrong)}
            self.invoke("--apply")
        self.assertFalse(self.docker.removed)

    def test_cache_protected_and_builds(self):
        name = VOL + "-protected"
        self.fs.nodes[2] = {name: 3}
        self.docker.volumes = {name: volume(name)}
        self.docker.volumes[name][-1] = "/builds"
        self.docker.images.clear()
        self.invoke("--apply")
        self.assertEqual(self.docker.removed, [("volume", "rm", name)])

    def test_age_of_nested_file_directory_and_link(self):
        self.docker.images.clear()
        cutoff = NOW - 7 * 86400 * 10**9
        for index in (4, 5, 6, 7):
            self.fs.times = {index: cutoff + 1}
            self.invoke("--apply")
            self.assertFalse(self.docker.removed)
        self.fs.times = {6: cutoff}
        self.invoke("--apply")
        self.assertEqual(len(self.docker.removed), 1)

    def test_cross_device_skipped(self):
        self.docker.images.clear()
        self.fs.devices[5] = 2
        self.invoke("--apply")
        self.assertFalse(self.docker.removed)

    def test_recheck_change(self):
        for change in ("runner", "used", "label", "mtime", "inode", "root"):
            with self.subTest(change=change):
                self.fs = Linux()
                self.docker = Docker()
                self.docker.images.clear()

                def alter(*args):
                    if self.fs.scans == 1:
                        if change == "runner":
                            self.docker.containers = [["runner-active", "running", "true"]]
                        if change == "used":
                            self.docker.used.add(VOL)
                        if change == "label":
                            self.docker.volumes[VOL][-1] = "/builds"
                        if change == "mtime":
                            self.fs.times[6] = NOW
                        if change == "inode":
                            self.fs.inodes[4] = 777
                        if change == "root":
                            self.docker.root = "/wrong"
                    return self.docker(*args)

                self.invoke("--apply", docker=alter, code=int(change == "root"))
                self.assertFalse(self.docker.removed)

    def test_image_must_remain_untagged_old_managed(self):
        self.docker.volumes.clear()
        for pos, wrong in enumerate(("bad", NEW, True, True, "false")):
            self.docker.images[IMG] = [IMG, OLD, False, False, "true"]
            self.docker.images[IMG][pos] = wrong
            self.invoke("--apply")
            self.assertFalse(self.docker.removed)

    def test_limit(self):
        self.docker.volumes.clear()
        self.docker.images.clear()
        for i in range(9):
            key = "sha256:" + str(i) * 64
            self.docker.images[key] = [key, OLD, False, False, "true"]
        with patch.object(gc, "LIMIT", 5):
            self.invoke("--apply")
        self.assertEqual(len(self.docker.removed), 5)

    def test_enough_free_space_touches_nothing(self):
        self.fs.free = gc.MIN_FREE
        out = self.invoke("--apply")
        self.assertIn("status=enough", out)
        self.assertFalse(self.docker.calls)

    def test_anonymous_volume_old_dangling_only(self):
        self.docker.volumes.clear()
        self.docker.images.clear()
        old, new, used, bad = ("1" * 64, "2" * 64, "3" * 64, "4" * 64)
        for key, created in ((old, OLD), (new, NEW), (used, OLD)):
            self.docker.anon[key] = [key, "local", "local", f"{ROOT}/volumes/{key}/_data", created, False, ""]
        self.docker.anon[bad] = [bad, "local", "local", "/elsewhere", OLD, False, ""]
        self.docker.anon["named-volume"] = ["named-volume", "local", "local", "x", OLD, False, ""]
        self.docker.used.add(used)
        self.invoke("--apply")
        self.assertEqual(self.docker.removed, [("volume", "rm", old)])
        self.assertEqual(self.fs.scans, 0)  # không quét cây volume vô danh

    def test_image_change_before_delete(self):
        for change in ("tag", "label", "id", "age", "not-dangling", "container"):
            with self.subTest(change=change):
                self.docker = Docker()
                self.docker.volumes.clear()

                def alter(*args):
                    if args[:2] == ("image", "ls") and any(a[:2] == ("image", "ls") for a in self.docker.calls):
                        if change == "not-dangling":
                            return []
                        if change == "container":
                            self.docker.used.add(IMG)
                        else:
                            pos, value = {"tag": (2, True), "label": (4, "false"), "id": (0, "sha256:" + "a"*64),
                                          "age": (1, NEW)}[change]
                            self.docker.images[IMG][pos] = value
                    return self.docker(*args)

                self.invoke("--apply", docker=alter)
                self.assertFalse(self.docker.removed)

    def test_changed_after_delete_does_not_hide_partial_count(self):
        def start_runner(*args):
            if self.docker.removed:
                self.docker.containers = [["runner-second", "running", "true"]]
            return self.docker(*args)

        report = self.invoke("--apply", docker=start_runner)
        self.assertIn("runner-active", report)
        self.assertIn("removed=1", report)
        self.assertEqual(len(self.docker.removed), 1)

    def test_rfc3339_nanos(self):
        a = gc.created_ns("2026-12-02T00:00:00Z")
        b = gc.created_ns("2026-12-02T07:00:00.000000001+07:00")
        self.assertEqual(b - a, 1)

    def test_filesystem_error_not_logged(self):
        with patch.object(self.fs, "scandir", side_effect=PermissionError("private-value")):
            self.invoke("--apply", code=1)
        self.assertFalse(self.docker.removed)

    def test_cli_pin_and_redaction(self):
        with patch.object(subprocess, "run", return_value=subprocess.CompletedProcess([], 0, "", "")) as call:
            gc.docker("info", "--format", "{{.DockerRootDir}}")
            self.assertEqual(call.call_args.args[0][:3], ["/usr/bin/docker", "-H", "unix:///var/run/docker.sock"])
            self.assertNotIn("DOCKER_HOST", call.call_args.kwargs["env"])
        with patch.object(subprocess, "run", return_value=subprocess.CompletedProcess([], 1, "", "private-value")):
            self.invoke("--apply", docker=gc.docker, code=1)


if __name__ == "__main__":
    unittest.main()
