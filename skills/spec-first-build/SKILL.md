---
name: "spec-first-build"
description: "Use when starting a new build in Antigravity or Claude Code from a rough idea: interview, write a spec to the vault, then run a goal-driven build with critics."
---

# Spec-first build (grill, then goal)

Source: teardown of "Antigravity 20 new features" (2026-12-06). Works in Antigravity (/grill-me, /goal, /swarm) and in Claude Code (same steps, done by hand).

## 1. Grill
In Antigravity, send:
```
/grill-me I want <one-line idea> for <brand>. Ask one question at a time with your suggested answer.
When done, write the agreed plan to vault/<Area>/specs/<slug>.md and the rules to gemini.md.
```
In Claude Code: ask the questions one at a time yourself, each with a suggested answer, max 10. Then write the same spec file.

The spec must state what "done" means: the exact deliverable, size or length, and the folder it lands in.

## 2. Goal + swarm
```
/goal Build <slug> per specs/<slug>.md. Done = <exact deliverable, size, length, folder path>.
/swarm Use a builder+critic pair per part. Critic uses the strongest model; builders use a fast, cheap model.
Add a stall monitor. Each helper works only in its own subfolder. Test the result in the built-in browser.
Stop and report if usage passes 60% of the weekly limit.
```
For a single hard part, use /boost (paid) or one expert pass instead of a swarm. For many copies of one job, use /run-workflow on a fast, cheap model.

## 3. Check and close
- The main agent tests anything user-facing in the browser (swarm helpers can't open one).
- When something breaks, describe what you see or send a screenshot instead of debugging files yourself.
- Run /learn on any correction you had to make twice, then copy the saved rule into the vault.
- Write a short QA report next to the deliverable.

## Rules
- /goal has no time cap, so always include the usage stop line.
- Never reuse Antigravity's sign-in or tokens in outside tools or loops.