# FR-007 Test report

## RUN-1 (2026-12-15, trigger: CODE-READY)

| Case | Result | Actual / notes | Evidence | Bug |
|---|---|---|---|---|
| T-1 | PASS | | evidence/RUN-1/T-1.txt | |
| T-2 | PASS | | evidence/RUN-1/T-2.txt | |
| T-3 | FAIL | old task missing | evidence/RUN-1/T-3.txt | BUG-1 |

## RUN-2 (2026-12-16, trigger: FIXED-RETEST BUG-1)

| Case | Result | Actual / notes | Evidence | Bug |
|---|---|---|---|---|
| T-1 | PASS | | evidence/RUN-2/T-1.txt | |
| T-2 | FAIL | task done 30d 2h ago (Hanoi) still listed; boundary uses server local time | evidence/RUN-2/T-2.txt | |
| T-3 | PASS | | evidence/RUN-2/T-3.txt | |
