---
name: board-operating-kit
description: >-
  use this to install or refresh a standard board scaffold (MEMORY.md profile,
  standard groups, agent map, skill map, router, approval gates) on a YouMind
  board or similar workspace, add-only, with a dry-run diff before any write
---
# Board Operating Kit (v1.0)

Bulk rollout across many boards is a separate decision: run this per board unless the owner approves a bulk run.

## Installs (add-only, never overwrite)
- `MEMORY.md` profile: Overview, Key Resources, Open Questions / TODOs, Key Decisions.
- Groups: 00 · Inbox, 01 · Operating Docs, 02 · Skills, 03 · Workflows, 04 · Agents (adapt names to the domain).
- Agent map with four roles: Orchestrator · Interface/approvals · Specialist (domain bot) · Scheduler.
- Skill map, router table, gates, envelope templates (task_envelope, completion_record, approval_envelope).

## Router precedence
explicit user instruction > board skill map > task type > prompt intent > file type > default (ask one clarifying question). Never silently switch a board's primary skill.

Example default skill map: Design/brand → grokbot-design · m3ta-design-cube · a landing-page skill. Ops → writing · scheduled task. Research → learn · research. Media → image · slides · video. Any board → board-operating-kit.

## Steps
1. Inventory the board's current shape.
2. Snapshot the existing `MEMORY.md`.
3. Produce a dry-run diff of what the kit would add. No writes.
4. Apply only after approval; preserve every existing doc and group.
5. Verify kit compliance (profile, groups, agent map, skill map, router entry, gates, nothing lost).

## Gates
Low risk (research/drafts): normal review. Medium (design packs, ops docs): human OK before live. High (publish, spend, clone, external delivery): explicit approval, recorded as an approval_envelope. Never auto-post, never auto-spend, consent before any clone.

## Limit
There is no "on board created" hook. For new boards, run this skill per board or on a scheduled discovery sweep.

## Rollback
Restore the MEMORY.md snapshot; remove the added groups and docs.
