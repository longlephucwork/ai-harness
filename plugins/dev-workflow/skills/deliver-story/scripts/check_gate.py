#!/usr/bin/env python3
"""Mechanical gate check for a deliver-story run: exit 0 = pass, 1 = fail (reasons on stdout).

Usage: check_gate.py <code-ready|all-passed|delivered|commit> <story_folder> [--cmd "<unit test command>"] [--docs <docs dir>]
Run it before logging the matching handoff line (commit: before each commit); a failing gate means don't go on.
  code-ready  plan and log exist, the testing plan exists when a tester is in scope, --cmd is given and passes,
              design.md has a filled Approach and a Mermaid diagram or a "No diagram: <why>" line,
              every part P-n in design.md has "P-n removal check: PASS" in coder-log.md
  all-passed  no open bug; the last RUN in test-report.md has no FAIL or BLOCKED case
  delivered   all-passed checks, no open decision, a summary, and ALL-PASSED / ACCEPTED / DESIGN-OK final /
              RELEASE-READY (for roles in scope) logged after the last CODE-READY or FIXED-RETEST
  commit      delivered checks, run-log.md, a filled "Design map:" line in delivery-summary.md, WRAPPED after the last DELIVERED; with --docs, no pending:<STORY> stamp
              and every SHIFTED-RIGHT decision listed as <STORY>/DEC-n outside the story folder (the design map)
"""
import re, subprocess, sys
from pathlib import Path

BUG_OPEN = {"open", "fixed", "reopened"}  # fixed-verified/closed/rejected/deferred are settled
CASE_OK = {"pass", "skipped", "waived"}
CODE_EVENTS = ("CODE-READY", "FIXED-RETEST")


def rows(text, prefix):
    """Table rows starting with prefix (e.g. '| BUG-') as lists of cells."""
    return [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.splitlines() if l.startswith(prefix)]


def read(folder, name):
    p = Path(folder) / name
    return p.read_text() if p.exists() else None


def in_scope(folder, role, file):
    """A role is in scope when scope.md marks it required; without scope.md, when its file exists."""
    r = rows(read(folder, "scope.md") or "", f"| {role} |")
    return r[0][1].strip("*` ").lower().startswith("required") if r and len(r[0]) > 1 else read(folder, file) is not None


def events(log):
    """Handoff types in order; 'DESIGN-OK final' counts as its own type."""
    out = []
    for line in log.splitlines():
        m = re.search(r"\] (\S+)(?: (final))?", line)
        if m:
            out.append("DESIGN-OK final" if m.group(1) == "DESIGN-OK" and m.group(2) else m.group(1))
    return out


def last(ev, *types):
    return max((i for i, t in enumerate(ev) if t in types), default=-1)


def check(gate, folder, cmd=None, docs=None):
    fails = []
    tester = in_scope(folder, "tester", "testing-plan.md")
    bugs = read(folder, "bugs.md")
    open_bugs = [r[0] for r in rows(bugs or "", "| BUG-") if len(r) > 3 and r[3].lower() in BUG_OPEN and r[1] != ""]
    if gate == "code-ready":
        for f in ("implement-plan.md", "coder-log.md") + (("testing-plan.md",) if tester else ()):
            if read(folder, f) is None:
                fails.append(f"{f} missing")
        log = read(folder, "coder-log.md") or ""
        design = read(folder, "design.md")
        if design is None:
            fails.append("design.md missing")
        else:
            filled = re.sub(r"<!--.*?-->", "", design, flags=re.S)  # template hints don't count
            if not any(s.strip() for s in re.findall(r"^## [^\n]*\bApproach\b[^\n]*\n(.*?)(?=^## |\Z)", filled, re.M | re.S)):
                fails.append("design.md has no filled Approach section")
            if not re.search(r"^\s*```\s*mermaid|\bNo diagram:[ \t]*[^\s<]", filled, re.M):
                fails.append("design.md has no Mermaid diagram and no `No diagram: <why>` line")
        for r in rows(design or "", "| P-"):
            if len(r) > 1 and r[1] and not re.search(rf"\b{re.escape(r[0])} removal check: PASS\b", log):
                fails.append(f"{r[0]} has no `{r[0]} removal check: PASS` in coder-log.md")
        if not cmd:
            fails.append("no --cmd given: the unit tests were not run")
        else:
            r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if r.returncode:
                fails.append(f"`{cmd}` failed (exit {r.returncode})")
    elif gate in ("all-passed", "delivered", "commit"):
        if open_bugs:
            fails.append("open bugs: " + ", ".join(open_bugs))
        if tester:
            runs = (read(folder, "test-report.md") or "").split("\n## RUN-")[1:]
            if not runs:
                fails.append("test-report.md has no RUN")
            else:
                bad = [r[0] for r in rows(runs[-1], "| ") if re.match(r"[TX]-\d", r[0]) and len(r) > 1 and r[1].lower() not in CASE_OK]
                if bad:
                    fails.append(f"RUN-{runs[-1].split()[0]} has cases not passed: " + ", ".join(bad))
        if gate != "all-passed":
            dec = read(folder, "decisions.md") or ""
            open_decs = [r[0] for r in rows(dec, "| DEC-") if len(r) > 3 and r[3] == "OPEN"]
            if open_decs:
                fails.append("open decisions: " + ", ".join(open_decs))
            if not (read(folder, "delivery-summary.md") or "").strip():
                fails.append("delivery-summary.md missing or empty")
            ev = events(read(folder, "handoff-log.md") or "")
            code = last(ev, *CODE_EVENTS)
            need = ["DESIGN-OK final"]
            if tester:
                need.append("ALL-PASSED")
            if in_scope(folder, "business-analyst", "__none__"):
                need.append("ACCEPTED")
            if in_scope(folder, "devops", "release-plan.md"):
                need.append("RELEASE-READY")
            for t in need:
                if last(ev, t) <= code:
                    fails.append(f"no {t} line after the last code change in handoff-log.md")
            if gate == "commit":
                if read(folder, "run-log.md") is None:
                    fails.append("run-log.md missing")
                if not re.search(r"\bDesign map:[ \t]*[^\s<]", read(folder, "delivery-summary.md") or ""):
                    fails.append("delivery-summary.md has no filled `Design map:` line")
                if last(ev, "DELIVERED") <= code:
                    fails.append("no DELIVERED line after the last code change")
                elif last(ev, "WRAPPED") <= last(ev, "DELIVERED"):
                    fails.append("no WRAPPED line after the last DELIVERED")
                if docs:
                    stamp = f"pending:{Path(folder).resolve().name}"
                    left = [str(p) for p in Path(docs).rglob("*.md") if stamp in p.read_text(errors="ignore")]
                    if left:
                        fails.append(f"{stamp} stamps left in: " + ", ".join(left))
                    story = Path(folder).resolve()
                    pages = "\n".join(p.read_text(errors="ignore") for p in Path(docs).resolve().rglob("*.md") if story not in p.parents)
                    unlisted = [r[0] for r in rows(dec, "| DEC-") if len(r) > 3 and r[3] == "SHIFTED-RIGHT"
                                and not re.search(rf"\b{re.escape(story.name)}/{re.escape(r[0])}\b", pages)]
                    if unlisted:
                        fails.append("decisions missing from the design map's \"Decisions to review\": " + ", ".join(unlisted))
    else:
        fails.append(f"unknown gate {gate}")
    return fails


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    opt = lambda k: a[a.index(k) + 1] if k in a else None
    fails = check(a[0], a[1], opt("--cmd"), opt("--docs"))
    print("\n".join(f"FAIL {a[0]}: {f}" for f in fails) or f"PASS {a[0]}")
    sys.exit(1 if fails else 0)
