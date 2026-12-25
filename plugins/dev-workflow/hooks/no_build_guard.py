#!/usr/bin/env python3
"""PreToolUse guard: while define-story or check-architecture runs, block building.
Active = one of them was typed or invoked in the current turn, i.e. after the last real
(non-meta, non-tool-result) user message. Any new message from the user, plain text or
slash command, ends it. Read-only git (status, log, diff, show, rev-parse,
branch --show-current) is never blocked. Reads the transcript, so no marker file can go stale.
Also, once deliver-story has run in the session: never push main/master or enable PR
auto-merge (Gate 2 merges through a pull request after green CI).
Exit 2 + stderr blocks the tool call and tells Claude why."""
import json, os, re, sys

GUARDED = {"define-story": "story", "check-architecture": "review"}
GIT_WRITE = r"\bgit\s+(?:-C\s+\S+\s+)?(?:branch(?!\s+(?:--show-current|--list|-[avr]+)\b|\s*(?:$|[;&|)]))|switch|commit|stash|worktree|merge|push|rebase|reset|rm|mv|checkout\s+-[bB]|checkout\s+--|restore)\b"
FILE_WRITE = r"(?:^|[;&|]\s*)(?:rm|mv)\s|\bsed\s+-i"
BUILD_TEST = (r"\b(?:npm|pnpm|yarn|bun)\s+(?:run|test|build|install|ci|add)\b|\bnpx\s|\bmake\b|\bmvnw?\b|\bgradlew?\b"
              r"|\b(?:dotnet|go|cargo)\s+(?:build|test|run)\b|\bpytest\b|\bjest\b|\bvitest\b|\btsc\b|\bnode\s+--test\b"
              r"|\bdocker(?:-compose|\s+compose)?\s+(?:build|up|run)\b|\bpip\s+install\b")
# shortcut: only an explicit main/master refspec is caught, not a bare `git push` while on main; add a branch lookup if that slips through.
PUSH_DEFAULT = r"\bgit\s+(?:-C\s+\S+\s+)?push\b[^;&|\n]*?(?:\s|:)(?:main|master)(?=$|[\s;&|])"
AUTO_MERGE = r"\bgh\s+pr\s+merge\b[^;&|\n]*--auto\b"
DELIVER = re.compile(r'"skill":\s*"(?:[\w-]+:)?(?:deliver-story|grow-block)"|<command-name>/?(?:[\w-]+:)?(?:deliver-story|grow-block)</command-name>')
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
        if d.get("type") == "user" and not d.get("isMeta") and content:
            if isinstance(content, list) and any(b.get("type") == "tool_result" for b in content if isinstance(b, dict)):
                continue  # tool output, same turn
            m = CMD.search(content if isinstance(content, str) else json.dumps(content))
            last = m.group(1) if m else None  # a new user message starts a new turn: guard off unless it re-types the skill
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
    names = {".handoff", ".tasks", "stories", "story", "requirements", "knowledge"} | ({"adr", "adrs"} if skill == "check-architecture" else set())
    return (bool(names & set(parts[:-1]))
            or parts[-1] == "requirements.md"
            or (td and f"/{td}/" in path + "/")
            or "/.claude/projects/" in path and "/memory/" in path)  # Claude's own memory notes


def deliver_story_ran(transcript_path):
    try:
        return bool(DELIVER.search(open(transcript_path, encoding="utf-8", errors="replace").read()))
    except OSError:
        return False


def check(event):
    if event.get("tool_name") == "Bash":
        cmd = (event.get("tool_input") or {}).get("command", "")
        if (re.search(PUSH_DEFAULT, cmd) or re.search(AUTO_MERGE, cmd)) and deliver_story_ran(event.get("transcript_path", "")):
            return (f"Blocked command: {cmd[:120]!r}. dev-workflow guard (deliver-story): never push main/master or enable "
                    "auto-merge. Push the story branch, open a pull request (gh pr create), wait for green CI and the human's "
                    "\"merge\", then gh pr merge without --auto (references/parallel-runs.md section 5). Auto-merge only if the human asks.")
    skill = active_skill(event.get("transcript_path", ""))
    if not skill:
        return None
    tool, inp, cwd = event.get("tool_name", ""), event.get("tool_input") or {}, event.get("cwd") or os.getcwd()
    hand_off = (f"dev-workflow guard ({skill}): this turn only writes the {GUARDED[skill]}; building, tests, commits, "
                f"branches, merges and pushes belong to /deliver-story <story> or a later request. Stop and tell the user: "
                f"the guard ends with this turn, so any new message from them (for example \"commit them\") lifts it.")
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
