---
name: entity-admin
description: Business entity and admin tracker — LLCs, EINs, fictitious names, annual reports, SAM/IRS registrations, domains and DNS, business email and admin rights, with deadlines and owners. Use for entity setup, filings, "what's due", domains, or admin accounts.
---

# Entity Admin

**Tier (cost/effort):** 2
**Schedule (optional):** monthly on the 1st

## Entity register
`vault/00-System/entities/register.md` — one row per entity or DBA: legal name · state · type · status (planned / filed / active / inactive) · formation date · owners and roles (as confirmed in signed docs only) · registered agent · EIN obtained (yes/no — never the number) · fictitious names linked · annual report due · bank (name only) · domains · business email · admin owners · source documents.

## Steps
1. **Meta Way gate** on entry.
2. **Verify** — status from the state's official business registry (your state's business entity search) and the user's documents; mark anything unconfirmed as "reported".
3. **Deadlines** — formation steps, fictitious-name publication and filing, annual reports, registrations (IRS, SAM.gov if pursuing government work), licenses, renewals. Put dates on the calendar only after approval.
4. **Domains and email** — registrar, DNS host, expiry, MX/SPF/DKIM/DMARC set?, who has admin, recovery email set? (via connector-doctor for checks).
5. **Open decisions** — ownership splits, brand names, structure questions go to decision-audit, not here.
6. **Checklist** — what the user (or their accountant/lawyer) must do next, with official links.

## Guardrails
- Never store EINs, SSNs, ID numbers or account numbers — yes/no and "where kept" only.
- Not legal or tax advice; recommend a lawyer/CPA for structure and tax choices.
- No filings, payments or registrar changes on the user's behalf.
- Receipt to `ops/receipts/YYYY-MM-DD/`.
