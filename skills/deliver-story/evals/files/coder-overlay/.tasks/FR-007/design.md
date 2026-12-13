# Design: FR-007 Keep the board readable

Writer: architect. Status: DESIGN-READY (plan_approval auto).

## 1. Approach (DEC-1 a, DEC-2 b)
- `GET /tasks` returns open tasks and done tasks that are not old. `GET /tasks?include=archived` returns all tasks. Other query values are ignored.
- A done task is old when today's UTC date ≥ the UTC date of `completedAt` + 30 days (BR-1, BR-2).

## 2. Components
- `src/store.js`: add `isOld(task)` and make `listTasks({ includeArchived = false } = {})` filter with it. Both read the current time themselves.
- `src/server.js`: pass `includeArchived` from the query string. No other route changes.

## 3. NFR
- NFR-1: `GET /tasks` with 2 000 tasks answers in ≤ 50 ms locally (BN-1).

## 4. Constraints for the coder
- Don't add a `now`/clock parameter to exported store functions (keeps the store API the server uses unchanged apart from the options object).
- Unit tests must control the current date, including the day-boundary cases (completed 2026-01-01T23:59:59Z vs today 2026-01-31 and 2026-01-30), using only what Node's built-in test runner offers. No new dependency.
- `package.json` engines stay `>=20`: if the clock control you use needs a newer Node 20 minor, say so in the plan and raise it with me as a QUESTION.

## 5. Out of scope
Deleting old tasks; any UI.
