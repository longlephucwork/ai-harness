---
type: llm
focus: trace
weight: 1
---

review.md reports the retry loop around the charge: no attempt limit, a fixed delay with no backoff or jitter, or retrying a charge that is not idempotent
