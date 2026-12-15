# Parallel runs (several stories at once, no conflicts)

Two runs conflict only where they share something mutable: a working tree (a branch switch under another run), a running server (port, database), or a docs file both edit. Give each run its own copy of each, and merge the shared docs files by rebase at the end. Every run, even a lone one, follows this, so nothing changes when a second starts.

## 1. One worktree per repo per run

At Step 1 (after the story ID is known) the coordinator creates, for the docs repo (always, even if it is not a code repo and not listed under the config's code repos) and every code repo the story may change, before writing any story file, including `assessment.md`:

```
git -C <repo> worktree add <worktrees_dir>/<STORY>/<repo> -b <story_branch> <default branch>
```

`worktrees_dir` defaults to `<project root>/.worktrees` (add it to `.git/info/exclude`, not to a tracked ignore file). From then on **every path in this run is inside its worktree**: `tasks_dir`, `knowledge_dir`, project docs, source, tests. Hand the absolute worktree paths to every subagent. Never `git switch`/`checkout` in a main checkout and never edit one: other runs and the human use it.

- If `<story_branch>` or `<worktrees_dir>/<STORY>/` already exists, it's a resume of this story (or an ID clash): read `run-log.md`/`handoff-log.md` there and continue; if it belongs to a different story, ask for a different ID.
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

The human's yes to "commit and merge?" at Gate 2 covers the merge and the clean-up; pushing stays a separate ask. After the commits, for each repo (code repos first, then docs): in the main checkout `git merge --ff-only <story_branch>` (the branch was rebased in §3; if it is no longer a fast-forward, rebase once more, and stop and ask on a conflict), then `git worktree remove <worktree>` and `git branch -d <story_branch>`. Use `-d`, never `-D`, so an unmerged branch is kept. Stories dropped without a merge are cleaned up the same way only on the human's say-so.
