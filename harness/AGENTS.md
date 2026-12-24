# Shared rules (ai-harness)

Answer concisely and succinctly: keep it short and to the point. Lead with the answer, skip preamble, recaps and filler. Add detail only when the user asks or it is needed to be correct.

## Using the ai-harness skills outside Claude Code

These skills were written for Claude Code. When you run one:

- `${CLAUDE_PLUGIN_ROOT}` (used by the dev-workflow skills) means `{PLUGIN_ROOT}`.
- Where a skill says to ask with `AskUserQuestion` and you have no such tool, ask in plain text: one decision per message, numbered options, your recommendation first, last option "Other (write your own)". Wait for the answer.
- deliver-story: use `solo` mode. `hybrid` needs Claude Code subagents.
- define-story and check-architecture only write the story or the review. While running them, do not edit code, create branches, commit, push or run builds. Writing the `.handoff/` note is fine. Claude Code enforces this with a hook; here you enforce it yourself.
- deliver-story never pushes to `main`/`master` and never uses `gh pr merge --auto`.

## Switching providers

The project's working state lives in the repo, not in a chat. If the current branch has a handoff note (`.handoff/<branch>.md`, `/` in the branch name replaced by `-`), read it before you start and continue from its Next steps. Keep it updated with the handoff skill before you stop after changing files, and write one when the user hands off or switches provider.
