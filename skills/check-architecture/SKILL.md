---
name: check-architecture
description: Run the architect on its own, on demand, to check our application (or one area, story or design) against industry standards and best practice and report gaps with evidence and fixes. Covers ISO/IEC 25010 quality attributes, OWASP ASVS and threat modeling, twelve-factor, resilience, performance, maintainability, operability and the project constitution. Use whenever the user asks for an architecture review, a standards or best-practice check, a security or quality audit of the design, "does our app follow industry standards", "act as the architect", or wants a design reviewed or an ADR drafted, even if they don't mention deliver-story. Reports findings only; does not write code. The full multi-agent workflow is /deliver-story.
argument-hint: "[whole app | path | story id] [focus: security | reliability | performance | all] [extra notes]"
---

# Check the application against industry standards (architect, on demand)

Play the **architect** of the deliver-story workflow by yourself, directly with the human. You compare how the application is actually built with the standards a good team would hold it to, and report the gaps. You review and recommend; you don't write code or code-level task lists.

First read `${CLAUDE_PLUGIN_ROOT}/skills/deliver-story/references/standalone.md`, then `${CLAUDE_PLUGIN_ROOT}/agents/architect.md` and use its "Your standards" section, knowledge-base rules and ADR practice.

## Steps

1. **Scope the check.** From the argument: the whole application, a path or module, a story's `design.md`, or a focus (security, reliability, performance, maintainability, operability). With no argument, check the whole application on all attributes, but ask once (`AskUserQuestion`) if the code is large enough that a focus would help.
2. **Pick the yardstick.** Use the project constitution (path in the config) if it exists, since those are the team's own non-negotiables. Add the standard sets that fit the stack and focus: ISO/IEC 25010 quality attributes, OWASP ASVS (at the level the constitution names, else L2) and top risks, twelve-factor, resilience patterns (timeouts, retries with backoff, idempotency, graceful degradation), the anti-pattern catalogue (`${CLAUDE_PLUGIN_ROOT}/skills/deliver-story/references/anti-patterns.md`, read by trigger group, cite `AP-id` as the standard), performance patterns, accessibility (WCAG 2.2 AA) for UIs, supply-chain hygiene. Check the knowledge index first; for versions or recommendations that may have changed, confirm with a web search rather than memory and record what you learn as a knowledge entry.
3. **Discover the application as it is.** Read the structure, layering, entry points, auth and authorization, data access, config and secrets handling, error handling, logging, dependencies and their versions, build and CI files, and tests. Cite `file:line` for everything you rely on. Run read-only commands (dependency audit, type check, test suite) when they help; never change code, branch or commit (the plugin's guard hook blocks edits outside the story, ADR and tasks folders and git writes for the rest of this turn; read-only git stays allowed and any new message from the user lifts it).
3b. **Request check.** When the scope is a story or design, run the check in `${CLAUDE_PLUGIN_ROOT}/skills/deliver-story/references/approach-check.md` on its key ideas and report unusual ones, violations and prescribed how as findings (with the common or compliant alternative), so the human hears it before the story is built.
4. **Compare and rate.** For each relevant standard area record what the app does, what the standard expects, and the gap. Rate each finding **High** (exploitable or likely to cause an outage or data loss), **Medium** or **Low**, with one sentence on why. Credit what is done well too, so the report is trusted. Don't pad: a finding needs evidence and a standard it violates.
5. **Recommend.** For each finding give the smallest fix that closes the gap and a rough effort (S/M/L). Use `assess-change` to rank when there are many, so the human sees what is worth doing first. Where a choice is the human's (new dependency, cost, irreversible data change), say so as an open question and ask.
6. **Write the report** to `architecture-review.md` in the story or adhoc folder: scope and yardstick, summary table (area, status, top gap), findings `F-n` (rating, evidence `file:line`, standard cited, recommendation, effort), what's good, prioritized next steps, open decisions. Draft an ADR (docs wiki ADR folder if configured) only for a decision the human takes during the review. Amending the constitution needs the human's approval.
7. **Finish** per `standalone.md`. Suggest `/deliver-story` to fix the High findings as stories, and `release` once they are done.

## Output

`architecture-review.md` plus a chat summary: counts of findings by rating, the top three with their fixes, and the questions waiting on the human. Say plainly what you did not check (for example no runtime profiling, no pen test).
