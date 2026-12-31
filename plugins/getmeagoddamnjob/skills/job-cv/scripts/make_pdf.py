#!/usr/bin/env python3
"""Turn a CV or letter written as JSON into a one-page PDF with readable text.

Usage: make_pdf.py cv|letter content.json output.pdf
"""
import json
import os
import re
import sys
import unicodedata
from xml.sax.saxutils import escape

from pypdf import PdfReader
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import A4, LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

FONTS = [
    ("/usr/share/fonts/truetype/crosextra/Carlito-{}.ttf", "Regular", "Bold", "Italic"),
    ("/usr/share/fonts/truetype/liberation/LiberationSans-{}.ttf", "Regular", "Bold", "Italic"),
    ("/usr/share/fonts/truetype/liberation2/LiberationSans-{}.ttf", "Regular", "Bold", "Italic"),
]


def load_fonts():
    for pattern, *styles in FONTS:
        paths = [pattern.format(s) for s in styles]
        if all(os.path.exists(p) for p in paths):
            for name, path in zip(("Body", "Body-Bold", "Body-Italic"), paths):
                pdfmetrics.registerFont(TTFont(name, path))
            pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold",
                                          italic="Body-Italic", boldItalic="Body-Bold")
            return "Body", "Body-Bold", set(pdfmetrics.getFont("Body").face.charToGlyph)
    return "Helvetica", "Helvetica-Bold", None


FONT, BOLD, GLYPHS = load_fonts()


def all_text(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [t for k, v in value.items() if k not in ("paper", "lang") for t in all_text(v)]
    if isinstance(value, list):
        return [t for v in value for t in all_text(v)]
    return []


def check_characters(data):
    bad = set()
    for char in "".join(all_text(data)):
        if char.isspace():
            continue
        if GLYPHS is not None:
            if ord(char) not in GLYPHS:
                bad.add(char)
        else:
            try:
                char.encode("cp1252")
            except UnicodeEncodeError:
                bad.add(char)
    if bad:
        sys.exit("These characters cannot be printed, replace them: " + " ".join(sorted(bad)))


def rich(text):
    # Keep "13 %" and "20 000 €" on one line.
    text = re.sub(r"(\d) (?=[%€$£]|\d{3}\b)", "\\1\u00a0", text)
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", escape(text))


def style(size, **kw):
    kw.setdefault("fontName", FONT)
    kw.setdefault("leading", size * 1.25)
    return ParagraphStyle("s", fontSize=size, **kw)


def build_cv(data, size, width):
    out = [Paragraph(rich(data["name"]), style(size * 1.9, fontName=BOLD, alignment=TA_CENTER))]
    if data.get("headline"):
        out.append(Paragraph(rich(data["headline"]), style(size * 1.08, alignment=TA_CENTER, spaceBefore=2)))
    if data.get("contact"):
        out.append(Paragraph(rich(" | ".join(data["contact"])), style(size * 0.95, alignment=TA_CENTER, spaceBefore=2)))
    for section in data["sections"]:
        out.append(Spacer(1, size * 0.75))
        out.append(Paragraph(rich(section["title"]), style(size * 1.2, fontName=BOLD)))
        out.append(HRFlowable(width="100%", thickness=0.6, color="black", spaceBefore=2, spaceAfter=size * 0.35))
        for item in section.get("items", []):
            left = f"<b>{rich(item['title'])}</b>"
            if item.get("subtitle"):
                left += f" | <i>{rich(item['subtitle'])}</i>"
            right = ", ".join(rich(item[k]) for k in ("place", "dates") if item.get(k))
            if right:
                right_width = min(width * 0.45, 8 + pdfmetrics.stringWidth(
                    ", ".join(item[k] for k in ("place", "dates") if item.get(k)), FONT, size))
                row = Table([[Paragraph(left, style(size)), Paragraph(right, style(size, alignment=TA_RIGHT))]],
                            colWidths=[width - right_width, right_width])
                row.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                         ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 1),
                                         ("VALIGN", (0, 0), (-1, -1), "TOP")]))
                out.append(row)
            else:
                out.append(Paragraph(left, style(size)))
            for bullet in item.get("bullets", []):
                out.append(Paragraph(rich(bullet), style(size, leftIndent=11, bulletIndent=2), bulletText="\u2022"))
            out.append(Spacer(1, size * 0.4))
        for line in section.get("lines", []):
            out.append(Paragraph(rich(line), style(size)))
    return out


def build_letter(data, size, width):
    body = style(size, leading=size * 1.42, spaceAfter=size * 0.85)
    plain = style(size, leading=size * 1.35)
    out = [Paragraph(rich(data["name"]), style(size * 1.35, fontName=BOLD))]
    out += [Paragraph(rich(" | ".join(data.get("contact", []))), plain), Spacer(1, size * 1.8)]
    out += [Paragraph(rich(line), plain) for line in data.get("recipient", [])]
    out.append(Spacer(1, size * 1.2))
    if data.get("date"):
        out += [Paragraph(rich(data["date"]), plain), Spacer(1, size * 1.2)]
    if data.get("subject"):
        out.append(Paragraph(f"<b>{rich(data['subject'])}</b>", body))
    out.append(Paragraph(rich(data["greeting"]), body))
    out += [Paragraph(rich(p), body) for p in data["paragraphs"]]
    out += [Paragraph(rich(data["closing"]), body), Paragraph(rich(data["name"]), plain)]
    return out


def squash(text):
    text = unicodedata.normalize("NFKC", text.replace("**", ""))
    return re.sub(r"[\s\u2022\-]+", "", text)


def main():
    if len(sys.argv) != 4 or sys.argv[1] not in ("cv", "letter"):
        sys.exit(__doc__)
    kind, source, target = sys.argv[1:]
    with open(source, encoding="utf-8") as handle:
        data = json.load(handle)
    check_characters(data)
    paper = LETTER if str(data.get("paper", "A4")).upper() == "LETTER" else A4
    margin = 42 if kind == "cv" else 64
    sizes = [11, 10.75, 10.5, 10.25, 10, 9.75, 9.5] if kind == "cv" else [11.5, 11, 10.5, 10]
    builder = build_cv if kind == "cv" else build_letter
    for size in sizes:
        width = paper[0] - 2 * margin
        doc = SimpleDocTemplate(target, pagesize=paper, leftMargin=margin - 6, rightMargin=margin - 6,
                                topMargin=margin - 6, bottomMargin=margin - 12, title=f"{data['name']}",
                                author=data["name"], lang=data.get("lang", "en"))
        doc.build(builder(data, size, width))
        reader = PdfReader(target)
        if len(reader.pages) == 1:
            break
    else:
        os.remove(target)
        sys.exit(f"Too long for one page at {sizes[-1]} pt. Remove the least relevant lines and run again.")
    found = squash(reader.pages[0].extract_text())
    missing = [t for t in all_text(data) if squash(t) and squash(t) not in found]
    if missing:
        sys.exit("The PDF exists but these texts do not read back correctly:\n- " + "\n- ".join(missing))
    print(f"OK: {target}, 1 page, {size} pt, all text readable")


if __name__ == "__main__":
    main()
