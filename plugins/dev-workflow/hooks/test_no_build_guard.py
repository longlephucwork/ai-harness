#!/usr/bin/env python3
"""Self-check for no_build_guard.py: python3 plugins/dev-workflow/hooks/test_no_build_guard.py"""
import json, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
GUARD = os.path.join(HERE, "no_build_guard.py")
tmp = tempfile.mkdtemp()


def typed(cmd):
    return {"type": "user", "message": {"content": f"<command-message>x</command-message>\n<command-name>/{cmd}</command-name>\n<command-args>do all of it</command-args>"}}


def skill_call(name):
    return {"type": "assistant", "message": {"content": [{"type": "tool_use", "name": "Skill", "input": {"skill": name}}]}}


def said(text):  # plain message, e.g. a voice call: text blocks, no slash command
    return {"type": "user", "message": {"content": [{"type": "text", "text": "<system-reminder>x</system-reminder>"}, {"type": "text", "text": text}]}}


META = {"type": "user", "isMeta": True, "message": {"content": [{"type": "text", "text": "Base directory for this skill: ..."}]}}
RESULT = {"type": "user", "message": {"content": [{"type": "tool_result", "content": "done"}]}}


def run(entries, tool, inp):
    t = os.path.join(tmp, "t.jsonl")
    with open(t, "w") as f:
        f.write("\n".join(json.dumps(e) for e in entries) + "\nnot json\n")
    ev = {"transcript_path": t, "cwd": "/repo", "tool_name": tool, "tool_input": inp}
    return subprocess.run([sys.executable, GUARD], input=json.dumps(ev), capture_output=True, text=True).returncode


DS = [typed("dev-workflow:define-story")]
CA = [typed("check-architecture")]
DL = [typed("dev-workflow:deliver-story"), said("yes, open the PRs")]
cases = [
    # (transcript, tool, input, expected exit code)
    (DS, "Write", {"file_path": "/repo/src/app.js"}, 2),
    (DS, "Edit", {"file_path": "docs/guide.md"}, 2),
    (DS, "Write", {"file_path": "/docs/.tasks/adhoc/2026-12-19-x/requirements.md"}, 0),
    (DS, "Edit", {"file_path": "/docs/Stories/FR-7.md"}, 0),
    (DS, "Write", {"file_path": "/repo/.handoff/feat-x.md"}, 0),  # handoff note may be saved mid-story
    (DS, "Bash", {"command": "git checkout -b story/FR-7"}, 2),
    (DS, "Bash", {"command": "cd api && git -C ../ui switch main"}, 2),
    (DS, "Bash", {"command": "git commit -m x"}, 2),
    (DS, "Bash", {"command": "git worktree add ../wt"}, 2),
    (DS, "Bash", {"command": "npm test"}, 2),
    (DS, "Bash", {"command": "rm -rf src/old"}, 2),
    (DS, "Bash", {"command": "git log --oneline -5 && git status"}, 0),
    (DS, "Bash", {"command": "git status && git branch --show-current && git diff --stat"}, 0),  # read-only git always allowed
    (DS, "Bash", {"command": "git -C ../ui branch --show-current; git rev-parse HEAD; git show --stat"}, 0),
    (DS, "Bash", {"command": "git branch"}, 0),
    (DS, "Bash", {"command": "git branch -av | head"}, 0),
    (DS, "Bash", {"command": "git branch story/FR-7"}, 2),
    (DS, "Bash", {"command": "git branch -D old"}, 2),
    (DS, "Bash", {"command": "git status && git commit -m x"}, 2),
    (DS + [META, RESULT], "Bash", {"command": "git commit -m x"}, 2),  # skill body and tool output stay in the turn
    (DS + [META, RESULT, said("commit them")], "Bash", {"command": "git commit -m x"}, 0),  # new plain message ends it
    ([said("write the story"), skill_call("define-story"), RESULT, said("ok, commit them")], "Bash", {"command": "git push"}, 0),
    ([said("write the story"), skill_call("define-story"), RESULT], "Bash", {"command": "git push"}, 2),
    (DS + [said("thanks"), typed("define-story")], "Bash", {"command": "npm test"}, 2),  # re-typed skill: on again
    (DS, "Read", {"file_path": "/repo/src/app.js"}, 0),
    (DS + [typed("dev-workflow:deliver-story")], "Write", {"file_path": "/repo/src/app.js"}, 0),  # hand-off ends it
    (DS + [skill_call("dev-workflow:assess-change")], "Bash", {"command": "git push"}, 2),  # nested skill keeps it
    ([skill_call("define-story")], "Bash", {"command": "git stash"}, 2),  # Claude-invoked counts too
    ([typed("deliver-story")], "Bash", {"command": "git commit -m x"}, 0),  # other sessions untouched
    ([], "Write", {"file_path": "/repo/src/app.js"}, 0),
    (CA, "Bash", {"command": "npm test"}, 0),  # check-architecture may run the suite
    (CA, "Bash", {"command": "git merge main"}, 2),
    (CA, "Write", {"file_path": "/docs/ADR/0007.md"}, 0),
    (CA, "Edit", {"file_path": "/repo/src/app.js"}, 2),
    # deliver-story: PRs only, never push the default branch
    (DL, "Bash", {"command": "git push origin main"}, 2),
    (DL, "Bash", {"command": "cd api && git -C ../ui push origin HEAD:master"}, 2),
    (DL, "Bash", {"command": "gh pr merge 12 --squash --auto"}, 2),
    (DL, "Bash", {"command": "git push -u origin story/FR-7 && gh pr create --base main --head story/FR-7"}, 0),
    (DL, "Bash", {"command": "gh pr merge 12 --squash && git pull --ff-only"}, 0),
    (DL, "Bash", {"command": "git push origin story/main-menu"}, 0),
    ([skill_call("dev-workflow:deliver-story")], "Bash", {"command": "git push origin master"}, 2),
    ([typed("dev-workflow:deliver-story-v2")], "Bash", {"command": "git push origin master"}, 2),
    ([said("push it")], "Bash", {"command": "git push origin main"}, 0),  # other sessions untouched
]
fails = [(i, c[1], c[2]) for i, c in enumerate(cases) if run(c[0], c[1], c[2]) != c[3]]
# missing transcript or bad stdin never blocks
assert subprocess.run([sys.executable, GUARD], input="{", capture_output=True, text=True).returncode == 0
assert subprocess.run([sys.executable, GUARD], input=json.dumps({"transcript_path": "/nope", "tool_name": "Bash", "tool_input": {"command": "git push"}}), capture_output=True, text=True).returncode == 0
print("FAIL", fails) if fails else print(f"ok: {len(cases) + 2} checks")
sys.exit(1 if fails else 0)
