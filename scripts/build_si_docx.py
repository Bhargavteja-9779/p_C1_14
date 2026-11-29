#!/usr/bin/env python3
"""Build the Supporting Information .docx: title block, SI text, Supporting Tables, then Supporting Figures S1-S3 with
legends. Times New Roman 10.5 pt, single spacing, page numbers.
usage: build_si_docx.py SI.md TABLES.md LEGENDS.md FIGDIR OUT.docx TITLE"""
import sys, re, subprocess, os, tempfile, datetime
from docx import Document
from docx.shared import Pt, Cm, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
si, tabs, legs, figdir, out, title = sys.argv[1:7]
H = os.path.dirname(os.path.abspath(__file__))
tmp = tempfile.mkdtemp(); allmd = os.path.join(tmp, "all.md")
open(allmd, "w").write(open(si).read().replace("# Supporting Information\n", "", 1) + "\n\n" + open(tabs).read())
subprocess.run([sys.executable, os.path.join(H, "md_to_docx.py"), allmd, out, figdir], check=True, capture_output=True)
d = Document(out)
for p in d.paragraphs:
    for r in p.runs: r.font.size = Pt(10.5); r.font.name = "Times New Roman"
for t in d.tables:
    for row in t.rows:
        for c in row.cells:
            for p in c.paragraphs:
                for r in p.runs: r.font.size = Pt(7.5)
first = d.paragraphs[0]
def before(text, size=11, bold=False, center=False):
    p = first.insert_paragraph_before(); r = p.add_run(text); r.bold = bold; r.font.size = Pt(size); r.font.name = "Times New Roman"
    if center: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return p
before("Supporting Information", 16, True, True)
before(title, 12, True, True)
before("P. N. Bhargav Teja and Ragavan K", 11, False, True)
before("School of Computer Science and Engineering, Vellore Institute of Technology, Vellore-632014, Tamil Nadu, India", 10, False, True)
before("Correspondence: Ragavan K (ragavan.k@vit.ac.in)", 10, False, True)
d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
h = d.add_paragraph(); r = h.add_run("Supporting Figures"); r.bold = True; r.font.size = Pt(13)
text = open(legs).read().strip()
for i, (fig, f) in enumerate([("S1", "figureS1_site_methods.png"), ("S2", "figureS2_gmhi.png"), ("S3", "figureS3_mhia.png")]):
    if i: d.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    d.add_picture(os.path.join(figdir, f), width=Inches(6.3))
    m = re.search(rf"\*\*Supporting Figure {fig}\.(.*?)\*\*(.*?)(?=\n\n\*\*Supporting Figure|\Z)", text, re.S)
    p = d.add_paragraph(); r = p.add_run(f"Figure {fig}.{m.group(1)}"); r.bold = True; r.font.size = Pt(10)
    r2 = p.add_run(re.sub(r"\s*\n\s*", " ", m.group(2))); r2.font.size = Pt(10)
sec = d.sections[0]
for side in ("top_margin", "bottom_margin", "left_margin", "right_margin"): setattr(sec, side, Cm(2.0))
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
    rr = fp.add_run()
    if kind: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind); rr._r.append(e)
    else: e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt; rr._r.append(e)
cp = d.core_properties; cp.author = "P. N. Bhargav Teja; Ragavan K"; cp.last_modified_by = "Ragavan K"; cp.title = "Supporting Information"
cp.comments = ""; cp.keywords = ""; cp.subject = ""; cp.created = cp.modified = datetime.datetime(2026, 11, 29, 9, 0); cp.revision = 1
d.save(out); print("wrote", out)
