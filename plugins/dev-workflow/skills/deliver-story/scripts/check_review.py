#!/usr/bin/env python3
"""Fixed criteria table for an architecture review, so every scan covers the same rows with the same severity.

Usage: check_review.py new [AREA ...]             print the table to fill in (AREA: SEC REL DATA PERF API MNT OPS SUP UX; default all)
       check_review.py check <review.md> [AREA ...] [--waivers <architecture-waivers.md>]
                                                     exit 0 = complete and unchanged, 1 = fail (reasons on stdout)
Also prints a note when the references in the catalogue have expired (not a failure).
"""
import re, sys
from datetime import date
from pathlib import Path

CATALOGUE = Path(__file__).resolve().parent.parent / "references" / "standards.md"
STATUSES = {"pass", "gap", "waived", "n/a", "unknown"}
SEVERITIES = {"High", "Medium", "Low"}
HEAD = "| ID | Criterion | Severity | Severity from | Source | Status | Evidence or reason |\n|---|---|---|---|---|---|---|"


def rows(text, prefix):
    return [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.splitlines() if l.startswith(prefix)]


def catalogue(areas=()):
    """ID -> [criterion, severity, severity from, source], in catalogue order."""
    out = {r[0]: [r[1], r[2], r[3], r[5]] for r in rows(CATALOGUE.read_text(encoding="utf-8"), "| STD-")}
    unknown = set(areas) - {i.split("-")[1] for i in out}
    if unknown:
        sys.exit(f"unknown area: {', '.join(sorted(unknown))}")
    return {i: v for i, v in out.items() if not areas or i.split("-")[1] in areas}


def new(areas=()):
    return "\n".join([HEAD] + [f"| {i} | {' | '.join(v)} |  |  |" for i, v in catalogue(areas).items()])


def expired(day, today=None):
    """True for a past date; an unreadable date counts as expired."""
    try:
        return day != "none" and date.fromisoformat(day) < (today or date.today())
    except ValueError:
        return True


def references_note(today=None):
    m = re.search(r"Expires: (\S+)", CATALOGUE.read_text(encoding="utf-8"))
    day = m.group(1) if m else "missing"
    return f"NOTE: references expired ({day}): say so in the report and refresh them (rules in standards.md)" if expired(day, today) else ""


def active_waivers(text, today=None):
    """Criterion ID -> waiver IDs that are complete, approved and not expired."""
    out = {}
    for r in rows(text, "| W-"):
        if len(r) == 7 and all(r) and "<" not in r[4] and not expired(r[5], date.min) and r[5] != "none" and not expired(r[6], today):
            out.setdefault(r[1], []).append(r[0])
    return out


def check(text, areas=(), waivers=""):
    waived = active_waivers(waivers)
    want, fails, seen = catalogue(areas), [], []
    for r in rows(text, "| STD-"):
        i = r[0]
        seen.append(i)
        if len(r) != 7:
            fails.append(f"{i}: needs 7 cells, has {len(r)} (no | inside a cell)")
        elif i not in want:
            fails.append(f"{i}: not in the catalogue for this scope")
        else:
            if r[1:5] != want[i]:
                fails.append(f"{i}: criterion, severity or source differs from the catalogue (severity must be {want[i][1]})")
            if r[5] not in STATUSES:
                fails.append(f"{i}: status {r[5]!r} is not one of {', '.join(sorted(STATUSES))}")
            elif r[5] == "waived" and not any(re.search(rf"\b{w}\b", r[6]) for w in waived.get(i, [])):
                fails.append(f"{i}: waived needs the ID of an approved, unexpired waiver for this criterion")
            elif r[5] in ("pass", "gap", "waived") and not re.search(r"\S+:\d+|`[^`]+`", r[6]):
                fails.append(f"{i}: {r[5]} needs file:line or the `command` that shows it")
            elif not r[6]:
                fails.append(f"{i}: {r[5]} needs a reason")
    fails += [f"{i}: missing" for i in want if i not in seen]
    fails += [f"{i}: listed {seen.count(i)} times" for i in dict.fromkeys(seen) if seen.count(i) > 1]
    for r in rows(text, "| R-"):  # part B: ID, finding, severity, source, evidence, recommendation
        if len(r) != 6 or r[2] not in SEVERITIES or "](http" not in r[3] or not r[4]:
            fails.append(f"{r[0]}: needs finding, High/Medium/Low, a source link, evidence and a recommendation")
    return fails


if __name__ == "__main__":
    args = sys.argv[1:]
    if args[:1] == ["new"]:
        print(new(args[1:]))
    elif args[:1] == ["check"] and len(args) > 1:
        waivers = ""
        if "--waivers" in args:
            k = args.index("--waivers")
            waivers = Path(args[k + 1]).read_text(encoding="utf-8")
            del args[k:k + 2]
        problems = check(Path(args[1]).read_text(encoding="utf-8"), args[2:], waivers)
        print("\n".join(filter(None, [references_note(), "\n".join(problems) or "PASS"])))
        sys.exit(1 if problems else 0)
    else:
        sys.exit(__doc__)
