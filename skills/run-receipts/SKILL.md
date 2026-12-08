---
name: run-receipts
description: The receipt every skill and agent run writes, plus a ledger summary — what ran, what changed, what failed and why. Use at the end of any run, when a skill says "write a receipt", or to answer "what did the agents do this week?"
---

# Run receipts

Receipts are the memory that self-healing and self-annealing learn from. No receipt, no learning.

## Where
`ops/receipts/YYYY-MM-DD/HHMM-<skill>.md` in the vault (or any folder you choose; pass `--root`).

## Format
```
---
skill: content-cascade
status: ok            # ok | partial | failed | blocked
started: 2026-12-08T09:12:00-05:00
minutes: 6
failure_class:        # auth | not_found | rate_limit | schema | timeout | flaky | logic | policy | human_wait
corrections: 0        # times a human had to fix or redo the output
---
## Did
- one line per action that changed something (file, post draft, message draft, row)
## Outputs
- path or link for each deliverable
## Failed / skipped
- what, why, what is left to do
## Lesson
- one line, only if this run taught something reusable
```

## Steps
1. Write the receipt **after** checking the outputs exist (read them back). Never record "done" for something you did not verify.
2. Fill `status` honestly: `partial` if anything asked for was not delivered; `blocked` if waiting on a human or an outside system.
3. Count `corrections` from this run's human feedback ("no, redo", "that's wrong", edits to your draft).
4. Create it with `python3 scripts/receipt.py new --root ops/receipts --skill NAME --status ok --summary "..."` and edit the body, or write it by hand.
5. Weekly: `python3 scripts/receipt.py summary --root ops/receipts --days 7` gives runs, failure rate, corrections and top failure classes per skill. Feed it to skill-anneal and weekly-ceo-review.

## Rules
- No secrets, tokens, card numbers or customer private data in receipts.
- One receipt per run, even when it failed. Failed runs are the valuable ones.
