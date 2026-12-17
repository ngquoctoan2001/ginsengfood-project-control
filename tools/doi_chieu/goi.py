"""Đối chiếu cửa sổ xác nhận M3 và M8. Không suy ra hạn giữ kho."""

from collections import defaultdict
from datetime import datetime, timedelta, timezone


MOC = datetime.fromisoformat("2026-12-17T00:00:00+07:00")


def _utc(value):
    t = datetime.fromisoformat(value)
    if t.tzinfo is None:
        raise ValueError("Thiếu múi giờ")
    return t.astimezone(timezone.utc)


def _cua_so(row):
    return (row["program"], _utc(row["start"]), _utc(row["end"]),
            _utc(row["session_end"]) if row.get("session_end") is not None else None)


def _nhom(rows, k, ben):
    groups = defaultdict(list)
    for row in rows:
        if row.get("task"):
            groups[row["task"]].append(row)
        else:
            k["thieu_ma_" + ben] += 1
    k["trung_" + ben] = sum(len(g) > 1 for g in groups.values())
    return groups


def kiem(gui, nhan):
    """Đếm theo mã duy nhất. cap_moi = 0 nghĩa là chưa có cặp để kiểm.

    Phân kỳ theo lúc M3 gửi. Chỉ so luật khi hai đầu cùng cửa sổ.
    24/7 tạm lấy start làm mốc, cần đối chứng giờ khách chọn để nghiệm thu.
    """
    k = dict.fromkeys((
        "thieu_ma_gui", "thieu_ma_nhan", "thieu_gui", "thieu_nhan", "du_lieu_loi",
        "cap_cu", "cap_moi", "khop_cu", "khop_moi", "lech_cu", "lech_moi",
        "gh_dung_12h", "gh_lech_12h", "tu_start_24h", "tu_start_khac_24h",
    ), 0)
    a, b = _nhom(gui, k, "gui"), _nhom(nhan, k, "nhan")
    k["thieu_gui"] = len(b.keys() - a.keys())
    k["thieu_nhan"] = len(a.keys() - b.keys())
    thieu = [a[t][0].get("ket_qua") for t in a.keys() - b.keys() if len(a[t]) == 1]
    k["thieu_nhan_dry_run"] = thieu.count("TASK_ACCEPTED_DRY_RUN_ONLY")
    k["thieu_nhan_422"] = thieu.count("IVR_HTTP_422")
    k["thieu_nhan_da_tao_viec_goi"] = thieu.count("TASK_ACCEPTED_CALL_JOB_CREATED")
    for task in a.keys() & b.keys():
        if len(a[task]) != 1 or len(b[task]) != 1:
            continue
        x, y = a[task][0], b[task][0]
        try:
            ky = "moi" if _utc(x["created"]) >= MOC else "cu"
            gui_luc, nhan_luc = _cua_so(x), _cua_so(y)
        except (KeyError, TypeError, ValueError, OverflowError):
            k["du_lieu_loi"] += 1
            continue
        k["cap_" + ky] += 1
        if gui_luc != nhan_luc:
            k["lech_" + ky] += 1
            continue
        k["khop_" + ky] += 1
        if ky == "cu":
            continue
        program, start, end, session_end = gui_luc
        if end <= start:
            k["du_lieu_loi"] += 1
        elif program == "GOLDEN_HOUR" and session_end is not None:
            k["gh_dung_12h" if end - session_end == timedelta(hours=12) else "gh_lech_12h"] += 1
        elif program == "TWENTY_FOUR_SEVEN":
            k["tu_start_24h" if end - start == timedelta(days=1) else "tu_start_khac_24h"] += 1
        else:
            k["du_lieu_loi"] += 1
    return k
