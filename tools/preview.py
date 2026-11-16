#!/usr/bin/env python3
"""Local preview of a README, close to the GitHub look. No network call.

Usage: python3 tools/preview.py case-studies/01-product-signal/README.md
Writes preview.local.html next to the README (git-ignored) and prints its path.
Supports only the Markdown used in this repo: headings, paragraphs, lists, images, links, bold, code, tables, raw HTML lines.
"""
import html
import pathlib
import re
import sys

CSS = """
body{font-family:-apple-system,'Segoe UI',Helvetica,Arial,sans-serif;max-width:900px;margin:40px auto;padding:0 24px;
color:#1f2328;line-height:1.55;font-size:16px;background:#fff}
h1{font-size:2em;border-bottom:1px solid #d1d9e0;padding-bottom:.3em}
h2{font-size:1.5em;border-bottom:1px solid #d1d9e0;padding-bottom:.3em;margin-top:1.6em}
img{max-width:100%;border:1px solid #d1d9e0;border-radius:6px}
code{background:#eff1f3;padding:.15em .35em;border-radius:4px;font-size:.9em}
table{border-collapse:collapse}td,th{border:1px solid #d1d9e0;padding:6px 12px;vertical-align:top}
a{color:#0969da}
"""


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"!\[([^\]]*)\]\(([^)]+)\)", r'<img alt="\1" src="\2">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def render(md):
    out, lines, i = [], md.splitlines(), 0
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.lstrip().startswith("<"):
            out.append(line)
            i += 1
        elif line.startswith("#"):
            n = len(line) - len(line.lstrip("#"))
            out.append(f"<h{n}>{inline(line[n:].strip())}</h{n}>")
            i += 1
        elif re.match(r"^(- |\d+\. )", line):
            tag = "ul" if line.startswith("- ") else "ol"
            out.append(f"<{tag}>")
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
                out.append("<li>" + inline(re.sub(r"^(- |\d+\. )", "", lines[i])) + "</li>")
                i += 1
            out.append(f"</{tag}>")
        elif line.startswith("|"):
            out.append("<table>")
            first = True
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    tag = "th" if first else "td"
                    out.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in cells) + "</tr>")
                    first = False
                i += 1
            out.append("</table>")
        else:
            para = []
            while i < len(lines) and lines[i].strip() and not re.match(r"^(#|- |\d+\. |\||<)", lines[i]):
                para.append(lines[i])
                i += 1
            out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "\n".join(out)


if __name__ == "__main__":
    src = pathlib.Path(sys.argv[1]).resolve()
    dst = src.parent / "preview.local.html"
    dst.write_text(f"<!doctype html><meta charset='utf-8'><title>Preview</title><style>{CSS}</style>\n{render(src.read_text())}\n")
    print(dst)
