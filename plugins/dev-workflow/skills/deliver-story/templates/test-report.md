<!--
Template: test report (test log per run + completion summary, after ISO/IEC/IEEE 29119-3).
Purpose: what was run, on which code, with what result and evidence; the loop counts.
Writer: tester only. Append a new RUN-n block per round; don't rewrite earlier runs.
Readers: coder (what failed), architect (stop conditions, delivery), human.
IDs: RUN-n, results by T-n, bugs by BUG-n. Evidence under evidence/RUN-n/.
Delete these comments when filling it in.
-->
# <STORY> Test report

## Status

| Item | Value |
|---|---|
| Runs so far / limit | 0 / <max_test_runs> |
| Open bugs | none |
| Waived cases (human OK, date) | none |
| Verdict | in progress | ALL-PASSED | BLOCKED |

## RUN-1 (<date>, branch `<story_branch>` @ `<sha or "uncommitted">`, trigger: CODE-READY)

| Case | Result | Actual / notes | Evidence | Bug |
|---|---|---|---|---|
| T-1 | PASS | | `evidence/RUN-1/T-1.txt` | |
| T-2 | FAIL | | `evidence/RUN-1/T-2.txt` (accessibility snapshot) | BUG-1 |
| T-4 | PASS | layout at 375 | `evidence/RUN-1/T-4.png` (visual check) | |

Result values: PASS · FAIL · BLOCKED (precondition or plan gap) · SKIPPED (with reason).
Summary: <n> pass / <n> fail / <n> blocked. Test data created: …
Screenshots taken: <n> (why: e.g. T-4 layout at 375, T-2 failure proof); text evidence is the default.

## Completion summary (when the verdict is final)

- Cases run vs planned; deviations from the plan (PC-n, waived cases).
- Bugs found / fixed / open; rounds per bug.
- AC coverage: each AC-n with its passing cases.
- Anything that blocked progress.
