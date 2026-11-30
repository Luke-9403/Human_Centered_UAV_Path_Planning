#!/usr/bin/env python3
"""Render the four-page Korean introduction using Pandoc and WeasyPrint 66."""
from pathlib import Path
import subprocess
from weasyprint import HTML

ROOT = Path(__file__).resolve().parents[1]
source = (ROOT / "research_brief.md").read_text(encoding="utf-8")
pages = source.split("<!-- PAGEBREAK -->")
if len(pages) != 4:
    raise SystemExit("Expected exactly four page sections")
css = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; color: #1d2939; font-family: 'Noto Sans CJK KR', sans-serif; }
.page { width: 210mm; height: 297mm; padding: 16mm 18mm 17mm;
        break-after: page; position: relative; font-size: 10pt; line-height: 1.65; }
.page:last-child { break-after: auto; }
h1 { color: #143c55; font-size: 21pt; line-height: 1.3; margin: 0 0 3mm; letter-spacing: -.6px; }
h2 { color: #327b87; font-size: 12pt; line-height: 1.45; margin: 0 0 5mm; font-weight: 500; }
h3 { color: #143c55; font-size: 11pt; line-height: 1.45; margin: 5mm 0 2mm; }
p { margin: 2mm 0; word-break: keep-all; overflow-wrap: break-word; }
ul { padding-left: 4.5mm; margin: 2mm 0; }
li { margin-bottom: 1.5mm; word-break: keep-all; }
table { width: 100%; border-collapse: collapse; font-size: 9pt; line-height: 1.55; margin: 3mm 0; }
th { background: #eaf2f4; color: #143c55; text-align: left; }
td, th { padding: 2mm; border-bottom: 1px solid #cddbe0; vertical-align: top; word-break: keep-all; }
strong { font-weight: 700; } em { color: #527083; font-size: 8.7pt; }
code { font-size: 8pt; overflow-wrap: anywhere; }
.footer { position: absolute; left: 18mm; right: 18mm; bottom: 9mm;
          border-top: 1px solid #cddbe0; padding-top: 2mm; color: #527083; font-size: 8pt;
          display: flex; justify-content: space-between; }
"""
sections = []
for i, page in enumerate(pages, 1):
    rendered = subprocess.run(
        ["pandoc", "--from=markdown", "--to=html5"], input=page,
        capture_output=True, text=True, check=True).stdout
    sections.append(f'<section class="page">{rendered}<div class="footer">'
                    f'<span>Human-Centered Aerial Robotics · Research Concept</span>'
                    f'<span>{i} / 4</span></div></section>')
out = ROOT / "docs"
out.mkdir(exist_ok=True)
html = out / "research_brief.html"
html.write_text('<!doctype html><html lang="ko"><meta charset="utf-8">'
                '<title>Human-Centered Aerial Robotics</title>'
                f'<style>{css}</style><body>{"".join(sections)}</body></html>', encoding="utf-8")
HTML(filename=str(html)).write_pdf(out / "research_brief.pdf")
print(out / "research_brief.pdf")
