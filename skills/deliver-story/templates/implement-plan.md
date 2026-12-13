<!--
Template: implementation plan (code level).
Purpose: the coder's breakdown of the approved design into small, checkable code steps, reviewed by the architect
before coding starts (IMPL-PLAN-READY → DESIGN-OK).
Writer: coder only. Readers: architect (reviews against design and constitution), tester (context), human.
IDs: C-n (code steps); cites design sections, NFR-n, AC-n and constitution ART-n.
Delete these comments when filling it in.
-->
# <STORY> Implementation plan

- Design: `design.md` (version reviewed: <date / PC-n>); constitution: `<path>`
- Branch: `<story_branch>` off `<repo>@<sha>`
- Status: draft | submitted (IMPL-PLAN-READY <date>) | approved (DESIGN-OK <date>)

## Steps

| ID | Repo / files | Change | Tests added | Done-check | Serves |
|---|---|---|---|---|---|
| C-1 | | | unit: … | `npm test -- …` | design §Contracts, AC-1, ART-7 |

Each step leaves the build green and can be checked alone. Note any library API you rely on with the installed version.

## Tests at my level

| Case (from testing-plan.md, owner coder) | Level (unit / integration / API) | Where |
|---|---|---|

## Self-check commands

From config: install, build, typecheck, lint, unit, integration.

## Questions for the architect

Anything in the design that can't be implemented as written (send as QUESTION; record the answer and PC-n here).
