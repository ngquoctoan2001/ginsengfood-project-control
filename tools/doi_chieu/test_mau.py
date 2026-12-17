import unittest

import mau


class Mau(unittest.TestCase):
    def test_kenh(self):
        self.assertEqual(mau.phieu_giu(), (2, 1, 1))

    def test_ma(self):
        ds = [dict(sku=s, amount=1) for s in ("TPCN/NEUROSAM", "B1/CS/RM/ĐX", "MOCK-SELLABLE")]
        self.assertEqual(mau.ma_video(ds + [dict(sku="KHONG/SUAT", amount=0)]),
                         dict(ma_co_suat=3, m7_tu_choi=2, m5_tu_choi=1, hai_ben_nhan=1))
