#!/usr/bin/env python3
"""Summarise where the learner is, from the learning hub's notes.

Usage: gather_context.py [HUB_DIR]   (default: current directory)
Prints: latest weekly log, the last 3 session notes (front matter + Win + Next step),
and per-milestone last learning_week and total hours. Read-only; writes nothing.
"""
import re, sys
from pathlib import Path

hub = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
sessions = sorted((hub / "sessions").glob("*.md"))
logs = sorted((hub / "log").glob("*.md"))

def front(text):
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    d = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                d[k.strip()] = v.strip()
    return d

def section(text, head):
    m = re.search(rf"^(\*\*{head}:\*\*.*?$|## {head}\n.*?)(?=\n## |\Z)", text, re.S | re.M)
    return m.group(1).strip() if m else ""

print("== Latest weekly log ==")
print(logs[-1].read_text() if logs else "(none yet)")

stats = {}
for f in sessions:
    d = front(f.read_text())
    ms = d.get("milestone", "?")
    s = stats.setdefault(ms, {"hours": 0.0, "week": 0, "last": ""})
    try: s["hours"] += float(d.get("hours", 0))
    except ValueError: pass
    try: s["week"] = max(s["week"], int(d.get("learning_week", 0)))
    except ValueError: pass
    s["last"] = f.name

print("\n== Per milestone (from sessions/) ==")
for ms, s in sorted(stats.items()):
    print(f"Milestone {ms}: last learning_week {s['week']}, total hours {s['hours']}, last note {s['last']}")

print("\n== Last 3 session notes ==")
for f in sessions[-3:]:
    t = f.read_text()
    print(f"--- {f.name}\n{section(t,'Win')}\n{section(t,'Still unclear')}\n{section(t,'Next step')}\n")
