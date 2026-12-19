"""Dùng đúng hai mẫu nội bộ và thư mục tạm. Không ghi lên ổ Y."""
from copy import deepcopy
from io import BytesIO
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree as ET
from zipfile import ZipFile

TOOLS = Path(__file__).resolve().parent
sys.path.insert(0, str(TOOLS))
from xep_phieu import (ASK, BLOCKED, BOTH, DONE, FAIL, NOTE, REVIEW, TEST, WAIT,
                       V, W, classify, read_form, scan, digest)
from theo_doi import publish

SAMPLES = TOOLS.parents[1] / "chung" / "mau-word"


def sample(hint):
    return next(SAMPLES.glob(f"2026-12-19 - Mẫu {hint}*.docx")).read_bytes()


def fill(data, tags):
    buf = BytesIO()
    with ZipFile(BytesIO(data)) as z, ZipFile(buf, "w") as out:
        doc = ET.fromstring(z.read("word/document.xml"))
        for s in doc.iter(W + "sdt"):
            k = s.find(W + "sdtPr/" + W + "tag").get(W + "val")
            if k not in tags:
                continue
            val = tags[k]
            t = s.find(".//" + W + "t")
            if isinstance(val, bool):
                s.find(".//" + V + "checked").set(V + "val", str(int(val)))
                t.text = "☑" if val else "☐"
            else:
                t.text = val
        out.writestr("word/document.xml", ET.tostring(doc))
    return buf.getvalue()


class Rules(unittest.TestCase):
    def setUp(self):
        self.qa, self.accept = sample("hỏi"), sample("hướng")
        self.q, self.t = read_form(self.qa), read_form(self.accept)

    def test_tracking_and_colour(self):
        for doc in [self.qa, self.accept]:
            with ZipFile(BytesIO(doc)) as z:
                settings = ET.fromstring(z.read("word/settings.xml"))
                self.assertIsNotNone(settings.find(W + "trackRevisions"))
                self.assertEqual(settings.find(W + "revisionView").get(W + "insDel"), "1")
                root = ET.fromstring(z.read("word/document.xml"))
                for el in root.iter(W + "sdt"):
                    self.assertEqual(el.find(".//" + W + "color").get(W + "val"), "FF0000")

    def test_choice(self):
        for picks, words, want in [("", "", ASK), ("A", "", DONE), ("C", "Lưu ý", DONE),
                                   ("", "Chốt làm cách khác", DONE), ("", "Để xem", NOTE),
                                   ("", "Chọn B", DONE), ("AC", "", REVIEW), ("C", "Chọn A", REVIEW)]:
            with self.subTest(picks=picks, words=words):
                edits = {"PC_Q1_" + p: True for p in picks}
                edits["PC_Q1_NOTE"] = words
                self.assertEqual(classify(read_form(fill(self.qa, edits)))[0], want)

    def test_two_questions(self):
        self.q["Q2"] = deepcopy(self.q["Q1"])
        self.q["Q1"]["B"] = True
        self.assertEqual(classify(self.q)[0], ASK)
        self.q["Q2"]["C"] = True
        self.assertEqual(classify(self.q)[0], DONE)

    def test_mixed(self):
        g = self.q | self.t
        self.assertEqual(classify(g)[0], BOTH)
        g["T1"]["AI"] = True
        self.assertEqual(classify(g)[0], ASK)
        g["Q1"]["A"] = True
        self.assertEqual(classify(g)[0], DONE)
        g["T1"]["AI"] = False
        self.assertEqual(classify(g)[0], TEST)

    def test_result(self):
        for checked, want in [([], TEST), (["HUMAN"], DONE), (["AI"], DONE), (["FAIL"], FAIL),
                              (["UNTESTED"], BLOCKED), (["WAIT", "AI"], WAIT),
                              (["HUMAN", "WAIT"], DONE), (["FAIL", "HUMAN"], REVIEW)]:
            with self.subTest(checked=checked):
                t = deepcopy(self.t)
                t["T1"].update(dict.fromkeys(checked, True))
                self.assertEqual(classify(t)[0], want)

    def test_text_escalation(self):
        t = read_form(fill(self.accept, {"PC_T1_AI_NOTE": "Cần chờ chú Dũng quyết định.", "PC_T1_AI": True}))
        self.assertEqual(classify(t), (WAIT, ["T1"]))
        t["T1"]["AI_NOTE"] = ""
        self.assertEqual(classify(t, ["T1"])[0], WAIT)
        t["T1"]["HUMAN"] = True
        self.assertEqual(classify(t, ["T1"])[0], DONE)

    @unittest.skipUnless(sys.platform == "win32", "Dùng cơ chế đổi tên của Windows")
    def test_folder(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp) / "Toàn cần Chú xem và trả lời"
            state = Path(tmp) / "chạy thử"
            (root / DONE).mkdir(parents=True)
            name = "2026-12-19 - Thử.docx"
            f = root / name
            f.write_bytes(self.accept)
            lock = root / ("~$" + f.name[2:])
            lock.touch()
            self.assertEqual(list(scan(root, state).values()), ["Đang mở"])
            lock.unlink()
            scan(root, state)
            f = root / (TEST + " - " + name)
            self.assertEqual(f.read_bytes(), self.accept)
            f.write_bytes(fill(self.accept, {"PC_T1_WAIT": True}))
            scan(root, state)
            f = root / (WAIT + " - " + name)
            self.assertTrue(f.exists())
            f.write_bytes(fill(self.accept, {"PC_T1_AI": True}))
            self.assertEqual(list(scan(root, state).values()), [WAIT])
            data = fill(self.accept, {"PC_T1_HUMAN": True})
            f.write_bytes(data)
            target = root / DONE / (DONE + " - " + name)
            target.write_bytes(b"ban cu")
            self.assertEqual(list(scan(root, state).values()), ["Trùng tên"])
            self.assertEqual(target.read_bytes(), b"ban cu")
            target.unlink()
            scan(root, state)
            self.assertFalse(f.exists())
            self.assertEqual(target.read_bytes(), data)
            self.assertFalse(scan(root, state))

    def test_stale_snapshot(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            f = root / "2026-12-19 - Thử.docx"
            f.write_bytes(self.accept)
            self.assertEqual(publish(root, f.name, self.qa, digest(b"cu")), "Đã thay đổi, cần đối chiếu")
            self.assertEqual(f.read_bytes(), self.accept)


if __name__ == "__main__":
    unittest.main()
