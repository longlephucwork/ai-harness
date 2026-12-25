#!/usr/bin/env python3
"""Self-check for check_review.py. Run: python3 test_check_review.py"""
import re
from datetime import date
from check_review import CATALOGUE, SEVERITIES, active_waivers, build, catalogue, check, counts, listing, references_note, rows

src, cat = CATALOGUE.read_text(encoding="utf-8"), catalogue()
assert len(cat) == len(rows(src, "| STD-")), "duplicate ID"
assert f"\n{len(cat)} criteria" in src
assert all(len(v) == 5 and v[1] in SEVERITIES and "](https://" in v[4] for v in cat.values())
aps = (CATALOGUE.parent / "anti-patterns.md").read_text(encoding="utf-8")
signs = {s for v in cat.values() for s in re.findall(r"AP-[A-Z]+-\d+", v[3])}
assert signs == {r[0] for r in rows(aps, "| AP-")} - {"AP-ST-12"}, "every anti-pattern needs a criterion"
assert "http" not in listing() and "One status" in listing(["sec"]) and "STD-REL-1 " not in listing(["sec"])

short = "# Review\n\n" + "\n".join(f"| {i} | pass | src/a.ts:1 |" for i in cat) + "\n\n## Next\n"
problems, got = check(short)
assert problems == []
full = build(short, got)
assert full.count("| STD-") == len(cat) and full.startswith("# Review") and full.rstrip().endswith("## Next")
assert build(full, check(full)[1]) == full  # building again changes nothing
tampered = full.replace("| High |", "| Low |")
assert build(tampered, check(tampered)[1]) == full  # severity always comes from the catalogue
gap = short.replace("| STD-UX-2 | pass |", "| STD-UX-2 | gap |")
assert build(gap, check(gap)[1]).index("STD-UX-2") < build(gap, check(gap)[1]).index("STD-SEC-1 ")
assert counts(check(gap)[1]).startswith("gap: 1 Medium")


def bad(old, new, waivers=""):
    assert old in short
    return check(short.replace(old, new), waivers=waivers)[0]


S6 = "| STD-SEC-6 | pass | src/a.ts:1 |"
assert bad(S6 + "\n", "") == ["STD-SEC-6: missing"]
assert bad(S6, S6 + "\n" + S6) == ["STD-SEC-6: listed twice"]
assert len(bad(S6, "| STD-SEC-6 | pass | looks fine |")) == len(bad(S6, "| STD-SEC-6 | partial | a.ts:1 |")) == 1
assert len(bad(S6, "| STD-SEC-6 | n/a | |")) == len(bad(S6, "| STD-SEC-6 | gap | a.ts:1 a|b |")) == 1
assert bad(S6, "| STD-SEC-6 | n/a | no input |") == []
W = '| W-1 | STD-SEC-6 | `a.ts` | slow server | Lee: "fine for now" | 2026-01-31 | none |'
one = "| STD-SEC-6 | waived | W-1, src/a.ts:1 |"
assert bad(S6, one, W) == [] and bad(S6, one)
assert bad(S6, one, W.replace("none", "2020-01-01"))  # expired
assert bad(S6, one, W.replace("STD-SEC-6", "STD-SEC-7"))  # other criterion
assert bad(S6, one, W.replace('Lee: "fine for now"', ""))  # nobody approved it
assert not active_waivers((CATALOGUE.parent.parent / "templates" / "architecture-waivers.md").read_text(encoding="utf-8"))
assert check(short + "\n| R-1 | x | High | [d](https://e.org) | a.ts:1 | fix |")[0] == []
assert check(short + "\n| R-1 | x | High | from memory | a.ts:1 | fix |")[0]
assert references_note(date(2000, 1, 1)) == "" and "expired" in references_note(date(2999, 1, 1))
print("ok")
