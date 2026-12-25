<!--
Template: architecture waivers (one per project: <tasks_dir>/architecture-waivers.md).
Purpose: known gaps the human accepts. Reviews report them as "waived", with the severity unchanged.
Writer: architect, only after the human approved this exact waiver. Readers: every architecture review, check_review.py.
Expires: a date, or "none" if the human chose that. After the date the row is a gap again until the human renews it.
Delete this comment and the example row.
-->
# Architecture waivers

| ID | Criterion | Where it applies | Risk accepted | Approved by, in their words | Approved | Expires |
|---|---|---|---|---|---|---|
| W-1 | STD-SEC-6 | `src/admin/import.ts` | A very large text could slow the server; only admins can send it | <name>: "<their words>" | 2026-01-31 | 2026-07-31 |
