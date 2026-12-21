#!/usr/bin/env python3
"""Find exact dates, weekdays, clock times and time-slot words in a text/HTML file.
Usage: find_date_slots.py <file>   (exit 1 if hits)"""
import re, sys
M = r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*"
pats = {
 "weekday": r"\b(?:Mon|Tue|Wed|Thu|Fri|Sat|Sun)(?:day|sday|nesday|urday|rsday)?\b",
 "date": rf"\b\d{{1,2}}\s+{M}\b|\b{M}\s+\d{{1,2}}\b|\b\d{{4}}-\d{{2}}-\d{{2}}\b|\b\d{{1,2}}/\d{{1,2}}/\d{{2,4}}\b",
 "clock": r"\b\d{1,2}:\d{2}\b",
 "slot": r"\b(?:lunch|evening|morning|breakfast)\b",
}
hits = 0
for n, line in enumerate(open(sys.argv[1], errors="ignore"), 1):
    for k, p in pats.items():
        for m in re.finditer(p, line, re.I):
            hits += 1
            print(f"{n}: [{k}] {m.group(0)}  ...{line.strip()[:100]}")
print(f"{hits} hit(s)")
sys.exit(1 if hits else 0)
