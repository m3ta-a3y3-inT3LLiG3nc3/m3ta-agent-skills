---
name: mission-cockpit
description: Run a multi-agent mission with visible stages — Waiting on you, In progress, Review, Delivered — with an executor that picks the team, an Approve Plan gate before any spend, a live timeline of agent-to-agent briefs, and long output landing in files. Use when an objective needs more than one specialist or will produce a long report.
---

# Mission cockpit

## Mission spec (required before launch)
Objective (one outcome sentence) · owner and executor agent · team (executor picks, or a named list) · priority (standard / high / critical) and target date · limits (wall time, max steps, max cost, max report length) · post-finish (auto-deliver vs hold for review) · acceptance tests · stop/rollback rule · **artifact path** (vault folder, doc, ticket attachment — chat is never the artifact).

## Stages (mirror them in your ticket tool)
1. **Waiting on you** — spec drafted or plan generated; blocked on the owner's **Approve Plan**.
2. **In progress** — plan approved; agents working; a timestamped feed of executor↔specialist briefs is visible.
3. **Review** — work finished, waiting for final sign-off (when post-finish = hold).
4. **Delivered** — accepted; artifact linked; active load cleared.

## Steps
1. Write the spec (ask the owner up to 5 sharp questions first — goal, parameters, cost envelope, can't-dos, done).
2. Hand it to one executor (executor-handoff); the executor returns a step plan and team.
3. **Approve Plan gate**: nothing that spends credits, money or many agent-hours runs before the owner approves the plan.
4. Run. Silence mid-mission fails the transparency bar — post short status lines with links.
5. Long output goes to the artifact path (long-reports-to-docs).
6. Acceptance: check against the tests in the spec, by reading the artifact, not chat scrollback.

## Don't
Buy or install a third-party "mission control" app without the owner's yes; spin up a second chief-of-staff bot to wrangle agents; fan the same prompt out to every specialist.
