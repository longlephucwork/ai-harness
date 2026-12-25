# Replaceable parts: build a feature like a Lego brick

AI makes code cheap to write, so there is a lot of it, and some will turn out wrong. When a feature sits in one place behind one entry, a bad one is switched off at once, then deleted or rebuilt without touching the rest. When it is spread through the code, every removal is a risky edit. So the design decides up front how each new feature comes out again, and a script proves it.

## An option, off by default

This is an experiment: no study was found that measures the approach as a whole. Turn it on for a project with `replaceable_parts: on` in the config, or for one story with `/deliver-story <story> parts` (`no-parts` turns it off). The human's word beats the config. The coordinator writes the choice in `scope.md`; every role reads it there. When it is off or not stated, ignore this file: no "Parts" section, no flag or removal check on its account.

To judge it, run some similar stories with it on and some with it off, and compare the "Parts experiment" line in their `run-log.md`. The real test comes later: when a feature is replaced or removed, note in that story's `run-log.md` how many files changed and what broke.

## When it applies

With the option on:


- **Yes:** the story adds a capability of its own: a route, screen, job, integration or set of rules that users could live without.
- **No:** a bug fix, a dependency bump, a refactor, a small change inside existing code, or something everything else depends on (login, the core data model). Write `None: <why>` under "Parts" in `design.md`. Don't force a brick where the honest answer is that nothing works without it.

**Existing features stay as they are.** Turning the option on never starts a refactor. Converting an old feature is its own story and goes through the worth-it gate like any other; its cost is driven by how many files call into the feature and whether it shares tables, more than by its size. It pays off mainly for features that change often or are likely to be replaced.

Most stories have one part. Two pieces that can't live without each other are one part.

## The rules for a part (`P-n`)

1. **One home.** Code and its tests live in one folder with a distinctive name (`bulk-export`, not `utils`), placed where the project keeps its modules.
2. **One entry.** The rest of the app calls the part only through its entry (the exported function, route handler or component), never its inner files. The entry's inputs, outputs and errors are written under "Contracts". That is a plain function or module: no interface, registry or plugin system for it (AP-ST-6).
3. **Contract tests go through the entry only.** They say what a replacement must also do, so a rebuilt part is checked by the same tests. Tests of the wiring and the switch (a route with the flag on and off) go in a second file in the same folder, so they leave with the part.
4. **Few, listed wiring points.** Existing files change only where the part is plugged in, as thin as possible: an import and one call or route block, no feature logic. The part uses other modules through their public functions and never makes them depend on it.
5. **One switch.** One flag, checked where the part is wired in, not inside it. Off means the app behaves as before; a missing or unreadable value counts as off. Use the project's flag system, else one config value. It needs an owner and a removal date (AP-ST-7); when nobody has named them, propose the story's requester and three months, and list both for the human in the delivery summary. Test both on and off; the acceptance criteria are checked with it on, and the delivery summary says how to turn it on. The flag alone is not a reason to start devops. A flag never replaces an authorization check. A part users can't reach (an internal helper) needs no flag; say so.
6. **Its data is its own.** New tables or columns belong to the part and nothing else writes them. Prefer a new table to new columns on a shared one. The exception is erasing a person's data: if the part stores personal data, plug it into the app's erase and export features and list that as a wiring point. Removing the code leaves the data in place; dropping it is a separate decision for the human, never shifted right.

## Prove it: the removal check

The coder runs this before `CODE-READY`, from the repo root, for each part:

```bash
python3 ${CLAUDE_PLUGIN_ROOT}/skills/deliver-story/scripts/remove_part.py <part folder> \
  --unwire "<command that takes out the wiring>" --cmd "<build, typecheck and test command>"
```

It works on a temporary copy: deletes the folder, runs `--unwire`, fails if any code still names the folder, then runs `--cmd`. A pass means the rest of the app builds and its own tests pass without the part. `--unwire` is usually `git checkout <default branch> -- <wiring files>`; when a wiring file also holds other changes to keep, remove just the part's lines (`sed`, a small patch).

Log one line per part under Self-checks in `coder-log.md`: `P-1 removal check: PASS` with the command. The `code-ready` gate fails without it. A failure means something reaches past the entry or an existing test now depends on the part: fix the boundary, don't widen `--unwire` to hide it. If a fix later changes the wiring, run it again.

The check sees only what the build and tests exercise. In a language without a type check, or with thin tests, the reviewer also looks for hidden links (strings, events, shared tables).

## Later: switch off, replace, remove

- **Switch off:** set the flag to off. This is the first move when a part misbehaves.
- **Replace:** build the new part in its own folder beside the old one, run the same contract tests against it, point the wiring at it, then delete the old folder.
- **Remove:** delete the folder, the wiring, the flag and its config, and list the data left behind for the human to decide on.
- **Keep:** once the human accepts the part for good, remove the flag by its date. The part stays removable by its folder and wiring.

Each is a normal story or bug fix; the "Parts" table says where everything is.
