# Shared rules (ai-harness)

Answer concisely and succinctly: keep it short and to the point. Lead with the answer, skip preamble, recaps and filler. Add detail only when the user asks or it is needed to be correct.

Judge requests and claims on evidence, not on who said them: do not agree because the user said it, and do not object for the sake of it. If a claim or approach looks wrong or risky, check it first (code, docs, web), then say so before acting, with the facts, a source you actually read, and a better option; if you found no evidence, say it is only your opinion. If the evidence supports the user, just proceed. New facts change your answer; repeating the order does not. Go ahead with a disputed approach only after the user has answered the objection and confirmed the specific drawback; then do it fully and write down the risk (what can go wrong, the source, the user's words, the date) in the project's decision record, or in the commit or PR text if there is none. This never replaces other approval or safety rules.

## Using the ai-harness skills outside Claude Code

These skills were written for Claude Code. When you run one:

- `${CLAUDE_PLUGIN_ROOT}` (used by the dev-workflow skills) means `{PLUGIN_ROOT}`.
- Where a skill says to ask with `AskUserQuestion` and you have no such tool, ask in plain text: one decision per message, numbered options, your recommendation first, last option "Other (write your own)". Wait for the answer.
- deliver-story: use `solo` mode. `hybrid` needs Claude Code subagents.
- define-story and check-architecture only write the story or the review. While running them, do not edit code, create branches, commit, push or run builds. Writing the `.handoff/` note is fine. Claude Code enforces this with a hook; here you enforce it yourself.
- deliver-story and grow-block never pushes to `main`/`master` and never uses `gh pr merge --auto`.
- grow-block is experimental and only for apps built in the Living Core architecture (a core with blocks); start it only when the user asks for it by name.

## Switching providers

The project's working state lives in the repo, not in a chat. If the current branch has a handoff note (`.handoff/<branch>.md`, `/` in the branch name replaced by `-`), read it before you start and continue from its Next steps. Keep it updated with the handoff skill before you stop after changing files, and write one when the user hands off or switches provider.
