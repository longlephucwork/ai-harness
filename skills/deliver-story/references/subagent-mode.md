# Agents mode: one coordinator, role subagents, no messages

Use when the run mode is `agents` (`/deliver-story <story> agents`, or `mode: agents` in the config). This session is the coordinator. Each role's work is one **subagent run** (`Agent` tool, `subagent_type: my-claude-plugin:<role>`). `SendMessage`, `ROSTER` and `READY` are never used. Everything else is unchanged: `scope.md`, the story folder, file ownership, IDs, gates, loop limits, shift-right, the knowledge base and the Definition of Done.

Why: a long-lived session re-reads its whole, growing conversation on every turn. A subagent starts with an empty context, reads only the files it needs, writes its files and returns a few lines, then its context is gone. Cost per step is the files it reads, not the history. You get what solo mode can't: a tester and a reviewer that never saw the code being written. Measured on FR-007: about 3.6x solo tokens (see `sources.md`).

## Same hat order as solo mode

Follow the step table in `solo-mode.md` ("Order of hats"), including gates, the `check_gate.py` check, `handoff-log.md` and the keep-a-fresh-look rules. The only change: where solo says "wear the hat", you run that role as a subagent. Note the agent files now describe the team flow ("send X to Y"); in this mode read "send" as "write the file and log the line", and tell the subagent so in the prompt.

## Running a role

1. **Spawn** with a short prompt and nothing else (the files are the context, so don't paste documents):

```
You are the <role> for story <STORY>. Read and follow ${CLAUDE_PLUGIN_ROOT}/agents/<role>.md.
Story folder: <tasks_dir>/<STORY>/   Config: <config path>   Scope: <tasks_dir>/<STORY>/scope.md
Task: <one line, e.g. "write requirements.md" | "review implement-plan.md" | "run testing-plan.md, log bugs">
Agents mode: you are a subagent. Do not use SendMessage and do not ask the human. Read "send X to Y" as: write the file, then append the one-line X entry to handoff-log.md. Reply in at most 5 lines: the handoff line, files written, and any DECISION/BLOCKED/QUESTION for me.
```

2. **Read the reply, then check the file, not the reply.** The log line and the file are the record. If the reply claims something the file lacks, re-run that role with the gap named.
3. **Questions go through you.** A subagent cannot ask the human. A `DECISION`/`BLOCKED` in its reply becomes an `AskUserQuestion` (recommendation first), the answer is recorded verbatim in `decisions.md`, then you re-run the role with "continue; DEC-n answered in decisions.md". A `QUESTION`/`PLAN-GAP`/`ROLE-REQUEST` goes to a fresh architect run, which logs the `PC-n`.
4. **One run per role per step; keep prompts the same shape.** Re-run a role rather than resuming it.

## Where it saves and where it doesn't

- Parallel where files don't overlap: steps 6 (coder plan) and 8 (tester plan) run as two `Agent` calls in one message; so can step 4 and step 2 feedback reads.
- No wrap-up or close handshakes: ask each role (one run each, parallel) to update its project docs at step 13b; there are no sessions to close.
- **One writer for shared files.** Parallel runs must not touch the same file: last write wins and silently drops the others' rows (seen in a test run on `docs_index`). In wrap-up runs tell each role to write only its own pages and put its index row (`path | one-line summary | stamp`) in its reply, not in `docs_index`; you add the rows after all runs return. Only the architect run writes the knowledge `INDEX.md`.
- Subagents get their own `tools:` allowlist from the agent file, so only the tester gets browser tools.
- Keep tasks specific ("review implement-plan.md against design.md"), not "do your job": a vague task makes the role re-read the whole folder.
- Weaker than a live session on one point: a subagent can't challenge you mid-run.
