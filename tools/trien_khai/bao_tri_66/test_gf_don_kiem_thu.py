"""Chạy trên Linux: python3 test_gf_don_kiem_thu.py. Chỉ dùng thư mục tạm, không đụng Docker hay khu kiểm."""
import os
import tempfile
import time
import unittest

import gf_don_kiem_thu as d

GIO = 3600


def tep(p):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").close()


class Don(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.g = os.path.realpath(t.name)
        for a in ("a", "b", "giu"):
            for x in ("back-end/pom.xml", "back-end/src/target/pom.xml", "back-end/target/classes/A.class",
                      "back-end/target/surefire-reports/TEST-A.xml", "back-end/target/do.tsv",
                      "front-end/package.json", "front-end/node_modules/next/package.json"):
                tep(f"{self.g}/{a}/{x}")
        tep(f"{self.g}/giu/GIU-LAI")
        tep(f"{self.g}/rong/front-end/package.json")
        os.mkdir(f"{self.g}/rong/front-end/node_modules")
        os.symlink(f"{self.g}/a/back-end", f"{self.g}/lien-ket")
        self.sau = time.time() + 25 * GIO

    def ten(self, dung=(), luc=None):
        return sorted(p[len(self.g) + 1:] for _, p in d.chon(self.g, set(dung), 24 * GIO, luc or self.sau))

    def test_chi_lay_do_build(self):
        self.assertEqual(self.ten(), ["a/back-end/target/classes", "a/front-end/node_modules",
                                      "b/back-end/target/classes", "b/front-end/node_modules"])

    def test_moi_dung_thi_giu(self):
        self.assertEqual(self.ten(luc=time.time() + 20 * GIO), [])

    def test_dang_dung_thi_giu(self):
        self.assertEqual(self.ten([self.g + "/a"]), ["b/back-end/target/classes", "b/front-end/node_modules"])
        self.assertNotIn("a/back-end/target/classes", self.ten([self.g + "/a/back-end/target/surefire-reports"]))
        self.assertIn("a/back-end/target/classes", self.ten([self.g + "/a/back-end2"]))

    def test_doc_gan_day_thi_giu(self):
        f = f"{self.g}/b/front-end/node_modules/next/package.json"
        os.utime(f, (self.sau - GIO, os.stat(f).st_mtime))
        self.assertNotIn("b/front-end/node_modules", self.ten())


if __name__ == "__main__":
    unittest.main()
