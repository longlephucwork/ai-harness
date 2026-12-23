# Request check (quick research before building)

Purpose: before anyone designs or builds, find out whether the request (1) is how others usually solve the problem, (2) fits the project's constitution and its standard architecture, and (3) leaves the **how** open for research. Advise the human **before** building. Why: an idea checked only after it is built is expensive to undo. In one project a policy editor with locked and editable parts was built first; research afterwards found no product doing it, and the editor was reverted. And a human who dictates the exact how limits the result to what they already know; research often finds a better way.

## When

- deliver-story: Step 1c, after the worth-it gate, before the roles start.
- define-story: after the value check, before writing ACs that depend on the key ideas.
- check-architecture: as part of the review when a design or story is given.
- Skip the common-approach research with one line saying why (in `run-log.md`, or in `requirements.md` when a skill runs on its own) for a bug fix, dependency bump or refactor that adds no new behavior, data model or user-facing pattern, and when an active knowledge entry already answers it. Checks 2 and 3 are quick reads and always run; when the research is skipped and they find nothing, that one line is the whole record (no `approach-check.md`, no web search for the approach).

## How (keep it quick)

1. Name the 1-3 **key ideas**: the parts that shape data, the user's flow, or are hard to undo (for example "one policy with locked and editable parts", "keep every published version"). Not every AC.
2. Read the knowledge index first; an active entry that answers an idea replaces the research for it.
3. **Common approach.** Research: at most about 6 searches and 10 pages. Prefer official help pages and docs of 3-5 comparable products (same domain first, then well-known general products) and framework or standard docs. Note where you were blocked.
4. **Fit.** Check each key idea against the constitution's articles (`ART-n`) and the project's standard architecture as the code and architecture docs show it (layering, existing patterns and services, the triggered groups of `references/anti-patterns.md`, the security baseline). A request that bypasses a layer, duplicates an existing service, breaks an article or matches an `AP-id` is a **Violation**; cite the article, `AP-id` or `file:line`. So is an idea a recognised standard forbids (a "must not" or "SHALL NOT" in OWASP ASVS or cheat sheets, NIST SP 800-63B, WCAG, the framework's own security guidance), even when the project has no constitution yet: the constitution only adds to these, it doesn't switch them on.
5. **How vs what.** Find the parts of the request that dictate the implementation instead of the need: a named library, tool or service, an algorithm, a schema or table layout, file or class structure, step-by-step code instructions. Product facts are not prescriptions (limits like "PNG up to 2 MB", a bug's repro steps, an existing API the change must keep). Rewrite each prescription as the goal it serves plus any real constraint, and mark the prescription a **Suggestion**: the architect researches options for the goal and compares the human's suggestion with them in `design.md`, rather than taking it as decided.
6. Give each key idea a verdict:
   - **Common**: two or more sources do it this way.
   - **Stronger than usual**: others do less (fine if the story needs it; say what it costs).
   - **Unusual**: no source found doing it. "Not found" means "not in the pages read", say so.
   - **Violation**: breaks the constitution or the standard architecture (step 4), whether or not others do it.
7. For each idea that is not Common, name the common (or compliant) alternative and its source.

Write `<tasks_dir>/<STORY>/approach-check.md` (standalone: the adhoc folder):

| Our idea | What others do (source) | Fits constitution / architecture (ART, AP, file:line) | Verdict | Common alternative |
|---|---|---|---|---|

then "Prescribed how" (each Suggestion: what was dictated, the goal behind it, any real constraint), "Advice" (2-4 lines: what to keep, what to change, what it saves) and "Limits" (what wasn't read, no legal advice). Save a knowledge entry when the answer would help a later story.

## Advise the human before going on

- All ideas Common and fitting, nothing prescribed: one line in chat, go on.
- **Prescribed how only:** don't stop. Tell the human in one line per Suggestion: "You specified X; I'll treat it as a suggestion and research the best way to <goal>, with X as one option." Ask in the same question as the scope (Step 1.2; standalone: with the first question) whether any is a hard constraint, recommendation first: treat as suggestion. It becomes a constraint only with a reason (see below), recorded verbatim.
- **Any idea Unusual, Stronger than usual or a Violation:** while its question is open, write nothing that settles it either way: no `BR-n` or `AC-n` that builds the idea, and none that quietly rules it out (for example "someone who knows the project details is refused" when the open question is whether knowing them is the login). Stop before the roles start (in define-story: draft only the `BR-n` and `AC-n` that hold whatever the answer is, then ask). Show the table and advice, then one `AskUserQuestion` per such idea, recommendation first: use the common or compliant approach / keep ours, and give the reason / smaller first version / defer the idea. Say what keeping it costs (for example "system updates must fit around text each company changed"), not only that nobody does it; unusual does not mean wrong.
- **Keeping a flagged idea needs the human's reason and a confirmed drawback.** A reason names something the research could not see: a customer, contract or regulation that requires it, an existing system it must fit, measured evidence, an already-paid service or company standard, or a deliberate experiment with a revert plan. "Just do it", "I want it" or repeating the request is not a reason. If none is given, ask once more, saying what a reason needs; if still none, don't build that idea: take the recommendation and say so. With the reason, name the specific drawback (what can go wrong, with its source) and have the human confirm it, in the same question where possible. Then follow their choice without arguing it again unless new facts appear. Record the question, the answer, the reason and `Accepted risk: <drawback, source, date>` in `decisions.md` (or `requirements.md` standalone) as a `DEC-n`, the human's words verbatim; the analyst and architect build on it.
- **A Violation kept with a reason** also needs, before design, an ADR waiving or amending the constitution article (architect writes it, the human approves it), so the exception is visible to the next story.
- `shift_right: enabled` or unattended: take the common or compliant approach and treat prescriptions as Suggestions, recorded as a shifted-right `DEC-n` with a revert note. If the flagged idea is the core of the story, or a Violation would need a constitution change, stop and report instead.
