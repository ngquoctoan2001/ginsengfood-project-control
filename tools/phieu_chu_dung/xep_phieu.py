"""Xếp phiếu Word đã lưu. Không gọi Word, sửa nội dung hoặc chạy lệnh từ ổ chung."""
from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import unicodedata
from io import BytesIO
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
V = "{http://schemas.microsoft.com/office/word/2010/wordml}"
DONE = "Đã xong"
ASK = "Chưa trả lời"
TEST = "Cần nghiệm thu"
BOTH = "Chưa trả lời và cần nghiệm thu"
WAIT = "Chờ chú Dũng"
FAIL = "Chưa đạt"
BLOCKED = "Chưa thử được"
REVIEW = "Cần kiểm tra"
NOTE = "Có ý kiến"
TAGS = (ASK, TEST, BOTH, WAIT, FAIL, BLOCKED, REVIEW, NOTE, DONE)
SHAPES = {"Q": {"A", "B", "C", "NOTE"},
          "T": {"HUMAN", "AI", "FAIL", "UNTESTED", "WAIT", "AI_NOTE", "NOTE"}}
TAG = re.compile(r"PC_([QT][1-9]\d*)_([A-Z_]+)")
LIMIT = 32 * 1024 * 1024


def plain(s):
    s = unicodedata.normalize("NFD", s.casefold().replace("đ", "d"))
    return " ".join("".join(x for x in s if not unicodedata.combining(x)).split())


def read_form(data):
    """Chỉ lấy nội dung hiện hành. Bỏ chữ đã xoá, ô mờ và bản cũ của lần sửa."""
    with ZipFile(BytesIO(data)) as doc:
        xml = doc.getinfo("word/document.xml")
        if xml.file_size > LIMIT or doc.namelist().count(xml.filename) != 1:
            raise ValueError("Không đọc được phần thân")
        body = ET.fromstring(doc.read(xml)).find(W + "body")
    if body is None:
        raise ValueError("Thiếu phần thân")
    parents = {child: p for p in body.iter() for child in p}
    hidden = {W + t for t in ("del", "moveFrom", "sdtPrChange")}

    def ancestors(n):
        while n in parents:
            n = parents[n]
            yield n

    def visible(n):
        return not any(p.tag in hidden for p in ancestors(n))

    def words(el):
        return "".join(n.text or "" for n in el.iter(W + "t") if visible(n)).strip()

    def outside_text(sdt):
        # Có thể chú bấm cuối ô trong bảng, sau vùng nhập của Word.
        cell = next((p for p in ancestors(sdt) if p.tag == W + "tc"), None)
        if cell is not None and len(list(cell.iter(W + "sdt"))) == 1:
            return words(cell)
        return words(sdt)

    groups = {}
    foreign = False
    for el in body.iter(W + "sdt"):
        if not visible(el):
            continue
        pr = el.find(W + "sdtPr")
        tag = None if pr is None else pr.find(W + "tag")
        key = TAG.fullmatch(tag.get(W + "val", "")) if tag is not None else None
        if not key:
            foreign = True
            continue
        group, name = key.groups()
        answers = groups.setdefault(group, {})
        if name in answers:
            raise ValueError("Trùng ô")
        box = pr.find(V + "checkbox")
        if name.endswith("NOTE") and box is None:
            answers[name] = "" if pr.find(W + "showingPlcHdr") is not None else plain(outside_text(el))
        else:
            flag = None if box is None else box.find(V + "checked")
            val = "" if flag is None else flag.get(V + "val", "1").lower()
            if val not in {"true", "on", "1", "false", "off", "0"}:
                raise ValueError("Ô chọn thiếu trạng thái")
            tick = val in {"true", "on", "1"}
            if words(el) not in ({"☑", "☒", "✓", "✔"} if tick else {"☐"}):
                raise ValueError("Dấu hiển thị khác trạng thái")
            answers[name] = tick
    if not groups:
        return {}
    if foreign or any(set(g) != SHAPES[k[0]] for k, g in groups.items()):
        raise ValueError("Thiếu hoặc thừa ô")
    return groups


def question(q):
    picks = [x.lower() for x in "ABC" if q[x]]
    note = q["NOTE"]
    explicit = re.fullmatch(r"(?:(?:chu )?(?:chot |chon |dong y )?(?:phuong an |cach |pa )?)([abc])[.!]?", note)
    if len(picks) > 1 or (picks and explicit and explicit[1] != picks[0]):
        return REVIEW
    if re.search(r"\b(chua (?:chot|chon|quyet)|khoan chot|cho them|xem lai da)\b", note):
        return NOTE
    if picks or explicit or re.fullmatch(r"chot\b[\s:,.–-]+\w.*", note):
        return DONE
    return NOTE if note else ASK


def asks_owner(note):
    return bool(re.search(r"\b(?:(?:cho|can|nho|doi|de|xin)(?: y kien| phe duyet| xac nhan| quyet dinh)?(?: cua)? chu\b|chu dung (?:quyet|chot|xac nhan|duyet)|chi chu\b)", note))


def result(t, owner_required):
    human, ai = t["HUMAN"], t["AI"]
    if owner_required and not human:
        return WAIT
    if (human or ai) and (t["FAIL"] or t["UNTESTED"]) or (t["FAIL"] and t["UNTESTED"]):
        return REVIEW
    if t["FAIL"]:
        return FAIL
    if t["UNTESTED"]:
        return BLOCKED
    if human:
        return DONE
    if ai:
        if re.search(r"\b(chua dat|chua thu duoc|chua thu du|khong dat|chua the ket luan)\b", t["AI_NOTE"]):
            return REVIEW
        return DONE
    return TEST


def classify(groups, wait_before=()):
    """Chỉ dấu của chú kết thúc phần đã chuyển chú. Nhớ cả khi ô chờ bị bỏ dấu."""
    waiting = set(wait_before)
    states = set()
    for key, g in groups.items():
        if key.startswith("Q"):
            states.add(question(g))
        else:
            if g["WAIT"] or asks_owner(g["AI_NOTE"]):
                waiting.add(key)
            states.add(result(g, key in waiting))
    if not states:
        raise ValueError("Thiếu phiếu")
    if ASK in states and TEST in states:
        states.add(BOTH)
    status = next(x for x in (WAIT, REVIEW, FAIL, BLOCKED, BOTH, ASK, NOTE, TEST, DONE) if x in states)
    return status, sorted(waiting)


def split_name(name):
    for tag in TAGS:
        if name.startswith(tag + " - "):
            return tag, name[len(tag) + 3:]
    return "", name


def digest(data):
    return hashlib.sha256(data).hexdigest()


def save_json(path, obj):
    stage = path.with_suffix(".writing")
    stage.write_text(json.dumps(obj, ensure_ascii=False, sort_keys=True), encoding="utf-8")
    stage.replace(path)


def free(path):
    if os.name != "nt":
        return True
    import ctypes
    from ctypes import wintypes
    lib = ctypes.WinDLL("kernel32", use_last_error=True)
    op = lib.CreateFileW
    op.restype = wintypes.HANDLE
    op.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD, wintypes.LPVOID,
                   wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
    h = op(str(path), 0x80000000, 0, None, 3, 128, None)
    if h == ctypes.c_void_p(-1).value:
        return False
    lib.CloseHandle(wintypes.HANDLE(h))
    return True


def busy(path):
    name = path.name
    return any((path.parent / ("~$" + name[i:])).exists() for i in (0, 1, 2)) or not free(path)


def scan(root: Path, state: Path):
    """Tệp lạ chỉ đọc, tệp đã lưu chuyển nguyên bản, không ghi đè nếu trùng tên."""
    root = root.resolve(strict=True)
    done = root / DONE
    if done.resolve(strict=True) != done or not done.is_dir():
        raise ValueError("Thư mục đích không đúng")
    state.mkdir(parents=True, exist_ok=True)
    report = {}
    for f in root.iterdir():
        tag, base = split_name(f.name)
        if f.name.startswith("~") or not re.fullmatch(r"\d{4}-\d\d-\d\d - .+\.docx", base, re.I):
            continue
        if " - Hướng dẫn sử dụng thư mục " in base:
            continue
        key = digest(base.casefold().encode())
        ledger = state / (key + ".json")
        try:
            if not f.is_file() or f.resolve(strict=True) != f or f.stat().st_size > LIMIT:
                report[key] = "Bỏ qua"
                continue
            if busy(f):
                report[key] = "Đang mở"
                continue
            data = f.read_bytes()
            groups = read_form(data)
            if not groups:
                report[key] = "Khác mẫu"
                continue
            last = json.loads(ledger.read_text(encoding="utf-8")) if ledger.exists() else {}
            if last and last["groups"] != sorted(groups):
                raise ValueError("Đổi số câu")
            prior = last.get("wait", [])
            if tag == WAIT and not prior:
                prior = [k for k in groups if k.startswith("T")]
            status, waits = classify(groups, prior)
            record = dict(wait=waits, groups=sorted(groups))
            if record != last:
                save_json(ledger, record)
            target = (done if status == DONE else root) / (status + " - " + base)
            if target == f:
                report[key] = status
                continue
            if target.exists() or (done / (DONE + " - " + base)).exists():
                report[key] = "Trùng tên"
                continue
            if busy(f) or f.read_bytes() != data or not free(f):
                report[key] = "Đang sửa"
                continue
            # Windows rename không thay tệp đích đã tồn tại.
            if sys.platform != "win32":
                raise RuntimeError("Chỉ chuyển phiếu trên Windows")
            f.rename(target)
            if target.read_bytes() != data:
                raise OSError("Cần kiểm bản vừa chuyển")
            report[key] = status
        except Exception as e:
            report[key] = type(e).__name__
    return report
