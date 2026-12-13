# Scope: BUG-4

Story type: bug fix

## Change profile
| Signal | Answer | Evidence |
|---|---|---|
| S1 User-visible behavior | yes | members see tasks leads expect hidden |
| S2 Unclear expected behavior | no | coordinator judged the report clear enough to fix |
| S3 UI/API change | yes | GET /tasks result |

## Roles
| Role | Status | Why | If not required, its duty goes to |
|---|---|---|---|
| architect | required | leads every story | n/a |
| coder | required | every story changes something | n/a |
| business-analyst | skipped | S2 judged no | architect writes requirements.md |
| tester | required | S1, S3 | n/a |
| devops | skipped | no S5/S6/S7 | architect notes no release impact |

## Confirmation
- Human: confirmed as proposed
