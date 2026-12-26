#!/usr/bin/env python3
"""Rebuild "Decisions to review" on the design map from every story's decisions.md. No AI needed; safe to run any time.

Usage: decisions_to_review.py <tasks_dir> <design_map.md>
Lists each SHIFTED-RIGHT decision with its question, choice and link. What the human typed under "Your call" is kept:
`keep` marks the record CONFIRMED and drops the row; anything else stays until the record's status changes.
Rows the human added themselves are kept as they are. Exit 1 = nothing written, reason on stdout.
"""
import os, re, sys
from pathlib import Path

TITLE = "## Decisions to review"
HEAD = "| Decision | Question | AI chose | Affects | Your call |\n|---|---|---|---|---|"
SECTION = re.compile(rf"^{TITLE}[^\n]*\n.*?(?=^## |\Z)", re.M | re.S)


def cells(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip())[1:-1]]


def decisions(text):
    """The Summary table as (line number, row by column name)."""
    head, out = None, []
    for n, line in enumerate(text.splitlines()):
        if line.startswith("| DEC |"):
            head = cells(line)
        elif head and re.match(r"\| DEC-\d", line):
            out.append((n, dict(zip(head, cells(line)))))
    return out


def rebuild(tasks_dir, page):
    text = page.read_text(encoding="utf-8")
    calls, own = {}, []
    old = SECTION.search(text)
    for line in (old.group().splitlines() if old else []):
        if not line.startswith("|") or line.startswith(("| Decision |", "|---")):
            continue
        m = re.match(r"\| \[(.+?)/(DEC-\d+)\]", line)
        if m and (tasks_dir / m[1] / "decisions.md").exists():
            calls[m[1], m[2]] = cells(line)[-1]
        else:
            own.append(line)
    rows, kept = [], []
    for f in sorted(tasks_dir.glob("*/decisions.md")):
        lines = f.read_text(encoding="utf-8").splitlines(keepends=True)
        changed = False
        for n, d in decisions("".join(lines)):
            if d.get("Status") != "SHIFTED-RIGHT":
                continue
            story, call = f.parent.name, calls.get((f.parent.name, d["DEC"]), "")
            if re.match(r"keep\b", call, re.I):
                lines[n] = lines[n].replace("SHIFTED-RIGHT", "CONFIRMED", 1)
                changed = True
                kept.append(f"{story}/{d['DEC']}")
                continue
            link = Path(os.path.relpath(f, page.parent)).as_posix()
            rows.append(f"| [{story}/{d['DEC']}]({link}) | {d.get('Question', '')} | {d.get('Choice') or d.get('Answer', '')} "
                        f"| {d.get('Blocks / affects', '')} | {call} |")
        if changed:
            f.write_text("".join(lines), encoding="utf-8")
    body = "\n".join([HEAD, *rows, *own]) if rows or own else "None waiting."
    new = f"{TITLE}\n\nType `keep` or `rework: <why>` under \"Your call\". This list is written by a script.\n\n{body}\n"
    if old:
        text = text[:old.start()] + new + ("\n" if text[old.end():] else "") + text[old.end():]
    else:
        text = text.rstrip("\n") + "\n\n" + new
    page.write_text(text, encoding="utf-8")
    return rows, kept


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    tasks, page = Path(sys.argv[1]), Path(sys.argv[2])
    if not tasks.is_dir() or not page.is_file():
        print(f"FAIL not found: {page if tasks.is_dir() else tasks}")
        sys.exit(1)
    rows, kept = rebuild(tasks, page)
    print(f"{len(rows)} to review; confirmed: {', '.join(kept) or 'none'}")
