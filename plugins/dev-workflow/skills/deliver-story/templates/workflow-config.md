<!--
Template: per-project workflow config. Copy to .claude/deliver-story.md, or paste the body as a
"## Story delivery" section in the project's CLAUDE.md. Fill once per project; the agents read it every story.
Writer: coordinator (with the human). Readers: all agents.
No passwords, tokens or secret values here: point to where they're defined.
Delete these comments when filling it in.
-->
# Story delivery config

## Paths
- Project root: `<abs path>`
- Repos (name: path, default branch): `api: ntp-api (main)`, `ui: ntp-ui (main)`
- Docs repo: `docs_repo: <repo name>`; story documents and project docs live only here, never in a code repo (`references/project-docs.md`)
- Tasks folder (story folders go here): `tasks_dir: <docs repo>/<folder>/` (must be inside the docs repo)
- Knowledge base: `knowledge_dir: <tasks_dir>/knowledge/` (tracked in the docs repo, committed with each story) · `knowledge_ttl: 3 months` (default lifetime of a learned entry)
- Constitution: `<docs>/constitution.md`
- Backlog: `backlog: <docs>/…/backlog.md` (updated at every wrap-up, see `references/project-docs.md`)
- Docs wiki: `<path>`
  - analyst: stories `…/Stories/`, requirements `…`, glossary `…`, backlog `…`
  - architect: ADRs `…/ADR/`, architecture `…`, dev log `…`
  - devops: runbooks `…`, release notes `…`

## Project docs (living docs, read first and updated after each story; all inside the docs repo)
- docs_index: `<docs>/project-docs-index.md`
- codebase_docs_dir (coder): `<docs>/codebase/<repo>/`
- architecture_docs_dir (architect): `<docs>/…`
- design_map (architect): `<architecture_docs_dir>/design-map.md` (the one map of the whole system; point it at your existing map if you have one)
- business_docs_dir (business-analyst): `<docs>/…`
- testing_docs_dir (tester): `<docs>/…`
- ops_docs_dir (devops): `<docs>/…`

## Ownership of code-like files
- coder: app source, unit/integration tests, app config
- tester: `e2e_dir: <path or none>`
- devops: `devops_files: Dockerfile, docker-compose*.yml, .github/workflows/**, infra/**, .env.example`

## Branch
- story_branch: `story/<STORY>` (or the team's pattern, e.g. `chore/<slug>`)
- worktrees_dir: `<project root>/.worktrees` (each run works in `<worktrees_dir>/<STORY>/<repo>`, so stories can run in parallel; `references/parallel-runs.md`)

## Commands (per repo)
- install: `npm ci` · build: `npm run build` · typecheck: `npx tsc --noEmit` · lint: `npm run lint`
- unit: `npm test` · integration: `npm run test:e2e`
- start: `npm run start:dev` → `http://localhost:3000`

## Testing
- Browser: built-in browser (Claude desktop) | Claude in Chrome; viewports: 375×812, 1280×800
- App URLs: UI `http://localhost:…`, API `http://localhost:…`
- Seed / test accounts: defined in `<seed file>`; roles: staff, client, admin
- Only local or test hosts for testing; never production.

## Environments and delivery
- deployment: disabled | enabled (default disabled: DevOps stops at RELEASE-READY, nothing is deployed)
- Environments in order: local → staging `<url>` → production `<url>`
- CI: `<pipeline file / service>`; deploy on push? yes | no
- Deploy commands or pipeline per environment: `…` (uses the human's existing logins; agents never handle credentials)
- Migrations: `<command>`; backups: `<how>`
- Monitoring: health `<url>`, logs `<where>`, metrics/alerts `<where>`; watch window `<n>` min

## Workflow
- Models: business-analyst `sonnet`, architect `opus`, coder `sonnet`, tester `sonnet`, devops `sonnet`
- mode: auto | solo | hybrid (default **auto**: Step 1 suggests one from the change's complexity and you confirm. solo: this one session plays every role in turn, see `references/solo-mode.md`. hybrid: solo plus an independent tester subagent and a cold reviewer subagent, see `references/hybrid-mode.md`. `/deliver-story <story> hybrid` or `solo` overrides it for one run)
- assess_gate: on | off (default on: before scoping, `assess-change` scores the story, D = value over effort with maintenance cost, and a Marginal or Avoid score stops the run until you decide)
- scope: auto | all (default auto: the coordinator assesses each story and starts only the agents it needs, per `scope.md`; `all`: always start all five)
- plan_approval: required | auto (auto: GO is implicit when no DEC-n is open)
- shift_right: disabled | enabled (default disabled. enabled: the architect decides open questions by research, marks them SHIFTED-RIGHT for your later review, and reverts any on request; git, deploy, credentials, money, irreversible data and security stay with you)
- replaceable_parts: off | on (default off, experimental. on: each new feature is one removable part with an off switch, see `references/replaceable-parts.md`. `/deliver-story <story> parts` or `no-parts` overrides it for one run)
- max_fix_rounds: 3 (per bug) · max_test_runs: 5 (per story)
- Coordinator session: the one that ran the deliver-story skill
