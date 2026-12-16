"""Lưu bản phiếu Toàn đã trình, có Track Changes và chữ đỏ, vào «Đã xong\\<ngày>» trong thư mục của Toàn trên ổ Y (D-lead-125).

Máy chú sinh lại Word trong «2. Trình ký» mỗi lượt quét, nên dấu sửa ở đó mất. Tệp người thêm vào «Đã xong» được công cụ
ổ O: của chú giữ nguyên (loại «chu»), không sinh lại.
Bản nguồn đã có dấu sửa thì chép nguyên. Bản nguồn máy đã sinh lại thì đánh dấu lại phần Toàn ghi: các dòng trong bảng
«Lần N · Người hỗ trợ ghi / Người kiểm ghi / Người nhận ghi» của lần mới nhất (trừ dòng ô bấm) thành chữ chèn, tác giả Nguyễn Quốc Toàn, màu đỏ, rồi bật Track Changes.

  python tools/phieu_ban_luu.py "<phiếu .docx>" [...] [--ghi-de]
"""
import io, re, sys, zipfile
from datetime import datetime, timezone
from pathlib import Path
from lxml import etree

sys.stdout.reconfigure(encoding="utf-8")
GOC = Path(r"Y:\NGHIÊN CỨU SẢN PHẨM MỚI\9. DEV COST\HỒ SƠ QUẢN LÝ HỆ THỐNG\10. TRAO ĐỔI VỚI TEAM")
DA_XONG = GOC / "Nguyễn Quốc Toàn – hạ tầng, quyền, máy; kiểm kỹ thuật M1–M2, M7, M8" / "Đã xong"
TAC_GIA = "Nguyễn Quốc Toàn"
W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
q = lambda t: f"{{{W}}}{t}"
# Thứ tự phần tử đứng trước w:trackRevisions trong settings.xml (Word bắt đúng thứ tự).
TRUOC_TRACK = ["writeProtection", "view", "zoom", "removePersonalInformation", "removeDateAndTime",
               "doNotDisplayPageBoundaries", "displayBackgroundShape", "printPostScriptOverText",
               "printFractionalCharacterWidth", "printFormsData", "embedTrueTypeFonts", "embedSystemFonts",
               "saveSubsetFonts", "saveFormsData", "mirrorMargins", "alignBordersAndEdges", "bordersDoNotSurroundHeader",
               "bordersDoNotSurroundFooter", "gutterAtTop", "hideSpellingErrors", "hideGrammaticalErrors",
               "activeWritingStyle", "proofState", "formsDesign", "attachedTemplate", "linkStyles",
               "stylePaneFormatFilter", "stylePaneSortMethod", "documentType", "mailMerge", "revisionView"]


def chu(el) -> str:
    return "".join(el.itertext())


def to_do(run) -> None:
    rpr = run.find(q("rPr"))
    if rpr is None:
        rpr = etree.Element(q("rPr")); run.insert(0, rpr)
    c = rpr.find(q("color"))
    if c is None:
        c = etree.SubElement(rpr, q("color"))  # shortcut: thêm cuối rPr, Word nhận được dù sai thứ tự sơ đồ; lỗi mở tệp thì xếp lại
    c.set(q("val"), "FF0000")


def danh_dau(doc: etree._Element) -> int:
    dau = [p for p in doc.iter(q("p")) if re.match(r"Lần \d+ · Người (hỗ trợ|kiểm|nhận) ghi", chu(p).strip())]
    if not dau:
        raise SystemExit("không thấy mục «Lần N · Người hỗ trợ / kiểm / nhận ghi»")
    bang = dau[-1].getnext()
    if bang is None or bang.tag != q("tbl"):
        raise SystemExit("mục người ghi không có bảng ngay sau")
    so, ngay = 0, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    for tr in bang.findall(q("tr"))[1:]:
        o = tr.findall(q("tc"))
        if len(o) < 2 or tr.find(".//" + q("sdt")) is not None:  # dòng ô bấm (Trình, Gửi AI): chữ mẫu, không phải Toàn ghi
            continue
        for run in list(o[1].iter(q("r"))):
            if not chu(run).strip():
                continue
            to_do(run)
            cha = run.getparent()
            if cha.tag == q("p"):  # chạy thường: bọc thành chữ chèn; chạy trong ô bấm chỉ tô đỏ
                ins = etree.Element(q("ins"))
                ins.set(q("id"), str(9000 + so)); ins.set(q("author"), TAC_GIA); ins.set(q("date"), ngay)
                cha.replace(run, ins); ins.append(run)
                so += 1
    return so


def bat_track(settings: etree._Element) -> None:
    if settings.find(q("trackRevisions")) is not None:
        return
    vi_tri = 0
    for i, el in enumerate(settings):
        if etree.QName(el).localname in TRUOC_TRACK:
            vi_tri = i + 1
    settings.insert(vi_tri, etree.Element(q("trackRevisions")))


def kiem(z: zipfile.ZipFile) -> tuple[bool, int]:
    return b"w:trackRevisions" in z.read("word/settings.xml"), z.read("word/document.xml").count(b"<w:ins ")


def lam(nguon: Path, ghi_de: bool) -> str:
    m = re.match(r"(\d{4}-\d{2}-\d{2}) ", nguon.name)
    if not m:
        return f"BỎ: {nguon.name} (tên không bắt đầu bằng ngày)"
    dich = DA_XONG / m.group(1) / nguon.name
    if dich.exists() and not ghi_de:
        z = zipfile.ZipFile(dich)
        if all(kiem(z)):
            return f"ĐÃ CÓ: {dich.name} (còn dấu sửa)"
    zin = zipfile.ZipFile(nguon)
    track, ins = kiem(zin)
    ra = io.BytesIO()
    with zipfile.ZipFile(ra, "w", zipfile.ZIP_DEFLATED) as zout:
        so = 0
        for it in zin.infolist():
            data = zin.read(it.filename)
            if not (track and ins) and it.filename == "word/document.xml":
                doc = etree.fromstring(data); so = danh_dau(doc)
                data = etree.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)
            elif not track and it.filename == "word/settings.xml":
                st = etree.fromstring(data); bat_track(st)
                data = etree.tostring(st, xml_declaration=True, encoding="UTF-8", standalone=True)
            zout.writestr(it, data)
    t2, i2 = kiem(zipfile.ZipFile(io.BytesIO(ra.getvalue())))
    assert t2 and i2 > 0, f"{nguon.name}: chưa bật được dấu sửa"
    dich.parent.mkdir(parents=True, exist_ok=True)
    dich.write_bytes(ra.getvalue())
    return f"{'CHÉP NGUYÊN' if track and ins else f'ĐÁNH DẤU {so} đoạn'}: {dich.name} · trackRevisions={t2} · chữ chèn={i2}"


if __name__ == "__main__":
    ghi_de = "--ghi-de" in sys.argv
    for a in [x for x in sys.argv[1:] if x != "--ghi-de"]:
        print(lam(Path(a), ghi_de))
