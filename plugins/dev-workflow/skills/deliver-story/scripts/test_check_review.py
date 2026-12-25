#!/usr/bin/env python3
"""Self-check for check_review.py. Run: python3 test_check_review.py"""
import re
from datetime import date
from check_review import CATALOGUE, SEVERITIES, active_waivers, catalogue, check, new, references_note, rows

cat = catalogue()
assert len(cat) == len(rows(CATALOGUE.read_text(encoding="utf-8"), "| STD-")), "duplicate ID"
assert f"\n{len(cat)} criteria" in CATALOGUE.read_text(encoding="utf-8")
assert all(v[1] in SEVERITIES and "](https://" in v[2] for v in cat.values())
aps = (CATALOGUE.parent / "anti-patterns.md").read_text(encoding="utf-8")
signs = {s for r in rows(CATALOGUE.read_text(encoding="utf-8"), "| STD-") for s in re.findall(r"AP-[A-Z]+-\d+", r[3])}
assert signs == {r[0] for r in rows(aps, "| AP-")} - {"AP-ST-12"}, "every anti-pattern needs a criterion"

good = new().replace(" |  |  |", " | pass | src/a.ts:1 |")
assert check(good) == []
assert new() == new()
assert len(check(new())) == len(cat)  # nothing filled in
assert "must be High" in check(good.replace("| High |", "| Low |", 1))[0]
assert check("\n".join(l for l in good.splitlines() if "STD-SEC-6 " not in l)) == ["STD-SEC-6: missing"]
assert "file:line" in check(good.replace("src/a.ts:1", "looks fine", 1))[0]
assert check(good.replace("pass | src/a.ts:1", "n/a | no uploads", 1)) == []
assert check(good.replace("pass", "partial", 1))
sec = new(["SEC"]).replace(" |  |  |", " | gap | a.py:2 |")
assert check(sec, ["SEC"]) == [] and check(sec)
assert check(good + "\n| R-1 | x | High | [d](https://e.org) | a.ts:1 | fix |") == []
assert check(good + "\n| R-1 | x | High | from memory | a.ts:1 | fix |")

W = '| W-1 | STD-SEC-6 | `a.ts` | slow server | Lee: "fine for now" | 2026-01-31 | none |'
one = good.replace(cat["STD-SEC-6"][2] + " | pass | src/a.ts:1", cat["STD-SEC-6"][2] + " | waived | W-1, src/a.ts:1")
assert one != good and check(one, waivers=W) == []
assert "waiver" in check(one)[0]  # no waiver file
assert check(one, waivers=W.replace("none", "2020-01-01"))  # expired
assert check(one, waivers=W.replace("STD-SEC-6", "STD-SEC-7"))  # other criterion
assert check(one, waivers=W.replace('Lee: "fine for now"', ""))  # nobody approved it
assert not active_waivers((CATALOGUE.parent.parent / "templates" / "architecture-waivers.md").read_text(encoding="utf-8"))
assert references_note(date(2000, 1, 1)) == "" and "expired" in references_note(date(2999, 1, 1))
print("ok")
