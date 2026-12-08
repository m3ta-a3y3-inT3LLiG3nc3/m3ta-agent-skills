---
name: finance-flags
description: Read-only money check across brands — revenue by offer, campaign ROI, affiliate payout reconciliation, open invoices, subscriptions and tool spend — with a worst-first list of flags. Use for ROI questions, "are we getting paid?", a spend review or invoice status.
---

# Finance flags

Read-only. This skill looks and flags; it never pays, charges, refunds, transfers or changes billing.

## Sources
Payment processor (read-only), CRM revenue, ad-spend exports, affiliate dashboards/exports, an affiliate ledger, a tools/subscriptions list.

## Steps
1. **Revenue** by brand and offer: this month vs last.
2. **Campaign ROI**: spend, leads, cost per lead, appointments, closes, revenue, return on ad spend per campaign vs its target.
3. **Affiliate reconciliation**: expected commission (orders × rate) vs reported vs received, per program; flag gaps > 5% or payouts > 30 days late.
4. **Open invoices**: who owes what, days outstanding; draft polite reminders (the owner sends).
5. **Spend review**: each subscription/tool — cost, last used, overlap with another tool; list cancel/downgrade candidates (the owner decides).
6. **Flags**, worst first: missing payouts, negative-ROI campaigns, unused subscriptions, overdue invoices, unusual charges.

## Output
`finance/YYYY-MM-flags.md` (or a sheet). Receipt.

## Guardrails
Never move money, approve payouts, cancel subscriptions or change billing. Never store card or bank numbers in notes. Not tax or accounting advice.
