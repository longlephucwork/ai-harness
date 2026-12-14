# Dry walk-through (reference, not needed at run time)


All five roles are required here because `FR-031` is a user-visible feature (scope: S1, S3 yes). A scoped run differs only by dropping steps: for a vulnerability fix (say `SEC-12` upgrading a library with a CVE), `scope.md` skips the analyst and leaves devops required (S5); the architect writes `requirements.md` (AC-1 vulnerable call path no longer exploitable, AC-2 existing behavior unchanged), steps 2, 3 and 5's `BA-FEEDBACK` and step 13's `ACCEPTED` don't exist, and the architect's `DESIGN-OK final` closes acceptance.

Story `FR-031` "Staff can export quote requests as CSV". Sessions: analyst `a`, architect `r`, coder `c`, tester `t`, devops `d`, coordinator `k`.

0. k assesses the change, writes `scope.md` (feature, S1 S3 yes → all five required), the human confirms, k starts the five agents.
1. k → all: `[FR-031] ROSTER business-analyst=a architect=r coder=c tester=t devops=d coordinator=k; folder <docs repo>/tasks/FR-031/`
2. a writes `requirements.md` (AC-1 staff downloads CSV of filtered list, AC-2 non-staff get no data, AC-3 empty list gives header-only file; BR-1..BR-4; BN-1 up to 5 000 rows, Vietnamese names). a → k: `[FR-031] DECISION DEC-1: include customer phone in the export? Recommend no (privacy); blocks AC-1 column list only`
3. Human: "no phone". k → a (cc r): `[FR-031] ANSWER DEC-1: no phone column (human, verbatim: "no phone")`. a → r, t (cc k, d): `[FR-031] REQUIREMENTS-READY AC-1..AC-3, BR-1..BR-4, BN-1; 0 open DEC`
4. r reads the knowledge index: `K:csv-excel-utf8` (active, expires in 2 months) already answers how Excel opens UTF-8 CSVs, so no research there; `K:express-streaming-responses` expired last week, so r re-checks the Express docs, renews it and logs `LEARNED`. r compares options (build in browser vs streamed API endpoint) with `assess-change`, writes `design.md` (option B, sequence diagram, `GET /quote-requests/export` role staff, NFR-1 p95 ≤ 800 ms at 5 000 rows, NFR-2 403 for other roles, STRIDE notes, ADR-021). r → a, c, t, d (cc k): `[FR-031] DESIGN-READY option B streamed CSV endpoint, NFR-1..NFR-2, ADR-021; gate: approval`
5. d → r: `[FR-031] OPS-FEEDBACK add EXPORT_MAX_ROWS env var; check proxy read timeout ≥ 30 s; otherwise ok`. a → r: `[FR-031] BA-FEEDBACK design ok`. r logs PC-1 (env var) and edits `design.md`.
6. Human approves. k → all: `[FR-031] GO requirements and design approved by human; coder write implement-plan`
7. c → r: `[FR-031] IMPL-PLAN-READY C-1..C-4 in implement-plan.md; please review`. r → c: `[FR-031] DESIGN-OK implement-plan C-1..C-4`
   t → c, a, r: `[FR-031] TEST-PLAN-READY T-0..T-9, X-1; coder owns T-0..T-3`. c → t (cc r): `[FR-031] TEST-PLAN-ACK coder runs T-0..T-3 (T-1,T-2 unit; T-0,T-3 API)`. a → t (cc r): `[FR-031] BA-FEEDBACK test plan covers AC-1..AC-3, BR-1..BR-4`
8. c branches `story/FR-031`, implements, self-checks. c → t (cc r, d): `[FR-031] CODE-READY RUN-1: C-1..C-4 done, self-checks pass, T-0..T-3 PASS; run T-4..T-9`
9. t runs browser and curl cases. t → c (cc r): `[FR-031] TEST-FAILED RUN-1: 8/10 pass; BUG-1 (major) Vietnamese names garbled when CSV opened in Excel (T-5)`
10. c → t (cc r): `[FR-031] FIXED-RETEST BUG-1: UTF-8 BOM added (C-3) + unit test; retest T-5, regression T-4`
11. t → r: `[FR-031] PLAN-GAP no case for 5 000-row export timing against NFR-1; propose T-10`. r logs PC-2. r → t (cc c): `[FR-031] PLAN-CHANGED PC-2: tester adds T-10 (NFR-1 timing) to testing-plan.md; no code change`
12. t → r, a (cc c, d): `[FR-031] ALL-PASSED RUN-2: T-0..T-10 PASS (T-10 p95 410 ms), X-1 done, BUG-1 closed, 0 open`
13. a → r (cc d, t): `[FR-031] ACCEPTED AC-1..AC-3 and BR-1..BR-4 met as a staff user would expect`. r reviews the diff → c: `[FR-031] DESIGN-OK final; diff matches design and constitution`
14. d runs release checks. d → r (cc k): `[FR-031] RELEASE-READY build, audit, config diff pass; no migration; strategy rolling; rollback RB-1`
15. r updates ADRs and docs, writes `delivery-summary.md`, and adds the FR-031 row to the knowledge index (used `K:csv-excel-utf8`, renewed `K:express-streaming-responses`). r → k (cc all): `[FR-031] DELIVERED accepted, 2 runs, 1 bug fixed, 2 plan changes, release ready; uncommitted on story/FR-031`
16. k shows the summary and diff; the human commits and merges. With `deployment: disabled` (the default) the story ends here. With `deployment: enabled`, human: "deploy to staging". k → d (cc r, t): `[FR-031] DEPLOY-GO staging (human, verbatim: "deploy to staging")`. d → k, r (cc t): `[FR-031] DEPLOYED staging: S-1..S-2 pass, 30 min watch clean`
17. Human: "go to production". k → d: `[FR-031] DEPLOY-GO production (human, verbatim: "go to production")`. d → k, r: `[FR-031] DEPLOYED production: S-1..S-2 pass, watch clean; release recorded`. All agents: `WAITING for human`.

