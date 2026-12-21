---
name: learning-session-agenda-planning
description: Plan one study session as a timed agenda (blocks, done-when criteria, review questions, rules) from the user's learning roadmap and their prior session notes, without writing any files. Use whenever the user shares their roadmap link (a claude.ai/artifact URL) with a session date and time window, or says "plan today's session", "create agenda for this learning session", "what should I study in this slot", "start session Sat 28/11 8:30-9:30", even if they never say "agenda".
---

# Learning session agenda planning

Turn "here is the roadmap and my time slot" into a one-hour plan the learner can start immediately. The output is a reply in chat only. Saving notes is a separate step that happens at the end of the session, so writing files now would pre-empt it.

## Steps

1. **Find where the learner is.** In the learning hub (the working directory; it has `CLAUDE.md`, `sessions/`, `log/`), run `python3 <skill base directory>/scripts/gather_context.py <hub dir>`, where the skill base directory is the path shown when this skill loads. It prints the latest weekly log, the last 3 session notes (Win, Still unclear, Next step) and the last learning week and hours per milestone. Read the hub's `CLAUDE.md` for rules (language, who writes code, per-feature loop). If there is no hub, ask for the prior notes instead of guessing.
2. **Read the roadmap.** Fetch the artifact link with the Artifact tool (`action: read`), then follow its linked tab/schedule for the learning week the notes say is next. If it cannot be read, say so and plan from the notes alone.
3. **Look at the real files** for the upcoming topic (existing exercise code, tests, the project repo) so the agenda starts from what exists, not from what the roadmap assumes.
4. **Pick the topic.** Take the next roadmap item after the last "Next step"; honour "Still unclear" items as a warm-up. Say in one line whether this milestone is ahead, on track or behind (notes decide, not the calendar). If the other milestone has had no session for 2 weeks or under 3 hours that week, mention it.
5. **Fit it to the time window** given by the user (date, start, end). Blocks must add up exactly to the window, in local time, with a 5-minute warm-up and a closing block that saves the session and previews the next step.
6. **Reply with the agenda** in the format below. Offer to start block 1 or change the plan; do not save anything.

## Output format

```
# Agenda: <day date, start–end> (<tool: Claude Code | Claude chat>)

**Win:** <one observable end state, e.g. an endpoint returns an answer>

| Time | Block | What you do | Done when |
|---|---|---|---|
| 8:30–8:35 | **1. Warm-up** | ... | a checkable statement |
...

## Review questions
- 3-4 questions the learner answers aloud, in terms of design, data flow and failure modes, not syntax.

## Rules for this session
- Rules from the hub's CLAUDE.md that apply (e.g. learner decides the design, Claude writes the code; one small module; learner writes one test of their own; no secrets in notes).

Next step after this session: <one line>
```

## Principles

- Every block has a **done-when** that can be checked by running something or explaining something; "read X" is not a done-when.
- Who does what follows the hub's rules: the learner designs and explains, Claude implements and tests. Do not decide the design for them; where a decision is missing, list it as a question inside the block.
- One working, tested result per session beats several half-finished ones. Leave a small buffer if the slot is under 90 minutes.
- Keep it short enough to read in two minutes. Write in the language the hub's CLAUDE.md requires (English by default).
- Never include secrets or company data in the agenda.
