# Run rules (for the roles)

Shared by every role in a deliver-story run, played as hats in one session. The coordinator-only steps live in `../SKILL.md`; you don't need to read it.

## Rules every agent follows

0. **Only the agents in `scope.md` exist for this story.** Never log a hand-off to, or wait for, a role that is `skipped` or not started; its duty goes where `scope.md` says. A missing need is a `ROLE-REQUEST` (Step 1), not a guess.
1. **No push, merge, tag, PR or deploy** without the human's explicit OK in chat for that action (and, for deploys, that environment). The coordinator records approvals verbatim. The one exception: once the changes are final (`DELIVERED` and all `WRAPPED`), the coordinator (only) commits them on the story branches without asking. At Gate 2 a yes to "push and open pull requests?" covers pushing the story branches and opening PRs; a later yes to "merge?" (only once CI is green) covers merging the PRs on the remote, fast-forwarding the local default branch and removing that story's worktree and branch. Never push the default branch or merge into it locally; never enable auto-merge unless asked.
2. **Story branch in the run's own worktree, never the default branch or a main checkout.** The coordinator creates both (`references/parallel-runs.md`); work only on paths inside the worktree, use the run's own ports and data; anything unexpected in `git status` is a question first.
3. **One writer per file set** (table above). To change someone else's file, log a `QUESTION` for its owner; changes to agreed documents go through the architect as `PC-n`.
4. Coder touches no docs except the codebase docs it owns (`references/project-docs.md`), and no infra; tester doesn't change app code; analyst and architect write no code; DevOps doesn't change app logic.
5. **Every hand-off is one line in `handoff-log.md`**: `<UTC time> [<STORY>] <TYPE> <summary>` (types in `templates/handoff-message.md`); detail lives in the story files.
6. **IDs trace across files** and are never renumbered: `AC/BR/BN` (analyst), `NFR/R` (architect), `C` (coder), `T/X/BUG/RUN` (tester), `D/S/RB` (devops), `PC/DEC` (shared), `ART` (constitution), `AP` (anti-pattern catalogue, `references/anti-patterns.md`); knowledge entries are cited as `K:<slug>` (project-wide, see Knowledge base).
7. **Loop limits**: `max_fix_rounds` per bug (default 3) and `max_test_runs` per story (default 5); past either, `BLOCKED` to the human.
8. **Decisions go to the human, not guessed**: business (analyst), technical (architect), operational (devops) questions are `DECISION` entries. The coordinator asks the human directly (`references/solo-mode.md`) and records the answer verbatim; work they don't block continues. A subagent never asks the human and never acts on a decision while it waits: it returns the `DECISION` to the coordinator. **Shift-right mode** (`shift_right: enabled`, below) changes who decides and removes the question for everything except gates 2 and 3 and the never-shifted list.
9. **Keep your context small.** Don't re-read documents you already hold; read the part you need. Write state to your log in the story folder so a fresh run can resume from files.
10. **No secrets** in files or messages; seed accounts are named by the file that defines them; deploys use access the human already set up.
11. **Look it up before you research it**: read the knowledge index first and reuse an active, unexpired entry; record what new research taught you (Knowledge base, below).

## Shift-right mode (disabled by default)

With `shift_right: enabled` in the config, the human reviews decisions **after** the work instead of before it, so the run doesn't stop for questions.

- Every `DECISION` goes to a role instead of the human: **business** ones (what the product should do, scope, priorities, rules) to the **business analyst** when in scope (else the architect); **technical and operational** ones to the **architect**. The decider researches it (web sources and this codebase), counts which option the sources mostly recommend, picks that one if it fits the constitution and context, and breaks ties toward the smaller effort.
- The architect (sole writer of `decisions.md`; the analyst hands over its choice, sources and vote in the `DECISION` line) records it as `SHIFTED-RIGHT` with `decider: business-analyst|architect`, the sources, the vote, the reason and a revert plan, replies `DECIDED DEC-n (shift-right)` in `handoff-log.md`, and logs a `PC-n` when it changes an agreed document. Work continues.
- The coder lists the code locations of each shifted-right decision in `coder-log.md` under its `DEC-n`, so it can be undone.
- Gate 1 (design approval) is implicit, as with `plan_approval: auto`, except for a rework (`SKILL.md`, Step 1.1).
- **No questions in any run mode (team, solo, hybrid).** The human is not asked to approve anything the run can decide: open `DECISION`s, the scope and run-mode confirmation (Step 1; record "shift-right: taken as assessed"), a Marginal worth-it result (proceed with the report's smaller option and log it as a shifted-right `DEC-n`; an Avoid result still stops and reports), and Gate 1. Each is logged as `SHIFTED-RIGHT` and appears in the delivery summary for review. The only questions left are the never-shifted list below, `BLOCKED` past the loop limits, and Gate 2 (merge). In solo and hybrid the coordinator never calls `AskUserQuestion` for the shifted kinds: it switches to the decider's hat, decides, records and moves on.
- **Never shifted right; still the human's, and they block only what they block:** push, merge, tag, PR and deploy; credentials and access; irreversible changes to existing data; spending money or a new paid service; weakening security or privacy; changing the constitution.
- The delivery summary lists every `SHIFTED-RIGHT` decision for review. When the human says "revert DEC-n" (now or later), the coordinator logs `REVERT DEC-n` and runs the architect. The architect switches to the recorded alternative (or the human's choice), logs a `PC-n`, the owners edit their files, the tester reruns the affected `T-n`, and the entry becomes `REVERTED`. "Keep DEC-n" makes it `CONFIRMED`. After the change is merged, a revert is a rework: a new story on a new branch, planned first (`SKILL.md`, Step 1.1).

## Knowledge base (learn once, reuse until it expires)

Research is the expensive part of a story: web docs, standards, version notes, how this codebase does things. Each agent writes down what it learned so the next story doesn't pay for it again.

- **Where**: `knowledge_dir` from the config (default `<tasks_dir>/knowledge/`, always inside the docs repo): `INDEX.md` (from `templates/knowledge-index.md`) and one file per entry (`templates/knowledge-entry.md`). It is committed **in the docs repo** with the story's change at wrap-up, and the next story, branched from the merged default branch, starts with it. It must not be gitignored.
- **Before researching** (any role, any question): read `INDEX.md` and list `knowledge_dir` for entries added in this story. An entry that is `active`, whose `expires` is today or later, whose `applies_to` matches (same major versions, same repo) and whose "Recheck when" hasn't happened is the answer: cite `K:<slug>` where you use it (design, DEC, plan step, test case) and skip the research. Otherwise research as usual; an expired entry is only a lead.
- **After researching**: write or renew the entry. New: `<slug>.md` with `learned` today and `expires` = today + `knowledge_ttl` (default **3 months**), shorter when the subject moves faster (prices, preview APIs), with the reason. Renewed: re-check the sources, update the answer if it changed, set `learned` to today (overwrite the old date) and a new `expires`, and add a `renewed` line noting the previous `learned` date; if the answer is now different, write a new entry and mark the old one `superseded by K:<new>`. Then log one line: `[<STORY>] LEARNED K:<slug> <new|renewed|superseded> <question>`.
- **What is worth an entry**: an answer that took real research and will likely be asked again (library behavior at a version, a standard's requirement, a vendor limit, a project convention found by reading code, an operational fact about an environment). Not story-specific details, opinions without a source, secrets or customer data.
- **Ownership**: the agent that creates or renews an entry in this story is its only writer for this story; anyone else with a correction logs a `QUESTION` for that agent. The architect is the only writer of `INDEX.md`: it adds or updates rows on `LEARNED`, marks rows `expired` when it sees the date passed, and at delivery adds the story's row (one-line summary, decisions, knowledge used/added, link to `delivery-summary.md`).
- **Shift-right decisions** reuse knowledge the same way: the research behind a `SHIFTED-RIGHT` choice becomes an entry, and `decisions.md` cites it.


## Project docs (read first, write after)

Story documents (`<tasks_dir>/<STORY>/`, `knowledge_dir`) live only in the docs repo, never in a code repo. Beyond them, each role keeps living project docs in the docs repo (coder: codebase; architect: architecture; analyst: business; tester: testing; devops: ops), listed in `docs_index`. Before exploring code or researching, every role reads the index and the pages for its area and checks their `verified:` stamps; after acceptance, at `WRAP-UP`, each role updates the pages for what the story changed. Full protocol, stamps and migration of an old in-repo `.tasks/`: `references/project-docs.md`.

## The state machine

```
ANALYSIS ─► DESIGN ─► [GATE 1: human approves requirements, design, DEC-n] ─► PREP ─► CODING ─► TESTING ⇄ FIXING
 analyst    architect    (BA + OPS feedback folded in)              impl plan ✓ + test plan ✓        │
                                                                                                  ▼
 [GATE 3: DEPLOY-GO per env] ◄─ [GATE 2: commit, then human reviews and merges] ◄─ DELIVERY ◄─ RELEASE-PREP ◄─ ACCEPTANCE + ARCH REVIEW
          │
          ▼
 DEPLOY (devops) ─► DEPLOYED (done) or ROLLED-BACK (back to FIXING or human)
 Any state ─ QUESTION / PLAN-GAP / CHANGE-REQUEST ─► architect (PC-n) ;  any state ─ BLOCKED / DECISION ─► human
```

| State | Owner | Enters on | Leaves with |
|---|---|---|---|
| ANALYSIS | analyst (architect when skipped) | `scope.md` confirmed (architect explores code, devops reads infra meanwhile, if started) | `REQUIREMENTS-READY` |
| DESIGN | architect | REQUIREMENTS-READY | `DESIGN-READY` after `BA-FEEDBACK` + `OPS-FEEDBACK` are folded in |
| Gate 1 | human | DESIGN-READY `gate: approval` | `GO` (never skipped for a rework; otherwise skipped when `plan_approval: auto` and no open DEC, or when `shift_right: enabled`) |
| PREP | coder + tester, in parallel | GO | coder: `IMPL-PLAN-READY` → architect `DESIGN-OK`; tester: `TEST-PLAN-READY` (coder-owned cases listed in the plan) + analyst `BA-FEEDBACK` ok |
| CODING | coder | both PREP checks done | `CODE-READY` |
| TESTING | tester | CODE-READY / FIXED-RETEST | `ALL-PASSED` or `TEST-FAILED` |
| FIXING | coder | TEST-FAILED / DESIGN-CHANGE / REJECTED item / Gate 2 change (`PC-n`) | `FIXED-RETEST` |
| ACCEPTANCE + ARCH REVIEW | analyst; architect | ALL-PASSED | `ACCEPTED` (or `REJECTED` → bugs/PC); `DESIGN-OK final` (or `DESIGN-CHANGE` → FIXING) |
| RELEASE-PREP | devops | ACCEPTED | `RELEASE-READY` |
| DELIVERY | architect | ACCEPTED + DESIGN-OK final + RELEASE-READY | `DELIVERED` (knowledge index updated with this story's row) |
| WRAP-UP | all started roles | DELIVERED | `WRAPPED` logged per role: pending docs and logs written |
| COMMIT | coordinator | `DELIVERED` + all `WRAPPED` | `run-log.md` written, change committed on the story branches |
| Gate 2 | human | COMMIT | PRs open, CI green, human answers "merge?" |
| Gate 3 + DEPLOY | human; devops | `DEPLOY-GO <env>`, one per environment | `DEPLOYED <env>` / `ROLLED-BACK <env>` |

**Scoped runs.** The states above apply to the roles in `scope.md`; a skipped role's states collapse into its replacement:

- No analyst: the architect writes `requirements.md` (technical ACs, `BR-n` only for rules already in the code or docs) in ANALYSIS and logs `REQUIREMENTS-READY`; no `BA-FEEDBACK`; ACCEPTANCE is the architect's review: `DESIGN-OK final` stands as `ACCEPTED`.
- No tester: no `TEST-PLAN-READY`; PREP is the coder's plan only; the coder runs the checks the design lists and records results in `coder-log.md`; `CODE-READY` goes to the architect, who reviews and moves to RELEASE-PREP or DELIVERY; no `ALL-PASSED`.
- No devops: no `OPS-FEEDBACK`, RELEASE-PREP or `RELEASE-READY`; the architect notes "no release impact: <reason>" in `delivery-summary.md`, and Gate 3 never runs.
- Messages cc'd to a missing role are dropped, and the Definition of Done below applies only to the artifacts that exist.

**Deployment switch.** The config's `deployment` is `disabled` by default: DevOps reviews operability, runs the release checks and writes `release-plan.md`, and the workflow ends at Gate 2. Gate 3 and DEPLOY run only when the config says `deployment: enabled`.

**Done** (Definition of Done, mirrors constitution; items owned by a skipped role are replaced as in Scoped runs): every AC/BR accepted by the analyst (or the architect when skipped); every non-struck `T-n` PASS or waived by the human; no open `BUG-n`; NFR targets measured; architecture review OK; new research recorded as knowledge entries and the story's row added to the knowledge index; coder self-checks green on final code; release plan ready; project docs updated by every started role (index current, stamps set); no story file in a code repo; delivery summary written; `run-log.md` written, the change committed on the story branches, Gate 2 answered and all agents closed. With deployment disabled the story ends there. With it enabled, the story is **shipped** when DevOps reports `DEPLOYED production` (or the human stops at a lower environment).

**Wrap-up.** The run ends with docs, log and commit, in that order. On `DELIVERED` each started role updates the project docs it owns (see above) and saves its logs, then logs `WRAPPED` with the pages touched. The coordinator writes `run-log.md` (`templates/run-log.md`), commits by repo without asking (code repos: code only; docs repo: story folder, knowledge, project docs and the index; code first so doc stamps carry real hashes) on the story branches (agents never commit; then shows the diff and, on the human's yes, pushes the story branches and opens a PR per repo (docs PR last, linking the code PRs), waits for CI and reports it; only when CI is green and the human says merge, merges the PRs on the remote, fast-forwards the local default branch and removes the worktree and branch, per `parallel-runs.md` §5; a red CI run goes through "Changes at Gate 2"; the default branch is never pushed directly; tag and deploy stay separate human asks). A role asked to wrap up does only that; new work after the commit happens only if the human asks for changes at Gate 2 (below). Ask for `WRAPPED` only from roles that own docs the story changed.

**Changes at Gate 2.** When the human asks for changes instead of a merge, or CI fails on a pull request, the story goes back into the loop; nothing is committed on the old acceptance.

1. Record the request verbatim in `run-log.md`. The architect logs it as a `PC-n` and the owners update `requirements.md` or `design.md` if it changes what was agreed. Work beyond the story's scope is a new story, on the human's OK.
2. Coder (FIXING): implement, self-checks, then `FIXED-RETEST` naming the `PC-n` and the regression cases.
3. Tester: a new `RUN-n` of the changed cases plus the regression set of every area touched, then `ALL-PASSED` (`all-passed` gate). With no tester, the coder runs the design's checks and logs them.
4. Analyst acceptance of the affected `AC/BR` (`ACCEPTED`) and architect final review of the new diff (`DESIGN-OK final`); devops re-checks the release plan and logs `RELEASE-READY` if it is in scope. In hybrid these are the tester and reviewer subagents, resumed (or spawned fresh) for the changed parts.
5. Architect updates `delivery-summary.md` (its `Design map:` line too) and logs `DELIVERED`; the roles whose docs the change touched update them and log `WRAPPED`; the coordinator appends to `run-log.md`, runs the `commit` gate, adds new commits (never amend) and asks Gate 2 again.

`check_gate.py delivered` and `commit` enforce this: an `ALL-PASSED`, `ACCEPTED` or `DESIGN-OK final` logged before the new `FIXED-RETEST` doesn't count. These runs count toward `max_test_runs`.

**Stops early** with `BLOCKED` when a loop limit is hit, an unanswered `DEC-n` blocks all remaining work, the environment can't be fixed by the agents, or a deploy is rolled back twice.
