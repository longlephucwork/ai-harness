# Parallel runs (several stories at once, no conflicts)

Two runs conflict only where they share something mutable: a working tree (a branch switch under another run), a running server (port, database), or a docs file both edit. Give each run its own copy of each, and merge the shared docs files by rebase at the end. Every run, even a lone one, follows this, so nothing changes when a second starts.

## 1. One worktree per repo per run

At Step 1 (after the story ID is known) the coordinator creates, for the docs repo and every code repo the story may change:

```
git -C <repo> worktree add <worktrees_dir>/<STORY>/<repo> -b <story_branch> <default branch>
```

`worktrees_dir` defaults to `<project root>/.worktrees` (add it to `.git/info/exclude`, not to a tracked ignore file). From then on **every path in this run is inside its worktree**: `tasks_dir`, `knowledge_dir`, project docs, source, tests. Hand the absolute worktree paths to every subagent. Never `git switch`/`checkout` in a main checkout and never edit one: other runs and the human use it.

- **Same story in two sessions.** The run writes `<worktrees_dir>/<STORY>/.run.lock` (time and one line of who) at start and refreshes it with every `handoff-log.md` line. If `<STORY>`'s worktree or branch already exists: a lock younger than 60 minutes means another session is live, so don't resume it; start an independent run with the next free suffix (`<STORY>-r2`, `-r3`), used everywhere the story ID is (branch `story/<STORY>-r2`, worktrees, story folder, ids in log lines, ports, data), and tell the human in one line. No lock or an older one means the earlier session is gone: read its `run-log.md`/`handoff-log.md` and resume. Two runs of one story are independent attempts: at Gate 2 the human keeps one and drops the other; the delivery summary names the sibling run. Delete the lock at `WRAPPED`/commit. An existing branch that belongs to a different story is an ID clash: ask for another ID.
- The coder skips its `git switch -c` step: the branch exists, the worktree is clean.
- A repo the story turns out to need later gets its worktree then, the same way.
- Install dependencies per worktree (`install` command), not shared.

## 2. Own port, own data

Before the app is started for the first time, pick a free port per service (`lsof -i :<port>`; start from the config's port and add 1 until free), write them to `scope.md` under "Run environment", and start every server on that port (env var or flag), never the config's default. Data the app writes (database, files, uploads) goes to a per-run location (a copy of the seed in the worktree or a database named `<app>_<STORY>`); never point a run at a shared dev database it might mutate. Browser and curl tests use only the run's URLs. Stop servers by the PID you started. If the app can't take a port or data path from the environment, say so in `scope.md`; runs of that app are then serialized (the second waits for the first's `DELIVERED`).

## 3. Shared docs files: rebase, keep both

`docs_index`, `knowledge_dir/INDEX.md` and project docs pages are edited by several runs. While working, change only the lines you own (add your row, edit your section); don't reformat, sort or rewrite the file, so the diffs stay small. At wrap-up, before the docs-repo commit, the coordinator runs `git rebase <default branch>` in the docs worktree (and in each code worktree). On a conflict in an index or docs page, keep both sides' rows (each story adds distinct lines, since stamps and ids carry the `<STORY>`), re-read the merged page for contradictions, and ask the human only if two stories changed the same sentence. Code conflicts mean the stories overlap: stop and ask the human, never resolve silently. Knowledge slugs that collide: keep the newer `learned` entry, cite both stories.

## 4. Check for overlap early

At Step 1 list the other active runs (`git worktree list`, folders in `worktrees_dir`). If another run's `design.md` or branch diff touches files this story will change, record it in `scope.md` ("Overlaps") and tell the human in the scope question; suggest running them in order. Disjoint stories need no coordination.

## 5. After the commit

The commit stays on the story branch in its worktree; merging, pushing and removing worktrees are the human's asks. Remove a worktree (`git worktree remove`) only after they say it's merged or dropped.
