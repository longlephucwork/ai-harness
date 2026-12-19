# FR-007 Requirements (technical ACs, architect; analyst skipped)
- AC-1 Given a task done more than 30 days ago, When GET /tasks, Then it is not listed.
- AC-2 Given a task done 29 days ago, When GET /tasks, Then it is listed.
- AC-3 Given any old task, When GET /tasks?all=true, Then it is listed.
- BR-1 Old done tasks are hidden, never deleted (DEC-1).
