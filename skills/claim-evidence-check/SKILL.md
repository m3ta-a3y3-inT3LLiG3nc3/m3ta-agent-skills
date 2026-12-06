---
name: claim-evidence-check
description: Decision tree that labels any claim Confirmed, Unconfirmed or PARKED before it enters a draft, a tracker or a knowledge base. Use before stating any fact, figure, credential, partner term or date in content or a deal note.
---

# Claim evidence check

Run it on every claim. It takes seconds, and it is what keeps a brand credible.

## Tree (start at `sourced`)
- **sourced**: Can you point to a live URL, a paid invoice, a document, or a login the owner can produce? Yes → `current` · No → `parked`
- **current**: Is the source dated and not contradicted by a later decision (check `superseded-by`)? Yes → `confirmed` · No → `recheck`
- **parked**: Has the owner deliberately set this aside? Yes → `is_parked` · No → `unconfirmed`
- **recheck**: Does the newer source confirm it? Yes → `confirmed` · No → `unconfirmed`
- **confirmed** → Label **Confirmed** and cite the source inline.
- **unconfirmed** → Label **Unconfirmed**. Keep it out of public copy and add it to the open-questions list.
- **is_parked** → Label **PARKED**. Do not use it.

## Hard rules
- Never invent market size, commission rates, revenue estimates, conversion numbers, follower counts or hex colors.
- A partner's spoken figure (credits, referral %, pricing) is Unconfirmed until it is in writing.
- When a decision lands, set `superseded-by:` on what it overrides and mark the contradicted claims PARKED.
- An unsourced number is written as "not sourced", never estimated.
