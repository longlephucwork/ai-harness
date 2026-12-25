# Octozoa, a Living Core architecture: rules for octozoa

Source: `paper.md` in the octozoa repository (https://github.com/longlephucwork/octozoa). These rules are the part of that design the three trials have exercised. Parts that are designed but not built (the AI sub-core that chooses blocks by itself) are left out on purpose.

## 1. The parts

| Part | What it is | Rule |
|---|---|---|
| Core | The small, stable program that runs blocks | Knows no block by name. Changes rarely, and only with the human's yes |
| Slot | A named place for one kind of feature | Has a written contract (inputs, outputs, errors) and its own tests |
| Block | One feature, self-contained | Fills one slot. Uses only what the core gives it |
| Library | The approved blocks of each slot | Several per slot. One is active; the others are standby or frozen |
| Slot list | Which block fills which slot now | Data, not code: switching a block is one change to this list |
| Gate | The check every new block passes | Refuses a block that fails; a refused block never enters the library |

## 2. How big is a block

One feature a user could live without: a report, a photo upload, a set of rules. Two pieces that cannot work without each other are one block. Login and the core data model are not blocks.

## 3. Where a block lives

By default a block is a folder or file in the repo, in the place the core loads blocks from, so it is reviewed and versioned like any code. Store blocks as text in a database only when the project must change them without a deploy; then the gate and the owner's approval are the only way in, and blocks need isolation from each other before strangers can write them.

## 4. How blocks talk

Never directly. Everything goes through the core, by one of these channels:

- **Ask for data:** a block asks the core for another slot's items; the core calls whichever block provides them.
- **Offer a piece of screen:** a block gives the core a piece to draw inside another block's page.
- **Actions:** the core routes a user's action to the block that owns it.
- **Signals:** a block sends a named signal; the core passes it to every block that receives that name. The sender does not know who receives it, and a receiver that fails does not stop the sender.
- **Questions:** a block asks a named question that one other block answers. No answer means that slot is empty; handle it.
- **Rules:** a rule block is asked before an action runs and may refuse it with a reason. A rule across two blocks lives here, not inside either block.

Each slot has its own data. A block cannot read or write another slot's data. Data belongs to the slot, so it stays when the block changes.

## 5. The gate

Before a block enters the library, the gate, on a copy of the data and never the live data:

1. loads the candidate with the blocks now active and checks the app starts;
2. runs the slot's tests;
3. exercises every channel the block uses (draws its pages, asks its rules about every action, replays recorded signals);
4. runs every remembered case of the slot (§7).

It must be one command with a pass or fail result. It catches crashes and failed tests, not a wrong result nobody wrote a test for: say so when it matters.

A project may start with less: the slot's tests run against the candidate with the blocks now active (points 1 and 2). That is a valid first gate as long as the project's notes say which points it skips.

## 6. States and reflexes

A block is **active** (fills the slot), **standby** (approved, the way back), or **frozen** (failed while running, kept as evidence).

- A broken block is frozen, not deleted and not patched. A fix is a new block.
- If the project runs blocks in production with a reflex: a block that fails three times in a row is frozen and the standby takes the slot; with no standby the slot is left empty and the rest of the app keeps working; two freezes in a row lock the slot until a person looks.
- Without a reflex, the same moves are done by hand: switch the slot list back, mark the block frozen with the reason.

## 7. Memory

When a block is frozen, keep the data that broke it as a test for the slot, but only if the failure repeats on that data and another approved block passes on it. Otherwise the cause may be the data and the lesson would be wrong. Every later block for the slot must pass the kept cases. Remove a case when the running block also fails on it. Keep no personal data in a case; reduce it to the smallest data that still shows the failure.

## 8. Known limits

- Unmeasured: no comparison with a plain design exists yet. The log in step 8 is how this project finds out.
- Changing a block that holds live data is untested when the new block needs a different data shape. Treat a data-shape change as a core change.
- Two blocks can each pass the gate and still work badly together; the gate tests the candidate with the blocks active now, not with every combination.
- A growing library needs pruning: remove a frozen block once its case is kept and nobody needs the evidence.
