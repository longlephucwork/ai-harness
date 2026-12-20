<!--
Template: testing plan (a light version of the ISO/IEC/IEEE 29119-3 test plan + test case specification).
Purpose: the strategy and cases that prove every AC/BR holds at the quality the NFRs set, and nothing regressed.
Writer: tester only (changes after TEST-PLAN-READY: PC-n via the architect).
Readers: coder (runs coder-owned cases), analyst (business coverage), architect (NFR/risk coverage), human.
IDs: T-n (T-0 = baseline before the change), X-n (exploratory charters); traces to AC-n, BR-n, NFR-n, R-n.
Delete these comments when filling it in.
-->
# <STORY> Testing plan

- Inputs: `requirements.md`, `design.md`, constitution `<path>`
- Environment: app URLs, start commands, browsers and viewports (from config)
- Test data: seed accounts by role and the file that defines them (no passwords here); data each case creates
- Entry: CODE-READY, coder's self-checks and coder-owned cases pass
- Exit: every non-struck T-n PASS or waived by the human; no open BUG-n; every AC-n, BR-n, NFR-n covered
- Loop limits: max_fix_rounds = <n> per bug, max_test_runs = <n> per story
- Status: draft | ready (TEST-PLAN-READY <date>) | BA ok (<date>)

## Strategy

| Area | Business impact | Failure likelihood | Risk | Depth / techniques |
|---|---|---|---|---|
| export permissions | high | medium | high | decision table per role, security smoke |

Levels: what runs as unit/integration (coder), API by curl, browser end-to-end. Not tested, and why. Browser cases are checked as text (accessibility tree); write `screenshot` in Steps only for a visual/layout/colour check.

## Test cases

| ID | Owner | Level | Type | Technique | Preconditions | Steps | Expected | Covers |
|---|---|---|---|---|---|---|---|---|
| T-0 | coder | API | baseline | — | before C-1 | run T-… on current code, save to `evidence/T-0/` | reference | R-… |
| T-1 | coder | unit | functional | BVA | | | | BR-2 |
| T-2 | tester | API | security | error guessing | token of role client | `curl …/export` | 403, no data | BR-1, NFR-2 |
| T-3 | tester | browser | functional | EP | signed in as `<seed role>` | 1. … 2. … | … | AC-1 |

Types: functional, negative/edge, permissions, regression, API contract, security, accessibility, cross-browser/responsive, performance smoke, data integrity, localization.

## Exploratory charters

| ID | Charter (explore <area> with <resources> to discover <risk>) | Time box |
|---|---|---|
| X-1 | | 20 min |

## Traceability

| AC / BR / NFR / R | Cases |
|---|---|
| AC-1 | T-3, T-… |

## Regression sets

Which cases to rerun when an area changes, e.g. `auth: T-2, T-5`.
