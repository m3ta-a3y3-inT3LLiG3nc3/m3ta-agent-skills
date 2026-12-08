---
name: elephant-goldfish-review
description: The Elephant–Goldfish Model (EGM) for changes that matter — the Elephant (full-context author) writes a design, a Goldfish (a fresh reviewer with no prior context) reviews only the design and the diff, then the owner approves. Includes the tier markers every change declares. Use before shipping any non-trivial change to code, agents, workflows or shared knowledge.
---

# Elephant–Goldfish review (EGM)

**Why:** the author remembers everything (the Elephant) and so misses what's unclear or wrong. A reviewer who remembers nothing (the Goldfish) sees the work the way a newcomer, a future agent, or a user will.

## Tiers — every change declares exactly one
- `EGM: T1 docs/designs/<name>.md` — changes production behavior, agents, data, money or anything outward. Needs a design doc, a Goldfish review and owner approval.
- `EGM: T2` — research or drafts that don't change production behavior. Goldfish review recommended.
- `egm-skip: <reason>` — only for allowlisted reasons: `bugfix`, `typo`, `lookup`, `status-read`, `one-line-config`, `docs-typo`, `revert`, `format`, `lint`, `deps-patch`, `ledger`.
Never combine markers. Put the marker in the PR description, task or receipt.

## Elephant (author) — design doc for T1
`docs/designs/<name>.md`: objective (one sentence) · context and constraints · proposed change · alternatives considered · risks and how they fail · rollback · tests/acceptance · who and what it touches · open questions. Frontmatter: `egm: tier-1-draft-awaiting-goldfish`.

## Goldfish (reviewer)
1. Start a **fresh** session or agent with no access to the author's chat. Give it only the design doc and the diff (or draft).
2. It answers: Is the objective clear? Does the change do what the doc says? What breaks, for whom? What's missing (tests, rollback, permissions, privacy)? What would you ask before approving?
3. Findings are numbered, each marked blocker / should-fix / nit.

## Close
The Elephant resolves every finding (fixed, or why not). Update frontmatter to `egm: tier-1-goldfish-passed`. The owner approves; record the approval. Only then merge, deploy or write to shared systems.

## Rules
A Goldfish never reviews its own work. A failed or skipped review on T1 stops the change. Pairs with release-gate and publish-gate-decision.
