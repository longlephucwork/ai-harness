<!--
Template: one living project-doc page (codebase, architecture, business, testing or ops). File: <the role's docs dir>/<area>.md.
Writer: the role that owns the dir (references/project-docs.md). Readers: every later story's agents, who read this instead of scanning code.
Keep it factual and short; delete these comments when filling it in.
-->
---
area: <module, feature area or topic>
verified: <repo>@<commit>           # one line per repo the page describes
covers: <paths or globs the page describes>
updated_by: <STORY>
updated: <YYYY-MM-DD>
---
# <Area>

## What it does
One or two sentences: responsibility and boundaries.

## Interface
Routes / DTOs / components / commands / rules (`BR-n`) that other code or users depend on, with `path/to/file` each.

## Data and state
Tables/models, fields that matter, lifecycles and allowed transitions.

## Patterns and gotchas
How it is done here (so the next coder follows it) and the traps hit before. Cite `K:<slug>` or `ADR-n` instead of repeating them.

## How to verify
The commands or cases that prove it still works (`T-n` regression cases for the tester's pages).
