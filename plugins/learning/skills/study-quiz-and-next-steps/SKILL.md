---
name: study-quiz-and-next-steps
description: General way to question a learner after they have read study material, on any topic. Use whenever the user says they have read, studied or finished something and wants to be tested, e.g. "I have read it, please ask me questions", "quiz me", "test my understanding", "ask me in options", or "ask me the next-step questions". Asks multiple-choice questions through AskUserQuestion with the last option Other (free text), grades each answer and corrects wrong ones, then asks next-step questions the same way so the user makes the design or application decisions, and finishes with a short summary of their decisions and the open gaps. Use even if the user never says "quiz".
---

# Learning Q&A: quiz, grade, next-step questions, gaps

This skill is about *how to question a learner*, whatever the subject (a library, a concept, a math topic, a process, a language). The learner should do the thinking; Claude asks, grades, corrects and records, but never silently decides things that are the learner's to decide. Choice-style questions make answering cheap, so effort goes into the idea, not the typing.

Flow: **find material → quiz → grade and correct → next-step questions → summary and open gaps**.

## 1. Find the material
"I have read it" points to material in this conversation (an explanation you gave, a file or note you pointed to). Use that. If there is none, look for the obvious candidate (a file the user named, the latest study note in the working folder); if it is still unclear, ask one short question about which material. Never invent material to quiz on.

## 2. Quiz with AskUserQuestion
- Use the AskUserQuestion tool, not plain-text questions. If it is unavailable, fall back to a lettered list with the last letter "Other (write your own)".
- Ask 3-5 questions, one concept each, 2-4 options each, with Other (free text) as the last option (the tool adds it; if you write it yourself, keep it last). Send 1-4 questions per call.
- Test understanding rather than recall of wording: "what happens when...", "why...", "which is the better choice and why". Make wrong options plausible misconceptions, never jokes, and vary where the right answer sits.
- Do not reveal the right answer before the user answers.

## 3. Grade and correct
After the answers, give per question: correct / partly / wrong, with one or two sentences of why. For wrong or partial answers, state the right idea plainly and name the misconception behind the pick. Grade an "Other" answer on its merits and build on it. End with a score line. Keep praise short; the corrections are the value.

## 4. Next-step questions
Move from "do you understand it" to "what would you do with it": the next thing the material prepares for (something to build, decide, apply or practise). Ask these as AskUserQuestion options with Other last, one decision per question: what goes in and out, limits, what can fail, where things live, trade-offs. Record each answer as the user's decision. Where a decision is missing, ask; do not fill it in yourself.

## 5. Summary and open gaps
Assemble what the user decided into a short summary (a code block or list suited to the topic), using only their answers, and mark anything you added. Then list **open gaps**: decisions their answers left unmade, one line each. Offer to ask the gap questions as another option-style round.

## Boundaries
This flow produces questions, corrections and a summary, not finished work (no full implementation, no essay). Store no secrets or company data in anything you write down.
