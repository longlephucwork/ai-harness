# Story delivery config (taskboard)

- Repos: `.` (Node 20, no dependencies), default branch `main`, story_branch `story/<STORY>`
- tasks_dir: `.tasks/` · docs: stories `docs/stories/`, ADRs `docs/adr/`
- Commands: install none · build none · test `npm test` · start `npm start` (http://localhost:3000)
- Seed accounts: none; roles via header `x-role: lead | member`
- constitution: `docs/constitution.md` (not created yet)
- deployment: disabled
- scope: auto
- plan_approval: required
- shift_right: disabled
- max_fix_rounds: 3 · max_test_runs: 5
