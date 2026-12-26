import tempfile
from pathlib import Path
from decisions_to_review import rebuild

T = "| DEC | Question | Raised by | Status | Choice | Blocks / affects | PC |\n|---|---|---|---|---|---|---|\n"
root = Path(tempfile.mkdtemp())
for story, body in {"A-1": "| DEC-1 | q1 | a | SHIFTED-RIGHT | x, instead of y | AC-1 | |\n| DEC-2 | q2 | a | ANSWERED | z | | |\n",
                    "B-2": "| DEC-1 | a \\| b? | a | SHIFTED-RIGHT | a | | |\n\n## DEC-1: a\n- Status: SHIFTED-RIGHT\n"}.items():
    (root / "tasks" / story).mkdir(parents=True)
    (root / "tasks" / story / "decisions.md").write_text(T + body)
page = root / "docs" / "map.md"
page.parent.mkdir()
page.write_text("# Map\n\n```mermaid\nflowchart LR\n```\n")
run = lambda: rebuild(root / "tasks", page)

assert len(run()[0]) == 2
first = page.read_text()
assert "| [A-1/DEC-1](../tasks/A-1/decisions.md) | q1 | x, instead of y | AC-1 |  |" in first and "DEC-2" not in first
run()
assert page.read_text() == first  # running it again changes nothing

page.write_text(first.replace("| AC-1 |  |", "| AC-1 | rework: too slow |").replace("a \\| b? | a |  |  |", "a \\| b? | a |  | Keep |")
                + "| mailer box | | | | rework: not needed |\n| [OLD-9/DEC-1](x) | q | c | | rework: r |\n\n## Notes\n\nmine\n")
rows, kept = run()
now = page.read_text()
assert kept == ["B-2/DEC-1"] and len(rows) == 1 and "B-2" not in now
assert "rework: too slow" in now and "mailer box" in now and "OLD-9" in now  # the human's words survive
assert now.endswith("\n\n## Notes\n\nmine\n") and now.startswith("# Map\n\n```mermaid")
b = (root / "tasks" / "B-2" / "decisions.md").read_text()
assert "| CONFIRMED |" in b and "- Status: SHIFTED-RIGHT" in b

a = root / "tasks" / "A-1" / "decisions.md"
a.write_text(a.read_text().replace("SHIFTED-RIGHT", "REVERTED"))
run()
assert "A-1/DEC-1" not in page.read_text()  # rework delivered
print("ok")
