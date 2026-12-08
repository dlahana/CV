#!/usr/bin/env python3
"""Render a resume YAML file to PDF.

Usage:
    python build.py base/resume.yaml                     # -> base/resume.pdf
    python build.py applications/acme-scientist/resume.yaml
    python build.py --all                                # every resume.yaml in the repo

Text fields accept ReportLab inline markup: <b>, <i>, <sub>, <super>, <a href="...">.
"""
import argparse
import sys
from pathlib import Path

import yaml
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (HRFlowable, KeepTogether, ListFlowable, ListItem,
                                Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle)

NAVY = colors.HexColor("#1F3A5F")
LINK = colors.HexColor("#2A6EBB")
GREY = colors.HexColor("#444444")
BASE = 9.5

S = {
    "name": ParagraphStyle("name", fontName="Helvetica-Bold", fontSize=20, leading=24,
                           alignment=TA_CENTER, textColor=NAVY),
    "contact": ParagraphStyle("contact", fontName="Helvetica", fontSize=8, leading=11,
                              alignment=TA_CENTER, textColor=GREY),
    "section": ParagraphStyle("section", fontName="Helvetica-Bold", fontSize=10.5, leading=13,
                              textColor=NAVY, spaceBefore=8),
    "body": ParagraphStyle("body", fontName="Helvetica", fontSize=BASE, leading=BASE * 1.25),
    "org": ParagraphStyle("org", fontName="Helvetica-Bold", fontSize=BASE, leading=BASE * 1.25),
    "role": ParagraphStyle("role", fontName="Helvetica-Oblique", fontSize=BASE, leading=BASE * 1.25),
    "right": ParagraphStyle("right", fontName="Helvetica-Oblique", fontSize=BASE,
                            leading=BASE * 1.25, alignment=TA_RIGHT),
    "label": ParagraphStyle("label", fontName="Helvetica-Bold", fontSize=BASE,
                            leading=BASE * 1.25, textColor=NAVY),
    "sub": ParagraphStyle("sub", fontName="Helvetica-Bold", fontSize=BASE, leading=BASE * 1.4),
    "pub": ParagraphStyle("pub", fontName="Helvetica", fontSize=8.5, leading=10.5),
}
WIDTH = letter[0] - 1.4 * inch


def row(left, right, lstyle, rstyle=S["right"], split=0.72):
    t = Table([[Paragraph(left, lstyle), Paragraph(right or "", rstyle)]],
              colWidths=[WIDTH * split, WIDTH * (1 - split)])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 1)]))
    return t


def bullets(items, style=S["body"]):
    return ListFlowable([ListItem(Paragraph(b, style), leftIndent=12, value="•") for b in items],
                        bulletType="bullet", bulletFontSize=BASE, leftIndent=12, bulletOffsetY=-1)


def section(title, body):
    head = [Paragraph(title.upper(), S["section"]),
            HRFlowable(width="100%", thickness=0.8, color=NAVY, spaceBefore=1, spaceAfter=4)]
    if not body:
        return head
    # keep the heading with the first line of the first item so it never dangles at a page bottom
    first = body[0]
    if isinstance(first, KeepTogether):
        inner = first._content
        return [KeepTogether(head + inner[:2])] + [KeepTogether(inner[2:])] + body[1:]
    return [KeepTogether(head + [first])] + body[1:]


def render_experience(items):
    out = []
    for it in items:
        right = it.get("location", "") if it.get("role") else it.get("dates", "")
        block = [row(it["org"], right, S["org"])]
        if it.get("role"):
            block.append(row(it["role"], it.get("dates", ""), S["role"]))
        if it.get("text"):
            block.append(Paragraph(it["text"], S["body"]))
        if it.get("bullets"):
            block.append(bullets(it["bullets"]))
        block.append(Spacer(1, 3))
        out.append(KeepTogether(block))
    return out


def render_skills(items):
    data = [[Paragraph(i["label"] + ":", S["label"]), Paragraph(i["value"], S["body"])] for i in items]
    t = Table(data, colWidths=[WIDTH * 0.31, WIDTH * 0.69])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
    return [t]


def render_dated_list(items):
    out = []
    for name, detail, date in items:
        left = f"{name}, {detail}" if detail else name
        out.append(row(left, date, S["body"], split=0.78))
    return out


def render_publications(groups):
    out = []
    for g in groups:
        entries = [bullets([i], S["pub"]) for i in g["items"]]
        # keep each sub-heading with its first entry
        out.append(KeepTogether([Paragraph(g["heading"], S["sub"]), entries[0]]))
        out += entries[1:]
        out.append(Spacer(1, 2))
    return out


NOTE = ParagraphStyle("note", fontName="Helvetica-Oblique", fontSize=7.5, leading=9, textColor=GREY)


RENDERERS = {
    "experience": lambda s: render_experience(s["items"]),
    "skills": lambda s: render_skills(s["items"]),
    "dated_list": lambda s: render_dated_list(s["items"]),
    "publications": lambda s: render_publications(s["groups"])
                              + ([Paragraph(s["note"], NOTE)] if s.get("note") else []),
    "bullets": lambda s: [bullets(s["items"])],
    "text": lambda s: [Paragraph(s["text"], S["body"])],
}


def build(src: Path, out: Path | None = None):
    data = yaml.safe_load(src.read_text())
    out = out or src.with_suffix(".pdf")
    if data.get("output_name"):
        out = src.parent / data["output_name"]
    contact = "  ·  ".join(
        f'<a href="{c["url"]}" color="#2A6EBB">{c["text"]}</a>'
        if c.get("url") and not c["url"].startswith("mailto:") else c["text"]
        for c in data["contact"])
    story = [Paragraph(data["name"].upper(), S["name"]), Paragraph(contact, S["contact"]), Spacer(1, 4)]
    if data.get("summary"):
        story += section("Summary", [Paragraph(data["summary"].strip(), S["body"])])
    for sec in data["sections"]:
        story += section(sec["title"], RENDERERS[sec["type"]](sec))
    doc = SimpleDocTemplate(str(out), pagesize=letter, leftMargin=0.7 * inch, rightMargin=0.7 * inch,
                            topMargin=0.55 * inch, bottomMargin=0.55 * inch,
                            title=f'{data["name"]} - Resume', author=data["name"])
    doc.build(story)
    print(f"wrote {out}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", type=Path)
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()
    root = Path(__file__).parent
    files = sorted(root.glob("**/resume.yaml")) if args.all else args.files
    if not files:
        ap.print_help()
        sys.exit(1)
    for f in files:
        build(f)
