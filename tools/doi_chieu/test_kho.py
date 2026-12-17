import unittest

from kho import kiem


TON = [dict(sku="TPCN/" + ma, lot="L", warehouse="K", unit="hộp", hsd="2028-01-01",
            available=4, reserved=2)
       for ma in ("BEAUTYSAM", "BOJOSAM", "NEUROSAM", "POWERSAM")]
CHUNG = dict(source_id="S", allocation_id="A", warehouse="K", unit="hộp",
             quantity=3, status="RELEASED")
GIU = dict(CHUNG, lines=1)
PHAN = dict(CHUNG, issued=False)


class KiemKho(unittest.TestCase):
    def test_khong_co_mau(self):
        kq = kiem([], [], [], [])
        self.assertEqual(kq["ma_thieu"], 4)
        self.assertEqual(kq["giu_khop"], 0)

    def test_nhieu_vi_tri(self):
        tach = dict(TON[0], available="2.00", reserved=1)
        kq = kiem(TON, [tach, tach] + TON[1:], [GIU], [PHAN])
        self.assertEqual((kq["ma_khop"], kq["lo_khop"], kq["giu_khop"]), (4, 4, 1))
        self.assertTrue(all(type(x) is int for x in kq.values()))

    def test_lech_lo(self):
        for sua in (dict(lot="L2"), dict(warehouse="B"), dict(unit="thùng"),
                    dict(available=3), dict(reserved=1), dict(hsd="2028-01-02")):
            with self.subTest(sua=sua):
                kq = kiem(TON, [dict(TON[0], **sua)] + TON[1:], [], [])
                self.assertEqual(kq["ma_khop"], 3)

    def test_thieu_hai_chieu(self):
        kq = kiem(TON[:2], TON[1:], [], [PHAN])
        self.assertEqual((kq["lo_thieu_web"], kq["lo_thieu_xuong"]), (2, 1))
        self.assertEqual(kq["phan_bo_chua_khop"], 1)
        self.assertEqual(kiem([], [], [GIU], [])["giu_chua_khop"], 1)

    def test_nhieu_lo(self):
        g = dict(GIU, lines=2, status="EXPIRED")
        ds = [dict(PHAN, allocation_id="B", quantity=1), dict(PHAN, quantity=2)]
        self.assertEqual(kiem([], [], [g], ds)["giu_khop"], 1)
        for sua in (dict(allocation_id="C"), dict(source_id="Y"),
                    dict(quantity=2), dict(lines=1), dict(status="ISSUED")):
            with self.subTest(sua=sua):
                self.assertEqual(kiem([], [], [dict(g, **sua)], ds)["giu_khop"], 0)

    def test_cung_nguon_nhieu_lan_giu(self):
        ds = [dict(PHAN, allocation_id="B", quantity=1),
              dict(PHAN, quantity=2), dict(PHAN, allocation_id="C")]
        web = [dict(GIU, lines=2), dict(GIU, allocation_id="C")]
        self.assertEqual(kiem([], [], web, ds)["giu_khop"], 2)

    def test_xuat_phai_co_phieu(self):
        g, p = dict(GIU, status="ISSUED"), dict(PHAN, status="ISSUED")
        self.assertEqual(kiem([], [], [g], [p])["giu_khop"], 0)
        self.assertEqual(kiem([], [], [g], [dict(p, issued=True)])["giu_khop"], 1)
        self.assertEqual(kiem([], [], [GIU], [dict(PHAN, issued=True)])["giu_khop"], 0)

    def test_khong_dung_lai_mot_dong_phan_bo(self):
        self.assertEqual(kiem([], [], [GIU, GIU], [PHAN])["giu_khop"], 0)
        self.assertEqual(kiem([], [], [GIU], [PHAN, PHAN])["giu_khop"], 0)

    def test_sai_thong_tin_dong(self):
        for sua in (dict(warehouse="B"), dict(unit="g"), dict(source_id="X"),
                    dict(status="ISSUED"), dict(allocation_id=None)):
            self.assertEqual(kiem([], [], [GIU], [dict(PHAN, **sua)])["giu_khop"], 0)
