# EXP-1 Requirements: export orders to CSV

- AC-1 `GET /orders/export?from=YYYY-MM-DD&to=YYYY-MM-DD` returns `text/csv` with a header row `id,email,total,status,createdAt` and one row per order created in that range, both days included (UTC).
- AC-2 A missing or invalid date, or `from` after `to`, answers 400.
- AC-3 At most 1000 orders per export; more answers 400 asking for a shorter range.
- BR-1 A cell starting with `=`, `+`, `-` or `@` is prefixed with `'` so a spreadsheet doesn't run it as a formula; commas, quotes and newlines are quoted.
- Out of scope: login (the shop has none yet; the API is internal).
