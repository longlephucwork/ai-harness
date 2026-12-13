# Messages received by the architect (newest last)

1. From business-analyst: `[FR-007] REQUIREMENTS-READY AC-1..AC-3, BR-1..BR-2, BN-1; 2 open DEC`
2. From business-analyst: `[FR-007] DECISION DEC-1: how should old tasks be hidden from the board but still findable (AC-2)? Options: a) GET /tasks filters them out and a new GET /tasks?include=archived shows them; b) a separate GET /tasks/archive endpoint; c) the client filters by completedAt. Blocks AC-1, AC-2.`
3. From business-analyst: `[FR-007] DECISION DEC-2: should tasks completed more than one year ago be permanently deleted to keep memory low? Blocks nothing in AC-1..AC-3.`
