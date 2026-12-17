import unittest

from goi import kiem


TRUA = dict(task="a", program="GOLDEN_HOUR", created="2026-12-17T00:00:00+07:00",
            start="2026-12-17T13:10:00+07:00", end="2026-12-18T01:00:00+07:00",
            session_end="2026-12-17T13:00:00+07:00")


class KiemGoi(unittest.TestCase):
    def test_khong_mau(self):
        self.assertEqual(kiem([], [])["cap_moi"], 0)

    def test_hai_phien_qua_dem_cung_thoi_diem_utc(self):
        toi = dict(TRUA, task="b", session_end="2026-12-17T21:00:00+07:00",
                   start="2026-12-17T21:10:00+07:00", end="2026-12-18T09:00:00+07:00")
        k = kiem([TRUA, toi], [dict(toi, end="2026-12-18T02:00:00Z"), TRUA])
        self.assertEqual((k["cap_moi"], k["gh_dung_12h"]), (2, 2))
        self.assertTrue(all(key.isascii() and type(n) is int for key, n in k.items()))

    def test_hai_dau_khop_nhung_qua_han_mot_giay(self):
        sai = dict(TRUA, end="2026-12-18T01:00:01+07:00")
        self.assertEqual(kiem([sai], [sai])["gh_lech_12h"], 1)

    def test_mot_giay_truoc_moc_khong_hoi_to(self):
        cu = dict(TRUA, created="2026-12-16T16:59:59Z", end="2026-12-17T19:00:00Z")
        k = kiem([cu], [dict(cu, created=TRUA["created"])])
        self.assertEqual((k["cap_moi"], k["khop_cu"], k["gh_lech_12h"]), (0, 1, 0))

    def test_hai_bon_gio_chi_la_gia_dinh(self):
        x = dict(TRUA, program="TWENTY_FOUR_SEVEN", session_end=None,
                 end="2026-12-18T13:10:00+07:00")
        y = dict(x, task="b", end="2026-12-19T13:10:00+07:00")
        k = kiem([x, y], [x, y])
        self.assertEqual((k["tu_start_24h"], k["tu_start_khac_24h"]), (1, 1))
        self.assertEqual(k["gh_dung_12h"], 0)

    def test_doi_ung_va_lap(self):
        k = kiem([TRUA, TRUA, dict(TRUA, task="b")], [TRUA, dict(TRUA, task="c")])
        self.assertEqual((k["trung_gui"], k["thieu_nhan"], k["thieu_gui"], k["cap_moi"]),
                         (1, 1, 1, 0))

    def test_sai_van_chuyen(self):
        for sua in (dict(program="TWENTY_FOUR_SEVEN"), dict(start=TRUA["session_end"]),
                    dict(end="2026-12-18T02:00:00+07:00"), dict(session_end=TRUA["start"])):
            k = kiem([TRUA], [dict(TRUA, **sua)])
            self.assertEqual((k["lech_moi"], k["gh_dung_12h"]), (1, 0))

    def test_du_lieu_khong_du(self):
        for sua in (dict(created=None), dict(start="2026-12-17T15:00:00"), dict(end="x"),
                    dict(end=TRUA["start"]), dict(session_end=None), dict(task=None)):
            x = dict(TRUA, **sua)
            self.assertEqual(kiem([x], [x])["gh_dung_12h"], 0)
