<!--
Template: delivery summary (final report to the human).
Purpose: let the human decide in a few minutes whether to merge and deploy: what changed, proof it works, what's left.
Writer: architect, after ACCEPTED, DESIGN-OK final and RELEASE-READY; devops appends deploy results later in release-plan.md.
Readers: human, coordinator.
IDs: refers to AC-n, BR-n, NFR-n, C-n, T-n, BUG-n, PC-n, DEC-n, S-n, K:<slug>; never introduces new ones.
Delete these comments when filling it in.
-->
# <STORY> Delivery summary: <title>

**Verdict:** ready to merge and release | ready with waivers | blocked. One sentence on what the change does for users.

## Business acceptance (analyst)

| AC / BR | Met? | Proven by |
|---|---|---|
| AC-1 | yes | T-…, T-… |

## Quality (architect)

| NFR | Target | Measured | By |
|---|---|---|---|
| NFR-1 | | | T-… |
Architecture review: DESIGN-OK final <date>; constitution deviations: none | ART-n waived by human.

## What changed

- Branch `<story_branch>` in `<repo>` (committed at wrap-up): `git diff --stat` summary, steps C-1..C-n.
- Dependencies / config / migrations / infra: …
- Docs: requirements/story status, ADR-…, architecture pages, runbook, backlog (always updated), log (paths).

## Parts (switch off, replace, remove)

Only when replaceable parts are on. One row per `P-n` in `design.md`, or none.

| Part | Switch off | Replace or remove: folder, wiring | Data left behind | Removal check | Flag remove by |
|---|---|---|---|---|---|

## Testing

- Runs: <n> (limit <n>); cases planned / passed / waived (who, why); exploratory charters done.
- Bugs: BUG-… (one line each); none open.
- Plan changes: PC-… (one line each).
- Coder self-checks on the final code: build / typecheck / lint / unit / integration.

## Release (devops)

Strategy, environments, release checks, rollback summary: see `release-plan.md`. Deploy status: not deployed.

## Decisions made by the human

DEC-n: question → answer (date).

## Decisions shifted right (review these)

Only when `shift_right: enabled`. Say "keep DEC-n" or "revert DEC-n" for each; details and revert plans are in `decisions.md`.

| DEC | Question | Decider and choice | Sources / votes | Effort | Revert affects |
|---|---|---|---|---|---|
| DEC-n | | | | | |

## Knowledge

- Reused (no research needed): K:… (one line each: what it answered).
- Added or renewed this story: K:… (question, expires YYYY-MM-DD).
- Superseded or found expired: K:… → K:….
- Knowledge index updated: `<knowledge_dir>/INDEX.md` (story row added). It is committed with this change.

## Project docs
- Pages created / updated / deleted per role (from each `WRAPPED`): `<path>` (role, one line).
- Roles skipped or pages left unchanged, and why. Pages with a stale or `pending` stamp: none | list.
- Design map: <created or updated `<path>`, what changed | no change, why>
- Index updated: `<docs_index>`.

## Next steps for the human

1. Review the diff and say whether to push and open pull requests (title: `<type>(<scope>): <summary> (<STORY>)`); once CI is green, say merge. The default branch is never pushed directly.
2. Only if the config has `deployment: enabled`: send `DEPLOY-GO <env>` through the coordinator for each environment, staging first. Otherwise deploy with your own process using `release-plan.md`.
3. Follow-ups out of scope; open risks (R-n); what to watch after release.
