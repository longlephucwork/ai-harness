# my-claude-plugin

Skills, agents, scripts and tools exported from [ai-self-learning](https://github.com/longlephucwork/ai-self-learning): tasks this user's Claude Code learned from their own repeated work and approved, then exported for sharing. No session data or test fixtures are included.

## Contents

- **Skills:** learning-roadmap-revision, learning-session-agenda-planning, study-quiz-and-next-steps, assess-change (from [software-change-assessment](https://github.com/longlephucwork/software-change-assessment))

Version 0.2.3.

## Install

This repo is also a one-plugin marketplace. In Claude Code:

    /plugin marketplace add <this repo: owner/repo, git URL or local path>
    /plugin install my-claude-plugin@my-claude-plugin

## Hooks

- `hooks/hooks.json`: a `UserPromptSubmit` hook that adds an instruction to every message telling Claude to answer concisely and to the point. To turn it off, disable the plugin or remove this file.
