from pathlib import Path
import subprocess
import unittest
from unittest.mock import patch

from nguon_thu import chon_nguon


BASE, SHA, TREE = "a" * 40, "b" * 40, "c" * 40
REPO = Path("kho-thu")
GROUP = "git@192.168.1.66:ssavigroup/"


class NguonThu(unittest.TestCase):
    def setUp(self):
        self.out = {
            ("remote", "get-url", "--all", "origin"): GROUP + "ginsengfood-ops-core.git",
            ("symbolic-ref", "--quiet", "HEAD"): "refs/heads/main",
            ("rev-parse", "--verify", "refs/remotes/origin/main^{commit}"): BASE,
            ("rev-parse", "--verify", SHA + "^{commit}"): SHA,
            ("merge-base", "--is-ancestor", BASE, SHA): "",
            ("rev-parse", "--verify", SHA + "^{tree}"): TREE,
        }
        self.refs = "refs/heads/main " + "d" * 40
        mock = patch("subprocess.run", side_effect=self.git)
        self.run = mock.start()
        self.addCleanup(mock.stop)

    def git(self, command, **kwargs):
        self.assertIn("--no-lazy-fetch", command)
        self.assertIn("--no-replace-objects", command)
        args = tuple(command[command.index(str(REPO)) + 1:])
        if args[0] == "for-each-ref":
            self.assertIn("--contains=" + SHA, args)
            value = self.refs
        else:
            value = self.out[args]
        return subprocess.CompletedProcess(command, int(value is None), value or "")

    def expect_ok(self, module="m12"):
        self.assertEqual(chon_nguon(REPO, module, BASE, SHA),
                         dict(module=module, base=BASE, sha=SHA, tree=TREE))

    def test_ghim_ca_commit_cu_tren_main_noi_bo(self):
        for module, slug in (("m12", "ops-core"), ("m7", "golden-hour"), ("m8", "ivr")):
            self.out["remote", "get-url", "--all", "origin"] = GROUP + "ginsengfood-" + slug + ".git"
            self.expect_ok(module)

    def test_chi_nhan_dung_dau_mr(self):
        for prefix in ("refs/", "refs/remotes/origin/"):
            self.refs = prefix + "merge-requests/12/head " + SHA
            self.expect_ok()

    def test_chan_ref_khac_va_mr_da_doi(self):
        for ref in ("", "refs/heads/khac " + SHA, "refs/merge-requests/12/head " + TREE,
                    "refs/merge-requests/12/merge " + SHA, "refs/remotes/khac/merge-requests/12/head " + SHA):
            self.refs = ref
            with self.subTest(ref=ref), self.assertRaises(ValueError):
                chon_nguon(REPO, "m12", BASE, SHA)

    def test_chan_sai_dinh_dang_va_ban_da_gop_truoc_khi_goi_git(self):
        for module, base, sha in (("m3", BASE, SHA), ("m12", "HEAD", SHA), ("m12", BASE, "--help"),
                                  ("m12", BASE, SHA[:8]), ("m12", BASE, SHA + "\n"), ("m12", BASE, BASE)):
            with self.subTest(module=module, sha=sha), self.assertRaises(ValueError):
                chon_nguon(REPO, module, base, sha)
        self.run.assert_not_called()

    def test_chan_sai_kho_nhanh_base_lich_su_va_tree(self):
        for args, bad in (
            (("remote", "get-url", "--all", "origin"), GROUP + "ginsengfood-ivr.git"),
            (("remote", "get-url", "--all", "origin"), GROUP + "ginsengfood-ops-core.git\nkhac"),
            (("symbolic-ref", "--quiet", "HEAD"), "refs/heads/may-thu"),
            (("rev-parse", "--verify", "refs/remotes/origin/main^{commit}"), TREE),
            (("rev-parse", "--verify", SHA + "^{commit}"), TREE),
            (("merge-base", "--is-ancestor", BASE, SHA), None),
            (("rev-parse", "--verify", SHA + "^{tree}"), "thieu"),
        ):
            with self.subTest(args=args), patch.dict(self.out, {args: bad}), self.assertRaises(ValueError):
                chon_nguon(REPO, "m12", BASE, SHA)

    def test_loi_git_khong_in_thong_tin_nguon(self):
        self.run.side_effect = subprocess.TimeoutExpired("noi-bo", 10)
        with self.assertRaises(ValueError) as error:
            chon_nguon(REPO, "m12", BASE, SHA)
        self.assertNotIn("noi-bo", str(error.exception))
