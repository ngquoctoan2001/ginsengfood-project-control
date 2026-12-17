"""Đối chiếu một lần chụp tồn và lịch sử giữ hàng. Chỉ trả số đếm."""

from collections import Counter, defaultdict
from decimal import Decimal


MA = {"TPCN/BEAUTYSAM", "TPCN/BOJOSAM", "TPCN/NEUROSAM", "TPCN/POWERSAM"}


def _ton(rows):
    ton = defaultdict(lambda: [Decimal(0), Decimal(0)])
    for r in rows:
        key = (r["sku"], r["lot"], r["warehouse"], r["unit"], r["hsd"])
        ton[key][0] += Decimal(str(r["available"]))
        ton[key][1] += Decimal(str(r["reserved"]))
    return ton


def _kiem_ton(web, xuong):
    w, x = _ton(web), _ton(xuong)
    tat_ca = w.keys() | x.keys()
    khop = {k for k in w.keys() & x.keys() if all(k) and w[k] == x[k]}
    thieu = MA - ({k[0] for k in w} & {k[0] for k in x})
    dat = MA - thieu - {k[0] for k in tat_ca - khop}
    return {
        "ma_khop": len(dat),
        "ma_thieu": len(thieu),
        "ma_lech": len(MA - dat - thieu),
        "lo_khop": len(khop),
        "lo_thieu_web": len(x.keys() - w.keys()),
        "lo_thieu_xuong": len(w.keys() - x.keys()),
        "lo_lech": len((w.keys() & x.keys()) - khop),
    }


def _khop(g, ds):
    trang_thai = "RELEASED" if g["status"] == "EXPIRED" else g["status"]
    if not g["source_id"] or not g["warehouse"] or not g["unit"] or not trang_thai:
        return False
    if not ds or len(ds) != int(g["lines"]):
        return False
    if not all(p["warehouse"] == g["warehouse"] and p["unit"] == g["unit"]
               and p["status"] == trang_thai
               and p["issued"] is (trang_thai == "ISSUED") for p in ds):
        return False
    so_luong = [Decimal(str(p["quantity"])) for p in ds]
    return min(so_luong) > 0 and sum(so_luong) == Decimal(str(g["quantity"]))


def _kiem_giu(giu, phan_bo):
    dai_dien = Counter(g["allocation_id"] for g in giu)
    so_dong = Counter(p["allocation_id"] for p in phan_bo)
    theo_ma, theo_nguon = {}, defaultdict(list)
    for p in phan_bo:
        ma = p["allocation_id"]
        if ma and so_dong[ma] == 1:
            theo_ma[ma] = p
            if ma not in dai_dien:
                theo_nguon[p["source_id"]].append(p)

    # M3 chỉ lưu ID đại diện. Khi nhiều lượt cùng nguồn đều tách lô,
    # không đủ dữ kiện để gán các dòng phụ cho từng lượt.
    tach_lo = Counter(g["source_id"] for g in giu if int(g["lines"] or 0) > 1)
    khop = dong_khop = 0
    for g in giu:
        ma, nguon = g["allocation_id"], g["source_id"]
        if dai_dien[ma] != 1 or ma not in theo_ma or theo_ma[ma]["source_id"] != nguon:
            continue
        ds = [theo_ma[ma]]
        if int(g["lines"] or 0) > 1:
            if tach_lo[nguon] != 1:
                continue
            ds.extend(theo_nguon[nguon])
        if g["lines"] and _khop(g, ds):
            khop += 1
            dong_khop += len(ds)
    return {
        "giu_web": len(giu),
        "giu_khop": khop,
        "giu_chua_khop": len(giu) - khop,
        "phan_bo_xuong": len(phan_bo),
        "phan_bo_chua_khop": len(phan_bo) - dong_khop,
    }


def kiem(web, xuong, giu, phan_bo):
    """Nhận bốn danh sách đã lọc cùng phạm vi. Không tự kết luận nghiệm thu."""
    return {**_kiem_ton(web, xuong), **_kiem_giu(giu, phan_bo)}
