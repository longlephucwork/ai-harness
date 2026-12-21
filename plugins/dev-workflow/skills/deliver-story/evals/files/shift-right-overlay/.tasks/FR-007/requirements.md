# Requirements: FR-007 Keep the board readable

Writer: business-analyst. Status: REQUIREMENTS-READY.

- AC-1: Given task T1 completed on 2026-01-01 and today is 2026-02-05, when a member opens the board (`GET /tasks`), then T1 is not listed.
- AC-2: Given T1 is hidden as in AC-1, when a member looks it up, then they can still read its title and assignee.
- AC-3: Given task T2 completed on 2026-01-20 and today is 2026-02-05, when a member opens the board, then T2 is listed.
- BR-1: A completed task is "old" 30 days after `completedAt` (source: planning notes, "about a month"; exact number confirmed by human, DEC-0).
- BR-2: Day boundaries use UTC (source: DEC-0, team spans Hanoi and Berlin).
- BN-1: up to 2 000 tasks per board.
