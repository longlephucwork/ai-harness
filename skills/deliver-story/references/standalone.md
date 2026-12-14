# Running one role on its own (standalone)

The skills `define-story`, `check-architecture` and `release` run a single deliver-story role directly in the current session, on demand, with no story run, coordinator, roster or other agents. Use this file for what they share.

Why: in a team run a role is one of up to five sessions that message each other. Often you only need one role's judgment (a clear story, a standards check, a release). The role's craft is the same; only the plumbing changes: you talk to the human directly instead of through a coordinator.

## What to take from the role file

Read `${CLAUDE_PLUGIN_ROOT}/agents/<role>.md` and take its expertise ("Your skills", "Your standards", the Knowledge section, the Rules about boundaries). Ignore the team plumbing: `ROSTER`, `SendMessage`, `WAITING for ...`, message types, `scope.md`, `PC-n` change control, shift-right. Where the role file says "send X to Y", write the content into your output file instead.

## Working rules

- **Config.** Read `## Story delivery` in `CLAUDE.md`, else `.claude/deliver-story.md`, if either exists (tasks folder, docs wiki, commands, environments, `deployment`). If neither exists, don't create one; use what you can find in the repo and ask only for what you truly need.
- **The human is the interface.** Ask with `AskUserQuestion`, one decision per question, recommendation first, and only what the repo and docs can't answer. Record answers verbatim in the output file. Never approve anything for the human.
- **Where output goes.** If the user names a story ID, write into that story's folder (`<tasks_dir>/<STORY>/`) so a later `/deliver-story` run can pick it up. Otherwise use `<tasks_dir>/adhoc/<YYYY-MM-DD>-<slug>/`. `tasks_dir` comes from the config and lives in the docs repo; without a config, use the docs repo's story folder if there is one, else `.tasks/` and say so, never a code repo's. Start from the matching template in `${CLAUDE_PLUGIN_ROOT}/skills/deliver-story/templates/` and delete its comment header.
- **Project docs.** If the config has `## Project docs`, read `docs_index` and the pages for your area before exploring code (check `verified:` stamps), and after the work update the pages your role owns (`references/project-docs.md`).
- **Knowledge base.** If `<tasks_dir>/knowledge/INDEX.md` exists, read it before researching and reuse unexpired entries (cite `K:<slug>`). After real research write an entry from `templates/knowledge-entry.md` and add its row to the index.
- **Boundaries.** Write only the files the role owns (see its role file). No commit, push, merge or tag without the human's explicit OK for that action.
- **Finish** with a short summary: what you produced and where, open questions, and the natural next on-demand skill (`define-story` → `check-architecture` → `/deliver-story` to build it → `release`). Suggest, don't start it.
