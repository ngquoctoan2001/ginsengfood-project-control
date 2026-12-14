import hashlib
import io
import os
from pathlib import Path
import stat
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import cai


class KiemMay(unittest.TestCase):
    def test_dung_dia_chi(self):
        for host in ["192.168.1.63", "192.168.1.163", "192.168.2.63"]:
            with self.subTest(host=host), patch.object(
                cai.subprocess, "check_output", return_value=f"2: eth0 inet {host}/24 scope global"
            ):
                if host == "192.168.1.63":
                    cai.kiem_may()
                else:
                    with self.assertRaises(ValueError):
                        cai.kiem_may()

    def test_quyen(self):
        for mode, uid, gid in [
            (stat.S_IFLNK | 0o755, 0, 0),
            (stat.S_IFDIR | 0o775, 0, 0),
            (stat.S_IFDIR | 0o757, 0, 0),
            (stat.S_IFDIR | 0o755, 1000, 0),
            (stat.S_IFDIR | 0o755, 0, 1000),
            (stat.S_IFREG | 0o755, 0, 0),
        ]:
            with self.subTest(mode=mode, uid=uid, gid=gid), self.assertRaises(ValueError):
                cai.kiem_quyen(SimpleNamespace(st_mode=mode, st_uid=uid, st_gid=gid), thu_muc=True)

    def test_tep_bat_buoc_dung_quyen(self):
        cai.kiem_quyen(SimpleNamespace(st_mode=stat.S_IFDIR | 0o755, st_uid=0, st_gid=0), thu_muc=True)
        cai.kiem_quyen(SimpleNamespace(st_mode=stat.S_IFREG | 0o555, st_uid=0, st_gid=0, st_nlink=1))
        for mode, links in [(stat.S_IFLNK | 0o555, 1), (stat.S_IFREG | 0o555, 2), (stat.S_IFREG | 0o775, 1)]:
            with self.subTest(mode=mode, links=links), self.assertRaises(ValueError):
                cai.kiem_quyen(SimpleNamespace(st_mode=mode, st_uid=0, st_gid=0, st_nlink=links))


class CaiThu(unittest.TestCase):
    mau = b"noi dung gia lap\n"

    def setUp(self):
        # Chỉ dùng thư mục tạm trong phạm vi đã khoá. Không chạy tập lệnh, sudo hay máy chủ.
        folder = self.enterContext(tempfile.TemporaryDirectory(dir=Path(__file__).parent))
        self.dich = Path(folder) / "libexec" / "m7-deploy-63"
        self.enterContext(patch.object(cai, "DICH", self.dich))
        self.enterContext(patch.object(cai, "SHA256", hashlib.sha256(self.mau).hexdigest()))
        self.enterContext(patch.object(cai, "kiem_may"))
        self.enterContext(patch.object(cai, "kiem_quyen"))
        self.enterContext(patch.object(os, "geteuid", return_value=0, create=True))
        self.chmod = self.enterContext(patch.object(os, "fchmod", create=True))

    def test_xem_truoc_khong_ghi(self):
        cai.xu_ly("xem", io.BytesIO(self.mau))
        self.assertFalse(self.dich.parent.exists())
        with self.assertRaises(FileNotFoundError):
            cai.xu_ly("kiem", io.BytesIO())

    def test_sai_ban_khong_cai(self):
        with self.assertRaises(ValueError):
            cai.xu_ly("cai", io.BytesIO(self.mau + b"khac"))
        self.assertFalse(self.dich.parent.exists())

    def test_thieu_sudo_khong_cai(self):
        with patch.object(os, "geteuid", return_value=1000), self.assertRaises(PermissionError):
            cai.xu_ly("cai", io.BytesIO(self.mau))
        self.assertFalse(self.dich.parent.exists())

    def test_cai_va_doc_lai_lap_khong_ghi_de(self):
        cai.xu_ly("cai", io.BytesIO(self.mau))
        self.assertEqual(self.chmod.call_args.args[1], 0o555)
        self.assertEqual(self.dich.read_bytes(), self.mau)
        with patch.object(os, "link", side_effect=AssertionError("ghi lần hai")):
            cai.xu_ly("cai", io.BytesIO(self.mau))
        cai.xu_ly("kiem", io.BytesIO())
        self.assertEqual(list(self.dich.parent.iterdir()), [self.dich])

    def test_tu_choi_ban_dang_cai_khac(self):
        self.dich.parent.mkdir()
        self.dich.write_bytes(b"giu nguyen")
        with self.assertRaises(ValueError):
            cai.xu_ly("cai", io.BytesIO(self.mau))
        self.assertEqual(self.dich.read_bytes(), b"giu nguyen")

    def test_co_phien_khac_vua_cai(self):
        with patch.object(os, "link", side_effect=FileExistsError), self.assertRaises(FileExistsError):
            cai.xu_ly("cai", io.BytesIO(self.mau))
        self.assertEqual(list(self.dich.parent.iterdir()), [])
