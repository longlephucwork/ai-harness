<!--
Template: plan change log. Copied into the story folder as plan-changes.md.
Purpose: every change to an agreed document (requirements, design, implement plan, testing plan, release plan)
after it was declared ready, so everyone knows what changed, why, and what to redo.
The architect is the change authority and the only writer of this log; the owner of each changed document edits
that document after the PC-n is logged. The documents hold the current truth; this log holds the history.
Readers: all agents, human.
IDs: PC-n, linked to who raised it (QUESTION / PLAN-GAP / CHANGE-REQUEST / BA-FEEDBACK / OPS-FEEDBACK / BUG-n / DEC-n)
and the IDs it touches.
Delete these comments when filling it in.
-->
# <STORY> Plan changes

| ID | Date | Raised by (message / ID) | Change | Why | Documents and owners to edit | Affects | Redo needed | Human OK |
|---|---|---|---|---|---|---|---|---|
| PC-1 | | tester PLAN-GAP | add T-7 | empty export untested | testing-plan.md (tester) | T-7 | tester runs T-7 | not needed |

Rules:
- A change to scope, an AC/BR, a target version, a dependency, the constitution or production data needs the human's OK first (a DEC-n); write "DEC-n, <date>" in the last column.
- Owners mark changed rows with `(PC-n)` and strike through retired IDs rather than deleting them.
- The architect sends `PLAN-CHANGED` to every agent under Affects and every owner who must edit.
