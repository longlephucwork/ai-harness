# Solo mode: one session, every role in turn

Use when the run mode is `solo` (`/deliver-story <story> solo`, or `mode: solo` in the config). No other session is started and `SendMessage` is never called. This one session is the coordinator **and** plays each role in turn, wearing one "hat" at a time. Everything else is unchanged: `scope.md`, the story folder, file ownership, IDs, gates, loop limits, shift-right, the knowledge base and the Definition of Done (`run-rules.md`).

Why it works: the story folder is the shared record; the hat switch and `handoff-log.md` replace any messaging. Why it is weaker: one mind writes the code and then tests it. The safeguards below exist to keep a fresh look at each step; for security, data or money-touching stories prefer the team.

## The hat switch (the only way work moves between roles)

1. **Finish and save** the files the current role owns. A fact that is only in your head is lost to the next hat, which must work from the files alone.
1b. **Run the gate check** for the line you are about to log, when one exists: `python3 ${CLAUDE_PLUGIN_ROOT}/skills/deliver-story/scripts/check_gate.py <code-ready|all-passed|delivered|commit> <story folder> [--cmd "<unit test command>"] [--docs <docs dir>]`. `code-ready` needs `--cmd` (the config's unit command) and fails on a missing plan, log, `design.md` or, with a tester in scope, testing plan, a design with an empty Approach or with neither a Mermaid diagram nor a `No diagram: <why>` line (back to the architect hat), a failing command, or a part `P-n` in `design.md` with no `removal check: PASS` in `coder-log.md`. `all-passed` fails on open bugs or a case in the last `RUN-n` that is not PASS, SKIPPED or WAIVED. `delivered` adds open decisions, an empty summary, and a missing `ALL-PASSED`, `ACCEPTED`, `DESIGN-OK final` or `RELEASE-READY` (for the roles in `scope.md`) after the last `CODE-READY` or `FIXED-RETEST`. `commit` (before the commits, step 14) adds `run-log.md`, a filled `Design map:` line in `delivery-summary.md` and `WRAPPED` after the last `DELIVERED`; run it again with `--docs <docs worktree>` before the docs-repo commit to catch any `pending:<STORY>` stamp left and any `SHIFTED-RIGHT` decision missing from the design map. On FAIL do not log the line or commit: fix it or log the bug. A script, not your own judgment, decides these, because the same mind that wrote the code tends to approve it.
2. **Append one line** to `<tasks_dir>/<STORY>/handoff-log.md` (create it with the heading `# Handoff log`): `<UTC time> [<STORY>] <TYPE> <summary>`, using the same types and first-line formats as `templates/handoff-message.md` (`REQUIREMENTS-READY`, `DESIGN-READY`, `CODE-READY`, `TEST-FAILED`, ...). Add a `state:` stamp with the same counts and IDs as in a message. This log replaces the message trail and is how a resumed session finds where the run stands.
3. **Say `Hat: <role>`** in chat, then **read that role's file** (`${CLAUDE_PLUGIN_ROOT}/agents/<role>.md`) the first time you wear the hat; on later switches back to it, re-read only if its rules are no longer fresh in your context (about 6-11 KB per role). Open only the files that role would open. Take the role's rules and craft from it; where it says "send X to Y", do steps 1 to 3 instead of sending.
4. **Wear one hat at a time.** While wearing a hat, write only that role's files (`run-rules.md` rule 3 and 4 still hold). A change in someone else's file is a hat switch to its owner, not a quick edit.

## Order of hats

Roles `skipped` or not started (`optional`) in `scope.md` are left out and collapse as in "Scoped runs"; write no log line for them.

| Step | Hat | Done when (log line) |
|---|---|---|
| 1 | analyst (architect if skipped) | `REQUIREMENTS-READY` |
| 2 | devops reads infra for operability, if in scope | `OPS-FEEDBACK` |
| 3 | architect: design, NFRs, DEC-n, constitution | `DESIGN-READY` |
| 4 | analyst reviews the design for business fit | `BA-FEEDBACK` |
| 5 | **Gate 1**: ask the human (skipped with `plan_approval: auto` and no open DEC, or `shift_right: enabled`, but always asked for a rework: decide open DEC-n in the decider's hat, then log `GO` yourself with "shift-right") | `GO` |
| 6 | coder: implementation plan | `IMPL-PLAN-READY` |
| 7 | architect reviews the plan | `DESIGN-OK` |
| 8 | tester: testing plan, from `requirements.md` and the NFRs, **before** reading the plan's code steps or any diff | `TEST-PLAN-READY` |
| 9 | coder: implement, run self-checks | `CODE-READY` |
| 10 | tester: run the plan, write evidence and bugs | `ALL-PASSED` or `TEST-FAILED` |
| 10b | on `TEST-FAILED`: coder fixes, tester retests the failed case plus the plan's regression set | `FIXED-RETEST` then back to 10 |
| 11 | (risky story: fresh-context reset first, see below) analyst acceptance against `requirements.md`; architect final review of the diff | `ACCEPTED`, `DESIGN-OK final` |
| 12 | devops release checks and `release-plan.md`, if in scope | `RELEASE-READY` |
| 13 | architect: `delivery-summary.md`, knowledge index row | `DELIVERED` |
| 13b | each hat updates the project docs it owns (`references/project-docs.md`: coder codebase, architect architecture, analyst business, tester testing, devops ops) and the index; the architect also updates the design map if a box or arrow changed, adds its "Decisions to review" rows, and writes the `Design map:` line in `delivery-summary.md`; log `WRAPPED` | `WRAPPED` |
| 14 | changes are final: write `run-log.md` (`templates/run-log.md`, coordinator), run the `commit` gate, then commit by repo without asking: code repos code only, then fill the doc stamps with the real hashes, then the docs repo (story folder, knowledge, project docs). | |
| 15 | **Gate 2**: present the summary and `git diff <default branch>...<story_branch>`; ask "push and open pull requests?". On yes push each story branch and open a PR (docs last), wait for CI and report it; when green ask "merge?", then merge the PRs on the remote, fast-forward the local default branch, remove the worktree and delete the branch (parallel-runs.md §5). Never push the default branch. No agents to close; say so in the log. Tag and deploy stay separate asks. Changes asked for instead of a yes go through "Changes at Gate 2" in `run-rules.md`. Gate 3 only if `deployment: enabled`. | `CLOSED` |

Questions and changes during the work (`QUESTION`, `PLAN-GAP`, `CHANGE-REQUEST`, `DESIGN-CHANGE`, `ROLE-REQUEST`) are hat switches to the architect, who logs a `PC-n` as usual. A role missing from scope is added the same way: the architect logs the `PC-n`, you create that role's files and wear its hat from then on.

## Keeping the fresh look

Author and tester separation is the point of the roles; in one session you keep what you can of it:

- **Tester hat starts from requirements, not from the code.** Build the plan and cases from `requirements.md`, `design.md` NFRs and the story, before opening the diff. Then run them as written; a case you wish you had written after seeing the code is an exploratory case `X-n`, logged as such.
- **Test with the running thing**, as the tester role says (browser tools, curl, the real commands), never by reading your own code and concluding it works.
- **Acceptance reads requirements and results, not `coder-log.md`.** The analyst hat checks each AC/BR against `test-report.md` evidence. The architect hat reads the diff cold against `design.md` and the constitution.
- **Fresh-context review for risky stories.** When `scope.md` has S4 (security), S7 (irreversible data) or the story touches money, the author's context is the main source of bias, so reset before step 11: run the `all-passed` gate, log `ALL-PASSED`, then tell the human in one line: "Risky story: run /clear, then say `resume <STORY>` so acceptance and the final review start without the coding history." In the new context follow "Context and resuming" below and read only `scope.md`, `requirements.md`, `design.md`, `constitution`, `test-report.md` and the diff; leave `coder-log.md` and `implement-plan.md` closed until a finding needs them. It costs one reset and re-reading those files, far less than a second agent. With no human to ask (unattended), skip the reset and write "fresh-context review skipped: unattended" in `delivery-summary.md`.
- **Assume it is wrong** when wearing tester, analyst or architect: look for the failing case first.
- **Bugs get written down before they are fixed**: tester hat adds `BUG-n` to `bugs.md` with evidence, then the coder hat fixes. No silent fixes during testing.

## Leftovers and drafts

If the story folder already holds files from an earlier run, treat their claims (for example "confirmed by human") as unverified unless the human's words are recorded; re-decide and say so in the delivery summary. A constitution drafted in this run is ratified by the human at the delivery summary when no design gate ran.

## The human

With no human to ask (an unattended run), record that in the place the answer would go (for example "no human available; recommended option taken") instead of a quote. When a shift-right decision needs research you cannot do (no web access), say so in `decisions.md` and mark the vote unverified rather than inventing sources.

You are the coordinator, so there is no relay. `DECISION`, `BLOCKED` and gates are asked directly with `AskUserQuestion` (one decision per question, recommendation first), and the answer is recorded verbatim in `decisions.md` or the gate's file. Work that the question doesn't block continues. Never approve anything for the human. **With `shift_right: enabled` do not ask** (no `AskUserQuestion`) for a `DECISION`, the scope/mode confirmation or Gate 1; the human reviews afterwards. When an analyst or architect hat hits an open question (a `DECISION` line), handle it at once, in the same pass:
1. Business question (behavior, scope, priority, rule) → wear the **analyst hat** (architect when the analyst is skipped); technical or operational → **architect hat**. Check the knowledge index, research, count which option the sources recommend, take the best fit, smaller effort on a tie.
2. Write it in `decisions.md` as `SHIFTED-RIGHT` with `decider:` (`business-analyst` or `architect`), sources, vote, why, revert plan; log `DECIDED DEC-n (shift-right) [decider]` in `handoff-log.md`; apply it to the owner's file via the usual hat switch (a `PC-n` if an agreed document changes). Keep working; no stopping.
3. Anything on the never-shifted list (run-rules.md) is still asked, and blocks only what it blocks.
The `delivered` gate counts a `SHIFTED-RIGHT` entry as settled, and the delivery summary lists each one under "Decisions shifted right" for "keep" or "revert".

## Context and resuming

State lives in the files, so a long run can be compacted or resumed at any hat switch. To resume: read `scope.md`, the last lines of `handoff-log.md` and the current role's file, then continue from the next row in the table. Don't re-read files you just wrote.

The session's model is the one you started with. An architect-heavy story is worth running on the stronger model; the per-role models in the config don't apply.
