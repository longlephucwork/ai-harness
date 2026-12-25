#!/usr/bin/env python3
"""Architecture review: list the fixed criteria, then build the full table from short rows.

Usage: check_review.py list [AREA ...]    rules and criteria, no links (AREA: SEC REL DATA PERF API MNT OPS SUP UX; default all)
       check_review.py build <review.md> [AREA ...] [--waivers <architecture-waivers.md>]
The review holds one short row per criterion: | STD-SEC-1 | gap | src/a.ts:12 no owner check |
build checks them, replaces them by the full table (severity and links from the catalogue, gaps first) and prints
the counts. It can be run again on a built review. Exit 1 = nothing written, reasons on stdout.
"""
import re, sys
from collections import Counter
from datetime import date
from pathlib import Path

CATALOGUE = Path(__file__).resolve().parent.parent / "references" / "standards.md"
STATUSES = ["gap", "unknown", "waived", "pass", "n/a"]  # report order
SEVERITIES = ["High", "Medium", "Low"]
HEAD = "| ID | Criterion | Severity | Severity from | Source | Status | Evidence or reason |\n|---|---|---|---|---|---|---|"


def rows(text, prefix):
    return [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.splitlines() if l.startswith(prefix)]


def catalogue(areas=()):
    """ID -> [criterion, severity, severity from, signs, source], in catalogue order."""
    out = {r[0]: r[1:] for r in rows(CATALOGUE.read_text(encoding="utf-8"), "| STD-")}
    areas = {a.upper() for a in areas}
    unknown = areas - {i.split("-")[1] for i in out}
    if unknown:
        sys.exit(f"unknown area: {', '.join(sorted(unknown))}")
    return {i: v for i, v in out.items() if not areas or i.split("-")[1] in areas}


def listing(areas=()):
    rules = CATALOGUE.read_text(encoding="utf-8").split("## Rules\n")[1].split("\n## ")[0].strip()
    return "\n".join([rules, ""] + [f"{i} [{v[1]}] {v[0]}. Signs: {v[3]}" for i, v in catalogue(areas).items()])


def expired(day, today=None):
    """True for a past date; an unreadable date counts as expired."""
    try:
        return day != "none" and date.fromisoformat(day) < (today or date.today())
    except ValueError:
        return True


def references_note(today=None):
    m = re.search(r"Expires: (\S+)", CATALOGUE.read_text(encoding="utf-8"))
    day = m.group(1) if m else "missing"
    return f"NOTE: references expired ({day}): say so in the report; refreshing them is a separate task" if expired(day, today) else ""


def active_waivers(text, today=None):
    """Criterion ID -> waiver IDs that are complete, approved and not expired."""
    out = {}
    for r in rows(text, "| W-"):
        if len(r) == 7 and all(r) and "<" not in r[4] and not expired(r[5], date.min) and r[5] != "none" and not expired(r[6], today):
            out.setdefault(r[1], []).append(r[0])
    return out


def check(text, areas=(), waivers=""):
    """(problems, ID -> (status, evidence))"""
    waived, want, fails, got = active_waivers(waivers), catalogue(areas), [], {}
    for r in rows(text, "| STD-"):
        i = r[0]
        if len(r) not in (3, 7):
            fails.append(f"{i}: write | ID | status | evidence | (no | inside a cell)")
        elif i not in want:
            fails.append(f"{i}: not in the catalogue for this scope")
        elif i in got:
            fails.append(f"{i}: listed twice")
        else:
            status, why = got[i] = r[-2], r[-1]
            if status not in STATUSES:
                fails.append(f"{i}: status {status!r} is not one of {', '.join(STATUSES)}")
            elif status == "waived" and not any(re.search(rf"\b{w}\b", why) for w in waived.get(i, [])):
                fails.append(f"{i}: waived needs the ID of an approved, unexpired waiver for this criterion")
            elif status in ("gap", "waived") and not re.search(r"\S+:\d+|`[^`]+`", why):
                fails.append(f"{i}: {status} needs file:line, or in backticks what is missing")
            elif status == "pass" and not re.search(r"\S+:\d+|`[^`]+`", why):
                fails.append(f"{i}: pass needs file:line or the `search`")
            elif not why:
                fails.append(f"{i}: {status} needs a reason")
    fails += [f"{i}: missing" for i in want if not any(f.startswith(i + ":") for f in fails) and i not in got]
    for r in rows(text, "| R-"):  # research: ID, finding, severity, source, evidence, fix
        if len(r) != 6 or r[2] not in SEVERITIES or "](http" not in r[3] or not r[4]:
            fails.append(f"{r[0]}: needs finding, High/Medium/Low, a source link, evidence and a fix")
    return fails, got


def build(text, got):
    cat = catalogue()
    order = sorted(got, key=lambda i: (STATUSES.index(got[i][0]), SEVERITIES.index(cat[i][1]), list(cat).index(i)))
    table = [HEAD] + [f"| {i} | {cat[i][0]} | {cat[i][1]} | {cat[i][2]} | {cat[i][4]} | {got[i][0]} | {got[i][1]} |" for i in order]
    lines = text.replace(HEAD + "\n", "").splitlines()
    at = next(n for n, l in enumerate(lines) if l.startswith("| STD-"))
    keep = [l for l in lines[at:] if not l.startswith("| STD-")]
    return "\n".join(lines[:at] + table + keep) + "\n"


def counts(got):
    cat = catalogue()
    c = Counter((s, cat[i][1]) for i, (s, _) in got.items())
    return "; ".join(f"{s}: " + ", ".join(f"{c[s, v]} {v}" for v in SEVERITIES if c[s, v]) for s in STATUSES if any(c[s, v] for v in SEVERITIES))


if __name__ == "__main__":
    args, waivers = sys.argv[1:], ""
    if "--waivers" in args:
        k = args.index("--waivers")
        waivers = Path(args[k + 1]).read_text(encoding="utf-8")
        del args[k:k + 2]
    if args[:1] == ["list"]:
        print(listing(args[1:]))
    elif args[:1] == ["build"] and len(args) > 1:
        report = Path(args[1])
        text = report.read_text(encoding="utf-8")
        problems, got = check(text, args[2:], waivers)
        if not problems:
            report.write_text(build(text, got), encoding="utf-8")
        print("\n".join(filter(None, [references_note(), "\n".join(problems) or "PASS " + counts(got)])))
        sys.exit(1 if problems else 0)
    else:
        sys.exit(__doc__)
