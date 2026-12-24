# Scope: <STORY>

Purpose: which agents this story needs, and why, so no agent is started for work the story doesn't have.
Writer: coordinator (first version, confirmed by the human); afterwards the architect, through a `PC-n`.
IDs: signals as listed below; `PC-n` for later changes.

## Change profile

Answer from the story, docs and a quick read of the code the story touches. Yes / no / unknown, one line of evidence each.

| Signal | Answer | Evidence |
|---|---|---|
| S1 User-visible behavior or a new/changed business rule | | |
| S2 Unclear expected behavior (needs a business decision) | | |
| S3 UI, API contract or data shape changes | | |
| S4 Security-relevant (vulnerability, auth, secrets, PII) | | |
| S5 Dependency, runtime or framework version change | | |
| S6 Config, infra, CI, build or deploy files change | | |
| S7 Data migration or irreversible data change | | |
| S8 Behavior must stay the same (refactor, upgrade, performance) | | |

Story type: feature | enhancement | bug fix | technical (refactor, upgrade, performance) | vulnerability fix | infra/config | other: ...

## Roles

Status: `required` (started now), `optional` (not started; started later only on a `ROLE-REQUEST` the coordinator accepts), `skipped` (never started; its duty moves as shown).

| Role | Status | Why | If not required, its duty goes to |
|---|---|---|---|
| architect | required | leads every story | n/a |
| coder | required | every story changes something | n/a |
| business-analyst | | S1 or S2 → required; else skipped | architect writes `requirements.md` as technical ACs (behavior unchanged, security or NFR outcomes); acceptance = architect's `DESIGN-OK final` |
| tester | | S1, S3, S4 or S8 → required; else optional | coder's self-checks + architect review; devops smoke checks if any |
| devops | | S5, S6 or S7 → required; else optional | architect notes "no release impact" and why in `delivery-summary.md` |

## Defaults by story type (start here, then adjust by the signals)

| Type | business-analyst | tester | devops |
|---|---|---|---|
| feature, enhancement | required | required | optional (required with S5/S6/S7) |
| bug fix | optional (required with S2) | required | optional |
| technical (refactor, upgrade, perf) | skipped | required (regression focus) | optional (required with S5/S6/S7) |
| vulnerability fix | skipped | required (security regression) | required when S5/S6, else optional |
| infra/config | skipped | optional | required |

Replaceable parts: on | off (from: the human's word | config | default off)

## Run environment (parallel runs, `references/parallel-runs.md`)

- Worktrees: <repo: absolute path on story_branch>
- Ports / data: <service: port; database or data path>
- Other active runs and overlaps: <none / STORY: files in common>

## Confirmation

- Human: <confirmed / changed, their words verbatim>
- Changes after the start (`PC-n`, `ROLE-REQUEST`): <list>
