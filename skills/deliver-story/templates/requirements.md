<!--
Template: business requirements for one story.
Purpose: what the story must do and why, testable and unambiguous, so the architect can choose an approach
and the tester can derive cases without guessing.
Writer: analyst only (changes after REQUIREMENTS-READY go through the architect as PC-n).
Readers: architect, tester, coder, devops, human.
IDs: AC-n (acceptance criteria), BR-n (business rules), BN-n (business quality needs), DEC-n (questions for the human).
Delete these comments when filling it in.
-->
# <STORY> Requirements: <title>

- Story file: `<docs path>`; status: draft | ready (REQUIREMENTS-READY <date>) | accepted (ACCEPTED <date>)
- Analyst `<id>`; sources read: story, docs pages, current UI/API behavior, data

## Problem and outcome

- Problem: who has it, how often, evidence (reports, data, observation).
- Outcome wanted and how success is measured (KPI or observable change).
- Value assessment (`assess-change`, value side): evidence, reach, frequency, impact, harm.

## Stakeholders

| Role | Need / concern | Decides? |
|---|---|---|

## Scope

- In scope: …
- Out of scope: …
- Assumptions and dependencies: …

## Process

As-is and to-be flow (Mermaid activity/flowchart); state diagram if the business object has a lifecycle.

```mermaid
flowchart LR
  A[Staff opens quote list] --> B[Clicks Export] --> C[CSV downloaded]
```

## Glossary

| Term (as used in the product) | Meaning |
|---|---|

## Business rules

| ID | Rule (declarative, one per row) | Source |
|---|---|---|
| BR-1 | Only staff may export quote requests | story, security policy |

## Acceptance criteria

INVEST check: I / N / V / E / S / T notes; split proposal if needed (as DEC-n).

### AC-1: <name>
```gherkin
Given <context with concrete example data>
When <action>
Then <observable outcome>
```
Examples (example mapping): happy path, alternatives, errors, permissions, edge cases (empty, max, duplicate, concurrent, locale, time).

## Business quality needs

| ID | Need (users, volume, peak, devices, accessibility, languages, privacy, uptime) | Source |
|---|---|---|
| BN-1 | | |

## Decisions for the human

| ID | Question | Options | Recommendation | Blocks | Answer (verbatim, date) |
|---|---|---|---|---|---|

## Acceptance review (after ALL-PASSED)

| AC / BR | Verdict | Notes (as a business user would see it) |
|---|---|---|
Verdict: ACCEPTED | REJECTED (reasons → BUG-n or PC-n)
