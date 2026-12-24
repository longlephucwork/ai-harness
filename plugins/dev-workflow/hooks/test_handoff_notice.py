#!/usr/bin/env python3
"""Self-check for handoff_notice.py: python3 plugins/dev-workflow/hooks/test_handoff_notice.py"""
import os, shutil, subprocess, sys, tempfile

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
assert "Careful" not in out, "fresh note: no stale warning"
git("add", "-A"); git("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "work")  # note committed on feat/login
git("checkout", "-q", "-b", "other")
assert run(tmp) == "", "another branch's note is not this branch's"
# the branch was merged into main with its note, then the name reused: warn that the note is probably stale
git("checkout", "-q", "-b", "main"); git("branch", "-q", "-D", "feat/login"); git("checkout", "-q", "-b", "feat/login")
assert "Careful: the same note is on main" in run(tmp)
assert run(tmp).count("Careful") == 1
git("checkout", "-q", "main")
assert run(tmp) == "", "main itself has no note of its own"
# a clone without a local main: the leftover is found through origin/HEAD
clone = os.path.join(tmp, "clone")
subprocess.run(["git", "clone", "-q", "--branch", "main", tmp, clone], check=True, capture_output=True)
subprocess.run(["git", "-C", clone, "checkout", "-q", "-b", "feat/login"], check=True)
subprocess.run(["git", "-C", clone, "branch", "-q", "-D", "main"], check=True)
assert "the same note is on origin/HEAD" in run(clone), run(clone)
gone = os.path.join(tmp, "gone"); os.makedirs(gone)
p = subprocess.run(f'cd "{gone}" && rmdir "{gone}" && "{sys.executable}" "{HOOK}"', shell=True, capture_output=True, text=True)
assert p.returncode == 0 and p.stdout == "" and p.stderr == "", p  # deleted cwd: still silent
shutil.rmtree(tmp)
print("ok")
