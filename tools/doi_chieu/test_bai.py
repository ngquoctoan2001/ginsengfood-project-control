import unittest
from datetime import datetime, timedelta, timezone

from bai import kiem


class KiemChuongTrinh(unittest.TestCase):
    def setUp(self):
        ma = ["TPCN/" + x for x in ("BEAUTYSAM", "BOJOSAM", "NEUROSAM", "POWERSAM")]
        ma += ["B1/CS/RM/ĐX"] + [f"CHAO/{i}" for i in range(17)]
        self.suat = [dict(sku=x, amount=1) for x in ma] + [dict(sku="C9", amount=0)]
        self.lich = []
        for i in range(13):
            gio = datetime(2027, 1, 1, 10, tzinfo=timezone.utc) + timedelta(hours=i * 8)
            self.lich.append(dict(session=f"S{i}", start=gio.isoformat(),
                                  public=(gio + timedelta(minutes=25)).isoformat(),
                                  end=(gio + timedelta(minutes=70)).isoformat()))
        self.viec = []
        for sku in ma:
            for kind in ("POST", "BANNER", "VIDEO"):
                self.viec.append(dict(sku=sku, kind=kind, session=None,
                                      status="DONE" if kind == "POST" else "PENDING"))
            for p in self.lich:
                self.viec.append(dict(sku=sku, kind="SESSION_READOUT",
                                      session=p["session"], due=p["start"], status="PENDING"))

    def dem(self):
        return kiem(self.suat, self.viec, self.lich)

    def test_tach_dot_dau(self):
        self.viec[3]["due"] = "2027-01-01T17:00:00+07:00"
        k = self.dem()
        self.assertEqual((k["viec_ban_truoc"], k["viec_chuan_bi"]), (64, 288))
        self.assertEqual((k["ma_du_viec"], k["viec_done"]), (22, 22))
        self.assertEqual(k["ma_sai_tap_phien"], 0)
        self.assertEqual((k["phien_m3"], k["phien_sai_thoi_luong"], k["loi_doc_sai_gio"]), (13, 0, 0))
        self.assertTrue(all(name.isascii() and type(val) is int for name, val in k.items()))

    def test_du_dong_trung_loai(self):
        self.viec[0]["kind"] = "VIDEO"
        k = self.dem()
        self.assertEqual((k["ma_du_viec"], k["viec_trung"]), (21, 1))

    def test_du_dong_nhung_lech_phien(self):
        self.viec[3]["session"] = "sai"
        k = self.dem()
        self.assertEqual(k["ma_sai_tap_phien"], 1)
        self.assertEqual(k["ma_du_viec"], 21)

    def test_phien_lap_va_thieu(self):
        self.viec[3]["session"] = "S1"
        self.viec[-1]["session"] = None
        k = self.dem()
        self.assertEqual((k["ma_sai_tap_phien"], k["viec_trung"]), (2, 1))

    def test_tat_ca_cung_sai_lich(self):
        for v in self.viec:
            if v["session"] == "S0":
                v["session"] = "khac"
        k = self.dem()
        self.assertEqual((k["ma_du_viec"], k["ma_sai_tap_phien"]), (0, 22))

    def test_sai_gio_va_thieu_mui_gio(self):
        self.viec[3]["due"] = "2027-01-01T10:01:00Z"
        self.viec[4]["due"] = "2027-01-01T18:00:00"
        self.assertEqual(self.dem()["loi_doc_sai_gio"], 2)

    def test_lech_hai_chang_du_tong_dung(self):
        self.lich[0]["public"] = "2027-01-01T10:26:00Z"
        self.assertEqual(self.dem()["phien_sai_thoi_luong"], 1)

    def test_trung_phien_m3(self):
        self.lich[1] = self.lich[0]
        self.assertEqual(self.dem()["lich_m3_du_13_phien"], 0)

    def test_thua_ma_va_het_suat(self):
        self.viec[0]["sku"] = "C9"
        self.viec[1]["sku"] = "khac"
        k = self.dem()
        self.assertEqual((k["viec_het_suat"], k["viec_ngoai_danh_muc"]), (1, 1))
        self.assertEqual(k["viec_ban_truoc"], 62)

    def test_thieu_mau(self):
        k = kiem([], [], [])
        self.assertEqual(k["ma_du_viec"], 0)
        self.assertEqual(k["ma_ban_truoc_thieu_suat"], 4)
        k = kiem(self.suat, [], self.lich)
        self.assertEqual((k["ma_thieu_hoac_sai_viec"], k["ma_khong_co_viec"]), (22, 22))
