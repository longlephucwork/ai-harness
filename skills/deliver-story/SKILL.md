---
name: deliver-story
description: Run one story (feature, upgrade, bug fix) from idea to a tested, accepted change (deployment optional, off by default) with up to five Claude Code agents, chosen by assessing the change, that message each other directly — a business analyst (requirements), an architect who leads the work (approach, quality, constitution), a coder (clean implementation), a tester (test strategy and execution in browser and curl) and a DevOps engineer (release preparation, and deploys when enabled). Started only by the user with /deliver-story <story>; not for a quick one-file fix that one session can do alone.
argument-hint: "<story id or story file> [extra scope notes]"
disable-model-invocation: true
---

# Deliver a story with up to five agents

You are the **coordinator**: the session the human talks to. You set the story up, assess the change to decide which agents it needs (Step 1), start only those, introduce them to each other, then step back. The agents talk directly with `SendMessage`; you relay only what needs the human (decisions, gates, escalations, the delivery summary, deploy approvals). You write no requirements, design, code, tests or docs yourself.

Why this shape: strong models where judgment matters (business analysis, architecture), cheaper models for execution, and author/tester separation for fresh eyes, with each agent given a clear objective, an output format and hard boundaries. The **story folder** is the shared record; messages only point into it. Sources: `references/sources.md`.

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

Agent files: `${CLAUDE_PLUGIN_ROOT}/agents/<role>.md`, where `<role>` is `business-analyst`, `architect`, `coder`, `tester` or `devops`; the same names are the role keys in messages. Models can be changed in the config. The architect and coder are always on; the other three depend on the change (Step 1).

## Rules every agent follows

0. **Only the agents in `scope.md` exist for this story.** Never message, wait for or cc a role that is `skipped` or not yet started; its duty goes where `scope.md` says. A missing need is a `ROLE-REQUEST` (Step 1), not a guess.
1. **No commit, push, merge, tag, PR or deploy** without the human's explicit OK in chat for that action (and, for deploys, that environment). The coordinator forwards approvals verbatim.
2. **Story branch, never the default branch.** The coder creates `story_branch` off the current HEAD; anything unexpected in `git status` is a question first.
3. **One writer per file set** (table above). To change someone else's file, message its owner; changes to agreed documents go through the architect as `PC-n`.
4. Coder doesn't touch docs or infra; tester doesn't change app code; analyst and architect write no code; DevOps doesn't change app logic.
5. **Every message's first line is self-contained**: `[<STORY>] <TYPE> <summary>` (formats in `templates/handoff-message.md`).
6. **IDs trace across files** and are never renumbered: `AC/BR/BN` (analyst), `NFR/R` (architect), `C` (coder), `T/X/BUG/RUN` (tester), `D/S/RB` (devops), `PC/DEC` (shared), `ART` (constitution); knowledge entries are cited as `K:<slug>` (project-wide, see Knowledge base).
7. **Loop limits**: `max_fix_rounds` per bug (default 3) and `max_test_runs` per story (default 5); past either, `BLOCKED` to the human.
8. **Decisions go to the human, not guessed**: business (analyst), technical (architect), operational (devops) questions are `DECISION` messages to the coordinator; work they don't block continues. **CLI mode** (agents started with `claude --agent` in terminals, no coordinator session): the architect is the coordinator. Every `DECISION`, `BLOCKED` and gate goes to the architect, who asks the human in its own terminal, one question at a time with a recommendation, waits for the answer, and relays it verbatim as `ANSWER`/`GO`. The other agents never act on a decision themselves while waiting. **Shift-right mode** (`shift_right: enabled`, see below) changes who decides, not this rule's routing for gates.
9. **Wait explicitly**: `WAITING for <TYPE> from <role>`, then end the turn. No polling or sleep loops.
10. **No secrets** in files or messages; seed accounts are named by the file that defines them; deploys use access the human already set up.
11. **Look it up before you research it**: read the knowledge index first and reuse an active, unexpired entry; record what new research taught you (Knowledge base, below).

## Shift-right mode (disabled by default)

With `shift_right: enabled` in the config, the human reviews decisions **after** the work instead of before it, so the run doesn't stop for questions.

- Every `DECISION` (business, technical or operational) goes to the **architect** instead of the human. The architect researches it (web sources and this codebase), counts which option the sources mostly recommend, picks that one if it fits the constitution and context, and breaks ties toward the smaller effort.
- The architect records it in `decisions.md` as `SHIFTED-RIGHT` with the sources, the vote, the reason and a revert plan, replies `DECIDED DEC-n (shift-right)` to the asker (cc coordinator), and logs a `PC-n` when it changes an agreed document. Work continues.
- The coder lists the code locations of each shifted-right decision in `coder-log.md` under its `DEC-n`, so it can be undone.
- Gate 1 (design approval) is implicit, as with `plan_approval: auto`.
- **Never shifted right; still the human's, and they block only what they block:** commit, push, merge, tag, PR and deploy; credentials and access; irreversible changes to existing data; spending money or a new paid service; weakening security or privacy; changing the constitution.
- The delivery summary lists every `SHIFTED-RIGHT` decision for review. When the human says "revert DEC-n" (now or later), the coordinator sends `REVERT DEC-n` to the architect. The architect switches to the recorded alternative (or the human's choice), logs a `PC-n`, the owners edit their files, the tester reruns the affected `T-n`, and the entry becomes `REVERTED`. "Keep DEC-n" makes it `CONFIRMED`. After the change is committed, a revert is a new change on a new branch, with the same steps.

## Knowledge base (learn once, reuse until it expires)

Research is the expensive part of a story: web docs, standards, version notes, how this codebase does things. Each agent writes down what it learned so the next story doesn't pay for it again.

- **Where**: `knowledge_dir` from the config (default `<tasks_dir>/knowledge/`): `INDEX.md` (from `templates/knowledge-index.md`) and one file per entry (`templates/knowledge-entry.md`). It sits in the repo, so it is committed **on the story branch** with the story's change at Gate 2, and the next story, branched from the merged default branch, starts with it. It must not be gitignored.
- **Before researching** (any role, any question): read `INDEX.md` and list `knowledge_dir` for entries added in this story. An entry that is `active`, whose `expires` is today or later, whose `applies_to` matches (same major versions, same repo) and whose "Recheck when" hasn't happened is the answer: cite `K:<slug>` where you use it (design, DEC, plan step, test case) and skip the research. Otherwise research as usual; an expired entry is only a lead.
- **After researching**: write or renew the entry. New: `<slug>.md` with `learned` today and `expires` = today + `knowledge_ttl` (default **3 months**), shorter when the subject moves faster (prices, preview APIs), with the reason. Renewed: re-check the sources, update the answer if it changed, set a new `learned`/`expires`, add a `renewed` line; if the answer is now different, write a new entry and mark the old one `superseded by K:<new>`. Then send the architect one line: `[<STORY>] LEARNED K:<slug> <new|renewed|superseded> <question>`.
- **What is worth an entry**: an answer that took real research and will likely be asked again (library behavior at a version, a standard's requirement, a vendor limit, a project convention found by reading code, an operational fact about an environment). Not story-specific details, opinions without a source, secrets or customer data.
- **Ownership**: the agent that creates or renews an entry in this story is its only writer for this story; anyone else with a correction messages that agent. The architect is the only writer of `INDEX.md`: it adds or updates rows on `LEARNED`, marks rows `expired` when it sees the date passed, and at delivery adds the story's row (one-line summary, decisions, knowledge used/added, link to `delivery-summary.md`).
- **Shift-right decisions** reuse knowledge the same way: the research behind a `SHIFTED-RIGHT` choice becomes an entry, and `decisions.md` cites it.

## Step 0: configuration (once per project)

Read the config from a `## Story delivery` section in the project's `CLAUDE.md`, else `.claude/deliver-story.md`. If neither exists, copy `SKILL_DIR/templates/workflow-config.md` to `.claude/deliver-story.md`, fill what you can find (repos, branches, scripts, docs folders, seed files, CI files), and ask the human only for the rest. If the config's constitution file doesn't exist, the architect drafts it from `templates/constitution.md` during the first story and the human ratifies it at the design gate.

## Step 1: set the story up

1. Identify the story: ID, story file, any ACs already written. If there's nothing written, ask the human for the goal in one question; the analyst does the rest.
2. **Assess the change and scope the team.** Copy `templates/scope.md` to `<tasks_dir>/<STORY>/scope.md` and fill it: read the story, its docs and a quick look at the code it touches, answer the change-profile signals (S1..S8) with a line of evidence each, name the story type, then set each role `required`, `optional` or `skipped` from the defaults table and the signals. Architect and coder are always required. Examples: a technical story or a vulnerability fix has no new business behavior, so the business analyst is skipped and the architect writes `requirements.md` as technical ACs; a dependency bump with no behavior change may skip the tester; a pure feature with no config or infra change may leave devops optional. When unsure, prefer `required` for tester and `optional` for the rest; never skip a role only to save effort when its signal is present. Show the human the profile and roles in one `AskUserQuestion` (recommendation first: your scope) and record their answer verbatim under Confirmation; with `plan_approval: auto` or `shift_right: enabled` don't ask, just record it, and the human can still change it at the delivery summary or earlier. `scope: all` in the config forces all five required and skips this assessment.
3. Create `<tasks_dir>/<STORY>/` if needed and copy from `SKILL_DIR/templates/` only the files for active roles: always `decisions.md`, `design.md`, `implement-plan.md`, `coder-log.md`, `delivery-summary.md`, `requirements.md` (written by the analyst, or by the architect when the analyst is skipped), `plan-change.md` as `plan-changes.md`; with the tester: `testing-plan.md`, `test-report.md`, `bug-report.md` as `bugs.md` and `evidence/`; with devops: `release-plan.md`. (Without a tester, the coder records any bug in `coder-log.md`.) A role started later gets its files then. Fill header fields (story, date, base commit per repo). If `<knowledge_dir>/INDEX.md` doesn't exist, create it from `templates/knowledge-index.md` (the architect owns it from then on).
4. Check preconditions and report gaps: repos clean (or accepted), app starts, seed accounts exist, environments reachable.

## Step 2: start the required agents

Start every `required` role in `scope.md` (not `optional` or `skipped` ones) with the same short prompt; each replies `READY <role>` and waits. Desktop app: `start_session` (`initiation` "user_asked", `context` "fresh", `use_worktree` false so they share the checkout; ownership keeps them apart), model from the config. CLI: one terminal per required role in the project folder, `claude --agent my-claude-plugin:<role>`.

```
You are the <ROLE> for story <STORY> in the deliver-story workflow.
Read and follow your role file: ${CLAUDE_PLUGIN_ROOT}/agents/<role>.md
Story folder: <tasks_dir>/<STORY>/   Config: <config path>
Message formats: ${CLAUDE_PLUGIN_ROOT}/skills/deliver-story/templates/handoff-message.md
Reply "READY <role>" and wait. I will send you the other agents' session ids.
```

When all required roles are READY, send each one `ROSTER` with every started session id, `-` for `skipped`/`optional` roles, and the `scope.md` path. That starts the analysis (the architect starts it when the analyst is skipped).

**Changing the team mid-story.** Any agent that finds it needs a role that isn't running (a bug fix whose expected behavior is unclear needs the analyst; a change that turns out to need a migration needs devops) sends `ROLE-REQUEST <role>: reason` to the architect. The architect decides, logs a `PC-n` in `plan-changes.md` and `scope.md`, and sends the coordinator `ROLE-REQUEST` (cc the asker). The coordinator starts it (Step 2 prompt, plus "Joining late: read the story folder first"), sends an updated `ROSTER` to everyone, and tells the architect `PLAN-CHANGED` once it is READY. If the human's scope answer needs a change, the coordinator does the same. Roles are only added, never dropped, after work has started.

## Step 3: the state machine

```
ANALYSIS ─► DESIGN ─► [GATE 1: human approves requirements, design, DEC-n] ─► PREP ─► CODING ─► TESTING ⇄ FIXING
 analyst    architect    (BA + OPS feedback folded in)              impl plan ✓ + test plan ✓        │
                                                                                                  ▼
 [GATE 3: DEPLOY-GO per env] ◄─ [GATE 2: human reviews diff, commits/merges] ◄─ DELIVERY ◄─ RELEASE-PREP ◄─ ACCEPTANCE + ARCH REVIEW
          │
          ▼
 DEPLOY (devops) ─► DEPLOYED (done) or ROLLED-BACK (back to FIXING or human)
 Any state ─ QUESTION / PLAN-GAP / CHANGE-REQUEST ─► architect (PC-n) ;  any state ─ BLOCKED / DECISION ─► human
```

| State | Owner | Enters on | Leaves with |
|---|---|---|---|
| ANALYSIS | analyst (architect when skipped) | ROSTER (architect explores code, devops reads infra meanwhile, if started) | `REQUIREMENTS-READY` |
| DESIGN | architect | REQUIREMENTS-READY | `DESIGN-READY` after `BA-FEEDBACK` + `OPS-FEEDBACK` are folded in |
| Gate 1 | human | DESIGN-READY `gate: approval` | `GO` (skipped when `plan_approval: auto` and no open DEC, or when `shift_right: enabled`) |
| PREP | coder + tester, in parallel | GO | coder: `IMPL-PLAN-READY` → architect `DESIGN-OK`; tester: `TEST-PLAN-READY` → coder `TEST-PLAN-ACK` + analyst `BA-FEEDBACK` ok |
| CODING | coder | both PREP checks done | `CODE-READY` |
| TESTING | tester | CODE-READY / FIXED-RETEST | `ALL-PASSED` or `TEST-FAILED` |
| FIXING | coder | TEST-FAILED / DESIGN-CHANGE / REJECTED item | `FIXED-RETEST` |
| ACCEPTANCE + ARCH REVIEW | analyst; architect | ALL-PASSED | `ACCEPTED` (or `REJECTED` → bugs/PC); `DESIGN-OK final` (or `DESIGN-CHANGE` → FIXING) |
| RELEASE-PREP | devops | ACCEPTED | `RELEASE-READY` |
| DELIVERY | architect | ACCEPTED + DESIGN-OK final + RELEASE-READY | `DELIVERED` (knowledge index updated with this story's row) |
| Gate 2 | human | DELIVERED | human commits/merges (or tells an agent to) |
| Gate 3 + DEPLOY | human; devops | `DEPLOY-GO <env>`, one per environment | `DEPLOYED <env>` / `ROLLED-BACK <env>` |

**Scoped runs.** The states above apply to the roles in `scope.md`; a skipped role's states collapse into its replacement:

- No analyst: the architect writes `requirements.md` (technical ACs, `BR-n` only for rules already in the code or docs) in ANALYSIS and sends `REQUIREMENTS-READY` to the tester (if any) and coordinator; no `BA-FEEDBACK`; ACCEPTANCE is the architect's review: `DESIGN-OK final` stands as `ACCEPTED`.
- No tester: no `TEST-PLAN-READY`/`TEST-PLAN-ACK`; PREP is the coder's plan only; the coder runs the checks the design lists and records results in `coder-log.md`; `CODE-READY` goes to the architect, who reviews and moves to RELEASE-PREP or DELIVERY; no `ALL-PASSED`.
- No devops: no `OPS-FEEDBACK`, RELEASE-PREP or `RELEASE-READY`; the architect notes "no release impact: <reason>" in `delivery-summary.md`, and Gate 3 never runs.
- Messages cc'd to a missing role are dropped, and the Definition of Done below applies only to the artifacts that exist.

**Deployment switch.** The config's `deployment` is `disabled` by default: DevOps reviews operability, runs the release checks and writes `release-plan.md`, and the workflow ends at Gate 2. Gate 3 and DEPLOY run only when the config says `deployment: enabled`.

**Done** (Definition of Done, mirrors constitution; items owned by a skipped role are replaced as in Scoped runs): every AC/BR accepted by the analyst (or the architect when skipped); every non-struck `T-n` PASS or waived by the human; no open `BUG-n`; NFR targets measured; architecture review OK; new research recorded as knowledge entries and the story's row added to the knowledge index; coder self-checks green on final code; release plan ready; docs updated; delivery summary written. With deployment disabled the story ends at `DELIVERED` plus the human's commit. With it enabled, the story is **shipped** when DevOps reports `DEPLOYED production` (or the human stops at a lower environment).

**Stops early** with `BLOCKED` when a loop limit is hit, an unanswered `DEC-n` blocks all remaining work, the environment can't be fixed by the agents, or a deploy is rolled back twice.

**Your job as coordinator after ROSTER:** also handle `ROLE-REQUEST` (start the role, update the ROSTER); on `DECISION`, `BLOCKED` or a gate, ask the human (AskUserQuestion where it fits, one decision per question, recommendation first) and send `ANSWER` / `GO` / `DEPLOY-GO` with the human's words verbatim. On `DELIVERED`, read `delivery-summary.md`, check `git status` and the diff yourself, and present it with the commit question. Never approve anything on the human's behalf.

## Step 4: dry walk-through (one story, exact messages)

All five roles are required here because `FR-031` is a user-visible feature (scope: S1, S3 yes). A scoped run differs only by dropping steps: for a vulnerability fix (say `SEC-12` upgrading a library with a CVE), `scope.md` skips the analyst and leaves devops required (S5); the architect writes `requirements.md` (AC-1 vulnerable call path no longer exploitable, AC-2 existing behavior unchanged), steps 2, 3 and 5's `BA-FEEDBACK` and step 13's `ACCEPTED` don't exist, and the architect's `DESIGN-OK final` closes acceptance.

Story `FR-031` "Staff can export quote requests as CSV". Sessions: analyst `a`, architect `r`, coder `c`, tester `t`, devops `d`, coordinator `k`.

0. k assesses the change, writes `scope.md` (feature, S1 S3 yes → all five required), the human confirms, k starts the five agents.
1. k → all: `[FR-031] ROSTER business-analyst=a architect=r coder=c tester=t devops=d coordinator=k; folder .tasks/FR-031/`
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

## Pitfalls

- Starting all five agents out of habit: a technical story or vulnerability fix usually needs no analyst, and a story with no behavior or infra change may need no tester or devops; read `scope.md`.
- Skipping a role the signals say is needed (e.g. S2 unclear behavior with no analyst): that is a `ROLE-REQUEST`, not a guess.
- Sending ROSTER before every required role is READY: messages to a missing session are lost.
- Long free-text messages: line 1 is all a preview shows; details belong in the story folder.
- The architect writing code steps, or the coder redesigning: the coder plans code inside the design; design questions are `QUESTION`s to the architect.
- Tester testing everything in the browser: push checks down to unit/API cases owned by the coder.
- Deploy pipelines that run on push: pushing is a deploy; it needs the human's go.
- Researching before reading the knowledge index, or trusting an entry past its `expires` date.
- Knowledge left only in messages or the story folder: if it would save the next story time, it belongs in an entry.
- Retesting only the failed case: every `FIXED-RETEST` names regression cases from the testing plan's regression sets.
