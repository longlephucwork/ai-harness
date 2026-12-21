#!/usr/bin/env python3
"""Self-check for handoff_notice.py: python3 plugins/dev-workflow/hooks/test_handoff_notice.py"""
import os, subprocess, sys, tempfile

HOOK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "handoff_notice.py")


def run(cwd):
    p = subprocess.run([sys.executable, HOOK], cwd=cwd, capture_output=True, text=True)
    assert p.returncode == 0, p.stderr
    return p.stdout


tmp = tempfile.mkdtemp()
assert run(tmp) == "", "not a git repo: silent"
git = lambda *a: subprocess.run(["git", "-C", tmp, *a], check=True, capture_output=True)
git("init", "-q", "-b", "feat/login")
assert run(tmp) == "", "no note: silent"
os.makedirs(os.path.join(tmp, ".handoff"))
open(os.path.join(tmp, ".handoff", "feat-login.md"), "w").write("# x\n")
out = run(tmp)
assert ".handoff/feat-login.md" in out and "handoff skill" in out, out
os.makedirs(os.path.join(tmp, "src"))
assert "../.handoff/feat-login.md" in run(os.path.join(tmp, "src")), "found from a subfolder"
git("checkout", "-q", "-b", "other")
assert run(tmp) == "", "another branch's note is not this branch's"
print("ok")
