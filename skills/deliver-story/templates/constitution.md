<!--
Template: project constitution (one per project, not per story; path set in the workflow config).
Purpose: the non-negotiable engineering principles every story follows. Each article is declarative and checkable.
Writer: architect, created on the first story and amended only through an ADR the human approves.
Readers: coder (must follow), tester and devops (verify), analyst, human.
IDs: articles ART-n, cited in reviews as "constitution ART-n".
Delete these comments and replace the examples with the project's real rules.
-->
# <Project> Constitution

Version <n> · ratified <date> by <human> · amendments: ADR-…

## Architecture
- ART-1 Layering: controller → service → repository; controllers hold no business logic.
- ART-2 Module boundaries follow the domain; cross-module calls go through the module's public service.
- ART-3 Prefer the platform and existing libraries; a new dependency needs an ADR (licence, maintenance, size, alternatives).

## Code
- ART-4 Language/framework style: the repo's lint and formatter configs are law; no disabled rules without a comment why.
- ART-5 Names reveal intent; functions do one thing; no duplicated business logic.
- ART-6 Errors are handled or propagated explicitly, never swallowed; user-facing messages come from one place.

## Security (OWASP ASVS level <1|2|3>)
- ART-7 Every endpoint declares its auth and role; deny by default.
- ART-8 All input validated at the boundary (DTO/schema); queries parameterized; output encoded.
- ART-9 No secrets or PII in code, logs, URLs or test fixtures; config from environment.
- ART-10 Dependencies with high/critical advisories block release.

## Performance
- ART-11 Budgets: API p95 ≤ <n> ms for typical requests; page LCP ≤ <n> s; lists paginate above <n> rows.
- ART-12 No N+1 queries; indexes for every new filter/sort column.

## Reliability and operability
- ART-13 Timeouts on all remote calls; retries only for idempotent operations, with backoff.
- ART-14 Twelve-factor config; health/readiness endpoint; structured logs with request ID.
- ART-15 Schema changes are backward-compatible (expand/contract) and have a rollback path.

## Accessibility and UX
- ART-16 UI meets WCAG 2.2 AA; all actions keyboard-reachable.

## Testing
- ART-17 New logic has unit tests; new endpoints have integration/API tests; every AC has at least one automated or recorded test.
- ART-18 Bugs get a regression test at the lowest level that reproduces them.

## Delivery
- ART-19 Work on a story branch; the coordinator commits final changes there; nothing is merged or deployed without the human's OK.
- ART-20 Definition of Done: ACs accepted by the analyst, all planned tests pass or are waived by the human, no open bugs, architecture review OK, release plan ready, docs updated.
