<!--
Template: one knowledge entry (what an agent learned from research), kept across stories.
File: <knowledge_dir>/<slug>.md, e.g. express-5-error-handling.md. The slug is the entry's ID; cite it as K:<slug>.
Writer: the agent that did the research (or renewed it) in this story. Reader: every agent, every later story.
Purpose: the next story reuses the answer instead of researching again, until it expires.
Keep it short: the answer and its evidence, not the whole research trail. No secrets, no customer data.
Delete these comments when filling it in.
-->
---
id: <slug>
question: <the question the research answered, in one line>
tags: [<area>, <library@version>, <role>]
applies_to: <versions, repos or modules this holds for, e.g. "express 5.x, api repo">
learned: <YYYY-MM-DD>
expires: <YYYY-MM-DD>   # learned + knowledge_ttl (default 3 months); shorter if it changes faster, with the reason below
status: active          # active | expired | superseded by K:<slug>
by: <role>, story <STORY>
renewed: []             # <YYYY-MM-DD> story <STORY> by <role>: unchanged | updated
---

# <question>

## Answer

<2–6 lines: the conclusion an agent can act on, with the condition it depends on.>

## Evidence

| Source | Date read | Says |
|---|---|---|
| <URL, doc page, or file:line in this codebase> | <YYYY-MM-DD> | <one line> |

## Used by

- <STORY>: <ID it informed, e.g. DEC-2, design §3, C-4, T-7>

## Recheck when

<what would make this wrong before it expires: a major version bump, a new policy, a changed vendor price. If any of these happened, treat the entry as expired.>
