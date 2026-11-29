#!/usr/bin/env python3
"""Build a submission-formatted manuscript .docx (iMeta Letter) from the manuscript Markdown and highlights.
Title page -> graphical-abstract summary + highlights -> main text -> back matter (iMeta order) -> references ->
figure legends. Times New Roman 12 pt, double spacing, 2.54 cm margins, continuous line numbers, page numbers.
usage: build_manuscript_docx.py MANUSCRIPT.md HIGHLIGHTS.md OUT.docx"""
import sys, re, datetime
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
md, hl, out = sys.argv[1:4]
T = open(md).read(); H = open(hl).read()
def section(name, nxt=None):
    s = T.index(f"## {name}\n") + len(f"## {name}\n"); e = T.index("\n## ", s) if "\n## " in T[s:] else len(T)
    return T[s:e].strip()
title = T.splitlines()[0].lstrip("# ").strip()
ga = re.search(r"\*\*Graphical-abstract summary\.\*\* (.*?)\n\n", T, re.S).group(1)
body = T[T.index("To the Editor,"):T.index("## ACKNOWLEDGMENTS")].strip()
backs = ["AUTHOR CONTRIBUTIONS", "ACKNOWLEDGMENTS", "CONFLICT OF INTEREST STATEMENT", "FUNDING", "ETHICS STATEMENT",
         "AI USE STATEMENT", "DATA AVAILABILITY STATEMENT"]
refs = section("REFERENCES"); legends = T[T.index("## FIGURE LEGENDS\n") + len("## FIGURE LEGENDS\n"):].strip()
highlights = [l[2:].strip() for l in re.sub(r"\n  ", " ", H).splitlines() if l.startswith("- ")]
words = len(re.findall(r"\S+", re.sub(r"^## .*$", "", body[:body.index("## METHODS")], flags=re.M)))

doc = Document()
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.paragraph_format.line_spacing = 2.0; st.paragraph_format.space_after = Pt(0)
sec = doc.sections[0]
for side in ("top_margin", "bottom_margin", "left_margin", "right_margin"): setattr(sec, side, Cm(2.54))
ln = OxmlElement("w:lnNumType"); ln.set(qn("w:countBy"), "1"); ln.set(qn("w:restart"), "continuous"); ln.set(qn("w:distance"), "360")
sec._sectPr.append(ln)
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
    r = fp.add_run()
    if kind: e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind); r._r.append(e)
    else: e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt; r._r.append(e)

def runs(p, text, size=None, bold=False):
    text = re.sub(r"\s*\n\s*", " ", text.strip())
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*\s][^*]*\*)", text):
        if not part: continue
        if part.startswith("**") and part.endswith("**"): r = p.add_run(part[2:-2]); r.bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2: r = p.add_run(part[1:-1]); r.italic = True
        else:
            for sp in re.split(r"([¹²³])", part):
                if sp in "¹²³" and sp: r = p.add_run({"¹": "1", "²": "2", "³": "3"}[sp]); r.font.superscript = True
                elif sp: r = p.add_run(sp); r.bold = bold or r.bold
                if sp: r.bold = bold or r.bold
        if size: r.font.size = Pt(size)
    return p
def para(text, **k):
    p = runs(doc.add_paragraph(), text, **k); p.paragraph_format.space_after = Pt(10); return p
def head(text): p = doc.add_paragraph(); r = p.add_run(text); r.bold = True; p.paragraph_format.space_before = Pt(12); return p
def pagebreak(): doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
def blocks(text):
    for b in re.split(r"\n\s*\n", text.strip()):
        b = b.strip()
        if not b or b == "---": continue
        if b.startswith("## "): head(b[3:].strip()); continue
        if b.startswith("- "):
            for item in re.split(r"\n(?=- )", b): runs(doc.add_paragraph(style="List Bullet"), item[2:])
            continue
        para(b)

# title page
p = doc.add_paragraph(); runs(p, "Article type: Letter")
p = doc.add_paragraph(); runs(p, title, size=14, bold=True); p.paragraph_format.space_before = Pt(12)
para("**Running title:** Microbiome test cut-offs do not travel")
para("P. N. Bhargav Teja¹ and Ragavan K¹*")
para("¹ School of Computer Science and Engineering, Vellore Institute of Technology, Vellore-632014, Tamil Nadu, India")
para("* **Correspondence:** Ragavan K, School of Computer Science and Engineering, Vellore Institute of Technology, "
     "Vellore-632014, Tamil Nadu, India. E-mail: ragavan.k@vit.ac.in")
para("**Keywords:** gut microbiome; diagnostic classifier; false-positive rate; specificity; population heterogeneity; "
     "calibration; health index")
para(f"**Main text:** {words:,} words; 3 figures; {len(re.findall(r'^\d+\. ', refs, re.M))} references; Supporting Information "
     "(Figures S1–S3, Tables S1–S27)")
pagebreak()
head("GRAPHICAL ABSTRACT"); para(ga)
head("HIGHLIGHTS")
for h in highlights: runs(doc.add_paragraph(style="List Bullet"), h)
pagebreak()
blocks(body)
for b in backs: head(b); blocks(section(b))
pagebreak(); head("REFERENCES")
for line in refs.splitlines():
    if line.strip():
        p = doc.add_paragraph(); runs(p, line.strip()); p.paragraph_format.left_indent = Cm(0.75); p.paragraph_format.first_line_indent = Cm(-0.75)
pagebreak(); head("FIGURE LEGENDS"); blocks(legends)
cp = doc.core_properties; cp.author = "P. N. Bhargav Teja; Ragavan K"; cp.last_modified_by = "Ragavan K"; cp.title = title
cp.comments = ""; cp.keywords = ""; cp.subject = ""; cp.created = cp.modified = datetime.datetime(2026, 11, 29, 9, 0); cp.revision = 1
doc.save(out); print("wrote", out, words, "words")
