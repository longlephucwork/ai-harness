# Requirements: FR-007 Keep the board readable
Status: ready (REQUIREMENTS-READY)
- AC-1: Given a task completed 31 days ago (2026-01-01T00:00:00Z) and now = 2026-02-01T00:00:00Z, When GET /tasks, Then it is not in the list.
- AC-2: Given a task completed 29 days ago, When GET /tasks, Then it is in the list.
- AC-3: The board should feel clean and uncluttered for the whole team.
- AC-4: Given a hidden task, When a member looks it up by id, Then they can still read its details.
