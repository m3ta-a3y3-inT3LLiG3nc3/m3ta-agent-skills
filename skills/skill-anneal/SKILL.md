---
name: skill-anneal
description: Self-annealing for skills — read receipts, failures and human corrections, propose small edits to a SKILL.md, test them on saved cases, and keep only changes that do better. Use weekly, after repeated failures, or when the same correction has been given twice.
---

# Skill anneal

Annealing = small, tested changes that remove the causes of repeated failures and corrections. Not rewrites.

## Inputs
- `python3 ../run-receipts/scripts/receipt.py summary --days 14` (or your receipts folder) — pick skills with problem rate ≥ 25% or 2+ corrections.
- The receipts' `Failed` and `Lesson` sections, postmortems, and the human's actual corrections (their words).
- The skill's current SKILL.md.

## Steps
1. **Pick one skill.** Never anneal several at once.
2. **Name the pattern.** Write each repeated problem as: trigger → what the skill did → what was wanted. Need at least 2 occurrences; a one-off is not a pattern.
3. **Build cases.** For each pattern, save a test case in `skills/<name>/evals/cases.md`: the input, and what a good output must and must not contain. Add 1–2 cases the skill already handles well (so the fix does not break them).
4. **Propose the smallest edit** that addresses the pattern: a clearer step, a rule, a check, a default, an example. Prefer adding a check over adding prose.
5. **Test.** Run the old and new skill on every case (fresh agent session each, so nothing leaks). Score pass/fail per case.
6. **Keep or drop.** Keep the edit only if it passes more cases and breaks none. Otherwise drop it and note why.
7. **Ship.** Run skill-lint, commit with a message that names the pattern, add a line to `skills/<name>/CHANGELOG.md` (date, pattern, change, cases passed before → after).
8. **Watch.** Check the next 5 receipts for that skill. If the problem rate did not drop, revert.

## Rules
- The description (trigger text) is part of the skill: anneal it when the skill fires at the wrong time or not at all.
- Never anneal away a guardrail (approval gates, confirmed-only facts) to make a case pass.
- If the edit is to someone else's or a shared skill, propose it as a PR or draft; don't overwrite.
