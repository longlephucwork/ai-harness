#!/usr/bin/env python3
"""List completed study sessions from note files (front matter + Win line).
Usage: completed_sessions.py <dir-or-files...>"""
import re, sys, pathlib

def files(args):
    for a in args:
        p = pathlib.Path(a)
        yield from (sorted(p.glob("*.md")) if p.is_dir() else [p])

rows = []
for f in files(sys.argv[1:]):
    t = f.read_text(errors="ignore")
    fm = dict(re.findall(r"^(\w+):\s*(.+)$", t.split("---")[1] if t.startswith("---") else "", re.M))
    win = re.search(r"\*\*Win:\*\*\s*(.+)", t)
    title = re.search(r"^#\s+(.+)", t, re.M)
    rows.append((fm.get("date", f.name[:10]), f.name, title.group(1) if title else "", fm.get("hours", "?"),
                 fm.get("learning_week", "?"), win.group(1) if win else ""))
for r in sorted(rows):
    print(f"{r[0]} | week {r[4]} | {r[3]}h | {r[2]} | {r[5]} | {r[1]}")
print(f"\n{len(rows)} sessions logged")
