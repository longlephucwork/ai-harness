# Knowledge index

## Knowledge

| Entry | Question | Tags | Applies to | Expires | Status | Last story |
|---|---|---|---|---|---|---|
| [K:api-hidden-items-filter](api-hidden-items-filter.md) | Should hidden/archived items be a filter on the collection or a separate endpoint? | api, rest, architect | REST JSON APIs in this repo | 2027-01-20 | active | FR-007 |
| [K:date-arithmetic-utc-days](date-arithmetic-utc-days.md) | Add N days to a timestamp: elapsed hours or calendar days, and in which timezone? | dates, timezones, node@20, architect | Node 20 `Date`, this repo | 2027-03-10 | active | FR-007 |
| [K:node-test-runner-basics](node-test-runner-basics.md) | How are tests organised and run here? | testing, node@20, coder | test/ with node:test | 2027-02-10 | active | FR-004 |

## Stories

| Story | Delivered | What it changed (one line) | Decisions | Knowledge used / added | Summary |
|---|---|---|---|---|---|
| FR-004 | 2026-11-10 | Leads can delete tasks (DELETE /tasks/:id, 403 for members) | DEC-1: soft vs hard delete → hard (human) | added K:api-hidden-items-filter, K:node-test-runner-basics | [delivery summary](../FR-004/delivery-summary.md) |
| FR-002 | 2026-07-01 | Tasks record completedAt in UTC | DEC-1: store UTC ISO strings (human) | added K:date-arithmetic-utc-days | [delivery summary](../FR-002/delivery-summary.md) |
