---
name: handoff
description: Save or resume where the work on this branch stands, in a note kept in the repo (`.handoff/<branch>.md`), so another AI provider (Claude, Codex, Gemini) or a later session can continue without the chat history. Use when the user hands off to another AI provider or session, switches to another AI, pauses or stops for today, asks to save progress, asks "where were we", or asks to resume or continue work another AI started; also when the branch already has a handoff note and you are about to stop after changing files. Not for handoffs between deliver-story roles.
---

# Handoff

The project's working state lives in the repo, never only in a chat. Any provider can read the note and continue; switching provider changes nothing in the project.

**The note:** `.handoff/<branch>.md` at the repo root, where `<branch>` is `git symbolic-ref --short HEAD` with `/` replaced by `-` (`feat/login` → `.handoff/feat-login.md`). One file per branch, so work on parallel branches never collides, and the note travels with its branch.

## Resume

1. Find the note for the current branch. If there is none, say so and ask what to work on; don't read other branches' notes unless the user asks.
2. Read it, then check that the repo still matches it: `git status`, `git log --oneline -5` (is its commit there, and what came after?) and the files it names. If they disagree, trust the repo and say what differs. If its work is already merged, it's a leftover: say so, don't follow it, and offer to delete it (don't delete it unasked).
3. Tell the user in two or three lines where things stand and what you'll do next (its first **Next** item), then continue. Ask first only if **Open questions** blocks that step.

## Save

Write or update the note when the user hands off or switches provider, and before you stop after changing files on a branch that has a note. Rewrite it so it's true now; don't append a log.

```markdown
# <goal in one line>

Updated: <YYYY-MM-DD> by <provider, e.g. Claude Code / Codex / Gemini> at <short commit, `git rev-parse --short HEAD`>

## Done
- <finished step, with file or commit>

## In progress
- <what is half done, and its state: files touched, tests failing, commands to rerun>

## Next
1. <the very next step, concrete enough to start without asking>

## Decisions
- <choice made and why, so the next provider doesn't reopen it>

## Open questions
- <what only the user can answer>

## Links
- <story, plan, PR, issue, docs>
```

- Keep it under about 40 lines. Leave out empty sections.
- No secrets, tokens or personal data: the note may be committed.
- If a skill keeps its own state (deliver-story's story folder), link to it under **Links** instead of copying it.
- An untracked `.handoff/` note doesn't count as uncommitted work (for example in deliver-story's "repos clean" check).
- Commit the note with the branch's work when you commit; the user decides when. It has to be pushed for a cloud or web agent to see it.
- The note must never reach `main`: delete it in the branch's last commit before the pull request is merged, or when the branch is abandoned.
- One provider per branch at a time: two providers rewriting the same note in different clones will conflict.
