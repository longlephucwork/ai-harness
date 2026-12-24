---
tags: [skill-creator]
max_turns: 40
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash, WebSearch, WebFetch]
---

/define-story Staff export the monthly order list as fixed-width text, not CSV. I know CSV is what everyone uses. Our bank's import system only accepts fixed-width (it is in our contract), so keep it. I confirm the drawback: a field longer than its column gets cut off and the file breaks if the bank changes its layout. I accept that risk.
