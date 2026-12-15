# Team rules (for the agents)

Shared by every role in a deliver-story run. The coordinator-only steps live in `../SKILL.md`; you don't need to read it.

## Rules every agent follows

0. **Only the agents in `scope.md` exist for this story.** Never message, wait for or cc a role that is `skipped` or not yet started; its duty goes where `scope.md` says. A missing need is a `ROLE-REQUEST` (Step 1), not a guess.
1. **No commit, push, merge, tag, PR or deploy** without the human's explicit OK in chat for that action (and, for deploys, that environment). The coordinator forwards approvals verbatim. The human's commit OK at Gate 2 lets the coordinator (only) make the story's commit at wrap-up; it covers nothing else.
2. **Story branch, never the default branch.** The coder creates `story_branch` off the current HEAD; anything unexpected in `git status` is a question first.
3. **One writer per file set** (table above). To change someone else's file, message its owner; changes to agreed documents go through the architect as `PC-n`.
4. Coder touches no docs except the codebase docs it owns (`references/project-docs.md`), and no infra; tester doesn't change app code; analyst and architect write no code; DevOps doesn't change app logic.
5. **Every message's first line is self-contained**: `[<STORY>] <TYPE> <summary>` (formats in `templates/handoff-message.md`).
6. **IDs trace across files** and are never renumbered: `AC/BR/BN` (analyst), `NFR/R` (architect), `C` (coder), `T/X/BUG/RUN` (tester), `D/S/RB` (devops), `PC/DEC` (shared), `ART` (constitution); knowledge entries are cited as `K:<slug>` (project-wide, see Knowledge base).
7. **Loop limits**: `max_fix_rounds` per bug (default 3) and `max_test_runs` per story (default 5); past either, `BLOCKED` to the human.
8. **Decisions go to the human, not guessed**: business (analyst), technical (architect), operational (devops) questions are `DECISION` messages to the coordinator; work they don't block continues. **Solo mode** (`references/solo-mode.md`): one session plays every role, so there is no relay; it asks the human directly. **CLI mode** (agents started with `claude --agent` in terminals, no coordinator session): the architect is the coordinator. Every `DECISION`, `BLOCKED` and gate goes to the architect, who asks the human in its own terminal, one question at a time with a recommendation, waits for the answer, and relays it verbatim as `ANSWER`/`GO`. The other agents never act on a decision themselves while waiting. **Shift-right mode** (`shift_right: enabled`, see below) changes who decides, not this rule's routing for gates.
9. **Wait explicitly**: `WAITING for <TYPE> from <role>`, then end the turn. No polling or sleep loops.
9a. **Every message you send wakes the receiver for a full turn that re-reads its whole conversation** (often 150k+ tokens), so a message must be worth that. Send only what the receiver must act on. A message that needs no action from you (an FYI, an acknowledgement, an `ACCEPTED` that crossed with your own message, a status you already know) gets **no reply at all**: end the turn silently, with no `WAITING` line, no thanks, no confirmation. Put detail in the story folder and keep the message to its first line plus a file pointer. cc only the roles that must act on it; the others read the file when their turn comes. Batch what you have to say into one message, not one per finding.
9b. **Keep your context small.** Don't re-read documents you already hold; read the part you need. When your context passes about 60% of the window, or a story ends, write your state to your log in the story folder and tell the coordinator `CONTEXT-HIGH`, so it can restart you fresh from the files instead of paying for the history on every turn.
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

- **Where**: `knowledge_dir` from the config (default `<tasks_dir>/knowledge/`, always inside the docs repo): `INDEX.md` (from `templates/knowledge-index.md`) and one file per entry (`templates/knowledge-entry.md`). It is committed **in the docs repo** with the story's change at wrap-up, and the next story, branched from the merged default branch, starts with it. It must not be gitignored.
- **Before researching** (any role, any question): read `INDEX.md` and list `knowledge_dir` for entries added in this story. An entry that is `active`, whose `expires` is today or later, whose `applies_to` matches (same major versions, same repo) and whose "Recheck when" hasn't happened is the answer: cite `K:<slug>` where you use it (design, DEC, plan step, test case) and skip the research. Otherwise research as usual; an expired entry is only a lead.
- **After researching**: write or renew the entry. New: `<slug>.md` with `learned` today and `expires` = today + `knowledge_ttl` (default **3 months**), shorter when the subject moves faster (prices, preview APIs), with the reason. Renewed: re-check the sources, update the answer if it changed, set `learned` to today (overwrite the old date) and a new `expires`, and add a `renewed` line noting the previous `learned` date; if the answer is now different, write a new entry and mark the old one `superseded by K:<new>`. Then send the architect one line: `[<STORY>] LEARNED K:<slug> <new|renewed|superseded> <question>`.
- **What is worth an entry**: an answer that took real research and will likely be asked again (library behavior at a version, a standard's requirement, a vendor limit, a project convention found by reading code, an operational fact about an environment). Not story-specific details, opinions without a source, secrets or customer data.
- **Ownership**: the agent that creates or renews an entry in this story is its only writer for this story; anyone else with a correction messages that agent. The architect is the only writer of `INDEX.md`: it adds or updates rows on `LEARNED`, marks rows `expired` when it sees the date passed, and at delivery adds the story's row (one-line summary, decisions, knowledge used/added, link to `delivery-summary.md`).
- **Shift-right decisions** reuse knowledge the same way: the research behind a `SHIFTED-RIGHT` choice becomes an entry, and `decisions.md` cites it.


## Project docs (read first, write after)

Story documents (`<tasks_dir>/<STORY>/`, `knowledge_dir`) live only in the docs repo, never in a code repo. Beyond them, each role keeps living project docs in the docs repo (coder: codebase; architect: architecture; analyst: business; tester: testing; devops: ops), listed in `docs_index`. Before exploring code or researching, every role reads the index and the pages for its area and checks their `verified:` stamps; after acceptance, at `WRAP-UP`, each role updates the pages for what the story changed. Full protocol, stamps and migration of an old in-repo `.tasks/`: `references/project-docs.md`.

## The state machine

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
| WRAP-UP | all started roles | DELIVERED | `WRAPPED` from each: pending docs and logs written |
| COMMIT + CLOSE | coordinator | human's commit OK at Gate 2 + all `WRAPPED` | `run-log.md` written, change committed, `CLOSED` from each, sessions ended |
| Gate 3 + DEPLOY | human; devops | `DEPLOY-GO <env>`, one per environment | `DEPLOYED <env>` / `ROLLED-BACK <env>` |

**Scoped runs.** The states above apply to the roles in `scope.md`; a skipped role's states collapse into its replacement:

- No analyst: the architect writes `requirements.md` (technical ACs, `BR-n` only for rules already in the code or docs) in ANALYSIS and sends `REQUIREMENTS-READY` to the tester (if any) and coordinator; no `BA-FEEDBACK`; ACCEPTANCE is the architect's review: `DESIGN-OK final` stands as `ACCEPTED`.
- No tester: no `TEST-PLAN-READY`/`TEST-PLAN-ACK`; PREP is the coder's plan only; the coder runs the checks the design lists and records results in `coder-log.md`; `CODE-READY` goes to the architect, who reviews and moves to RELEASE-PREP or DELIVERY; no `ALL-PASSED`.
- No devops: no `OPS-FEEDBACK`, RELEASE-PREP or `RELEASE-READY`; the architect notes "no release impact: <reason>" in `delivery-summary.md`, and Gate 3 never runs.
- Messages cc'd to a missing role are dropped, and the Definition of Done below applies only to the artifacts that exist.

**Deployment switch.** The config's `deployment` is `disabled` by default: DevOps reviews operability, runs the release checks and writes `release-plan.md`, and the workflow ends at Gate 2. Gate 3 and DEPLOY run only when the config says `deployment: enabled`.

**Done** (Definition of Done, mirrors constitution; items owned by a skipped role are replaced as in Scoped runs): every AC/BR accepted by the analyst (or the architect when skipped); every non-struck `T-n` PASS or waived by the human; no open `BUG-n`; NFR targets measured; architecture review OK; new research recorded as knowledge entries and the story's row added to the knowledge index; coder self-checks green on final code; release plan ready; project docs updated by every started role (index current, stamps set); no story file in a code repo; delivery summary written; after the human's commit OK, `run-log.md` written, the change committed and all agents closed. With deployment disabled the story ends there. With it enabled, the story is **shipped** when DevOps reports `DEPLOYED production` (or the human stops at a lower environment).

**Wrap-up.** The run ends with docs, log, commit and closure, in that order. On `DELIVERED` the coordinator sends `WRAP-UP`; each role updates the project docs it owns (see above) and saves its logs, then replies `WRAPPED` with the pages touched. The coordinator writes `run-log.md` (`templates/run-log.md`), shows the diff, and on the human's commit OK commits by repo (code repos: code only; docs repo: story folder, knowledge, project docs and the index; code first so doc stamps carry real hashes) on the story branches (agents never commit; push, merge, tag, PR and deploy stay separate human asks). Then it sends `CLOSE`; a role replies `CLOSED` once nothing it owns is unsaved, and the coordinator ends the sessions. With deployment enabled, devops stays until its last environment is done. A role that gets `WRAP-UP` or `CLOSE` does only that, and no new work starts after `CLOSE`. Send `WRAP-UP` once to everyone together, ask for `WRAPPED` only from roles that own docs the story changed, and send `CLOSE` once to everyone together.

**Stops early** with `BLOCKED` when a loop limit is hit, an unanswered `DEC-n` blocks all remaining work, the environment can't be fixed by the agents, or a deploy is rolled back twice.
