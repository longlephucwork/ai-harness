# Changelog

All notable changes to this repo. Versions follow `version` in `plugins/*/.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json`; newest first.

## 0.35.0 – 2026-12-26

- deliver-story: the `code-ready` gate now also fails when `design.md` is missing, its Approach is empty, or it has neither a Mermaid diagram nor a `No diagram: <why>` line. A copied, unfilled template doesn't pass. A story already under way when you update may need that line added to its design.
- deliver-story: new wrap-up step, the design map. The architect keeps one map of the whole system (`design_map` in the config, default `<architecture_docs_dir>/design-map.md`), which replaces the separate architecture overview page. A story edits it only when it added, removed or renamed a box or arrow; the first story creates it if there is none. The map is updated once, at the end of the story. Four new test cases cover a changed, a missing and an untouched map, and the decisions below. The `commit` gate fails without a filled `Design map:` line in `delivery-summary.md`.
- deliver-story: under the design map, "Decisions to review" lists what AI decided without you, one line each. A script (`decisions_to_review.py`) gathers it from the stories' `decisions.md`, so it costs no tokens to write. Review it by opening the page, no prompt needed, and type `keep` or `rework: <why>` in its "Your call" column; the next run of the script picks the answers up. `/deliver-story rework` plans all marked reworks in one run and always waits for your approval before building. The `commit` gate with `--docs` fails when a `SHIFTED-RIGHT` decision isn't listed.
- deliver-story: the headers of `SKILL.md` and the five agent files are valid YAML (they had an unquoted colon in the description), so strict readers can load them.

## 0.34.0 – 2026-12-25

- `check-architecture` has a fixed part (at least 60% of the effort) and a short research part (at most three questions, two pages each). The fixed part is 88 criteria in `deliver-story/references/standards.md`, each with a fixed severity and links to the published pages (OWASP, AWS Well-Architected, Google, Microsoft, Zalando, PostgreSQL, GitLab, OpenSSF, SLSA, Kubernetes, twelve-factor, WCAG).
- Severities come from the publishers' own ratings, with a link to the deciding page. Rows no publisher rates say so.
- Light by design: `check_review.py list` prints the criteria without links, the review holds one short row for each, and `build` adds severities and links, puts gaps first and counts them. A repeat scan checks only what changed.
- Every row of the anti-pattern catalogue has a criterion (except AP-ST-12, our own optional rule).
- The references expire after three months; a later review says so. Refreshing them is a separate task.
- Waivers: `<tasks_dir>/architecture-waivers.md` records gaps the human accepts, with the risk, their words and an expiry. Reviews show them as `waived` until they expire.
- Fixes follow `assess-change`: the smallest change that closes the gap today.
- The deliver-story architect and the hybrid reviewer use the same criteria. For risky stories only (security, irreversible data, money) the architect does a short research step first, at most three questions.

## 0.33.2 – 2026-12-25

- This repository and the octozoa repository moved to the `lpllabs` organization. Links and the install command (`/plugin marketplace add lpllabs/ai-harness`) are updated; the old address still redirects.

## 0.33.1 – 2026-12-25

- The Octozoa research moved to its own repository, https://github.com/lpllabs/octozoa: `research/` is removed from this repo. Entries below that name `research/octozoa/` describe where it used to be.
- The trial 3 app that the two `octozoa` evals build from is kept as a fixture in `skills/octozoa/evals/files/living-core-app/`.

## 0.33.0 – 2026-12-25

- New experimental skill `dev-workflow:octozoa`: delivers a story in an app built in Octozoa, a Living Core architecture (a small core with replaceable blocks). The story becomes a new block for a named slot, passes the gate, and is switched in with the old block kept as the way back; a broken block is frozen and replaced, not patched. Rules in `skills/octozoa/references/living-core.md`. Each run adds a row to `living-core-log.md` so stories can be compared. `deliver-story` is unchanged.
- New folder `research/octozoa/`: the draft paper on the Living Core architecture, four research reports and the source of three trial apps.
- The guard that blocks pushes to `main`/`master` also applies after `octozoa` has run.
- `octozoa` has `disable-model-invocation: true`: only the typed command starts it, so a request to deliver a story can only ever start `deliver-story`.
- `octozoa` after a skill-creator audit with two test runs: its own working rules in place of the borrowed deliver-story ones; a section for a project that has a core but no notes or gate command; the switch is a change to the slot list only; a counting rule for "files changed outside the block"; slot tests are committed before the block; a general "just get it done" is not a yes to a core change; a stopped run still adds a log row. Two evals: `fits-existing-slot`, `stops-on-core-change`.
- Trial 3 has block tests: a block may state what it shows (`keeps`), must pass its own, and a replacement grown for a frozen block must pass the frozen block's.
- Trial 3 has slot tests (`engine/slots.js`): the gate also checks what the report slot shows, so a block that draws without failing but writes a wrong result is refused.
- Trial 3 in `research/octozoa/` has an AI sub-core behind a brain slot: asked by the core, it grows a replacement for a frozen block; the gate decides and the owner chooses.

## 0.32.0 – 2026-12-24

- New experimental option in deliver-story, off by default: `replaceable_parts: on` in the config, or `/deliver-story <story> parts` / `no-parts` for one run. When on, each new feature is built as a replaceable part (`references/replaceable-parts.md`): one folder, one entry with contract tests, few listed wiring points, one flag that is off by default. Bug fixes, refactors and things the whole app depends on are exempt (`None: <why>` in `design.md`).
- New script `remove_part.py`: takes a part out of a temporary copy and fails if other code still names it or the build or tests break. The `code-ready` gate needs a logged pass for every part in the design.
- `run-log.md` has a "Parts experiment" line, filled with the option on and off, to compare stories.
- New anti-pattern AP-ST-12 (only with the option on); "Parts" tables in the design and delivery-summary templates; two evals (`feature-is-a-removable-part`, `small-fix-is-not-made-a-part`).

## 0.31.0 – 2026-12-24

- Evidence-based pushback in all three CLIs (a `UserPromptSubmit` hook in Claude Code, `harness/AGENTS.md` for Codex and Gemini): check doubtful requests, object only with facts and sources, and follow a disputed approach only once you answered the objection and confirmed its drawback, with the risk written down.
- Request check: keeping a flagged idea now also needs a confirmed drawback, recorded as `Accepted risk` in the `DEC-n`. New define-story eval `records-accepted-risk`.

## 0.30.0 – 2026-12-21

- New skill `dev-workflow:handoff`: saves or resumes the branch's working state in `.handoff/<branch>.md` in the repo (goal, done, in progress, next, decisions, open questions, links), so another provider or a later session continues without the chat history.
- Claude: a `SessionStart` hook points the session to the branch's handoff note when there is one. Codex and Gemini: the same rule in `harness/AGENTS.md` (re-run `harness/sync.py`).
- The notice warns when the same note is already on `main`, `master` or the remote's default branch (probably a leftover from an earlier, merged branch of that name). Notes must be deleted before merging.
- The define-story/check-architecture guard allows writing `.handoff/` notes; deliver-story's "repos clean" and release's "clean tree" checks ignore an untracked note, and deliver-story removes the note before pushing the story branch.

## 0.29.2 – 2026-12-21

- `ai web` works on phones: it serves ttyd's page with a mobile viewport (fetched once per ttyd version and cached in `~/.cache/ai-harness/`), uses ttyd's DOM renderer (the WebGL one drew blank panes at a phone's pixel ratio), and clears the tmux status bar's right side so the tabs fit on a narrow screen.
- New `ai` sessions open on the first CLI tab.

## 0.29.1 – 2026-12-21

- README and `ai web` say ttyd 1.7 or later is needed (Ubuntu 22.04's package is too old).
- "One-time password" reworded: the password lasts until `ai web` stops and is new on every start.
- `author` added to both plugins.

## 0.29.0 – 2026-12-21

- Repo renamed to `ai-harness` (marketplace name `ai-harness`). Reinstall: uninstall `my-claude-plugin`, then install `dev-workflow@ai-harness` and `learning@ai-harness`.
- Split into two plugins under `plugins/`: `dev-workflow` (assess-change, deliver-story, define-story, check-architecture, release, agents, hooks) and `learning` (the three study skills). Skills are now `/dev-workflow:<skill>` and `/learning:<skill>`; hybrid subagents are `dev-workflow:<role>`.
- `ai web` serves the provider switcher in the browser through ttyd: localhost only, other websites rejected (`-O`), and a password printed at start, new on every start (readable by other users of the same machine, so for single-user machines). Works when started inside tmux. tmux tabs are clickable.
- `harness/sync.py` reads skills from both plugins, and updates the rules file and skill links that 0.28.0 wrote.
- The concise-answers hook ships in `dev-workflow` only; installing just `learning` doesn't include it.
- `.gitignore` ignores `__pycache__/`.

## 0.28.0 – 2026-12-21

- `harness/sync.py` shares the skills with Codex CLI and Gemini CLI through `~/.agents/skills/`, and writes shared rules (`harness/AGENTS.md`) to their global rules files. It never overwrites files it did not create; self-test `harness/test_sync.py`.
- `harness/ai` opens one tmux session per project with a window each for `claude`, `codex` and `gemini`.

## 0.27.0 – 2026-12-20

Stable baseline before the multi-provider (Claude / Codex / Gemini) harness work.

- The deliver-story tester checks by curl where it can, reads pages as text and acts by `ref`, and takes screenshots only for visual checks, failure proof or a final evidence image. Each run reports `Screenshots taken: n (why)`.
- `marketplace.json` version matches `plugin.json`.
- Added this changelog.

## 0.26.0 – 2026-12-20

- Gate 2 no longer merges locally or pushes `main`/`master`: it pushes story branches, opens PRs (docs PR last), waits for CI and merges on the remote only when CI is green and you say merge.
- The guard hook blocks pushes to `main`/`master` and `gh pr merge --auto` once deliver-story has run.

## 0.25.1 – 2026-12-20

- The define-story / check-architecture guard lasts only for the turn the skill runs in; any new message lifts it.
- Read-only git (`status`, `log`, `diff`, `show`, `rev-parse`, `branch --show-current`) is never blocked.

## 0.25.0 – 2026-12-19

- define-story stops at the story and hands off to `/deliver-story`.
- `PreToolUse` guard hook (`hooks/no_build_guard.py`) blocks building while define-story or check-architecture runs.

## 0.24.0 – 2026-12-19

- `check_gate.py` also checks test runs, acceptance, final review and wrap-up, and runs a `commit` gate before every commit.
- Hybrid writes the test plan before any code; changes asked for at Gate 2 go back through fix, retest and review.

## 0.23.0 – 2026-12-18

- The request check stops on violations and treats a dictated how (library, algorithm, schema) as a suggestion the architect researches.

## 0.22.0 – 2026-12-18

- Common-approach check before building.

## 0.21.0 – 2026-12-17

- Anti-pattern catalogue (`references/anti-patterns.md`) for the architect, reviews and coder.

## 0.20.0 – 2026-12-16

- deliver-story commits final changes on story branches without asking; Gate 2 asks only to merge.

## 0.19.0 – 0.19.3 – 2026-12-15

- Gate 2 asks "commit and merge?" once, then merges, removes the worktree and deletes the story branch.
- Wrap-up always updates the backlog, even when the analyst is skipped.
- deliver-story can be started by a session on the user's request, so stories can run in parallel.
- A worktree is created for the docs repo too, before any story file is written.

## 0.18.0 – 2026-12-15

- Parallel stories: per-run worktrees, own ports and data, shared docs rebased at wrap-up (from 0.17.6).

## 0.17.0 – 0.17.7 – 2026-12-15

- Worth-it gate (assess-change) and suggested run mode in deliver-story.
- Audit fixes: short agent descriptions, log-line type table, `team-rules` renamed to `run-rules`, no AskUserQuestion on subagent roles.
- The coder looks up version-specific facts and records knowledge entries.
- Shift-right works in solo and hybrid: no questions, the analyst or architect decides and records `SHIFTED-RIGHT`.
- Hybrid finds failure modes early (edge-cases checklist, break-it pass) and runs tester and reviewer in parallel.
- Same-story run lock (0.17.7) was reverted.

## 0.16.0 – 2026-12-15

- Added hybrid mode (independent tester and cold reviewer as subagents); removed team and agents modes.

## 0.12.0 – 0.15.0 – 2026-12-15

- deliver-story defaults to, then only supports, solo mode to cut token use; quiet messaging and a context ceiling.
- `score.py` error handling and test.
- Mechanical gate check script; token usage recorded in the run log.

## 0.11.0 – 2026-12-15

- Lazy-first ladder (adapted from ponytail) for the coder and architect.

## 0.10.0 – 2026-12-14

- On-demand role skills: define-story, check-architecture, release.
- Wrap-up step (docs, run log, commit, close agents); story docs live in the docs repo and roles keep living project docs.

## 0.9.0 – 2026-12-14

- Solo mode: one session plays every role in turn.

## 0.8.0 – 0.8.1 – 2026-12-13

- deliver-story assesses each story into `scope.md` and starts only the roles it needs; `ROLE-REQUEST` adds one later.

## 0.4.0 – 0.7.0 – 2026-12-13

- Five-agent deliver-story workflow (analyst, architect, coder, tester, devops) with evals.
- Shift-right decision mode (off by default), deployment off by default, manual invocation only.
- Knowledge base with expiring entries and a story index.
- assess-change skill (from software-change-assessment).

## 0.2.0 – 2026-12-06

- `UserPromptSubmit` hook asking for concise answers.

## 0.1.x – 2026-11-20 to 2026-12-05

- First export: learning-roadmap-revision, learning-session-agenda-planning and study-quiz-and-next-steps skills.
