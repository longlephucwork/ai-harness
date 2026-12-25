---
name: grow-block
description: Experimental story delivery for apps built in the Living Core architecture, a small core with replaceable blocks (research/living-core). Delivers one story by growing a new block for a named slot, passing it through the gate, and switching to it with the old block kept as the way back; a broken block is frozen and replaced, never patched in place. Started only by the user with /grow-block <story>, never on Claude's own initiative. Not for projects that have no core and do not want one, and not for a change to the core itself beyond the first setup; use /deliver-story for those.
argument-hint: "<story id, story file or rough idea> [setup] [extra notes]"
# Only the user can start it, by typing the command: Claude can never choose it over deliver-story by itself.
disable-model-invocation: true
---

# Grow a block: deliver a story in a Living Core app (experimental)

You deliver one story in an app built in the **Living Core** architecture: the core is small and stable, each feature is a block that fills a named slot, and every new block passes a gate before it may run. This is an experiment. No study shows yet that it beats a plainly organised app, so every run ends with numbers that let the human compare (step 8).

One session plays every role in turn. `V1` below is `${CLAUDE_PLUGIN_ROOT}/skills/deliver-story`; this skill reuses its rules instead of repeating them.

Read first:

- `references/living-core.md` in this skill: the rules for the core, slots, blocks, gate and reflexes.
- `V1/references/standalone.md`, "Working rules": config, where output goes, asking the human, boundaries.
- `V1/references/run-rules.md`: commits, branches and pull requests. Never push `main` or `master`; work on a story branch and open a pull request only when the human says so.

## Steps

1. **Understand the story.** Read the story, the project's config and its "Living core" notes (where the core, the slots, the library and the gate command are). Write `<tasks_dir>/<STORY>/requirements.md` from `V1/templates/requirements.md`, short: the outcome and `AC-n` as Given/When/Then. Ask the human only what the sources can't answer.
2. **Classify it.** Write the answer and the reason at the top of `block-plan.md` in the story folder.

   | The story is | Do |
   |---|---|
   | New or changed behaviour that fits an existing slot | Grow a new block for that slot (steps 3 to 8) |
   | A bug in a block | The same: grow a fixed version, freeze the broken one. Never edit an approved block in place |
   | Behaviour no slot fits, or blocks that need a new way to talk | A core change. Stop and ask the human (see "Changing the core") |
   | A bug in the core, a dependency bump, infrastructure | Not for this skill. Tell the human to run `/deliver-story <story>` |
   | The project has no core yet | Only with `setup` or the human's yes: see "First setup" |

3. **Write the slot's tests first.** Each `AC-n` becomes a test that goes through the slot only, never into a block's inner code. They live with the slot, not with the block, so the next block for this slot is checked by the same tests. If the slot has no tests yet, write them for its current behaviour first and see them pass on the active block.
4. **Grow the block.** Write the candidate beside the blocks the slot already has, under a new name. It may use only what the core gives it. It never names another block: it reaches others through the core's channels (`references/living-core.md` §4). Keep every approved block as it is.
5. **Gate.** Run the project's gate command on the candidate. A refusal is information: fix the candidate and run again, at most three times, then stop and tell the human what the gate said. Never weaken the gate, a slot test or a remembered case to get a pass.
6. **Check the tests can fail.** Break the candidate on purpose in one place the story cares about and confirm the gate refuses it. If the gate still passes, the slot's tests are too weak: fix them before going on. Undo the break.
7. **Show the human, then switch.** Give a short summary: what the block does, the gate result, what changed outside the block. On the human's yes, make the candidate the active block and leave the one before it as standby. Say how to switch back in one step.
8. **Record the experiment.** Add one row to `<tasks_dir>/living-core-log.md` (create it with the header below) and commit the story on its branch.

   | Story | Slot | Files changed outside the block | Core changed | Gate refusals | Break caught (step 6) | Switched back later | Notes |
   |---|---|---|---|---|---|---|---|

   "Files changed outside the block" is the number that tests the idea: for a story that fits a slot it should be zero. When it is not, say why in Notes; that is a finding, not a failure to hide.

## Changing the core

A new slot or a new channel makes the core bigger, and everything depends on the core. So it is rare and the human decides. Stop and show: what the story needs, why no existing slot or channel can carry it, the smallest addition, and what it costs (every block may now use it; it must be tested by the gate). Build it only on the human's yes, as its own commit before the block, and count it in the log row.

## First setup

When the project has no core, propose the smallest one for its stack and build it only on the human's yes: a place for blocks, one slot with its tests for one real feature, a list that says which block fills which slot, and a gate command. Move no other feature; each later story moves or adds one. `research/living-core/trials/trial-3-living-core/` in the ai-harness repo is a working example in browser JavaScript; copy the ideas, not the code, unless the stack matches. Write where everything is under "Living core" in the project's config.

## Stop and tell the human when

- the gate cannot run, or there is no way to try a block on a copy of the data;
- a block would need to read another slot's data directly;
- the story touches login, payments or personal data, and the slot's tests do not cover that;
- three candidates in a row are refused.
