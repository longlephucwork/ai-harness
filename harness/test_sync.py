"""Run: python3 harness/test_sync.py"""
import tempfile
from pathlib import Path

import sync

with tempfile.TemporaryDirectory() as tmp:
    home = Path(tmp)
    (home / ".gemini").mkdir()
    (home / ".gemini" / "GEMINI.md").write_text("mine")  # user's own file must survive
    (home / ".agents" / "skills").mkdir(parents=True)
    (home / ".agents" / "skills" / "assess-change").symlink_to(home / "gone")  # dangling link gets replaced

    out = sync.sync(home)
    skill = home / ".agents" / "skills" / "assess-change"
    assert skill.resolve() == (sync.ROOT / "plugins" / "dev-workflow" / "skills" / "assess-change").resolve(), out
    assert (home / ".agents" / "skills" / "deliver-story" / "SKILL.md").exists()
    assert (home / ".agents" / "skills" / "handoff" / "SKILL.md").exists()
    assert (home / ".agents" / "skills" / "study-quiz-and-next-steps" / "SKILL.md").exists()  # second plugin too
    rules = (home / ".codex" / "AGENTS.md").read_text()
    assert sync.MARK in rules and str(sync.ROOT / "plugins" / "dev-workflow") in rules and "{PLUGIN_ROOT}" not in rules
    assert (home / ".gemini" / "GEMINI.md").read_text() == "mine"
    assert any("skipped" in l and "GEMINI.md" in l for l in out), out

    assert [l for l in sync.sync(home) if not l.startswith("skipped")] == []  # idempotent

    (home / ".agents" / "AGENTS.md").write_text(sync.MARKS[1] + "\nold rules")  # written by 0.28.0: still ours, rewritten
    old = home / ".agents" / "skills" / "deliver-story"
    old.unlink(); old.symlink_to(sync.ROOT / "harness")  # older link into this repo whose target still exists
    out = sync.sync(home)
    assert (home / ".agents" / "AGENTS.md").read_text().startswith(sync.MARK), out
    assert old.resolve() == (sync.ROOT / "plugins" / "dev-workflow" / "skills" / "deliver-story").resolve(), out

    (home / ".agents" / "AGENTS.md").write_text("user rules")  # not ours: left alone
    assert any("skipped" in l and "AGENTS.md" in l for l in sync.sync(home))
    assert (home / ".agents" / "AGENTS.md").read_text() == "user rules"
print("ok")
