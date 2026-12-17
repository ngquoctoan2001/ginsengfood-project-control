"""N01. Kiểm cơ cấu việc chuẩn bị Tết Dương lịch 2027, bản 1."""

from collections import Counter, defaultdict
from datetime import datetime, timedelta
from decimal import Decimal


BAN_TRUOC = {"TPCN/BEAUTYSAM", "TPCN/BOJOSAM", "TPCN/NEUROSAM", "TPCN/POWERSAM"}
LOAI_CHUNG = {"POST", "BANNER", "VIDEO"}
LOI_DOC = "SESSION_READOUT"


def _gio(s):
    try:
        gio = datetime.fromisoformat(s)
    except (TypeError, ValueError):
        return None
    return gio if gio.tzinfo else None


def kiem(suat, viec, lich):
    """Chỉ trả số đếm. DONE là trạng thái việc M7, chưa chứng minh đã đăng."""
    danh_muc = {s["sku"] for s in suat}
    con_suat = {s["sku"] for s in suat if Decimal(str(s["amount"])) > 0}
    bat_dau = {}
    sai_do_dai = 0
    for p in lich:
        dau, mo, cuoi = (_gio(p[k]) for k in ("start", "public", "end"))
        if p["session"]:
            bat_dau[p["session"]] = dau
        if (not all((dau, mo, cuoi)) or mo - dau != timedelta(minutes=25)
                or cuoi - mo != timedelta(minutes=45)):
            sai_do_dai += 1
    du_lich = len(lich) == len(bat_dau) == 13
    theo_ma = defaultdict(Counter)
    loai = Counter()
    sai_gio = 0
    thieu_phien = 0
    for v in viec:
        theo_ma[v["sku"]][v["kind"], v["session"]] += 1
        loai[v["kind"]] += 1
        if v["kind"] == LOI_DOC:
            gio = bat_dau.get(v["session"])
            if gio is None:
                thieu_phien += 1
            elif _gio(v.get("due")) != gio:
                sai_gio += 1

    # Đếm đủ việc riêng với đúng giờ để khoanh vùng lỗi lịch.
    phien = {
        ma: {p for k, p in theo_ma[ma] if k == LOI_DOC}
        for ma in con_suat
    }
    mau = Counter((k, None) for k in LOAI_CHUNG)
    mau.update((LOI_DOC, p) for p in bat_dau)
    du = sum(theo_ma[ma] == mau for ma in con_suat) if du_lich else 0
    so_viec = Counter(v["sku"] for v in viec)

    def dem(nhom):
        return sum(so_viec[ma] for ma in nhom)

    return {
        "ma_m3": len(danh_muc),
        "ma_con_suat": len(con_suat),
        "ma_ban_truoc_thieu_suat": len(BAN_TRUOC - con_suat),
        "ma_du_viec": du,
        "ma_thieu_hoac_sai_viec": len(con_suat) - du,
        "ma_khong_co_viec": len(con_suat - so_viec.keys()),
        "ma_sai_tap_phien": sum(p != bat_dau.keys() for p in phien.values()),
        "phien_m3": len(bat_dau),
        "lich_m3_du_13_phien": int(du_lich),
        "phien_sai_thoi_luong": sai_do_dai,
        "loi_doc_sai_gio": sai_gio,
        "loi_doc_thieu_gio_m3": thieu_phien,
        "tong_viec": len(viec),
        "viec_ban_truoc": dem(con_suat & BAN_TRUOC),
        "viec_chuan_bi": dem(con_suat - BAN_TRUOC),
        "viec_het_suat": dem(danh_muc - con_suat),
        "viec_ngoai_danh_muc": dem(so_viec.keys() - danh_muc),
        "viec_trung": len(viec) - sum(map(len, theo_ma.values())),
        "viec_bai": loai["POST"],
        "viec_anh": loai["BANNER"],
        "viec_video": loai["VIDEO"],
        "viec_loi_doc": loai[LOI_DOC],
        "viec_done": sum(v["status"] == "DONE" for v in viec),
    }
