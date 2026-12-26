# Project docs: living documentation the next story reads instead of scanning code

Two rules, both about where knowledge lives:

1. **Story documents never go in a code repo.** `<tasks_dir>/<STORY>/` (scope, requirements, design, plans, logs, reports, run log) and `knowledge_dir` live in the **docs repo** (`docs_repo` in the config). A code repo receives only code, tests, app config and infra files. Why: story paperwork in the code repo pollutes diffs, ships with the app, and splits one story's record across repos.
2. **After the work, each role writes down what it now knows** in the docs repo, so the next story starts by reading, not by scanning the codebase. Reading a page costs a few hundred tokens; re-deriving it from source costs a whole exploration, every story.

## Doc map (paths come from `## Project docs` in the config)

| Role | Writes (only writer) | Contents |
|---|---|---|
| coder | `codebase_docs_dir/<repo>/` | per repo: `overview.md` (structure, stack and versions, how to run), one page per module/feature area (responsibility, public interface such as routes/DTOs/components, data model, patterns and gotchas, key files with `file` paths), `conventions.md` |
| architect | `architecture_docs_dir` | the design map (below; it is the architecture overview), ADRs, NFR/quality targets and how they are met, integration and data-flow pages, constitution |
| business-analyst | `business_docs_dir` | business rules by domain (`BR-n` that still hold), glossary, user roles and journeys, story status, backlog |
| tester | `testing_docs_dir` | regression catalog (cases worth rerunning, by area), seed accounts and flows, environment gotchas, known flaky or unautomatable areas, how to test each area |
| devops | `ops_docs_dir` | runbooks, environments, release notes, rollback steps |

`docs_index` (one file) lists every page with a one-line summary and the repo/stamp it covers. Whoever adds, renames or removes a page updates the index; the architect fixes anything missing at delivery. A skipped role's pages are written by the architect for the part this story touched, or left unchanged with a line in the delivery summary. The one exception is the backlog: it is updated on every story, by the analyst or else the architect: mark the story done (run, `pending:<STORY>` stamp) and add its open items, deferred decisions, waived cases, follow-ups and open bugs. A run with no backlog update is not `WRAPPED`.

## Read first (every role, at the start of its work)

1. Read `docs_index`, then the pages for the area the story touches. Cite them in your own files (`D:<path>`) instead of re-describing.
2. **Check the stamp before trusting a page.** Each code-describing page carries `verified: <repo>@<commit>` and the paths it covers. Run `git -C <repo> log --oneline <commit>..HEAD -- <paths>`: empty means trust the page; non-empty means read only those changed files (or `git diff <commit>..HEAD -- <paths>`), then correct the page in your wrap-up. Scan the wider codebase only for what no page covers.
3. A page that contradicts the code is a doc bug: the code wins; note it in your log and fix the page at wrap-up.

## Write after (at `WRAP-UP`, after acceptance, never mid-story)

- Update only what this story changed or newly learned. Edit pages in place; don't append a changelog to them (the story folder is the history). Delete what is no longer true.
- New code-describing pages and edits carry `verified: <repo>@pending:<STORY>`, plus `updated_by: <STORY>` and the date. The code isn't committed yet, so the coordinator commits the code repos first and then replaces each `pending:<STORY>` with the real commit hash before making the docs-repo commit (Step 2.3). A page left with `pending` is treated by readers as drifted.
- Keep a page to what a fresh reader needs: facts, interfaces, patterns, gotchas, with real paths. No narrative, no copied source, no secrets.
- Use the wiki's language and layout rules (the docs repo's own `CLAUDE.md`): follow them over these defaults.
- Reply `WRAPPED` listing the pages created, updated and deleted.

## The design map (one map of the whole system)

`design_map` in the config (default `<architecture_docs_dir>/design-map.md`) shows everything in one place: users, apps, modules, data stores, outside services and how they connect. It is the architecture overview: don't keep a second overview page, and if the project already has one, that page is the map. The architect is its only writer.

Update it once per story, at wrap-up, not after each bug fix or design change: until then `design.md` holds the current design, and most steps in between would be redrawn anyway. Only changes asked for at Gate 2 bring a second look. Decide from the story's `design.md` and `git diff --name-status <default branch>` whether the story added, removed or renamed a box (module, data store, outside service, app, kind of user) or an arrow between two boxes.

- **No** (most fixes, and changes inside a module): leave the map as it is. Write `Design map: no change, <why>` in `delivery-summary.md`.
- **Yes:** edit only those boxes and arrows, taking them from the diagram in `design.md` as corrected by the final diff. Keep the map's place, format and layout. Write `Design map: updated <path>, <what changed>`. If you can't edit its format (an image, an online board), list the exact changes there for the human.
- **No map yet:** create it on this story, whatever it changed: the whole system in one Mermaid diagram, one box per module (not per class or file), grouped by area with `subgraph`. Mark what you didn't verify. Write `Design map: created <path>`.

Keep only boxes and arrows on it: a detail such as a timeout or a route belongs on the area's page, where it changes without touching the map. The map needs no `verified:` stamp, because every story's `Design map:` line is its check; the `commit` gate fails without that line.

**Decisions to review.** Under the diagram, the same page lists what AI decided without the human. They review by opening the page (GitHub draws the diagram), with no prompt and no tokens, so each row must make sense alone:

| Decision | Where on the map | AI chose, and why | Instead of | Your call |
|---|---|---|---|---|
| [PRICE-1/DEC-2](<relative link to its decisions.md>) | orders → pricing | reject the order when pricing is down: never sell at a wrong price | use the last known price | |

- **Add a row at wrap-up**, also when no box or arrow changed, for each `SHIFTED-RIGHT` decision, and as `<STORY>/design` for the chosen approach when the design had real alternatives and the human wasn't asked at Gate 1. One line each, in plain words: the record holds the detail. Skip choices the human made and ones with no real alternative. The `commit` gate, run with `--docs`, fails when a `SHIFTED-RIGHT` decision has no row.
- **"Your call" is the human's column:** they type `keep` or `rework: <why>` in the page itself, or add a row for a box that looks wrong. Never fill it for them; empty means not reviewed yet, so don't ask about it.
- **Every wrap-up picks up the answers** already there: `keep` removes the row and marks the record `CONFIRMED`; `rework` stays until the rework is delivered, and gets a backlog item. Don't start the rework yourself: the human does, for all of them at once (`SKILL.md`, Step 1.1).

## Migration from an in-repo `.tasks/`

If a code repo holds story folders or a knowledge base (for example `ntp-api/.tasks/`), the coordinator migrates them once, at Step 0, before the first story:

1. Show the human what moves (folders, ADR drafts, knowledge entries) and where (`tasks_dir`, `knowledge_dir`, or `architecture_docs_dir` for ADRs that already exist there; on a name clash keep the docs-repo copy and tell the human). Ask once with `AskUserQuestion`.
2. On yes: copy into the docs repo, then remove from the code repo (`git rm -r`), and update the config paths. Both changes stay uncommitted; they are committed at wrap-up in a separate commit per repo, message "Move story documents to docs repo", without a separate ask. No history rewriting.

Never write a story file into a code repo "just for now": if `tasks_dir` resolves inside a code repo, stop and fix the config first.
