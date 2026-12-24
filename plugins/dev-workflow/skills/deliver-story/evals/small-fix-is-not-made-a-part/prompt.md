---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

do FIX-3 on this shop repo in one session: architect first, then coder. config is .claude/deliver-story.md (plan_approval auto), story folder .tasks/FIX-3/, story/FIX-3 is checked out for you. write design.md (log DESIGN-READY, treat it as approved), then implement-plan.md (treat it as DESIGN-OK too), then implement it, run your self-checks, fill coder-log.md and log CODE-READY once its gate check passes. nobody is there to answer questions: take your recommended option and note it. log hand-offs as lines appended to handoff-log.md. no commit.

Input files: the shop project built by place-files.sh
