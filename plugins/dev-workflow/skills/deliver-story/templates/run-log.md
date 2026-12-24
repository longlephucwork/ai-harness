# Run log: <STORY>

**Purpose:** the coordinator's closing record of the run, written at wrap-up and committed with the story. It summarizes; the detail stays in the other story files.
**Who writes / reads:** coordinator writes (only writer); the human and the next story read.

- Story: <STORY>   Date: <YYYY-MM-DD>   Mode: solo | hybrid   Branch: <story branch>
- Scope: <roles run, from scope.md; skipped roles and why>
- Outcome: delivered | stopped early (<BLOCKED reason>)

## Timeline
One line per milestone, from `handoff-log.md`: `<UTC time> <TYPE> <summary>`.

## Numbers
Runs: <n> | bugs found/fixed/open: <n>/<n>/<n> | plan changes: PC-1..PC-n | decisions: DEC-1..DEC-n (shifted right: <ids>) | knowledge added/renewed: <K: slugs>

Parts experiment (fill it with parts on and off, so stories can be compared): replaceable parts <on|off> | existing source files changed: <n> | source lines added, without tests: <n> | time from start to accepted: <h:mm> | fixes after Gate 2: <n>

## Human decisions
Gate or question, the human's words verbatim, time.

## Docs written
Project-doc pages and story files: path, owner role, one line on what changed. Story files are in the docs repo only; confirm none in a code repo.

## Commits
Repo (docs repo last), branch, subject line, PR link and CI result, code commit hashes used for the doc stamps (the hash is in `git log`; this file is committed with the change). Nothing pushed, merged, tagged or deployed unless the human said so below.

## Tokens
Model: <id> | at start: <n> | at end: <n> | story total: <end - start> | tester runs: <n> | source: <where the figures came from>
Read the session's usage figure (the app's usage view or `mcp__ccd_session_mgmt__get_usage`, whichever you have) once when the story starts (Step 1) and once at wrap-up. If neither is available write `not available` instead of estimating. The story total is the number to compare across stories and modes (FR-007 solo: about 141k).

## Open items
Anything left for the human or the next story.
