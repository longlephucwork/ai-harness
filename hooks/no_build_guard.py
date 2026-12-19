#!/usr/bin/env python3
"""PreToolUse guard: while define-story or check-architecture is the active skill, block
building. Active = the last skill the user typed or Claude invoked in this transcript is
one of them; the user typing any other slash command (e.g. /deliver-story) or a new
session (/clear) ends it. No marker file, so nothing goes stale after a crash.
Exit 2 + stderr blocks the tool call and tells Claude why."""
import json, os, re, sys

GUARDED = {"define-story": "story", "check-architecture": "review"}
GIT_WRITE = r"\bgit\s+(?:-C\s+\S+\s+)?(?:branch|switch|commit|stash|worktree|merge|push|rebase|reset|rm|mv|checkout\s+-[bB]|checkout\s+--|restore)\b"
FILE_WRITE = r"(?:^|[;&|]\s*)(?:rm|mv)\s|\bsed\s+-i"
BUILD_TEST = (r"\b(?:npm|pnpm|yarn|bun)\s+(?:run|test|build|install|ci|add)\b|\bnpx\s|\bmake\b|\bmvnw?\b|\bgradlew?\b"
              r"|\b(?:dotnet|go|cargo)\s+(?:build|test|run)\b|\bpytest\b|\bjest\b|\bvitest\b|\btsc\b|\bnode\s+--test\b"
              r"|\bdocker(?:-compose|\s+compose)?\s+(?:build|up|run)\b|\bpip\s+install\b")
CMD = re.compile(r"<command-name>/?(?:[\w-]+:)?([\w-]+)</command-name>")


def active_skill(transcript_path):
    """Name of the guarded skill in force, or None."""
    try:
        data = open(transcript_path, encoding="utf-8", errors="replace").read()
    except OSError:
        return None
    if not any(s in data for s in GUARDED):  # cheap exit for most sessions
        return None
    last = None
    for line in data.splitlines():
        try:
            d = json.loads(line)
        except ValueError:
            continue
        content = (d.get("message") or {}).get("content")
        if d.get("type") == "user" and isinstance(content, str):
            m = CMD.search(content)
            if m:
                last = m.group(1)  # any typed slash command switches the active skill
        elif d.get("type") == "assistant" and isinstance(content, list):
            for b in content:
                if b.get("type") == "tool_use" and b.get("name") == "Skill":
                    name = str((b.get("input") or {}).get("skill", "")).split(":")[-1]
                    if name in GUARDED:  # Claude's own Skill calls only switch the guard on
                        last = name
    return last if last in GUARDED else None


def tasks_dir(cwd):
    for p in ("CLAUDE.md", ".claude/deliver-story.md"):
        try:
            m = re.search(r"tasks_dir:\s*`?([^`\s]+)", open(os.path.join(cwd, p), encoding="utf-8").read())
        except OSError:
            continue
        if m and "<" not in m.group(1):
            return m.group(1).strip("/")
    return None


def path_allowed(path, cwd, skill):
    path = os.path.normpath(os.path.join(cwd, os.path.expanduser(path)))
    parts = [p.lower() for p in path.split(os.sep)]
    td = tasks_dir(cwd)
    # shortcut: folder names stand in for the config's docs-wiki paths; parse them if this lets too much through.
    names = {".tasks", "stories", "story", "requirements", "knowledge"} | ({"adr", "adrs"} if skill == "check-architecture" else set())
    return (bool(names & set(parts[:-1]))
            or parts[-1] == "requirements.md"
            or (td and f"/{td}/" in path + "/")
            or "/.claude/projects/" in path and "/memory/" in path)  # Claude's own memory notes


def check(event):
    skill = active_skill(event.get("transcript_path", ""))
    if not skill:
        return None
    tool, inp, cwd = event.get("tool_name", ""), event.get("tool_input") or {}, event.get("cwd") or os.getcwd()
    hand_off = f"{skill} only writes the {GUARDED[skill]}; building belongs to /deliver-story <story>. Stop and hand off to the user (the guard ends when they type another slash command or start a new session)."
    if tool in ("Edit", "Write", "MultiEdit", "NotebookEdit"):
        path = inp.get("file_path") or inp.get("notebook_path") or ""
        if not path_allowed(path, cwd, skill):
            return f"Blocked: {path} is outside the story, requirements or tasks folders. {hand_off}"
    elif tool == "Bash":
        cmd = inp.get("command", "")
        rules = [GIT_WRITE, FILE_WRITE] + ([BUILD_TEST] if skill == "define-story" else [])  # check-architecture may run tests
        if any(re.search(r, cmd) for r in rules):
            return f"Blocked command: {cmd[:120]!r}. {hand_off}"
    return None


if __name__ == "__main__":
    try:
        reason = check(json.load(sys.stdin))
    except Exception:
        sys.exit(0)  # a broken guard must not break every session
    if reason:
        print(reason, file=sys.stderr)
        sys.exit(2)
