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
- ART-1 Layering: controller → service → repository; controllers hold no business logic; dependencies point inward and module dependencies have no cycles.
- ART-2 Module boundaries follow the domain; cross-module calls go through the module's public service; each table has one owning module and only that module writes it.
- ART-3 Prefer the platform and existing libraries; a new dependency needs an ADR (licence, maintenance, size, alternatives).

## Code
- ART-4 Language/framework style: the repo's lint and formatter configs are law; no disabled rules without a comment why.
- ART-5 Names reveal intent; functions do one thing; no duplicated business logic.
- ART-6 Errors are handled or propagated explicitly, never swallowed; user-facing messages come from one place.

## Security (OWASP ASVS level <1|2|3>)
- ART-7 Every endpoint declares its auth and role; deny by default, also when the check itself fails; new credentials and roles get only the access they need.
- ART-8 All input validated at the boundary (DTO/schema); queries parameterized; output encoded.
- ART-9 No secrets or PII in code, logs, URLs or test fixtures; config from environment.
- ART-10 Dependencies with high/critical advisories block release.

## Performance
- ART-11 Budgets: API p95 ≤ <n> ms for typical requests; page LCP ≤ <n> s; lists paginate above <n> rows; availability ≥ <n>% over <window> (delete if nothing measures it).
- ART-12 No query inside a loop (N+1); every list query has a limit and a maximum page size; indexes for every new filter/sort column.

## Reliability and operability
- ART-13 Every remote call has an explicit timeout that fits inside its caller's deadline. Retries: idempotent operations and transient errors only, at most 3 attempts, exponential backoff with jitter, owned by one layer.
- ART-14 Twelve-factor config; stateless processes (state lives in backing services); health/readiness endpoint; structured logs with request ID.
- ART-15 Schema and public API changes are backward-compatible (expand/contract) and have a rollback path.
- ART-21 No network or file I/O between BEGIN and COMMIT (HTTP, broker publish, email, job enqueue). Remote side effects go through an outbox row or run after commit, and are idempotent.
- ART-22 A state change and its event, cache or search-index update are never two independent writes. Use an outbox or change data capture and name the source of truth.
- ART-23 Every write that can be retried or redelivered is idempotent: the key is stored in the same transaction as the effect, behind a unique constraint.
- ART-24 The deliver-story anti-pattern catalogue (`AP-*`) applies to every design, plan and diff. An exception needs an ADR or a waiver the human approves.

## Accessibility and UX
- ART-16 UI meets WCAG 2.2 AA; all actions keyboard-reachable.

## Testing
- ART-17 New logic has unit tests; new endpoints have integration/API tests; every AC has at least one automated or recorded test.
- ART-18 Bugs get a regression test at the lowest level that reproduces them.
- ART-25 Each article a tool can check names its check (lint rule, dependency test, CI step); the rest are checked in review.

## Delivery
- ART-19 Work on a story branch; the coordinator commits final changes there; nothing is merged or deployed without the human's OK.
- ART-20 Definition of Done: ACs accepted by the analyst, all planned tests pass or are waived by the human, no open bugs, architecture review OK, release plan ready, docs updated.
