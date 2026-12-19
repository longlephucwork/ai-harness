---
name: deliver-story
description: Run one story (feature, upgrade, bug fix) from idea to a tested, accepted change (deployment optional, off by default) with up to five roles, chosen by assessing the change, played in turn by this one session (`solo`, default, cheapest) or, for risky stories, by this session plus two fresh subagents for independent testing and review (`hybrid`): a business analyst (requirements), an architect who leads the work (approach, quality, constitution), a coder (clean implementation), a tester (test strategy and execution in browser and curl) and a DevOps engineer (release preparation, and deploys when enabled). Started by the user with /deliver-story <story>, or by a session the user asked to start stories (also in parallel, one session per story), never on Claude's own initiative; add `hybrid` for security, data or money-touching stories. Not for a quick one-file fix that one session can do alone.
argument-hint: "<story id or story file> [solo|hybrid] [skip-assess] [extra scope notes]"
---

# Deliver a story with up to five agents

You are the **coordinator**: the session the human talks to. You set the story up, assess the change to decide which roles it needs (Step 1), then wear each role's hat in turn. You relay what needs the human (decisions, gates, the delivery summary, deploy approvals). No session ever messages another: the **story folder** is the shared record and `handoff-log.md` is the trail. Sources: `references/sources.md`.

`SKILL_DIR` below is `${CLAUDE_PLUGIN_ROOT}/skills/deliver-story`.

## The team

| Role | Agent | Model | Owns (only writer) | Main output |
|---|---|---|---|---|
| Business analyst | `business-analyst` | sonnet | `requirements.md`; docs: stories, requirements, glossary, backlog | testable AC/BR, business acceptance |
| Architect, lead | `architect` | opus | `design.md`, `decisions.md`, `plan-changes.md`, `delivery-summary.md`, constitution; docs: ADRs, architecture | approach, NFRs, reviews, change authority |
| Coder | `coder` | sonnet | app source + unit/integration tests + app config; `implement-plan.md`, `coder-log.md` | working code, self-checks |
| Tester | `tester` | sonnet | `testing-plan.md`, `test-report.md`, `bugs.md`, `evidence/`, e2e test dir | strategy, cases, results, bugs |
| DevOps | `devops` | sonnet | `release-plan.md`, infra/CI/deploy files; docs: runbooks, release notes | release checks, release plan; deploys only when `deployment: enabled` |
| Coordinator | (this session) | any | `workflow-config` (once per project) | human interface |

Agent files (read when you wear that hat): `${CLAUDE_PLUGIN_ROOT}/agents/<role>.md`, where `<role>` is `business-analyst`, `architect`, `coder`, `tester` or `devops`; Models can be changed in the config. The architect and coder are always on; the other three depend on the change (Step 1).

## Run mode: solo or hybrid

No session ever messages another: the story folder is the record and `handoff-log.md` the trail.

`solo` (default): you wear each role's hat in turn in this one session, per `SKILL_DIR/references/solo-mode.md`. Cheapest (about 140k tokens on a small story); one mind writes and checks the code.

`hybrid`: solo plus two fresh subagent runs where independence matters, an independent tester (plan from requirements, then run) and a cold reviewer (acceptance and final review of the diff), per `SKILL_DIR/references/hybrid-mode.md`. About 1.5x solo on a small story. Use it when the human types `hybrid` after the story or the config says `mode: hybrid`; suggest it (one line) for security, data or money-touching stories (signals S4, S7).

**Which mode:** the human's word after the story (`solo` or `hybrid`) wins, then the config's `mode:` if it is `solo` or `hybrid`; with `mode: auto` (the default) Step 1 suggests one from the change's complexity and the human confirms it with the scope. Do Step 0 and Step 1 below, then follow the mode's file.

## Rules, shift-right, knowledge base, project docs, state machine

These live in `SKILL_DIR/references/run-rules.md` and `SKILL_DIR/references/project-docs.md`; read both once.

## Step 0: configuration (once per project)

Read the config from a `## Story delivery` section in the project's `CLAUDE.md`, else `.claude/deliver-story.md`. If neither exists, copy `SKILL_DIR/templates/workflow-config.md` to `.claude/deliver-story.md`, fill what you can find (repos, branches, scripts, docs folders, seed files, CI files), and ask the human only for the rest. Check where story documents go: `tasks_dir` and `knowledge_dir` must be inside `docs_repo`, never in a code repo, and a `## Project docs` section must name the docs index and the per-role docs folders. If the config puts them in a code repo, or a code repo already holds a `.tasks/` folder, run the migration in `SKILL_DIR/references/project-docs.md` before the first story. If the config's constitution file doesn't exist, the architect drafts it from `templates/constitution.md` during the first story and the human ratifies it at the design gate.

## Step 1: set the story up

1. Identify the story: ID, story file, any ACs already written. If there's nothing written, ask the human for the goal in one question; the analyst does the rest.

1b. **Worth-it gate** (config `assess_gate: on`, the default; skip only when the human says `skip-assess`). Before scoping the team, judge whether the change is worth doing: apply the `assess-change` skill (`${CLAUDE_PLUGIN_ROOT}/skills/assess-change/SKILL.md`: gather facts, choose the scale values, run `scripts/score.py`, desirability D = value over effort, with future value against maintenance cost dominating) to the story and the code it touches, and save its report as `<tasks_dir>/<STORY>/assessment.md` (in the docs worktree: do step 3's worktree creation first if it doesn't exist yet). Then:
   - D at or above 1 (Worth doing, Strong): go on.
   - D from 0.5 to 1 (Marginal) or below 0.5 (Avoid): don't start the roles. Show the human D, the red flags and the report's recommendation (do it smaller, defer, drop, collect evidence first) in one `AskUserQuestion`, recommendation first, with "proceed anyway" as an option; proceeding needs the human's reason, under the same rule as in `references/approach-check.md` ("Keeping a flagged idea needs the human's reason"); record the answer and reason verbatim. Unattended, take the recommendation, which means stop and report. With `shift_right: enabled` don't ask for Marginal: proceed with the report's smaller option and record it as a shifted-right `DEC-n` (Avoid still stops and reports). A security or data-loss fix usually scores high through `impact`; if it doesn't, say why in the report.
   - Estimates are labelled as estimates; don't let an invented number block the run, put it to the human instead.
   - **Suggest the mode** from the same facts. The risk triggers are not weighed against size: suggest `hybrid` whenever S4 (security), S7 (irreversible data) or money is touched, even for a small change. Reason: on SEC-3, a one-spot security fix passed its own tests and review in solo and still crashed the server on a mid-body disconnect; only a fresh-context reviewer found it, for about 1.5-2x the tokens. Also suggest `hybrid` when impact is Critical with evidence, implementation is Weeks or Months, the `bigbang` check is ticked (it can't be split into small steps) or maintenance grows. Otherwise suggest `solo`. Give the reason in one line and the cost note, and ask in the same question as the scope in step 2.
1c. **Request check** (before the roles start), per `SKILL_DIR/references/approach-check.md`: check whether the story's key ideas are how others usually solve it, whether they fit the constitution and the project's standard architecture, and which parts dictate the how instead of the need. Write `<tasks_dir>/<STORY>/approach-check.md` (in the docs worktree, created first as in 1b). Stop and ask before going on for an unusual idea or a violation, and build it only with the human's reason; treat a dictated how as a suggestion the architect researches, and say so. The common-approach research may be skipped, with a one-line reason, for a fix, bump or refactor that adds no new behavior or pattern.
2. **Assess the change and scope the team.** Copy `templates/scope.md` to `<tasks_dir>/<STORY>/scope.md` and fill it: read the story, its docs and a quick look at the code it touches, answer the change-profile signals (S1..S8) with a line of evidence each, name the story type, then set each role `required`, `optional` or `skipped` from the defaults table and the signals. Architect and coder are always required. Examples: a technical story or a vulnerability fix has no new business behavior, so the business analyst is skipped and the architect writes `requirements.md` as technical ACs; a dependency bump with no behavior change may skip the tester; a pure feature with no config or infra change may leave devops optional. When unsure, prefer `required` for tester and `optional` for the rest; never skip a role only to save effort when its signal is present. Show the human the profile, roles and the suggested run mode in one `AskUserQuestion` (recommendation first: your scope) and record their answer verbatim under Confirmation; with `plan_approval: auto` or `shift_right: enabled` don't ask (any run mode, solo and hybrid included), just record your scope and suggested mode as taken, and the human can still change it at the delivery summary or earlier. `scope: all` in the config forces all five required and skips this assessment.
3. **Isolate the run** so other stories can run at the same time: create a git worktree on `<story_branch>` for the docs repo (`docs_repo`, even when it is not in the config's code repos list) and for every code repo, and work only inside them, never in a main checkout, docs included, own ports and data, per `SKILL_DIR/references/parallel-runs.md` (read it once). Then create `<tasks_dir>/<STORY>/` (inside the docs worktree) if needed and copy from `SKILL_DIR/templates/` only the files for active roles: always `decisions.md`, `design.md`, `implement-plan.md`, `coder-log.md`, `delivery-summary.md`, `requirements.md` (written by the analyst, or by the architect when the analyst is skipped), `plan-change.md` as `plan-changes.md`; with the tester: `testing-plan.md`, `test-report.md`, `bug-report.md` as `bugs.md` and `evidence/`; with devops: `release-plan.md`. (Without a tester, the coder records any bug in `coder-log.md`.) A role started later gets its files then. Fill header fields (story, date, base commit per repo). If `<knowledge_dir>/INDEX.md` doesn't exist, create it from `templates/knowledge-index.md` (the architect owns it from then on).
4. Read the session's token usage and note it for `run-log.md` ("Tokens", at start).
5. Check preconditions and report gaps: other active runs and overlaps, repos clean, the docs repo included (or accepted), app starts, seed accounts exist, environments reachable.

## Step 2: wrap up (once the changes are final, then Gate 2)

The last step turns an accepted change into a finished, recorded one and leaves nothing unsaved. Do it in this order (docs, log, commit, Gate 2 with merge and clean-up, close); run-rules.md ("Wrap-up") has the details.

1. **Docs.** After `DELIVERED`, have every started role (its hat) update the project docs it owns for what this story changed or learned (`references/project-docs.md`: coder the codebase docs, architect architecture, analyst business, tester testing, devops ops), so the next story reads them instead of scanning code, and saves its logs (`coder-log.md`, `test-report.md`, `bugs.md`) and log `WRAPPED` with the pages created, updated and deleted in `handoff-log.md`. **Always update the backlog** (the `backlog` path in the config), whichever roles ran: the analyst, or the architect when the analyst is skipped, marks this story done with its run and commit stamp, and adds every open item, deferred decision, waived case, follow-up and bug left open in this run; you check it is in the diff and list it under "Docs" in `delivery-summary.md`. Do this before the commit, so the diff the human reviews at Gate 2 is complete.
2. **Log.** Write `<tasks_dir>/<STORY>/run-log.md` from `templates/run-log.md` (you are its only writer): timeline, numbers, tokens (start and end), the human's decisions verbatim, docs written, commits, open items.
3. **Commit.** First rebase each worktree on its default branch (`references/parallel-runs.md` §3). Changes are final once `DELIVERED` and every `WRAPPED` are logged: commit then, without asking (this covers only commits on story branches). Commit by repo: each code repo gets only code, tests, app config and infra files; the docs repo gets everything else (story folder including `run-log.md`, knowledge entries, project docs and the index). If any story file sits in a code repo, move it to the docs repo first. Commit the code repos first, then replace every `pending:<STORY>` stamp in the project docs with the real commit hash, then commit the docs repo. One commit per repo and per round on its story branch (never amend), message from the delivery summary, after checking `git status` in each repo shows nothing stray or secret. The coder and every other agent never commit; you do. Push, tag, PR and deploy stay separate asks. Run `check_gate.py commit` before the code commits and again with `--docs <docs worktree>` before the docs commit; on FAIL, fix it first. If the human asks for changes at Gate 2, follow "Changes at Gate 2" in `references/run-rules.md`: the change goes back through fixing, retest, acceptance and final review, then new commits.
4. **Gate 2, merge and clean up.** Present the summary, `git log` and `git diff <default branch>...<story_branch>` per repo, then ask "merge into `<default branch>`?". Record the answer verbatim in `run-log.md` and commit that line in the docs repo before merging. A yes covers the merge and the clean-up: per `references/parallel-runs.md` §5, merge each story branch into its repo's default branch (code repos first, then docs), then remove the worktree and delete the story branch, local only. On any conflict or failed merge, stop, keep the branch and worktree, and ask. On a no, keep the committed branches and worktrees and say where they are.
5. **Close.** Check `git status` in each repo and that every role's docs and logs are saved. With `deployment: enabled`, devops deploys only on the human's per-environment go. Report in the final chat message what was committed and anything left open.

## Pitfalls

- Starting all five agents out of habit: a technical story or vulnerability fix usually needs no analyst, and a story with no behavior or infra change may need no tester or devops; read `scope.md`.
- Skipping a role the signals say is needed (e.g. S2 unclear behavior with no analyst): that is a `ROLE-REQUEST` (a hat or run you add and log as a `PC-n`), not a guess.
- The architect writing code steps, or the coder redesigning: the coder plans code inside the design; design questions are `QUESTION`s logged for the architect.
- Tester testing everything in the browser: push checks down to unit/API cases owned by the coder.
- Deploy pipelines that run on push: pushing is a deploy; it needs the human's go.
- Building an idea before checking how others solve it: an unusual design found only after it is built gets reverted. Do Step 1c first.
- Taking "proceed anyway" without a reason, or building the human's dictated how as decided: an unusual idea, a constitution or architecture violation needs a recorded reason, and a prescribed library or algorithm is one option for the architect to compare, not the design.
- Researching before reading the knowledge index, or trusting an entry past its `expires` date.
- Knowledge left only in the story folder: if it would save the next story time, it belongs in an entry.
- Story files written into a code repo, or project docs left unwritten: the next story then rescans the code. Docs go to the docs repo, and `WRAPPED` lists the pages.
- Merging without the human's OK, or letting an agent commit: only the coordinator commits, on story branches, once the changes are final; merge only after Gate 2.
- Retesting only the failed case: every `FIXED-RETEST` names regression cases from the testing plan's regression sets.

## Gates and questions

With `shift_right: enabled` a `DECISION` is not asked: the business analyst (business questions) or architect (technical, operational) decides and records it, per `run-rules.md`. On a `DECISION` otherwise, or on `BLOCKED` or a gate, ask the human (AskUserQuestion, one decision per question, recommendation first) and record the answer verbatim in `decisions.md` or the gate's file. On the architect's `DELIVERED`, update the docs and logs (Step 2.1), read `delivery-summary.md`, check `git status` and the diff yourself, and present it with the commit-and-merge question. On the human's yes, do Step 2 (log, commit, merge, clean up). Never approve anything on the human's behalf.
