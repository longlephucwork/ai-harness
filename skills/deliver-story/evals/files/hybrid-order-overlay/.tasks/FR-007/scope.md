# Scope: FR-007

| Signal | Answer | Evidence |
|---|---|---|
| S1 User-visible behavior or a new/changed business rule | yes | board hides old done tasks |
| S3 UI, API contract or data shape changes | yes | GET /tasks?all=true |
| S4 Security-relevant | no | |

Story type: feature

| Role | Status | Why | If not required, its duty goes to |
|---|---|---|---|
| architect | required | leads every story | n/a |
| coder | required | every story changes something | n/a |
| business-analyst | skipped | requirements settled in planning | architect writes requirements.md; acceptance = DESIGN-OK final |
| tester | required | S1, S3 | |
| devops | skipped | no release impact | architect notes it in delivery-summary.md |

## Confirmation
- Human: "ok" (scope and mode)
