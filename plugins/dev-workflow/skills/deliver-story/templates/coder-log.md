<!--
Template: coder log.
Purpose: what the coder did per step, the self-check results, and each bug's cause and fix, so the tester and architect
don't need to read the diff to follow along.
Writer: coder only. Readers: tester, architect, human.
IDs: C-n steps, P-n parts, BUG-n fixes, RUN-n handoffs.
Delete these comments when filling it in.
-->
# <STORY> Coder log

- Branch: `<story_branch>` created off `<repo>@<sha>` on <date>

## Steps

| Step | Files | Done-check result | Notes / questions (QUESTION, PC-n) |
|---|---|---|---|
| C-1 | | pass | |

## Self-checks

| Handoff | Command | Result |
|---|---|---|
| RUN-1 | `<build>` | pass |
| RUN-1 | T-1 (curl) | PASS |

Only with replaceable parts on: one line per part in `design.md` "Parts": `P-n removal check: PASS`, with the real ID, and the command (`references/replaceable-parts.md`).

## Bug fixes

### BUG-1 (round 1)
- Cause: …
- Fix: … (files, inside step C-…)
- Re-checked: self-checks, cases …

## Shifted-right decisions

Only when `shift_right: enabled`. One entry per `DEC-n` you implemented, so it can be reverted.

- DEC-n: `path/file.ts` `SymbolName` (what it does for this decision); tests: `path/file.spec.ts`
