# Hybrid mode: solo for the work, two fresh subagents for the independent checks

Use when the run mode is `hybrid` (`/deliver-story <story> hybrid`, or `mode: hybrid` in the config). This session does what solo mode does (analyst, architect, coder and devops hats, one context, no messages) and runs only the two steps where independence matters as subagents: **testing** and **review**. Everything else is unchanged: `scope.md`, the story folder, ownership, IDs, gates, `check_gate.py`, loop limits, shift-right, the knowledge base, project docs.

Why: a subagent starts empty, so it can't be biased by how the code was written, but each run costs a cold read of its role file and the story files. Measured on FR-007: solo about 141k tokens, hybrid about 210k (1.5x); a variant with a subagent per role cost 3.6x and found nothing more. Two runs keep the independent tester and reviewer for a small extra read. Parallel writers are avoided on purpose: only this session writes code; the subagents write only their own files and review.

## Order

Follow the step table in `solo-mode.md`, with these changes:

| Solo step | Hybrid |
|---|---|
| 1-7 analyst, devops read, architect design, gate 1, coder plan, plan review | unchanged, in this session |
| 8 tester plan | the **tester subagent** writes `testing-plan.md` (part 1 below) after `DESIGN-OK`, before any code exists; then this session wears the analyst hat for `BA-FEEDBACK` on the plan and the coder hat reads the cases assigned to `coder` (coder step 2) |
| 9 coder implements, 10 tester runs, 11 acceptance and final review | step 9 in this session (implements the coder-owned cases too, runs the "break it" pass and self-checks; the `code-ready` gate needs the testing plan), then the **tester (part 2) and reviewer subagents run together** (below), because both only read the code and write their own files |
| 10b fix loop | **one batched round**: collect every bug and review finding from both, fix them all together, then resume each subagent once for the changed parts |
| 12-15 release checks, delivery, docs, commit, gate 2 | unchanged, in this session; run `check_gate.py` before logging |

## The tester subagent (part 1: plan before code; part 2: run after `CODE-READY`)

Spawn `Agent` with `subagent_type: dev-workflow:tester` after the architect's `DESIGN-OK` on the implementation plan, before the coder writes code, so the plan cannot lean on the code. Prompt (short, no pasted documents):

```
You are the tester for story <STORY>. Read ${CLAUDE_PLUGIN_ROOT}/agents/tester.md.
Story folder: <tasks_dir>/<STORY>/   Config: <config path>   Scope: <tasks_dir>/<STORY>/scope.md
Hybrid mode: you are a subagent; don't use SendMessage, don't ask the human. Run every command under a timeout and stop servers you start. Cover the design's "Failure modes" section. Read "send X to Y" as: write the file, then append the one-line X entry to handoff-log.md.
Part 1 now: write testing-plan.md from requirements.md and the NFRs and "Failure modes" in design.md only; do not open src/, implement-plan.md or any diff. Assign each case a level and owner (coder for unit/integration/API at code level, tester for curl/browser). Any AC or BR you cannot turn into a test case (vague, untestable, contradictory) is not guessed at: list it under "Untestable requirements" and log `PLAN-GAP`. Log TEST-PLAN-READY and stop; part 2 comes later.
Reply in at most 5 lines: the log line, the coder-owned cases, any PLAN-GAP.
```

Before coding, fold the plan in here: the analyst hat logs `BA-FEEDBACK` on `testing-plan.md` (a change goes back to the tester at part 2's start, listed in the resume message), and the coder hat logs a `QUESTION` for any coder-owned case it can't run at its level.

Part 2, after `CODE-READY` and a passing `code-ready` gate: resume the same tester with `SendMessage` in the same message that starts the reviewer. If it can no longer be resumed, spawn a fresh tester with the part 1 prompt's first three lines and this part; it works from its own `testing-plan.md`.

```
Part 2: CODE-READY is logged. Apply these plan changes first: <BA-FEEDBACK or "none">. Then run the plan (curl or the browser as the config says, browser text first per your role: read_page/find, screenshots only for visual checks; local only; stop any server you start by PID), confirm the coder-owned cases in coder-log.md, write test-report.md, bugs.md, evidence/, and log ALL-PASSED or TEST-FAILED. A case you only thought of after seeing the code is an exploratory X-n.
Update your testing docs page; return your docs-index row in the reply, don't edit docs_index.
Reply in at most 5 lines: the log line, bugs, files written.
```

## The reviewer subagent (architecture review in parallel, then acceptance)

Spawn `Agent` with `subagent_type: dev-workflow:architect` in the same message as the tester's part 2, after `CODE-READY`. It starts with part (b), the architecture review of the diff, while the tester runs; when the tester logs `ALL-PASSED` (and the `all-passed` gate passes) resume it with `SendMessage` for part (a), acceptance against `test-report.md`. It judges cold:

```
You are the independent reviewer for story <STORY>. Read ${CLAUDE_PLUGIN_ROOT}/agents/architect.md and business-analyst.md (acceptance part only).
Story folder: <tasks_dir>/<STORY>/   Config: <config path>
Hybrid mode: you are a subagent; don't use SendMessage, don't ask the human, write no code. You run beside the tester: report every finding in one pass (not one at a time), including design drift from `design.md`, the "Failure modes" section, and whether each regression test would fail without the fix.
Read only requirements.md, design.md, decisions.md, the constitution, test-report.md, the triggered groups of references/anti-patterns.md, the fixed criteria of the areas the diff touches (`scripts/check_review.py list <AREA ...>`), <tasks_dir>/architecture-waivers.md if it exists and `git diff` on the story branch. Do NOT open coder-log.md or implement-plan.md unless a finding needs them.
Assume it is wrong: look for the failing case first. (a) Acceptance: each AC/BR against test-report.md evidence, as a business user would judge. (b) Architecture review of the diff against design.md, NFRs and constitution.
Write findings in the "Quality (architect)" section of delivery-summary.md (numbered, citing AC/ART/NFR/STD/AP ids, with file:line for each STD or AP finding and the fixed severity and link of its STD row); log ACCEPTED/REJECTED and DESIGN-OK final/DESIGN-CHANGE in handoff-log.md. Reply in at most 5 lines.
```

A `PLAN-GAP` for an untestable requirement comes back to this session: switch to the analyst hat, fix `requirements.md` (or raise a `DEC-n`), then resume the tester (part 1 again, for the changed requirements). This is the independent look at the requirements; no separate analyst run is needed.

A `REJECTED` or `DESIGN-CHANGE` joins the same batched fix (hat switch to coder); resume the reviewer once with `SendMessage` for the changed parts.

## Few rounds, not many

The aim is one fix round, rarely two. What makes that work:

- **Design lists the failure modes** (`edge-cases.md`) and the coder attacks its own diff with them before `CODE-READY`, so the independent checks find the leftovers, not the first obvious cases.
- **Tester and reviewer run in parallel** on the same `CODE-READY` code. Wait for both before touching code.
- **Fix in one batch.** Do not fix and retest bug by bug. Group findings by root cause (one fix often closes several), fix, run unit tests once, then resume each subagent once with the list of what changed. Retest and re-review only the changed parts plus the regression set.
- **A second round is the limit** (a third goes to `BLOCKED`, or the remainder is a low-severity known limit recorded as a shifted-right `DEC-n` with the revert plan). A tester's "waived" is not a decision; you decide it in the architect hat.
- **Prove before you decide.** A shifted-right choice that changes runtime behavior (a limit, a cap, a timeout) gets one quick measurement before it is logged (a 10-line script against the running app), so it isn't reverted later. DEC-3 on SEC-3 (a drain cap) lost the 413 for 22 of 72 requests and was reverted; one measurement would have shown it.
- **Tests that hang cost more than any bug.** Run every test and server command under a timeout (`timeout 60`, or on macOS, which has none, `perl -e 'alarm 60; exec @ARGV' <cmd>`), and kill what you started. A leaked server fails fast, never waits.

## Notes

- The tester does not need the coder's test cases explained: the plan assigns "coder-owned" cases from the requirements; this session already ran its own unit tests at `CODE-READY`, and the tester re-runs `npm test` once.
- Subagents write only their own files; this session adds the docs-index rows they return.
- A subagent can't ask the human. Anything it cannot settle comes back in its reply; ask the human here, or with `shift_right: enabled` decide it here in the decider's hat (business: analyst, technical or operational: architect), record it `SHIFTED-RIGHT` as in `solo-mode.md` and resume the subagent with the outcome (a `PLAN-GAP` becomes a shifted-right `DEC-n` that fixes `requirements.md`). The tester and reviewer never decide for shift-right themselves: a decision made by the same run that judges the result is not independent.
