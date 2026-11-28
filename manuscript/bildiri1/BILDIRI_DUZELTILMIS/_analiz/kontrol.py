"""Bicim, tablo, gorsel, atif ve kelime sayisi kontrolu (orijinal vs duzeltilmis)."""
import sys, re, hashlib, zipfile
from pathlib import Path
import docx
sys.stdout.reconfigure(encoding="utf-8")
B = Path(__file__).resolve().parents[2]
pairs = [(B/"MEETCON_EGE_5_TAM_METIN_REVIZE.docx", B/"BILDIRI_DUZELTILMIS/MEETCON_EGE_5_TAM_METIN_DUZELTILMIS.docx"),
         (B/"MEETCON_EGE_5_OZET_BILDIRI_REVIZE.docx", B/"BILDIRI_DUZELTILMIS/MEETCON_EGE_5_OZET_BILDIRI_DUZELTILMIS.docx")]
def fmt(p):
    pf = p.paragraph_format
    return (p.style.name, pf.alignment, pf.line_spacing, pf.first_line_indent, pf.left_indent, pf.space_before, pf.space_after,
            tuple((r.font.name, r.font.size.pt if r.font.size else None, r.bold, r.italic) for r in p.runs))
for a, b in pairs:
    print("=====", b.name)
    da, db = docx.Document(a), docx.Document(b)
    # sayfa / bolum
    sa = [(s.page_width, s.page_height, s.left_margin, s.right_margin, s.top_margin, s.bottom_margin, s.orientation) for s in da.sections]
    sb = [(s.page_width, s.page_height, s.left_margin, s.right_margin, s.top_margin, s.bottom_margin, s.orientation) for s in db.sections]
    print("sections identical:", sa == sb, len(sb))
    # stiller.xml, header/footer, media
    za, zb = zipfile.ZipFile(a), zipfile.ZipFile(b)
    for part in sorted(set(za.namelist()) | set(zb.namelist())):
        if part == "word/document.xml": continue
        ha = hashlib.sha256(za.read(part)).hexdigest() if part in za.namelist() else None
        hb = hashlib.sha256(zb.read(part)).hexdigest() if part in zb.namelist() else None
        if ha != hb: print("  PART DIFFERS:", part)
    print("non-document parts (styles, media, headers, numbering) identical unless listed above")
    # tablolar
    print("tables:", [(len(t.rows), len(t.columns)) for t in da.tables], "->", [(len(t.rows), len(t.columns)) for t in db.tables])
    for ti, (ta, tb) in enumerate(zip(da.tables, db.tables)):
        for ri, (ra, rb) in enumerate(zip(ta.rows, tb.rows)):
            for ci, (ca, cb) in enumerate(zip(ra.cells, rb.cells)):
                if ca.text != cb.text: print(f"  table {ti} cell ({ri},{ci}): {ca.text!r} -> {cb.text!r}")
                if [fmt(p) for p in ca.paragraphs] != [fmt(p) for p in cb.paragraphs]: print(f"  table {ti} cell ({ri},{ci}) FORMAT CHANGED")
    # gorseller
    na = len(da.element.body.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip'))
    nb = len(db.element.body.findall('.//{http://schemas.openxmlformats.org/drawingml/2006/main}blip'))
    print("images:", na, "->", nb)
    # paragraf bicimleri: her yeni paragraf orijinal bir paragrafin bicimiyle ayni olmali
    fa = {fmt(p)[:7] + (tuple((x[0], x[1], x[2], x[3]) for x in fmt(p)[7][:1]),) for p in da.paragraphs}
    bad = [p.text[:50] for p in db.paragraphs if (fmt(p)[:7] + (tuple(fmt(p)[7][:1]),)) not in fa]
    print("paragraphs whose formatting has no match in original:", bad or "none")
    fonts = {(r.font.name, r.font.size.pt if r.font.size else None) for p in db.paragraphs for r in p.runs if r.text.strip()}
    print("body fonts/sizes:", fonts)
    txt = "\n".join(p.text for p in db.paragraphs)
    print("İHA/IHA occurrences:", len(re.findall(r"\bİHA\b|\bIHA\b|\bUAV\b", txt)), "| UAV only in refs:", [m for m in re.findall(r".{20}UAV.{20}", txt)])
    print("author name 'Muhammed Can Hakan Bodur' count:", txt.count("Muhammed Can Hakan Bodur") + sum(c.text.count("Muhammed Can Hakan Bodur") for t in db.tables for r in t.rows for c in r.cells))
    print("leftover 'mAP50-95' (hyphen):", txt.count("mAP50-95"))
    # ozet kelime sayilari
    for p in db.paragraphs:
        if p.text.startswith("Selecting training frames") or p.text.startswith("Drone videolarında"):
            print("abstract words:", len(p.text.split()), p.text[:30])
