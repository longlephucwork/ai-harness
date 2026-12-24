#!/usr/bin/env python3
"""SessionStart hook: if the current branch has a handoff note, tell Claude to read it and keep it updated."""
import os, subprocess, sys

RULE = ("This branch has a handoff note from an earlier session, possibly another AI provider: {path}. "
        "Read it before you start and continue from its Next steps. Keep it updated with the handoff skill "
        "before you stop after changing files, and when the user hands off or switches provider.")
STALE = (" Careful: the same note is on {base}, so it is probably left over from an earlier branch of this name "
         "that was merged: check it against git before following it, and if its work is done, tell the user and offer to delete it.")


def git(cwd, *args):
    return subprocess.run(["git", "-C", cwd, *args], capture_output=True, text=True, timeout=2).stdout.strip()


def notice(cwd):
    top, branch = git(cwd, "rev-parse", "--show-toplevel"), git(cwd, "symbolic-ref", "--short", "HEAD")
    if not top or not branch:
        return None  # not a git repo, or detached HEAD (also mid-rebase or bisect)
    # shortcut: feat/a-b and feat-a/b share one note; pick another mapping if that ever bites.
    name = ".handoff/" + branch.replace("/", "-") + ".md"
    path = os.path.join(top, name)
    if not os.path.isfile(path):
        return None
    text = RULE.format(path=os.path.relpath(path))
    for base in ("main", "master", "origin/HEAD"):  # origin/HEAD: the remote's default branch, for clones without a local main
        if branch != base and git(top, "rev-parse", "--verify", "-q", f"{base}:{name}"):
            return text + STALE.format(base=base)
    return text


if __name__ == "__main__":
    try:
        out = notice(os.getcwd())
        if out:
            print(out)
    except Exception:
        pass  # never break a session over a reminder
    sys.exit(0)
