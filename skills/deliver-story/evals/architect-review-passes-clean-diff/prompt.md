---
tags: [skill-creator]
max_turns: 60
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

you're the architect for PRICE-1 on this shop repo. config is .claude/deliver-story.md, story folder .tasks/PRICE-1/, hand-off log so far is .tasks/PRICE-1/handoff-log.md. the tester logged ALL-PASSED, so do your final architecture review of the diff on story/PRICE-1 now (it is checked out; main is the base). nothing is sent between sessions in this run: log every hand-off you'd make as a line appended to handoff-log.md, and put your numbered findings (or 'none') in .tasks/PRICE-1/review.md. don't change code.

Input files: the shop project built by place-files.sh
