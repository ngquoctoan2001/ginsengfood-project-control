"""Chỉ dùng dữ liệu dựng sẵn. Không có kết nối mạng khi chạy kiểm."""
import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

import doc
import goi


class Doc(unittest.TestCase):
    @patch("doc.subprocess.run")
    def test_chi_doc_va_khong_de_lo_du_lieu(self, run):
        run.return_value.returncode = 0
        run.return_value.stdout = '[{"kenh":"X"},\n {"kenh":"Y"}]\n[]\n'
        self.assertEqual(len(doc.doc("m5")["trang"]), 2)
        sql = run.call_args.kwargs["input"]
        self.assertIn("REPEATABLE READ READ ONLY", sql)
        self.assertTrue(sql.endswith("ROLLBACK;"))
        self.assertIn("StrictHostKeyChecking=yes", run.call_args.args[0])
        run.return_value.returncode = 2
        run.return_value.stderr = "khong_in_loi_tho"
        stream = io.StringIO()
        with redirect_stdout(stream):
            self.assertEqual(doc.main(), 1)
        self.assertNotIn("khong_in_loi_tho", stream.getvalue())
        self.assertNotIn("K01", stream.getvalue())

    @patch("doc.subprocess.run")
    def test_khong_nhan_nguon_ngoai(self, run):
        with self.assertRaises(KeyError):
            doc.doc("khac")
        run.assert_not_called()

    def test_kenh_va_yeu_cau(self):
        j = dict(id="A", yeu_cau="R", kenh="K", so_kenh=1, ma_gia=True, dang_dung=True,
                 co_goi=False, duyet=False, da_gui=False, co_ket_qua=False)
        p = dict(id="A", yeu_cau="R")
        k = doc.video([j], [dict(kenh="K")], [p])
        self.assertEqual((k["dung_kenh"], k["bai_khop_ma"], k["da_gui"]), (1, 1, 0))
        for pages in ([], [dict(kenh="Z")], [dict(kenh="K")] * 2):
            k = doc.video([j], pages, [dict(p, yeu_cau="R2")])
            self.assertEqual((k["dung_kenh"], k["bai_khop_ma"]), (0, 0))
        self.assertNotIn("dung_kenh", doc.video([j, j], [dict(kenh="K")], []))

    def test_phan_loai_ban_gui_khong_co_cap(self):
        k = goi.kiem([dict(task="x", ket_qua="TASK_ACCEPTED_DRY_RUN_ONLY"),
                      dict(task="y", ket_qua="IVR_HTTP_422")], [])
        self.assertEqual((k["thieu_nhan"], k["thieu_nhan_dry_run"], k["thieu_nhan_422"],
                          k["thieu_nhan_da_tao_viec_goi"]), (2, 1, 1, 0))
