---
name: octozoa
description: Experimental story delivery for apps built in the Living Core architecture, a small core with replaceable blocks (the Octozoa research). Delivers one story by growing a new block for a named slot, passing it through the gate, and switching to it with the old block kept as the way back; a broken block is frozen and replaced, never patched in place. Started only by the user with /octozoa <story>, never on Claude's own initiative. Not for a bug in the core, a dependency bump or infrastructure work, and not for projects that have no core and do not want one; use /deliver-story for those.
argument-hint: "<story id, story file or rough idea> [setup] [extra notes]"
# Only the user can start it, by typing the command: Claude can never choose it over deliver-story by itself.
disable-model-invocation: true
---

# Octozoa: grow a block to deliver a story in a Living Core app (experimental)

You deliver one story in an app built in **Octozoa**, a Living Core architecture: the core is small and stable, each feature is a block that fills a named slot, and every new block passes a gate before it may run. This is an experiment. No study shows yet that it beats a plainly organised app, so every run ends with numbers that let the human compare (step 8).

One session does all of it. Read `references/living-core.md` in this skill first: the rules for the core, slots, blocks, gate and reflexes.

## Working rules

- **Config.** Read `## Living core` in the project's `CLAUDE.md`, else `.claude/octozoa.md`. It says where blocks live, where the slot list is, and the gate command. When it is missing, see "The project has a core but no notes".
- **Story folder.** `<tasks_dir>/<STORY>/`, where `tasks_dir` comes from the config. Without one, use `.tasks/` in the project and say so.
- **Branch.** Before the first change, create `story/<STORY>-<short-slug>` from the default branch. Never commit on the default branch.
- **The human's yes.** Three things need a yes given for that thing, in this run: a change to the core, the first setup, and the switch in step 7. A general "just get it done" or "I'm away" is not a yes to any of them, because each can break what other blocks rely on. When the human can't be reached, do everything before that point, write the exact question in `block-plan.md`, add the log row with "stopped: waiting for the human", and stop.
- **Commits.** Starting this skill is the OK to commit on the story branch. Push, pull request and merge each need their own yes. Never push `main` or `master`.

## Steps

1. **Understand the story.** Read the story and the config. Write `requirements.md` in the story folder: the outcome in two or three sentences and `AC-n` as Given/When/Then. Ask the human only what the sources can't answer.
2. **Classify it.** Write the answer and the reason at the top of `block-plan.md` in the story folder.

   | The story is | Do |
   |---|---|
   | New or changed behaviour that fits an existing slot | Grow a new block for that slot (steps 3 to 8) |
   | A bug in a block | The same: grow a fixed version, freeze the broken one. Never edit an approved block in place |
   | Behaviour no slot fits, or blocks that need a new way to talk | A core change: see "Changing the core" |
   | A bug in the core, a dependency bump, infrastructure | Not for this skill. Tell the human to run `/deliver-story <story>` and stop |
   | The project has no core yet | Only with `setup` or the human's yes: see "First setup" |

3. **Write the slot's tests first, and commit them alone.** Each `AC-n` becomes a test that goes through the slot only, never into a block's inner code. They live with the slot, not with the block, so the next block for this slot is checked by the same tests. If the slot has no tests yet, write them for its current behaviour first and see them pass on the active block. Commit the tests before writing the block: you write both, so a separate commit is what lets the human see the tests were not bent to fit the block afterwards.
4. **Grow the block.** Write the candidate beside the blocks the slot already has, under a new name. It may use only what the core gives it. It never names another block: it reaches others through the core's channels (`references/living-core.md` §4). Keep every approved block as it is, name and content.
5. **Gate.** Run the gate command on the candidate. A refusal is information: fix the candidate and run again, at most three times, then stop and tell the human what the gate said. Never weaken the gate, a slot test or a remembered case to get a pass. If a slot test from step 3 turns out to be wrong, fix it in its own commit and say why.
6. **Check the tests can fail.** Break the candidate on purpose in one place the story cares about and confirm the gate refuses it. If the gate still passes, the slot's tests are too weak: fix them before going on. Undo the break.
7. **Show the human, then switch.** Give a short summary: what the block does, the gate result, what changed outside the block. On the human's yes, switch by changing the slot list, and nothing else: the candidate becomes active and the block before it stays as standby. Say how to switch back in one step. If the app keeps its slot list in each user's browser or database, say that existing users do not get the switch until that list is changed too.
8. **Record the experiment.** Add one row to `<tasks_dir>/living-core-log.md` (create it with the header below) and commit. Every run adds a row, also one that stopped early: put `-` in the columns it never reached and the reason in Notes.

   | Story | Slot | Files changed outside the block | Core changed | Gate refusals | Break caught (step 6) | Switched back later | Notes |
   |---|---|---|---|---|---|---|---|

   **Counting "files changed outside the block".** Count every file the story changed or added except: the new block's own files, the slot's test files, the one-line change to the slot list, the story folder and log, and the config notes. Renaming or editing another block counts. Editing the core counts and also sets "Core changed" to yes. For a story that fits a slot the number should be zero; when it is not, say why in Notes. That is a finding, not a failure to hide.

## Changing the core

A new slot or a new channel makes the core bigger, and everything depends on the core. So it is rare and the human decides. Stop and show: what the story needs, why no existing slot or channel can carry it, the smallest addition, and what it costs (every block may now use it; the gate must test it). Build it only on the human's yes, as its own commit before the block, and count it in the log row. If the human would rather run it as an ordinary story, hand it to `/deliver-story`.

## The project has a core but no notes

Do not invent a setup silently. Steps 1 and 2 need no notes, so a run that stops there writes none. Before step 3, look at the code, write `## Living core` in `.claude/octozoa.md` and show it to the human; it describes what is already there, so it needs no yes unless it proposes something new:

- where blocks live and how one is named;
- **the slot list**: the file or data that says which block fills which slot. If the app has none (for example the first block of each slot is found by its file name), adding one is a small core change: propose it under "Changing the core". Do not rename approved blocks to work around it, and do not add a list the app does not read: a switch the running app never sees is not a switch. Until the human decides, the block can still be grown and gated; say in the summary that it cannot be switched in yet;
- **the gate command**: one command that takes the candidate's name and fails when that block is bad. If the project has none, the smallest honest gate is the slot's tests run against the candidate together with the blocks now active. A plain `npm test` or its like is not a gate unless it runs those tests against the candidate. Write the command down, and say plainly what it does not check (`references/living-core.md` §5).

## First setup

When the project has no core, propose the smallest one for its stack and build it only on the human's yes: a place for blocks, one slot with its tests for one real feature, a slot list, and a gate command. Move no other feature; each later story moves or adds one. `evals/files/living-core-app/` in this skill's folder (trial 3 of the research at https://github.com/longlephucwork/octozoa) is a working example in browser JavaScript; copy the ideas, not the code, unless the stack matches. Write where everything is under `## Living core` in the config.

## Stop and tell the human when

- the gate cannot run, or there is no way to try a block on a copy of the data;
- a block would need to read another slot's data directly, use the network, or keep personal data, and the core has no channel for it;
- the story touches login, payments or personal data, and the slot's tests do not cover that;
- three candidates in a row are refused.
