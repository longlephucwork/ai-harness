---
name: handoff
description: Save or resume where the work on this branch stands, in a note kept in the repo (`.handoff/<branch>.md`), so another AI provider (Claude, Codex, Gemini, their desktop or web apps) or a later session can continue without the chat history. Use when the user says hand off, switch to another AI or provider, pause, stop for today, save progress, "where were we", resume or continue from another AI, or when the branch already has a handoff note and you are about to stop after changing files.
---

# Handoff

The project's working state lives in the repo, never only in a chat. Any provider can read the note and continue; switching provider changes nothing in the project.

**The note:** `.handoff/<branch>.md` at the repo root, where `<branch>` is `git symbolic-ref --short HEAD` with `/` replaced by `-` (`feat/login` → `.handoff/feat-login.md`). One file per branch, so work on parallel branches never collides, and the note travels with its branch.

## Resume

1. Find the note for the current branch. If there is none, say so and ask what to work on; don't read other branches' notes unless the user asks.
2. Read it, then check that the repo still matches it: `git status`, `git log --oneline -5` and the files it names. If they disagree, trust the repo and say what differs.
3. Tell the user in two or three lines where things stand and what you'll do next (its first **Next** item), then continue. Ask first only if **Open questions** blocks that step.

## Save

Write or update the note when the user hands off or switches provider, and before you stop after changing files on a branch that has a note. Rewrite it so it's true now; don't append a log.

```markdown
# <goal in one line>

Updated: <YYYY-MM-DD> by <provider, e.g. Claude Code / Codex / Gemini>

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
- Commit the note with the branch's work when you commit; the user decides when. It has to be pushed for a cloud or web agent to see it.
- When the branch is merged or abandoned, delete its note.
