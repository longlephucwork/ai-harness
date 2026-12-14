# Hand-off messages (SendMessage formats)

**Purpose:** the short messages the agents in scope (up to five) and the coordinator send each other. A message announces a state change and points into the story folder; the details live in the files, not the message.
**Who writes / reads:** every role writes; the roles named in each row read.

## Shape

```
[<STORY>] <TYPE> <one-line summary that makes sense alone>
<optional field lines: key: value>
<optional: up to 5 short lines; point to files and IDs instead of pasting>
```

- Line 1 is all the recipient's human sees in a preview: include the story, the type and the key fact (counts, IDs, what's needed).
- Name IDs (`AC-n`, `BR-n`, `NFR-n`, `C-n`, `T-n`, `BUG-n`, `PC-n`, `DEC-n`, `RUN-n`, `S-n`, `K:<slug>`) instead of describing them again.
- One message per event; no acknowledgements unless the table asks for one.
- Never paste credentials, tokens or seed passwords.

In CLI mode (no coordinator session) read "coordinator" as the architect.

Roles: `business-analyst`, `architect`, `coder`, `tester`, `devops`, `coordinator` (talks to the human). Only the roles in `scope.md` are running: never send to, cc or wait for a skipped or unstarted role (a cc to one is dropped).

## Keep messages cheap without losing state

Every message lands in the recipient's context, so don't broadcast; but never trade away correctness. The file is the record, the message is the pointer.

- **Write the file first, then send.** A message that announces a bug, plan change, decision, scope change or test result is sent only after the owner has written it to the story folder (`bugs.md`, `plan-changes.md`, `decisions.md`, `scope.md`, `test-report.md`). Line 1 carries the IDs, so the recipient can open the exact entry; nothing is only in a message.
- **The table's cc's are the required floor for these state-changing types; keep them all:** `TEST-FAILED`, `FIXED-RETEST`, `CODE-READY`, `ALL-PASSED`, `REJECTED`, `DESIGN-CHANGE`, `PLAN-CHANGED`, `DECIDED`/`ANSWER`, `ROLE-REQUEST`, `BLOCKED`. Dropping a cc here is what lets the coder, tester and architect disagree about which bugs are open.
- **Trim only on informational types** (`READY`, `TEST-PLAN-ACK`, `BA-FEEDBACK` ok, `OPS-FEEDBACK` ok, `LEARNED`, `OPS-CHANGE`): send to the roles that act on it; others read the folder when they need it. The coordinator is cc'd only where the table lists it.
- **Sync stamp on every state-changing message.** Field line `state:` lists the counts and IDs the sender's file shows right now: `open bugs: BUG-2,BUG-5 | closed: BUG-1 | RUN-3 | PC: 1..4 | DEC open: DEC-2`. Include only the families the message touches, but always the full list for those (never "and the rest").
- **Receiver verifies before acting.** Compare the stamp with the file named in it. If they differ, or the recipient's own record differs, do not act on the message: send `SYNC-MISMATCH` (below) to the sender and the architect, and continue only on what the file says. The file always wins.
- **When unsure whether to cc, cc.** An extra cc costs tokens; a missing one costs a wrong bug list.
- **Messages never carry a fact that isn't in a file.** If a message says something the story folder doesn't, the sender writes it to the right file first, or the fact doesn't exist.
- **Pass IDs, not prose, but never drop a fact the recipient needs to act:** put severity, the failing `T-n` and the file path in line 1 or a field line; don't paste logs.

## Types

| Type | From → to (cc) | Line 1 example | Required fields |
|---|---|---|---|
| `READY` | each agent → coordinator | `[FR-031] READY business-analyst` | none |
| `ROSTER` | coordinator → all started | `[FR-031] ROSTER business-analyst=<id> architect=<id> coder=<id> tester=<id> devops=<id> coordinator=<id>; folder .tasks/FR-031/` (`-` for a role not running, e.g. `business-analyst=-`) | `config:` path, `scope:` path |
| `ROLE-REQUEST` | any → architect; architect → coordinator (cc asker) | `[FR-031] ROLE-REQUEST business-analyst: expected behavior of archived items is unclear (BUG-2); scope.md has it skipped` | `role:`, `reason:`, `blocks:` |
| `DECISION` | analyst, architect or devops → coordinator | `[FR-031] DECISION DEC-1: include phone in CSV? Recommend no (privacy); blocks AC-1 columns only` | `options:`, `recommend:`, `blocks:` |
| `ANSWER` | coordinator → asker (cc architect) | `[FR-031] ANSWER DEC-1: no phone column (human, verbatim: "no phone")` | the human's words verbatim |
| `DECIDED` | architect → asker (coordinator) | `[FR-031] DECIDED DEC-1 (shift-right): no phone column; 4/5 sources, effort S; revert plan in decisions.md` | sources, vote, revert plan in `decisions.md` |
| `REVERT` | coordinator → architect | `[FR-031] REVERT DEC-1 (human, verbatim: "add the phone column")` | the human's words verbatim |
| `REQUIREMENTS-READY` | analyst → architect, tester (coordinator, devops) | `[FR-031] REQUIREMENTS-READY AC-1..AC-3, BR-1..BR-4, BN-1; 0 open DEC` | open `DEC-n` |
| `DESIGN-READY` | architect → coder, tester, analyst, devops (coordinator) | `[FR-031] DESIGN-READY option A (streamed CSV endpoint), NFR-1..NFR-3, ADR-021; gate: approval` | `gate: approval` or `gate: none` |
| `BA-FEEDBACK` | analyst → architect or tester | `[FR-031] BA-FEEDBACK design ok; testing plan misses BR-3 (archived requests excluded)` | `concerns:` numbered, citing IDs |
| `OPS-FEEDBACK` | devops → architect | `[FR-031] OPS-FEEDBACK needs EXPORT_MAX_ROWS env var and a 30 s proxy timeout check; otherwise ok` | `concerns:` |
| `GO` | coordinator → all | `[FR-031] GO requirements and design approved by human; coder write implement-plan` | none |
| `IMPL-PLAN-READY` | coder → architect | `[FR-031] IMPL-PLAN-READY C-1..C-5 in implement-plan.md; please review` | none |
| `DESIGN-OK` / `DESIGN-CHANGE` | architect → coder (tester) | `[FR-031] DESIGN-CHANGE C-3: stream rows instead of loading all (design §Approach, ART-11)` | numbered changes citing design/ART |
| `TEST-PLAN-READY` | tester → coder, analyst, architect | `[FR-031] TEST-PLAN-READY T-0..T-9, X-1; coder owns T-0..T-3` | `coder:` cases |
| `TEST-PLAN-ACK` | coder → tester (architect) | `[FR-031] TEST-PLAN-ACK coder runs T-0..T-3 (T-1,T-2 unit, T-0,T-3 API)` | cases with levels |
| `QUESTION` | anyone → owner of the answer (architect for design, analyst for business) | `[FR-031] QUESTION C-3: design says res.attachment() but route uses @Res passthrough; which?` | `blocks:`, `suggest:` |
| `PLAN-GAP` / `CHANGE-REQUEST` | anyone → architect | `[FR-031] PLAN-GAP no test for empty export; propose T-7 (header-only CSV)` | `propose:` |
| `PLAN-CHANGED` | architect → affected agents | `[FR-031] PLAN-CHANGED PC-1: tester adds T-7 to testing-plan.md; no code change` | `affects:`, `owners:` |
| `CODE-READY` | coder → tester (architect, devops) | `[FR-031] CODE-READY RUN-1: C-1..C-5 done, self-checks pass, T-0..T-3 PASS; run T-4..T-9` | `branch:`, `app:`, `run:` |
| `OPS-CHANGE` | devops → coder, tester (architect) | `[FR-031] OPS-CHANGE added EXPORT_MAX_ROWS to .env.example and compose; restart API to pick it up` | files |
| `TEST-FAILED` | tester → coder (architect) | `[FR-031] TEST-FAILED RUN-1: 8/10 pass; BUG-1 (major) Vietnamese names garbled in CSV (T-5)` | `bugs:`, `blocked:` |
| `FIXED-RETEST` | coder → tester (architect) | `[FR-031] FIXED-RETEST BUG-1: UTF-8 BOM added (C-3) + unit test; retest T-5, regression T-4` | `fixed:`, `retest:`, `regression:` |
| `ALL-PASSED` | tester → architect, analyst (coder, devops) | `[FR-031] ALL-PASSED RUN-2: T-0..T-10 PASS, X-1 done, BUG-1 closed, 0 open` | `runs:`, `waived:` |
| `ACCEPTED` / `REJECTED` | analyst → architect (devops, tester) | `[FR-031] ACCEPTED AC-1..AC-3 and BR-1..BR-4 met as a staff user would expect` | reasons citing AC/BR if rejected |
| `RELEASE-READY` | devops → architect (coordinator) | `[FR-031] RELEASE-READY build, scans, migration dry run pass; strategy rolling; rollback RB-1..RB-2` | `checks:`, `envs:` |
| `BLOCKED` | any → architect; architect → coordinator | `[FR-031] BLOCKED BUG-2 reopened 3 times (limit 3); need human: accept, descope T-6, or redesign` | `reason:`, `options:`, `counts:` |
| `SYNC-MISMATCH` | any → sender and architect | `[FR-031] SYNC-MISMATCH TEST-FAILED RUN-2 says open BUG-2,BUG-5; bugs.md shows BUG-2,BUG-4; acting on bugs.md` | `message:`, `file:`, `difference:` |
| `LEARNED` | any role → architect | `[FR-031] LEARNED K:express-streaming-responses renewed how to stream large responses in Express 5` | entry path; new / renewed / superseded |
| `DELIVERED` | architect → coordinator (all) | `[FR-031] DELIVERED accepted, 2 runs, 1 bug fixed, release ready; uncommitted on story/FR-031` | `summary:` path |
| `WRAP-UP` | coordinator → all started | `[FR-031] WRAP-UP write pending docs and logs; reply WRAPPED with paths` | none |
| `WRAPPED` | each role → coordinator | `[FR-031] WRAPPED docs: docs/adr/021.md, docs/architecture.md; logs saved` | paths written |
| `CLOSE` | coordinator → all started | `[FR-031] CLOSE committed on story/FR-031; save anything unsaved and reply CLOSED` | none |
| `CLOSED` | each role → coordinator | `[FR-031] CLOSED nothing unsaved` | none (or what is still unsaved) |
| `DEPLOY-GO` | coordinator → devops (architect, tester) | `[FR-031] DEPLOY-GO staging (human, verbatim: "deploy to staging")` | env; human's words verbatim |
| `DEPLOYED` / `ROLLED-BACK` | devops → coordinator, architect (tester) | `[FR-031] DEPLOYED staging: S-1..S-3 pass, 30 min watch clean` | `env:`, smoke results, incidents |

## Waiting line

Not a message; the last line of a turn with nothing to do: `WAITING for <TYPE> from <role>`.
