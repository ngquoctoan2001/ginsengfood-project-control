"""Bản tin sáng (D-lead-069): tình hình từng người từ 3 nguồn, chỉ đọc.

  python tools/ban_tin_sang.py                      đủ người, fetch git, ghi modules/lead/ban-tin/<ngày>.md
  python tools/ban_tin_sang.py --nguoi Tài          một người (dùng cho /tinh-hinh)
  python tools/ban_tin_sang.py --module m5          một module
  python tools/ban_tin_sang.py --khong-fetch        không fetch git (nhanh)
  python tools/ban_tin_sang.py --tu-kiem            tự kiểm phần đọc sổ + tính hạn

Nguồn: (1) sổ việc giao `modules/lead/viec-giao.md` (Toàn giao qua Zalo, phiên lead ghi một dòng);
(2) Sheet theo dõi (các bạn tự ghi, đọc bằng `tools/sheet_lead.mjs doc`); (3) commit mọi nhánh remote của các repo.
"""
import argparse
import datetime as dt
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
PC = Path(__file__).resolve().parents[1]
GOC = Path(r"C:\Projects")
SO = PC / "modules" / "lead" / "viec-giao.md"
RA = PC / "modules" / "lead" / "ban-tin"
REPO = [("m12", "ginsengfood-ops-core"), ("m34 m9", "ginsengfood-business-platform"), ("m5 m6", "module5"),
        ("m7", "ginsengfood-golden-hour-video"), ("m8", "ginsengfood-ivr"), ("chung", "ginsengfood-contracts")]
# tên gọi: (tên tác giả git, tên trên Sheet, cách xưng trong tin nhắc)
NGUOI = {
    "Phúc": (["PhucApu"], "Trương Công Phúc", "em"),
    "Tài": (["Nguyễn Phát Tài"], "Nguyễn Phát Tài", "em"),
    "chú Dũng": (["Phù Tường Nguyên Dũng"], None, "chú"),
    "Toàn": (["Nguyen Quoc Toan"], "Nguyễn Quốc Toàn", None),
}
AGENT = {"module5": "Tài", "ginsengfood-business-platform": None}  # commit claude-subagent/*: theo chủ repo, mặc định Toàn
SHEET_MO = {"Chưa bắt đầu", "Đang làm", "Bị chặn"}
QL = GOC / "quan-ly-he-thong"  # hồ sơ chú Dũng, máy chú tự đẩy; chỉ đọc (D-lead-083)
NHANH_CHINH = {"ginsengfood-business-platform": "dev"}


def doc_so(text):
    rows = []
    for line in text.splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 8 and re.fullmatch(r"G-\d+", c[0]):
            rows.append(dict(ma=c[0], ngay=c[1], nguoi=c[2], module=c[3], viec=c[4], xong_khi=c[5], han=c[6], tt=c[7],
                             ghi=c[8] if len(c) > 8 else ""))
    return rows


def bang(text):
    """Dòng bảng markdown thành danh sách ô (bỏ dòng kẻ)."""
    return [[x.strip() for x in l.strip().strip("|").split("|")] for l in text.splitlines()
            if l.startswith("|") and not l.startswith("|---")]


def gy_mo(rows):
    """Góp ý GY của chú mà người được giao còn phải làm: (mã, giao cho, trạng thái)."""
    return [(c[0], c[5], c[7]) for c in rows if len(c) >= 8 and c[0].startswith("GY-")
            and c[7] not in ("Xong", "Huỷ", "Hủy", "Chờ chú duyệt")]


def ho_so_chu(fetch, since):
    """D-lead-083: hồ sơ chú Dũng trên .66 (chỉ đọc): tệp đổi 24 giờ, nhánh chudung/* chưa gộp, góp ý GY còn mở."""
    out = ["\n== Hồ sơ chú Dũng (quan-ly-he-thong, chỉ đọc) =="]
    if not (QL / ".git").exists():
        return out + [r"- chưa clone: git clone git@192.168.1.66:ssavigroup/quan-ly-he-thong.git vào C:\Projects"], []
    if fetch:
        git(QL, "pull", "--ff-only", "--quiet", timeout=180)
    log = git(QL, "log", f"--since={since}", "--name-only", "--format=@%h").splitlines()
    tep = sorted({l for l in log if l and not l.startswith("@")})
    chinh = [t for t in tep if t.endswith(("HO-SO.md", "SO-GOP-Y.md", "HO-SO-CHUNG.md"))]
    out.append(f"- 24 giờ qua: {sum(l.startswith('@') for l in log)} lần lưu, {len(tep)} tệp đổi"
               + (f"; quy tắc/góp ý đổi: {', '.join(chinh)}" if chinh else ""))
    rv = {c[2].strip("`"): c[4] for c in bang((QL / "nhat-ky-chung" / "NHAT-KY-SUA-CODE.md").read_text(encoding="utf-8"))
          if len(c) > 4 and c[2].startswith("`chudung/")}
    for _, d in REPO:
        nh = "origin/" + NHANH_CHINH.get(d, "main")
        for br in git(GOC / d, "branch", "-r", "--no-merged", nh, "--list", "origin/chudung/*").split():
            doi = git(GOC / d, "diff", "--name-only", f"{nh}...{br}").split()
            khac = git(GOC / d, "diff", "--name-only", nh, br, "--", *doi).split() if 0 < len(doi) <= 300 else doi
            sha = git(GOC / d, "rev-parse", "--short", br).strip()
            ten = br.removeprefix("origin/")
            out.append(f"- {d}: {ten} @{sha} · review: {rv.get(ten, '?')} · còn khác {len(khac)}/{len(doi)} tệp so {nh}"
                       + (" → nội dung đã vào, đóng được" if doi and not khac else ""))
    gy = gy_mo([c for f in sorted((QL / "modules").glob("*/SO-GOP-Y.md")) for c in bang(f.read_text(encoding="utf-8"))])
    return out, gy


def con_ngay(han, today):
    try:
        return (dt.datetime.strptime(han, "%d/%m/%Y").date() - today).days
    except ValueError:
        return None


def nhan_han(n):
    if n is None:
        return "chưa có hạn"
    return f"TRỄ {-n} ngày" if n < 0 else ("HẠN HÔM NAY" if n == 0 else f"còn {n} ngày")


def git(repo, *args, timeout=60):
    try:
        r = subprocess.run(["git", "--no-optional-locks", "-C", str(repo), *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=timeout)
        return r.stdout if r.returncode == 0 else ""
    except subprocess.TimeoutExpired:
        return ""


def ai_cua(author, repo_dir):
    for ten, (gits, _, _) in NGUOI.items():
        if author in gits:
            return ten
    if author.startswith("claude-subagent"):
        return AGENT.get(repo_dir, "Toàn")
    return None


def doc_sheet():
    f = Path(tempfile.gettempdir()) / "ban_tin_sheet.json"
    try:
        r = subprocess.run(["node", str(PC / "tools" / "sheet_lead.mjs"), "doc", "--json", str(f)], capture_output=True,
                           text=True, encoding="utf-8", errors="replace", timeout=180)
        if r.returncode != 0:
            return None
        return json.loads(f.read_text(encoding="utf-8"))["tasks"]
    except (subprocess.TimeoutExpired, OSError, ValueError, KeyError):
        return None
    finally:
        f.unlink(missing_ok=True)


def tin_nhac(ten, tre):
    xung = NGUOI[ten][2]
    ds = "; ".join(f"{r['viec']} (hạn {r['han']})" for r in tre)
    nang = any((con_ngay(r["han"], dt.date.today()) or 0) <= -3 for r in tre)
    if xung == "chú":
        return f"Dạ chú ơi, việc {ds} tới hạn rồi, chú xem giúp con tới đâu rồi hen."
    duoi = " Em báo anh lý do với ngày xong mới liền nghen." if nang else " Em báo anh tới đâu rồi, ngày nào xong hen."
    return f"{ten} ơi, mấy việc này quá hạn rồi nha: {ds}.{duoi}"


def ban_tin(args):
    today = dt.date.today()
    now = dt.datetime.now()
    repos = [(nhan, d) for nhan, d in REPO if not args.module or args.module.lower() in nhan]
    if not args.khong_fetch:
        for _, d in repos:
            git(GOC / d, "fetch", "--all", "--prune", "--quiet", timeout=180)
    since24, since48 = (now - dt.timedelta(hours=24)).isoformat(), (now - dt.timedelta(hours=48)).isoformat()
    commit24, commit48 = {}, {}
    for nhan, d in repos:
        for since, bang in ((since24, commit24), (since48, commit48)):
            seen = set()
            for line in git(GOC / d, "log", "--remotes", "--no-merges", f"--since={since}", "--format=%H\t%an\t%s").splitlines():
                h, a, s = (line.split("\t", 2) + ["", ""])[:3]
                ten = ai_cua(a, d)
                if ten and h not in seen:
                    seen.add(h)
                    bang.setdefault(ten, []).append((d, s))
    so = doc_so(SO.read_text(encoding="utf-8")) if SO.exists() else []
    sheet = doc_sheet()
    hom_qua = (now - dt.timedelta(hours=24)).strftime("%Y-%m-%d %H:%M")
    hai_ngay = (now - dt.timedelta(hours=48)).strftime("%Y-%m-%d %H:%M")
    out = [f"BẢN TIN SÁNG · {now:%d/%m/%Y %H:%M}" + (f" · module {args.module}" if args.module else "")]
    chu, gy = ho_so_chu(not args.khong_fetch, since24)
    if sheet is None:
        out.append("(Sheet: không đọc được lượt này)")
    nhac = []
    for ten, (_, sheet_ten, _) in NGUOI.items():
        if args.nguoi and args.nguoi.lower() not in ten.lower():
            continue
        giao = [r for r in so if r["nguoi"].lower() == ten.lower() and r["tt"] == "Đang làm"
                and (not args.module or args.module.lower() in r["module"].lower())]
        st = [t for t in (sheet or []) if sheet_ten and str(t.get("owner", "")).startswith(sheet_ten)
              and (not args.module or args.module.lower().lstrip("m") == str(t.get("module", "")).lower().lstrip("m"))]
        moi = [t for t in st if str(t.get("updatedAt", "")) >= hom_qua]
        c24, c48 = commit24.get(ten, []), commit48.get(ten, [])
        out.append(f"\n== {ten} ==")
        for r in sorted(giao, key=lambda r: (con_ngay(r["han"], today) is None, con_ngay(r["han"], today) or 0)):
            out.append(f"- [{r['ma']}] {r['viec']} — {nhan_han(con_ngay(r['han'], today))} (xong khi: {r['xong_khi']})")
        if not giao:
            out.append("- Việc giao đang mở: không có trong sổ")
        cua = [g for g in gy if ten in g[1] and (not args.module or args.module.lower() in g[0].lower())]
        if cua:
            out.append(f"- Góp ý chú (GY) còn mở: {len(cua)} — " + ", ".join(f"{m} {t}" for m, _, t in cua))
        theo_repo = {}
        for d, _ in c24:
            theo_repo[d] = theo_repo.get(d, 0) + 1
        dong = f"- 24 giờ qua: {len(c24)} commit" + (" (" + ", ".join(f"{d}: {n}" for d, n in theo_repo.items()) + ")" if c24 else "")
        if c24:
            dong += " — " + "; ".join(s[:70] for _, s in c24[:2])
        if sheet_ten and sheet is not None:
            dong += f" · Sheet cập nhật {len(moi)} task"
        out.append(dong)
        if sheet_ten and sheet is not None:
            mo = [t for t in st if t.get("status") in SHEET_MO]
            tre = [t for t in mo if t.get("dueDate") and str(t["dueDate"]) < today.isoformat()]
            cho = [t for t in st if t.get("status") == "Chờ review"]
            out.append(f"- Sheet: {len(mo)} task mở, {len(tre)} quá hạn, {len(cho)} chờ duyệt")
        im = not c48 and (not sheet_ten or sheet is None or not any(str(t.get("updatedAt", "")) >= hai_ngay for t in st))
        if im and ten != "Toàn":
            out.append("- CỜ: im lặng 2 ngày (không commit" + (", không cập nhật Sheet)" if sheet_ten else ")"))
        tre_giao = [r for r in giao if (con_ngay(r["han"], today) or 1) < 0]
        if tre_giao and NGUOI[ten][2]:
            nhac.append((ten, tin_nhac(ten, tre_giao)))
    if not args.nguoi:
        out += chu
    hop = len([p for p in (PC / "hop-thu").glob("lead-*.md")])
    out.append(f"\nChờ bạn: hộp thư lead {hop} mục chưa xử lý.")
    if nhac:
        out.append("\nTIN NHẮC SOẠN SẴN (dán Zalo):")
        out += [f"[{ten}] {t}" for ten, t in nhac]
    text = "\n".join(out) + "\n"
    if not args.nguoi and not args.module:
        RA.mkdir(parents=True, exist_ok=True)
        (RA / f"{today:%Y-%m-%d}.md").write_text(text, encoding="utf-8")
    print(text)


def tu_kiem():
    mau = "| G-001 | 03/12/2026 | Tài | M5 | sửa lỗi | code trên main | 01/12/2026 | Đang làm | |\n| khác | x |"
    r = doc_so(mau)
    assert len(r) == 1 and r[0]["nguoi"] == "Tài" and r[0]["tt"] == "Đang làm", r
    d = dt.date(2026, 12, 3)
    assert con_ngay("01/12/2026", d) == -2 and nhan_han(-2) == "TRỄ 2 ngày"
    assert nhan_han(0) == "HẠN HÔM NAY" and nhan_han(3) == "còn 3 ngày" and con_ngay("", d) is None
    assert ai_cua("claude-subagent/m5-1", "module5") == "Tài" and ai_cua("PhucApu", "x") == "Phúc"
    assert ai_cua("claude-subagent/x", "ginsengfood-business-platform") is None and ai_cua("manhth197", "x") is None
    gy = gy_mo(bang("| Mã | Ngày |\n|---|---|\n| GY-M8-001 | 15/11 | x | L | Cao | Nguyễn Quốc Toàn | — | Đã giao | b |\n"
                    "| GY-M8-002 | 16/11 | x | L | Cao | Claude sửa; Nguyễn Quốc Toàn review | — | Chờ chú duyệt | b |"))
    assert gy == [("GY-M8-001", "Nguyễn Quốc Toàn", "Đã giao")], gy
    print("ban_tin_sang: tự kiểm đạt")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--nguoi")
    ap.add_argument("--module")
    ap.add_argument("--khong-fetch", action="store_true")
    ap.add_argument("--tu-kiem", action="store_true")
    a = ap.parse_args()
    tu_kiem() if a.tu_kiem else ban_tin(a)
