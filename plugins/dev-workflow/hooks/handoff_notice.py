#!/usr/bin/env python3
"""SessionStart hook: if the current branch has a handoff note, tell Claude to read it and keep it updated."""
import os, subprocess, sys

RULE = ("This branch has a handoff note from an earlier session, possibly another AI provider: {path}. "
        "Read it before you start and continue from its Next steps. Keep it updated with the handoff skill "
        "before you stop after changing files, and when the user hands off or switches provider.")


def note_path(cwd):
    git = lambda *a: subprocess.run(["git", "-C", cwd, *a], capture_output=True, text=True, timeout=5).stdout.strip()
    try:
        top, branch = git("rev-parse", "--show-toplevel"), git("symbolic-ref", "--short", "HEAD")
    except (OSError, subprocess.TimeoutExpired):
        return None
    if not top or not branch:
        return None  # not a git repo, or detached HEAD
    path = os.path.join(top, ".handoff", branch.replace("/", "-") + ".md")
    return path if os.path.isfile(path) else None


if __name__ == "__main__":
    path = note_path(os.getcwd())
    if path:
        print(RULE.format(path=os.path.relpath(path)))
    sys.exit(0)
