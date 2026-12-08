---
name: crm-stage-sync
description: Keep every lead's stage current in the CRM or tracker in the same run as the contact — contacted, replied, call booked, won, not a fit — then read it back before reporting. Use whenever an agent sends something to, hears from, or books someone.
---

# CRM stage sync

## Rule
Update the stage **before** you report the event. Never tell the owner about a reply, send or booking while the row still shows the old stage.

## Stage map (adapt names to your CRM)
| Event | Stage |
|---|---|
| You sent anything | Contacted |
| They wrote back | Replied |
| They declined / not a fit | Not a fit (with reason) |
| Meeting booked | Call booked |
| Closed and paid | Won |
| No reply after the follow-up sequence | Nurture |

## Steps
1. Collect every stage change from this run.
2. Write them in one batch (upsert on the key column: email or contact id).
3. Read the rows back and confirm the new stages and dates.
4. Report: counts per stage, plus names only where the owner must act.

## Rules
- One card per person. Write only to your own tracker; if the person lives in another agent's or team's tracker, add them to yours or ask, never overwrite theirs.
- Deal values and close dates come from the CRM, never from memory.
