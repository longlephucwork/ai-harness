# Decisions: <STORY>

Purpose: one log of every open question the human would normally answer (`DEC-n`), and how it was settled.
Writer: architect only. Other agents raise questions as `DECISION` messages. The coder records where a shifted-right decision lands in code in `coder-log.md`.
IDs: DEC-n (never renumbered); links to AC-n, BR-n, NFR-n, PC-n, T-n.

Status values:
- `OPEN`: waiting for the human.
- `ANSWERED`: the human decided (their words verbatim).
- `SHIFTED-RIGHT`: the business analyst (business questions) or architect (the rest) decided under shift-right mode; the human has not reviewed it yet.
- `CONFIRMED`: the human reviewed a shifted-right decision and kept it.
- `REVERTED`: the human asked to undo it; see the PC-n that did.

## Summary

| DEC | Question | Raised by | Status | Choice | Blocks / affects | PC |
|---|---|---|---|---|---|---|
| DEC-1 | | analyst / architect / devops | OPEN | | AC-?, T-? | |

Choice, when a role decided: `<choice>, instead of <alternative>: <why>`, one plain line. It is what the human reads on the design map (`scripts/decisions_to_review.py`).

## DEC-n: <question>

- Raised by, date, message:
- Options (each with effort S/M/L and trade-offs):
  1. …
  2. …
- Human answer (verbatim, date), if ANSWERED:
- Accepted risk (drawback the human confirmed, source, date), if a flagged idea was kept:

Shift-right record (only when a role decided instead of the human):
- Decider: business-analyst | architect
- Research: sources consulted (link, kind: official docs / standard / widely used reference / this codebase), and which option each recommends.
- Votes: option → number of sources recommending it.
- Chosen: the option most sources recommend that fits the constitution and context; ties go to the smaller effort.
- Why it fits this context (one or two lines):
- Revert plan: the alternative to switch to, which files and IDs change, what must be retested (T-n), and whether data or contracts are affected.
- Applied in: design sections, AC/BR changes, PC-n; code locations are listed in `coder-log.md` under this DEC-n.
- Review: CONFIRMED or REVERTED by the human (verbatim, date):
