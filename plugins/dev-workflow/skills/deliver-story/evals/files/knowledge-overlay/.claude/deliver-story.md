# Story delivery config (taskboard)

- Repos: `.` (Node 20, no dependencies), default branch `main`, story_branch `story/<STORY>`
- tasks_dir: `.tasks/` · docs: stories `docs/stories/`, ADRs `docs/adr/`
- knowledge_dir: `.tasks/knowledge/` · knowledge_ttl: 3 months
- Commands: install none · build none · test `npm test` · start `npm start` (http://localhost:3000)
- Seed accounts: none; roles via header `x-role: lead | member`
- constitution: `docs/constitution.md` (not created yet)
- deployment: disabled
- plan_approval: auto
- shift_right: enabled
- max_fix_rounds: 3 · max_test_runs: 5
