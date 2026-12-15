#!/usr/bin/env python3
"""Mechanical gate check for a deliver-story run: exit 0 = pass, 1 = fail (reasons on stdout).

Usage: check_gate.py <code-ready|all-passed|delivered> <story_folder> [--cmd "<unit test command>"]
Run it before logging the matching handoff line; a failing gate means don't log it.
"""
import re, subprocess, sys
from pathlib import Path

BUG_OPEN = {"open", "fixed", "reopened"}  # fixed-verified/closed/rejected/deferred are settled


def rows(text, prefix):
    """Table rows starting with prefix (e.g. '| BUG-') as lists of cells."""
    return [[c.strip() for c in l.strip().strip("|").split("|")] for l in text.splitlines() if l.startswith(prefix)]


def read(folder, name):
    p = Path(folder) / name
    return p.read_text() if p.exists() else None


def check(gate, folder, cmd=None):
    fails = []
    bugs = read(folder, "bugs.md")
    open_bugs = [r[0] for r in rows(bugs or "", "| BUG-") if len(r) > 3 and r[3].lower() in BUG_OPEN and r[1] != ""]
    if gate == "code-ready":
        for f in ("implement-plan.md", "coder-log.md"):
            if read(folder, f) is None:
                fails.append(f"{f} missing")
        if cmd:
            r = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            if r.returncode:
                fails.append(f"`{cmd}` failed (exit {r.returncode})")
    elif gate in ("all-passed", "delivered"):
        if open_bugs:
            fails.append("open bugs: " + ", ".join(open_bugs))
        if gate == "delivered":
            dec = read(folder, "decisions.md") or ""
            open_decs = [r[0] for r in rows(dec, "| DEC-") if len(r) > 3 and r[3] == "OPEN"]
            if open_decs:
                fails.append("open decisions: " + ", ".join(open_decs))
            log = read(folder, "handoff-log.md") or ""
            if read(folder, "testing-plan.md") and "ALL-PASSED" not in log:
                fails.append("no ALL-PASSED line in handoff-log.md")
            if not (read(folder, "delivery-summary.md") or "").strip():
                fails.append("delivery-summary.md missing or empty")
    else:
        fails.append(f"unknown gate {gate}")
    return fails


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) < 2:
        sys.exit(__doc__)
    cmd = a[a.index("--cmd") + 1] if "--cmd" in a else None
    fails = check(a[0], a[1], cmd)
    print("\n".join(f"FAIL {a[0]}: {f}" for f in fails) or f"PASS {a[0]}")
    sys.exit(1 if fails else 0)
