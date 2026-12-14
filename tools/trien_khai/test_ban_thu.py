import io
import tarfile
import unittest
from unittest.mock import patch, Mock

import ban_thu as bt


SRC = dict(module="m12", base="a"*40, sha="b"*40, tree="c"*40)
M8 = dict(SRC, module="m8")
IMAGE = "sha256:" + "d"*64
CID = "e"*64
CODE = "apps/admin-web/src/select.tsx"
FILE = bt.RECIPES["m12"]


def row(path, mode="100644"):
    return f"{mode} blob {'a'*40} 3\t{path}\0".encode()


class Context(unittest.TestCase):
    @patch("ban_thu.git")
    @patch("ban_thu.chon_nguon", return_value=SRC)
    def test_main_doi_thi_dung(self, choose, git):
        git.side_effect = [b"", b"moi\trefs/heads/main\n"]
        with self.assertRaises(ValueError):
            bt.pin("m12", SRC["base"], SRC["sha"])
        self.assertEqual(git.call_args_list[0].args[-1], "refs/heads/main")

    @patch("ban_thu.git")
    def test_chi_lay_blob_da_ghim(self, git):
        for src, path in [(SRC, CODE), (M8, "src/Ivr.Api/CallRules.cs")]:
            dockerfile = bt.RECIPES[src["module"]]
            body = b"a"*40 + b" blob 3\nabc\n"
            git.side_effect = [path.encode()+b"\0", row(path) + row(dockerfile), body*2]
            with tarfile.open(fileobj=io.BytesIO(bt.context(src))) as t:
                self.assertEqual(t.getnames(), [path, dockerfile])
                self.assertEqual(t.extractfile(path).read(), b"abc")

    @patch("ban_thu.git")
    def test_khong_nhan_lien_ket_hay_tep_ngoai_pham_vi(self, git):
        for bad in [row("apps/admin-web/.env.local"), row("apps/admin-web/sheet.json"),
                    row("apps/admin-web/../a"), row(CODE, "120000"), row(CODE, "160000")]:
            git.side_effect = [CODE.encode(), row(FILE) + bad]
            with self.assertRaises(ValueError):
                bt.context(SRC)

    @patch("ban_thu.git")
    def test_chan_doi_cach_dung_anh_va_ban_khong_co_thay_doi(self, git):
        for change in [b"", b"pnpm-lock.yaml", b"apps/admin-web/Dockerfile", b"patches/script"]:
            git.return_value = change
            with self.assertRaises(ValueError):
                bt.context(SRC)
        self.assertEqual(git.call_count, 4)
        git.return_value = b"src/Ivr.Infrastructure/Persistence/Migrations/Init.cs"
        with self.assertRaises(ValueError):
            bt.context(M8)


class Preview(unittest.TestCase):
    @patch("ban_thu.secrets.token_hex", return_value="nonce")
    def test_mat_ket_noi_truoc_khi_nhan_id(self, nonce):
        docker = Mock(side_effect=[f"{IMAGE} {SRC['sha']} m12 {SRC['tree']} null",
                                   bt.subprocess.TimeoutExpired("run", 1), CID, IMAGE+" nonce", CID])
        with self.assertRaises(bt.subprocess.TimeoutExpired):
            bt.probe(SRC, IMAGE, docker)
        self.assertIn("label=vn.ginsengfood.yc005=nonce", docker.call_args_list[2].args)
        self.assertEqual(docker.call_args.args, ("stop", "--time", "5", CID))

    def test_khong_dung_container_sai_nhan(self):
        docker = Mock(side_effect=[CID, IMAGE+" other"])
        with self.assertRaisesRegex(ValueError, "vn.ginsengfood.yc005=nonce"):
            bt.stop_own(docker, None, "vn.ginsengfood.yc005=nonce", IMAGE)
        self.assertEqual(docker.call_count, 2)

    @patch("ban_thu.server_docker")
    @patch("sys.stderr")
    def test_giu_anh_vua_duoc_dung(self, stderr, docker):
        for refs, users in [('["tag"] []', ''), ('[] ["digest"]', ''), ('[] []', CID)]:
            docker.reset_mock()
            docker.side_effect = [IMAGE, f"{IMAGE} {SRC['sha']} m12 {SRC['tree']} null", refs, users]
            bt.remove_own_image(SRC, IMAGE)
            self.assertFalse(any(c.args[:2] == ("image","rm") for c in docker.call_args_list))

    @patch("ban_thu.transfer", side_effect=bt.subprocess.TimeoutExpired("load", 1))
    @patch("ban_thu.server_docker")
    @patch("ban_thu.pin", return_value=SRC)
    def test_chuyen_qua_han_nhung_anh_da_den(self, pin, docker, transfer):
        docker.side_effect = ["", IMAGE, f"{IMAGE} {SRC['sha']} m12 {SRC['tree']} null", "[] []", "", IMAGE]
        with self.assertRaises(bt.subprocess.TimeoutExpired):
            bt.preview(SRC, IMAGE)
        self.assertEqual(docker.call_args.args, ("image", "rm", "--no-prune", IMAGE))

    @patch("ban_thu.secrets.token_hex", return_value="nonce")
    def test_dung_rieng_va_don_dung_id(self, nonce):
        for src in (SRC, M8):
            m = src["module"]
            docker = Mock(side_effect=[
                f"{IMAGE} {src['sha']} {m} {src['tree']} null", CID, IMAGE+" true none",
                "200" if m == "m12" else "", CID, IMAGE+" nonce", CID])
            self.assertIn("GET /", bt.probe(src, IMAGE, docker))
            args = docker.call_args_list[1].args
            self.assertEqual(args[args.index("--network")+1], "none")
            self.assertEqual(args[args.index("--cap-drop")+1], "ALL")
            self.assertIn("--read-only", args)
            self.assertIn("--rm", args)
            self.assertIn("vn.ginsengfood.yc005=nonce", args)
            self.assertIn("120", args)
            self.assertFalse(set(args).intersection(["--privileged", "-p", "-v", "--mount", "--env-file"]))
            if m == "m8":
                self.assertIn("IVR_EXECUTION_MODE=MOCK", args)
                self.assertIn("REAL_CUSTOMER_CALL_ALLOWED=NO", args)
            self.assertEqual(docker.call_args.args, ("stop", "--time", "5", CID))

    def test_tu_choi_anh_khac_va_tranh_don_chung(self):
        for output in ["wrong sha", IMAGE+" wrong m12", ""]:
            docker = Mock(return_value=output)
            with self.assertRaises(ValueError):
                bt.probe(SRC, IMAGE, docker)
            self.assertEqual(docker.call_count, 1)
        docker = Mock(side_effect=[f"{IMAGE} {SRC['sha']} m12 {SRC['tree']} null", ValueError(), ""])
        with self.assertRaises(ValueError):
            bt.probe(SRC, IMAGE, docker)
        self.assertEqual(docker.call_count, 3)

    @patch("ban_thu.transfer")
    @patch("ban_thu.server_docker")
    @patch("ban_thu.pin")
    def test_doi_nguon_truoc_va_sau_khi_chuyen(self, pin, docker, transfer):
        pin.return_value = M8
        with self.assertRaises(ValueError):
            bt.preview(SRC, IMAGE)
        docker.assert_not_called()
        transfer.assert_not_called()
        pin.side_effect = [SRC, M8]
        docker.side_effect = ["", IMAGE, f"{IMAGE} {SRC['sha']} m12 {SRC['tree']} null", "[] []", "", IMAGE]
        with self.assertRaises(ValueError):
            bt.preview(SRC, IMAGE)
        transfer.assert_called_once_with(IMAGE)
        self.assertEqual(docker.call_args.args, ("image", "rm", "--no-prune", IMAGE))

    @patch("ban_thu.transfer")
    @patch("ban_thu.server_docker", return_value=IMAGE)
    @patch("ban_thu.pin", return_value=SRC)
    @patch("ban_thu.probe", side_effect=ValueError())
    def test_khong_xoa_anh_co_san(self, probe, pin, docker, transfer):
        with self.assertRaises(ValueError):
            bt.preview(SRC, IMAGE)
        transfer.assert_not_called()
        self.assertEqual(docker.call_count, 1)

    @patch("ban_thu.pin", return_value=SRC)
    @patch("ban_thu.context", return_value=b"data")
    @patch("ban_thu.preview")
    @patch("ban_thu.build")
    @patch("builtins.print")
    def test_mac_dinh_khong_dung_khong_trien_khai(self, output, build, preview, context, pin):
        with patch("sys.argv", ["ban_thu", "m12", SRC["base"], SRC["sha"]]):
            bt.main()
        build.assert_not_called()
        preview.assert_not_called()
