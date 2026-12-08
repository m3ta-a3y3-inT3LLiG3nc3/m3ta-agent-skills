---
name: youth-program-ops
description: "Run youth sports programs end to end — flag football camps, leagues and youth officials programs: planning, registration forms, waivers, parent comms, staffing, grants and sponsors. Use for camps, registration, waivers, league setup, or grant applications ."
---

# Youth Program Ops

**Tier (cost/effort):** 3

## Inputs
- Required: program type (camp / league / clinic / officials program), dates, location, age groups, partner(s).
- Optional: budget, capacity, coaches, sponsor list, prior flyers and forms.

## Steps
1. **Meta Way gate** on entry; open `vault/20-Areas/Coach-Meta/programs/<program-slug>/`.
2. **Program plan** — schedule, ratios (coaches per kids), equipment, field/venue, insurance, weather and emergency plan, budget, pricing and scholarships.
3. **Registration form** — collect only what's needed. Health/allergy and emergency-contact fields go to the smallest group who need them; restrict form and sheet access; never put kids' data in public docs, the vault's synced root or a cloud model.
4. **Waiver** — draft injury waiver/release, emergency care authorization and an opt-in (not default) media release. Mark it DRAFT — a local attorney or the league's insurer must review before use.
5. **Parent comms** — confirmation, what to bring, day-before reminder, weather/cancellation note, post-program thank-you + feedback form.
6. **Staffing** — coach/volunteer roles; background-check and safe-sport training requirements per the league/state; check-in/check-out procedure.
7. **Funding** — sponsors (packages, logos with permission) and grants (e.g. league foundations and community sports grants): eligibility check, deadlines, draft narrative; user submits.
8. **Wrap-up** — attendance, feedback, finances, photos only with media release, lessons for next time.

## Guardrails
- Minors' data: minimum collected, access-restricted, never used for marketing without guardian opt-in, never stored in synced or shared locations.
- Waivers and legal docs are drafts until reviewed by a lawyer or insurer.
- Parent messages go out only after approval.
- Receipt to `ops/receipts/YYYY-MM-DD/`.
