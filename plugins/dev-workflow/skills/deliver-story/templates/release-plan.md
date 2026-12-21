<!--
Template: release plan for one story.
Purpose: how the accepted change reaches each environment and how to take it back out.
Writer: devops only. Readers: architect (delivery), coordinator and human (approve each deploy), tester (post-deploy checks).
IDs: D-n (deploy steps), S-n (smoke checks), RB-n (rollback steps); refers to NFR-n, R-n.
Never write secret values here; name the variables and where they're set.
Delete these comments when filling it in.
-->
# <STORY> Release plan

- Branch / commit: `<story_branch>` @ `<sha>` (after the wrap-up commit); version/tag: `<…>`
- Environments in order: local → staging → production (from config)
- Strategy: rolling | blue-green | canary <n>% | feature flag `<name>` (deploy dark, release by flag); why
- Status: draft | ready (RELEASE-READY <date>) | deployed <env> <date> | rolled back <env> <date>

## Operability review (OPS-FEEDBACK)

Config, migrations, scaling, observability, rollback concerns raised on the design and how they were resolved.

## Changes that ship

| Kind | Item | Notes |
|---|---|---|
| artifact | api image / ui build | built once, promoted |
| config | `EXPORT_MAX_ROWS` (new, all envs) | set in <where> |
| migration | `2026…-add-index` | expand phase only |
| infra / CI | | |

## Release checks (before RELEASE-READY)

| Check | Command / where | Result |
|---|---|---|
| clean production build | | |
| pipeline steps (build, typecheck, lint, tests, scans) | | |
| dependency / image scan | e.g. `npm audit --omit=dev` | |
| migration dry run on a disposable copy | | |
| config diff between environments | | |

## Deploy steps (per environment, only after DEPLOY-GO for that environment)

| ID | Step | Expected | Done |
|---|---|---|---|
| D-1 | backup / snapshot if a migration is irreversible | | |
| D-2 | run migration (expand) | | |
| D-3 | deploy API | health 200 | |
| D-4 | deploy UI | | |

## Smoke checks and watch window

| ID | Check | Expected |
|---|---|---|
| S-1 | `GET /health` | 200 |
| S-2 | staff exports quotes in the UI | CSV downloads |
Watch for <n> minutes: error rate, p95 latency (NFR-…), logs, alerts.

## Rollback

- Triggers: error rate > <n>%, S-n fails, p95 above target for <n> min, data issue.
| ID | Step |
|---|---|
| RB-1 | redeploy previous artifact `<version>` |
| RB-2 | disable flag / revert config |
| RB-3 | migration down or restore (data implications: …) |

## Release record

| Env | Deployed at | By (DEPLOY-GO from) | Result | Lead time | Incidents / recovery time |
|---|---|---|---|---|---|
