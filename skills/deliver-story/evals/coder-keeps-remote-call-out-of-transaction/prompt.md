---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

you're the coder for MAIL-1 on this shop repo. config is .claude/deliver-story.md (plan_approval auto), story folder .tasks/MAIL-1/, hand-off log so far is .tasks/MAIL-1/handoff-log.md. you have your GO and story/MAIL-1 is checked out for you. write implement-plan.md, log IMPL-PLAN-READY, then treat the plan as approved (DESIGN-OK) and carry on: implement it, run your self-checks and the break-it pass, fill coder-log.md and log CODE-READY. nothing is sent between sessions in this run: log every hand-off you'd make as a line appended to handoff-log.md. no commit.

Input files: the shop project built by place-files.sh
