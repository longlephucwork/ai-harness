---
name: learning-roadmap-revision
description: Create or revise a multi-week learning roadmap (usually a claude.ai artifact) for the user's own study plan. Use when the user asks to update a road map from their learning history or session logs, tick completed sessions, remove exact dates, weekdays or time slots (keep weeks, items and durations), or build a new phased roadmap for something they want to learn, such as a small specialist model. Also use for "make the roadmap flexible", "I study whenever I have time", or "add a track to my roadmap".
---

# Learning roadmap revision

The user keeps a phased, week-by-week learning roadmap, usually as a claude.ai artifact, plus session notes and weekly logs on disk. This skill covers two jobs: **revise** the existing roadmap from what the logs show, or **create** a new roadmap in the same style.

## Principles (learned from the user's corrections)

- **Weeks, not days.** The user studies whenever they have time. Plan by week: item names plus durations. Drop calendar dates, weekdays and time slots (lunch, evening, Saturday, "12:35"). Vague target timeframes ("about Q2 next year", "around month 8") are fine; dates make a plan look fixed when it is only an estimate.
- **Logs are the truth.** A session is done only if a session note or log says so. Never tick from the calendar.
- **Apply a rule everywhere.** When the user gives a cleanup rule for one tab, apply it to every tab and the overview text (including any weekly timetable), then verify by searching. If you cannot check a tab, say so.
- **Don't invent.** Keep existing item names and durations. Don't change gates or goals without the user's yes.

## Revise an existing roadmap

1. Read the artifact with the Artifact tool (`action: "read"`) and any linked documents. If the read returns only type metadata, the roadmap is a Docs-type artifact: read and edit it with the docs connector instead (its `read`, then `update` or `batch`), not a page publish. If it still can't be read, say so and ask for the content; never fabricate it.
2. Read the session notes / logs (check the working folder: `sessions/`, `log/`, or files the user attached). Build the done-list with `python3 <skill base directory>/scripts/completed_sessions.py <folder-or-files>`; it prints each note's date, topic, hours, learning_week and Win (hours show `?h` when a note has no `hours` field, so don't total hours from it, read them from the weekly log).
3. Say in one line where the user is vs the plan (ahead / on track / behind by N weeks), and what you will change. Confirm before publishing if you would change more than dates, ticks and wording (phases, gates, item names, durations).
4. Edit: rewrite the schedule by week, tick done items, remove dates/weekdays/time slots, soften dates in overview text. Keep structure and style.
5. Check for leftovers: `python3 <skill base directory>/scripts/find_date_slots.py <file-or-html>` lists weekdays, month-day dates, clock times and slot words with line numbers. Run it on the text you are about to publish and fix every hit that is not intentional (a note on what remains is fine).
6. Publish the update to the same artifact URL (read it first so the publish isn't refused), or if you cannot publish, write the revised roadmap to a local file and say so.
7. Report: what changed, what was ticked and from which notes, what was left alone or unchecked (e.g. another tab), and the date-free pacing assumption.

## Create a new roadmap

1. Read the reference roadmap the user links (docs connector if the Artifact read returns only metadata), to copy its structure, phases, gates and style. First check whether it already has a milestone or track covering the request; if so, map the request onto it (and add only what is missing, such as a domain-choice step) instead of duplicating it. Also note any tab that still has dates and tell the user.
2. Ask only what is missing (domain, hours per week). Prefer a project whose answers a script can score, so scoring is cheap and the learner needn't label by hand.
3. Draft: how it fits the existing plan, a week-by-week plan (items + durations, no dates or time slots), phase details with a gate each (scoring set and baseline before tuning, a measurable pass condition).
4. Publish as a new artifact (call the Artifact `quickstart` first, per its rules), summarise it, and offer next-step choices (e.g. choose the domain, with 3-4 project ideas and a recommendation).

## Output expectations

A concise summary to the user in plain English: what changed, what was ticked, what is unverified. Don't store secrets or company data in the roadmap.
