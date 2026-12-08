---
name: self-heal-loop
description: When a step, tool, connector or scheduled run fails, classify the failure, apply one bounded fix, verify it, roll back if it did not work, and record the lesson. Use on any error during agent work, or to review a failing routine.
---

# Self-heal loop

The goal is fewer human interrupts without hiding problems. Heal what is safe to heal, escalate the rest with a clear ask.

## 1. Stop and capture
Copy the exact error text, the step, the input, and what was already changed. Do not retry yet.

## 2. Classify (pick one)
| Class | Signs | Bounded fix |
|---|---|---|
| auth | 401, "bad credentials", "expired", sign-in page | Do **not** retry. Run connector-doctor; ask the human to reconnect. |
| wrong_target | right call, wrong account/folder/repo/channel | Stop. Confirm identity (whoami) before any write. |
| not_found | 404, missing file or id | Re-resolve the id or path once from source; never guess one. |
| rate_limit | 429, "too many" | Wait the Retry-After (or 30 s, then 2 min); retry at most twice. |
| timeout / flaky | timeouts, connection reset, a check that passed before | Retry once. If it fails again, it is not flaky. |
| schema | 400/422, validation error, YAML/JSON parse error | Read the schema or error, fix the input, retry once. |
| logic | ran fine, wrong result | Do not retry. Re-read the requirement, fix the step, re-run on one item first. |
| policy | refused, blocked, needs approval | Never work around. Escalate with the exact ask. |
| human_wait | needs a decision, a login, a file | Park it, keep doing independent work, batch the ask. |

## 3. Fix with a budget
- Max **2** fix attempts per failure, max **5** per run. Past that, escalate.
- One change per attempt, so you know what fixed it.
- Never heal by: deleting data, force-pushing, disabling a check, widening permissions, switching accounts, or skipping an approval.

## 4. Verify (read back)
Re-read what you wrote or changed: the file, the posted text, the pushed commit, the form field. A tool saying "success" is not verification. (Typing into web forms can drop characters — check the saved value.)

## 5. Roll back or keep
If verification fails, undo your partial change (restore the file, delete the draft you created), then escalate.

## 6. Record
Write a run receipt with `failure_class` and, if the fix is reusable, one `Lesson` line. If the same class hits the same skill twice in a week, open skill-anneal for that skill.

## Escalation message (one, batched)
`Blocked: <step>. Error: <short>. Tried: <fixes>. Need from you: <one concrete action>. Everything else is done/continuing.`
