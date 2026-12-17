# Common-approach check (quick research before building)

Purpose: find out early whether the story's idea is how others usually solve the problem, and advise the human **before** anyone designs or builds it. Why: an idea researched only after it is built is expensive to undo. In one project a policy editor with locked and editable parts was built first; research afterwards found no product doing it, and the editor was reverted.

## When

- deliver-story: Step 1c, after the worth-it gate, before the roles start.
- define-story: after the value check, before writing ACs.
- check-architecture: as part of the review when a design or story is given.
- Skip with one line saying why (in `run-log.md`, or in `requirements.md` when a skill runs on its own) for a bug fix, dependency bump or refactor that adds no new behavior, data model or user-facing pattern, and when an active knowledge entry already answers it.

## How (keep it quick)

1. Name the 1-3 **key ideas**: the parts that shape data, the user's flow, or are hard to undo (for example "one policy with locked and editable parts", "keep every published version"). Not every AC.
2. Read the knowledge index first; an active entry that answers an idea replaces the research for it.
3. Research: at most about 6 searches and 10 pages. Prefer official help pages and docs of 3-5 comparable products (same domain first, then well-known general products) and framework or standard docs. Note where you were blocked.
4. Give each idea a verdict:
   - **Common**: two or more sources do it this way.
   - **Stronger than usual**: others do less (fine if the story needs it; say what it costs).
   - **Unusual**: no source found doing it. "Not found" means "not in the pages read", say so.
5. For each idea that is not Common, name the common alternative and its source.

Write `<tasks_dir>/<STORY>/approach-check.md` (standalone: the adhoc folder):

| Our idea | What others do (source) | Verdict | Common alternative |
|---|---|---|---|

then "Advice" (2-4 lines: what to keep, what to change, what it saves) and "Limits" (what wasn't read, no legal advice). Save a knowledge entry when the answer would help a later story.

## Advise the human before going on

- All ideas Common: one line in chat, go on.
- Any idea Unusual or Stronger than usual: stop before the roles start (before writing ACs in define-story). Show the table and advice, then one `AskUserQuestion` per such idea, recommendation first: use the common approach / keep ours (say why it's worth the extra work) / smaller first version / defer the idea. Record the answer verbatim in `decisions.md` (or `requirements.md` standalone); the analyst and architect build on it.
- Unusual does not mean wrong: say what the extra work is (for example "system updates must fit around text each company changed"), not only that nobody does it.
- `shift_right: enabled` or unattended: take the common approach and record it as a shifted-right `DEC-n` with a revert note. If the unusual idea is the core of the story, stop and report instead.
