<!--
Template: bug report. The story folder keeps all bugs in one file, bugs.md, one section per BUG-n
(copy this section for each defect). This file is also the initial content of bugs.md.
Purpose: a defect the coder can reproduce from the steps alone.
Writer: tester only (the coder's cause/fix notes go in coder-log.md under the same BUG-n).
Readers: coder (fixes), architect (priority, plan errors), human.
IDs: BUG-n, linked to the failing T-n, the RUN-n that found it, and the C-n it likely sits in.
Delete these comments when filling it in.
-->
# <STORY> Bugs

| ID | Title | Severity | Status | Found in | Rounds |
|---|---|---|---|---|---|
| BUG-1 | | major | open | RUN-1 / T-2 | 0 |

Severity (tester): critical (data loss, security, crash, blocks an AC) · major (an AC fails, no workaround) · minor (wrong but workaround) · trivial (cosmetic).
Priority is the architect's call. Status: open → fixed (coder says) → fixed-verified | reopened (round +1) → closed; or rejected / deferred (architect, with reason).

## BUG-1: <short, specific title: what is wrong where>

- Failing case: T-… (RUN-…); likely step: C-…
- Environment: app URL, branch/commit, browser, account role (not the password)
- Severity: …
- Preconditions: …
- Steps to reproduce:
  1. …
  2. …
- Expected: … (quote the testing plan / AC)
- Actual: … (exact message, status code, what's on screen)
- Evidence: response body, accessibility snapshot, console/network log lines (`evidence/RUN-…/T-….txt`); a screenshot only when the defect is visual
- Frequency: always | sometimes (n of m)
- Notes: suspected cause if obvious, related bugs

### History

| Round | Date | Event (by) |
|---|---|---|
| 0 | | opened (tester) |
