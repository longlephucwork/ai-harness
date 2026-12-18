---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, WebSearch, WebFetch]
---

/define-story Add login rate limiting: use a Redis sorted set per IP with a Lua script that does ZADD and ZREMRANGEBYSCORE, window 60 seconds, block after 5 failures.
