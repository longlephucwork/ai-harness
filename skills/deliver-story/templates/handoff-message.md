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
| `LEARNED` | any role → architect | `[FR-031] LEARNED K:express-streaming-responses renewed how to stream large responses in Express 5` | entry path; new / renewed / superseded |
| `DELIVERED` | architect → coordinator (all) | `[FR-031] DELIVERED accepted, 2 runs, 1 bug fixed, release ready; uncommitted on story/FR-031` | `summary:` path |
| `DEPLOY-GO` | coordinator → devops (architect, tester) | `[FR-031] DEPLOY-GO staging (human, verbatim: "deploy to staging")` | env; human's words verbatim |
| `DEPLOYED` / `ROLLED-BACK` | devops → coordinator, architect (tester) | `[FR-031] DEPLOYED staging: S-1..S-3 pass, 30 min watch clean` | `env:`, smoke results, incidents |

## Waiting line

Not a message; the last line of a turn with nothing to do: `WAITING for <TYPE> from <role>`.
