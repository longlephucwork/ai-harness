# Decisions: FR-007

| DEC | Question | Status | Answer |
|---|---|---|---|
| DEC-1 | How to hide old tasks but keep them findable | SHIFTED-RIGHT | a) GET /tasks hides old tasks; GET /tasks?include=archived lists all (K:api-hidden-items-filter) |
| DEC-2 | How "30 days after completedAt" is computed | SHIFTED-RIGHT | b) 30 calendar days on UTC dates (K:date-arithmetic-utc-days, renewed 2026-12-10, expires 2027-03-10) |
