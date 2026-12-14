# Run log: <STORY>

**Purpose:** the coordinator's closing record of the run, written at wrap-up and committed with the story. It summarizes; the detail stays in the other story files.
**Who writes / reads:** coordinator writes (only writer); the human and the next story read.

- Story: <STORY>   Date: <YYYY-MM-DD>   Mode: team | solo   Branch: <story branch>
- Scope: <roles run, from scope.md; skipped roles and why>
- Outcome: delivered | stopped early (<BLOCKED reason>)

## Timeline
One line per milestone, from the hand-off messages (or `handoff-log.md` in solo mode): `<UTC time> <TYPE> <summary>`.

## Numbers
Runs: <n> | bugs found/fixed/open: <n>/<n>/<n> | plan changes: PC-1..PC-n | decisions: DEC-1..DEC-n (shifted right: <ids>) | knowledge added/renewed: <K: slugs>

## Human decisions
Gate or question, the human's words verbatim, time.

## Docs written
Project-doc pages and story files: path, owner role, one line on what changed. Story files are in the docs repo only; confirm none in a code repo.

## Commits
Repo (docs repo last), branch, subject line, code commit hashes used for the doc stamps (the hash is in `git log`; this file is committed with the change). Nothing pushed, merged, tagged or deployed unless the human said so below.

## Agents closed
Role, how it was closed, confirmation received (`CLOSED`) or not.

## Open items
Anything left for the human or the next story.
