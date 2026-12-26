<!--
Template: technical design (approach) for one story.
Purpose: the architect's chosen approach, quality targets and constraints. It is not a code task list: the coder
derives implement-plan.md from it and the architect reviews that plan against it.
Writer: architect only (changes after DESIGN-READY: PC-n in plan-changes.md).
Readers: coder (implements within it), tester (NFRs, risks), analyst (business fit), devops (operability), human (gate).
IDs: P-n (replaceable parts), NFR-n (quality targets), R-n (risks), DEC-n (human decisions), ADR refs; traces to AC-n / BR-n / BN-n.
Delete these comments when filling it in.
-->
# <STORY> Design: <title>

- Requirements: `requirements.md`; constitution: `<path>`; status: draft | ready | approved (GO <date>)
- Repos and base commits: `<repo>@<sha>`; branch for the coder: `<story_branch>`

## Findings

Current structure relevant to the story, with `file:line`: modules, patterns in use, versions, data model, call sites, constraints.

## Failure modes

From `references/edge-cases.md`: each applicable item, how the design handles it and which test proves it; one line for each that doesn't apply.

## Options

| Option | Summary | Common practice (source, from `approach-check.md`) | Pros | Cons (what gets worse; run cost) | `assess-change` score |
|---|---|---|---|---|---|
| A | | common / stronger than usual / unusual | | | |
Chosen: A, because … (ADR-… if significant)

## Approach

<!--
How it works, in a few lines, then the architecture views that carry information for this story as ```mermaid blocks:
C4 context/container/component as needed, UML sequence for the main flow, class or state diagram when the model changes.
When no view would carry information (a small fix), write `No diagram: <why>` instead. The `code-ready` gate checks both.
-->

## Contracts

API endpoints (method, path, auth/role, request, response, status codes, error bodies); events; UI routes and states.

## Parts

Only when `scope.md` says replaceable parts are on; otherwise delete this section. See `references/replaceable-parts.md`. Each new capability, and how it comes out again; or `None: <why>`.

| ID | Folder | Entry (contract tests) | Wired in at | Flag (owner, remove by) | Data it owns |
|---|---|---|---|---|---|
| P-1 | | | | | |

## Data

Schema changes (tables, columns, indexes, constraints), migration approach (expand/contract), data backfill, owning module, retention and deletion of personal data.

## Quality targets (ISO/IEC 25010)

| ID | Characteristic | Target (measurable) | Verified by | Traces to |
|---|---|---|---|---|
| NFR-1 | performance | p95 ≤ 800 ms for 5 000 rows | T-… | BN-1 |
| NFR-2 | security | only role `staff`; 403 otherwise | T-… | BR-1 |

## Security

Threat model (STRIDE over new flows and trust boundaries), authn/authz per endpoint, validation, secrets/PII, ASVS requirements that apply.

## Research (risky stories only: security, irreversible data, money)

| Question | Answer | Source opened | What it changed here |
|---|---|---|---|

## Resilience and operability

Timeouts, retries/idempotency, transactions and consistency (what is atomic, what may be stale), failure behavior; config/env vars (names only), health, logs, metrics; DevOps feedback folded in.

Anti-patterns checked (`references/anti-patterns.md`, triggered groups only): `AP-id: avoided by <how>` | `n/a <why>`.

## Constraints for the coder

Must / must not, citing constitution articles: reuse X, no new dependency, follow pattern Y, keep public API Z unchanged.

## Out of scope

## Risks

| ID | Risk | Likelihood / impact | Mitigation | Tested by |
|---|---|---|---|---|

## Decisions for the human

| ID | Question | Options | Recommendation | Blocks | Answer (verbatim, date) |
|---|---|---|---|---|---|

## Reviews

- BA-FEEDBACK: … · OPS-FEEDBACK: … · implement-plan review: DESIGN-OK <date> · final architecture review: DESIGN-OK final <date>
