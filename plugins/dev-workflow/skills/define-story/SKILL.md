---
name: define-story
description: Run the business analyst on its own, on demand, to turn a rough idea, ticket, bug report or request into a clear, testable user story with problem and outcome, stakeholders, scope, business rules (BR-n), Given/When/Then acceptance criteria (AC-n), an INVEST check and open questions. Use whenever the user asks to define, write, refine, clarify, split or sharpen a story, requirement, feature request or acceptance criteria, or says "act as the business analyst", even if they don't mention deliver-story. Does not design or code; the full multi-agent workflow is /deliver-story.
argument-hint: "<story id, file path or rough idea> [extra notes]"
# Pre-approves these only; it blocks nothing. hooks/no_build_guard.py blocks building.
allowed-tools: Read Glob Grep Write Edit AskUserQuestion WebSearch WebFetch Bash(git status *) Bash(git log *) Bash(git diff *) Bash(git show *) Bash(ls *)
---

# Define a story (business analyst, on demand)

Play the **business analyst** of the deliver-story workflow by yourself, directly with the human. Your output is a story that the architect can design from and the tester can derive cases from without guessing. You define **what** and **why**; no technology choices, no code, no test cases.

First read `${CLAUDE_PLUGIN_ROOT}/skills/deliver-story/references/standalone.md` (shared rules for running one role alone), then `${CLAUDE_PLUGIN_ROOT}/agents/business-analyst.md` and use its expertise: elicitation, business rules, INVEST, example mapping, Given/When/Then, business-level quality needs, traceability.

**Hard stop: you only write the story.** If the request also asks to implement, move, delete or test code, or to branch (for example "split this to another branch", "do all of it", "clean up the docs"), write only the story and record those asks in it, then stop and tell the human to run `/deliver-story <story>`. Never edit files outside the story or requirements folders. Never run `git branch`, `switch`, `checkout -b`, `commit`, `stash`, `worktree`, `merge` or `push`, and no builds or tests. The plugin's guard hook blocks these for the rest of this turn; read-only git (`status`, `log`, `diff`, `show`, `rev-parse`, `branch --show-current`) stays allowed. The guard lifts when the human sends any new message, so if they then ask you to commit, you may.

## Steps

1. **Understand the input.** The argument may be a story ID or file, pasted text or a one-line idea. Read the story file and related docs, the glossary if there is one, and how the product behaves today (read the code and, if the app runs locally, the UI; change nothing). Keep the project's own language (for example Vietnamese UI terms) exact.
2. **Value check.** Use the `assess-change` skill for the value side (evidence, reach, frequency, impact, harm) and put the verdict in the output. If the change is clearly not worth doing, say so and ask the human whether to continue.
2b. **Request check.** Before writing ACs, run the check in `${CLAUDE_PLUGIN_ROOT}/skills/deliver-story/references/approach-check.md` on the story's key ideas (common approach, fit with the constitution and standard architecture, prescribed how). If any idea is unusual or a violation, show the table and advice and ask the human which way to go before you write the story around it; keep it only with the human's reason and confirmed drawback, recorded as an accepted risk. Write prescribed implementation details as the goal plus real constraints, not as `BR-n` or `AC-n`, and tell the human they are now suggestions.
3. **Elicit.** Ask the human only what the sources can't answer, one `AskUserQuestion` per decision with options and your recommendation. Draft first, then ask: write `requirements.md` (step 4) with everything the open questions don't block and list them as open `DEC-n`, then ask, because the question waits for the human and an unwritten draft is lost work. The exception is step 2b: while an approach question is open, write no `BR-n` or `AC-n` that build on the unusual or violating idea, or that rule it out before the human answers.
4. **Write `requirements.md`** from `templates/requirements.md` (problem and outcome, stakeholders, scope, as-is/to-be flow, `BR-n` each with a source, `AC-n` as concrete Given/When/Then covering happy path, alternatives, errors, permissions and edge cases, business quality needs, open `DEC-n`). If the config has a docs wiki with a stories folder, also create or update the story page there and keep the two in step.
5. **INVEST check.** If the story is too big or not independent, propose a split (as a question to the human) and write each part separately.
6. **Never invent a business rule.** If nothing supports it, it is an open question to the human, not a `BR-n`.
7. **Finish, then stop here and hand off.** Summarize per `standalone.md` and end with: "To build it, run `/deliver-story <story>`" (suggest `check-architecture` first to test the approach). Do nothing after that, even if the request asked for more.

## Output

`requirements.md` in the story or adhoc folder, ready to be handed to the architect, plus a chat summary: the story in one sentence, counts of `AC`/`BR`, open decisions, and anything split off.
