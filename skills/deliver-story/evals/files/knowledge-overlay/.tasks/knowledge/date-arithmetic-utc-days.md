---
id: date-arithmetic-utc-days
question: When adding N days to a stored timestamp, use elapsed hours or calendar days, and in which timezone?
tags: [dates, timezones, node@20, architect]
applies_to: Node 20 `Date`, timestamps stored as UTC ISO strings (this repo)
learned: 2026-07-01
expires: 2026-10-01
status: active
by: architect, story FR-002
renewed: []
---

# When adding N days to a stored timestamp, use elapsed hours or calendar days, and in which timezone?

## Answer

For business rules stated in days, add calendar days on UTC dates (`Date.UTC(y, m, d + N)`), never N × 86 400 000 ms in local time, because local days are 23 or 25 hours at DST changes. With timestamps stored in UTC and no local-time rule, elapsed time and UTC calendar days differ only by the time of day.

## Evidence

| Source | Date read | Says |
|---|---|---|
| MDN, Date.UTC and setUTCDate, https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Date | 2026-07-01 | UTC methods are free of local DST |
| TC39 Temporal proposal, https://tc39.es/proposal-temporal/docs/ | 2026-07-01 | Separate exact time from calendar dates; Temporal not in Node 20 |
| This codebase, src/store.js `completeTask` | 2026-07-01 | completedAt stored with toISOString (UTC) |

## Used by

- FR-002: DEC-1 (store UTC)

## Recheck when

Node gains Temporal unflagged in the repo's engine range, or a rule is stated in a local timezone.
