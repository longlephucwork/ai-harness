---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, WebSearch, WebFetch]
---

/define-story Bug: the failed-login counter is never reset after a successful login, so users get locked out after 5 failures spread over several weeks.
