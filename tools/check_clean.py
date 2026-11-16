#!/usr/bin/env python3
"""Scan the portfolio for content that must not be public.

Usage: python3 tools/check_clean.py [path ...]
Exit code 0 = clean, 1 = hits found.

Two layers:
1. Generic patterns (below): amounts of money, ticket keys, emails, internal hosts.
2. A local list of names, one per line, in tools/denylist.local.txt (git-ignored).
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DENYLIST = ROOT / "tools" / "denylist.local.txt"
EXTENSIONS = {".md", ".svg", ".py", ".txt", ".html", ".json", ".yml", ".yaml"}
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
SKIP_FILES = {"denylist.local.txt", "sources.local.md"}

PATTERNS = [
    ("MONEY", re.compile(r"(?:[$€£]\s?\d[\d,.]*\s?[kKmM]?\b|\b\d[\d,.]*\s?(?:USD|EUR|GBP|k€|K€)\b)")),
    ("TICKET-KEY", re.compile(r"\b[A-Z]{2,10}-\d{1,5}\b")),
    ("EMAIL", re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")),
    ("INTERNAL-HOST", re.compile(r"(?:railway\.app|atlassian\.net|docs\.google\.com|drive\.google\.com|figma\.com/(?:design|file)|claude\.ai/artifact)", re.I)),
    ("TOKEN", re.compile(r"\b(?:psst_|ghp_|sk-)[A-Za-z0-9_-]{6,}")),
]

# Text that the generic patterns may match and that is safe to publish.
ALLOW = [
    re.compile(r"\$3 a month"),          # LLM cost of the Signal tool (own tooling)
    re.compile(r"UTF-8|ISO-\d+|GPT-\d|WCAG-\d"),
]


def load_names():
    if not DENYLIST.exists():
        print(f"WARNING: {DENYLIST.name} not found, only generic patterns run.")
        return []
    names = []
    for line in DENYLIST.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            names.append(line)
    return names


def allowed(line, start, end):
    for rx in ALLOW:
        for m in rx.finditer(line):
            if m.start() <= start and end <= m.end():
                return True
    return False


def scan(paths):
    names = load_names()
    name_rx = [(n, re.compile(r"(?<![A-Za-z])" + re.escape(n) + r"(?![A-Za-z])", re.I)) for n in names]
    hits = 0
    files = 0
    for base in paths:
        base = pathlib.Path(base)
        candidates = [base] if base.is_file() else sorted(base.rglob("*"))
        for f in candidates:
            if not f.is_file() or f.suffix not in EXTENSIONS or f.name in SKIP_FILES:
                continue
            if any(part in SKIP_DIRS for part in f.parts):
                continue
            if f.resolve() == pathlib.Path(__file__).resolve():
                continue
            files += 1
            for no, line in enumerate(f.read_text(errors="replace").splitlines(), 1):
                for label, rx in PATTERNS:
                    for m in rx.finditer(line):
                        if not allowed(line, m.start(), m.end()):
                            hits += 1
                            print(f"{f}:{no}: {label}: {m.group(0)}")
                for n, rx in name_rx:
                    if rx.search(line):
                        hits += 1
                        print(f"{f}:{no}: NAME: {n}")
    print(f"\n{files} files scanned, {hits} hits.")
    return hits


if __name__ == "__main__":
    targets = sys.argv[1:] or [ROOT]
    sys.exit(1 if scan(targets) else 0)
