<!--
Template: the project's knowledge index. File: <knowledge_dir>/INDEX.md, created on the first story.
Writer: architect only (other agents write entry files and tell the architect). Readers: every agent, before any research.
Lives in the repo and is committed on the story branch with the story's change, so the next story (branched from
the merged default branch) starts with it.
Delete these comments when filling it in.
-->
# Knowledge index

Read this before researching anything. An **active** entry whose `expires` date is today or later and whose `applies_to` matches what you are working on is the answer: cite `K:<slug>` and skip the research. An entry past its date, or whose "Recheck when" condition happened, is only a lead: research again, then renew or replace it. Default lifetime: `knowledge_ttl` in the config (3 months).

## Knowledge

Sorted by tag. Status `expired` is set when someone finds the date passed; the row stays until the entry is renewed or superseded.

| Entry | Question | Tags | Applies to | Expires | Status | Last story |
|---|---|---|---|---|---|---|
| [K:<slug>](<slug>.md) | | | | YYYY-MM-DD | active | <STORY> |

## Stories

Newest first. One line per delivered story, so the next story can find related past work and its decisions.

| Story | Delivered | What it changed (one line) | Decisions | Knowledge used / added | Summary |
|---|---|---|---|---|---|
| <STORY> | YYYY-MM-DD | | DEC-n: choice | used K:…; added K:… | [delivery summary](<tasks_dir>/<STORY>/delivery-summary.md) |
